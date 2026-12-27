"""Exercise native search, consent and illustrations against an isolated static server."""
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import json
import os
from pathlib import Path
from threading import Thread
import tomllib
from urllib.parse import urlsplit

from playwright.sync_api import sync_playwright

assert __debug__
config = tomllib.loads(Path("zensical.toml").read_text())["project"]
prefix = urlsplit(config["site_url"]).path
evidence = Path("verification")
evidence.mkdir(exist_ok=True)
api = "https://api.github.com/repos/chris-day/ISO20022-Editor"
optional = {api, api + "/releases/latest"}
live = os.getenv("LIVE_GITHUB") == "1"
log = {"live": live, "requests": [], "errors": [], "states": {}}
phase = "initial"


class Handler(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def do_GET(self):
        if not self.path.startswith(prefix):
            self.send_error(404)
            return
        self.path = "/" + self.path[len(prefix):]
        super().do_GET()


def check(page, base):
    global phase
    page.set_default_timeout(8000)
    page.on("pageerror", lambda error: log["errors"].append(str(error)))
    page.on("requestfailed", lambda r: log["errors"].append([r.url, r.failure]))
    page.on("response", lambda r: log["errors"].append([r.url, r.status]) if r.status >= 400 else None)
    page.on("request", lambda r: log["requests"].append([phase, r.url]))

    def route(request_route):
        url = request_route.request.url
        if url.startswith(base) or (live and url in optional):
            request_route.continue_()
        elif url in optional:
            request_route.fulfill(json={"tag_name": "test", "stargazers_count": 1, "forks_count": 1},
                                  headers={"Access-Control-Allow-Origin": "*"})
        else:
            request_route.abort()

    page.context.route("**/*", route)
    form = page.locator("form[name=consent]")
    box = form.locator("input[name=github]")
    footer = page.get_by_text("Change cookie settings", exact=True)

    def state(expected):
        page.wait_for_load_state("networkidle")
        data = page.evaluate("({local: {...localStorage}, session: {...sessionStorage}})")
        data["cookies"] = [c["name"] for c in page.context.cookies()]
        log["states"][phase] = data
        choice = data["local"].get(prefix + ".__consent")
        assert (choice is None) == (expected is None), data
        assert bool(json.loads(choice or "{}").get("github")) == bool(expected), data
        assert not data["cookies"]
        external = {u for p, u in log["requests"] if p == phase and not u.startswith(base)}
        assert external == (optional if expected else set()), external

    def save(name, action, expected):
        global phase
        phase = name
        with page.expect_navigation(wait_until="load"):
            form.get_by_text(action, exact=True).click()
        state(expected)

    def reopen(checked):
        footer.click()
        form.wait_for()
        assert box.is_checked() == checked
        if not page.locator("#__settings").is_checked():
            form.get_by_text("Manage settings", exact=True).click()

    page.goto(base)
    form.wait_for()
    assert not box.is_checked()
    state(None)
    page.screenshot(path=evidence / "initial.png")
    save("reject", "Reject", False)
    reopen(False)
    save("accept-empty", "Accept", False)
    reopen(False)
    form.locator(".task-list-control").click()
    assert box.is_checked()
    save("opt-in", "Accept", True)
    reopen(True)
    save("revoked", "Reject", False)
    # Eliminate the theme's session cache so it cannot mask a post-revocation request.
    page.evaluate("sessionStorage.clear()")
    page.reload()
    state(False)
    reopen(False)
    save("reading", "Reject", False)
    assert page.locator("a.md-source").first.get_attribute("href") == config["repo_url"]
    assert "Made with" not in page.locator("footer").inner_text()
    assert page.evaluate("""async () => {
      const image = new Image();
      image.src = document.querySelector('link[rel=icon]').href;
      await image.decode();
      return [image.naturalWidth, image.naturalHeight]
    }""") == [57, 38]
    page.locator("button.md-search__button").click()
    page.locator("input:visible").fill("StatementTransport")
    result = page.locator('a[href*="MessageTransportMode/#worked-example"]:visible').first
    result.wait_for()
    assert result.evaluate("el => !!el.getRootNode().host")
    result.click()
    page.wait_for_url("**/MessageTransportMode/#worked-example*")
    page.wait_for_load_state("networkidle")
    for slug in ("", "guide/", "practice/", "BusinessProcess/", "MessageTransmission/", "coverage/", "recovery/", "activity/"):
        page.goto(base + slug, wait_until="networkidle")
        assert not page.locator(".mermaid").count(), "Review new Mermaid renderer and its requests"
        page.locator("article img").evaluate_all("imgs => Promise.all(imgs.map(i=>i.decode()))")
        if slug == "guide/":
            assert page.locator("article table tr").count() == 6
            assert page.locator("article img").count() == 5
        if slug == "practice/":
            assert "Credit Entry Through Transit Account" in page.locator("article").inner_text()
        if slug == "MessageTransmission/":
            assert "1. Bank → Resident" in page.locator("article").inner_text()
        if slug == "BusinessProcess/":
            assert page.locator("article ol").count() == 2
        for device, w, h in [("desktop", 1360, 900), ("mobile", 390, 844)]:
            page.set_viewport_size({"width": w, "height": h})
            page.wait_for_timeout(250)
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), slug
            page.screenshot(path=evidence / f"{slug.strip('/') or 'home'}-{device}.png")
    # Decode the remaining manual illustrations, including off-screen diagrams.
    files = sorted(p.name for p in Path("docs/images").iterdir())
    page.evaluate("""async urls => Promise.all(urls.map(async url => {
        const image = new Image();
        image.src = url;
        await image.decode();
        if (!image.naturalWidth) throw Error(url);
    }))""", [base + "images/" + name for name in files])
    state(False)
    assert not log["errors"], log["errors"]


with ThreadingHTTPServer(("127.0.0.1", 0), partial(Handler, directory="site")) as server:
    Thread(target=server.serve_forever, daemon=True).start()
    try:
        with sync_playwright() as pw:
            browser = pw.chromium.launch()
            check(browser.new_page(), f"http://127.0.0.1:{server.server_port}{prefix}")
            browser.close()
    finally:
        server.shutdown()
        name = "live.json" if live else "browser.json"
        (evidence / name).write_text(json.dumps(log, indent=2) + "\n")
print("Browser checks passed", list(log["states"]))
