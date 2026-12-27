# Maintaining the manual

Edit Markdown in [docs](docs/index.md). The public source tree is self-contained. Keep drafts, operator notes, local paths and credentials outside it. Check any new file for publication rights before adding it to the manifest. Zensical copies even unlinked assets.

## Local build

Use CPython 3.14 on Linux x86-64, matching CI. Run from the checkout root. Skip creation if the repository already has a working environment.

```bash
python3.14 -m venv .venv
.venv/bin/python -m pip install --no-deps -r requirements-docs.txt
.venv/bin/python -m pip check
.venv/bin/zensical build --clean --strict
.venv/bin/python scripts/check_docs.py
.venv/bin/zensical serve --dev-addr 127.0.0.1:8000
```

Open [the preview](http://127.0.0.1:8000/ISO20022-Editor/). Stop the server with Ctrl+C. The native [llmstxt implementation](https://zensical.org/docs/compatibility/mkdocs/plugins/#llmstxt) uses the public Pages URL for the absolute Markdown links in `site/llms.txt`. The checker verifies those links against local files before publication. See [llmstxt output conventions](https://pawamoy.github.io/mkdocs-llmstxt/). No additional plugin, preprocess hook or aggregated copy is needed.

For browser verification after building, run the following in the same environment.

```bash
.venv/bin/python -m pip install --no-deps -r requirements-docs.txt -r requirements-docs-browser.txt
.venv/bin/python -m pip check
.venv/bin/playwright install --only-shell chromium
.venv/bin/python scripts/check_browser.py
```

CI also installs Chromium's system libraries with `--with-deps`. The test serves the built tree on a temporary loopback port. It intercepts the two GitHub API requests with fixtures so PRs need no credentials or API quota. For a live check, run `LIVE_GITHUB=1 .venv/bin/python scripts/check_browser.py`. Review screenshots and request, error and storage logs in ignored `verification/`. Search results live inside an open shadow root.

To update dependencies, edit the direct pins in [the resolver](scripts/lock_docs.py) and run `.venv/bin/python scripts/lock_docs.py`. Review both requirements diffs. Install both files as above and repeat pip check, strict build and both verification scripts. The resolver uses pip's clean resolution report, independent of unrelated installed packages. The browser file adds only packages outside the build closure.

## Migration record

The [manifest](scripts/migration.json) maps each source, article ID, PDF page range and asset to a destination relative to `docs/`. It records SHA-256 for the originals. All 37 Markdown files are new. The seven sections in [zensical.toml](zensical.toml) follow the desktop guide with an added overview. Add public pages to the inventory, navigation and LLM sections together.

| Input | Treatment |
| --- | --- |
| README.md | Keep a short introduction and links at root. Retain feature history, model and platform information on the home page and topic pages. |
| Help/UserManual.pdf | Keep a byte-identical download. Adapt the cover and contents to the home page and navigation. Combine form references with the corresponding worked pages. Combine pages 43–44 under recovery. |
| Help/guide.html | Use the 35 articles for structure and the revised PDF for the current examples. Retain headings, steps, captions, checks and cross-links. Keep the source ID spelling in each filename. |
| Help/index.html | Convert the quick guide, decision table and diagram gallery to guide.md. |
| Help/images | Keep five matching PNGs and all five SVGs. Replace the other 19 PNGs with images extracted from the revised PDF at the same paths. |
| Supplied favicon.png | Copy to assets/images/favicon.png and use for the tab icon and header. |
| LICENSE | Keep the canonical CC BY-NC 4.0 terms at root and link them in the footer. No separate copyright holder or year was asserted. |

The original ignored Help tree matched all 32 entries of the [2.10.0 Help archive](https://github.com/chris-day/ISO20022-Editor/releases/download/2.10.0/ISO20022Editor-2.10.0-Help.zip) byte for byte. Archive SHA-256 is `5c1955f0f07d0613a628af03f0ed736e54851cac0df6e9e5b41c8e408b2f7b85`.

The revised 45-page PDF still identifies itself as 2.10.0. It replaces the AccountClosing walkthrough and account-opening exercises with Credit Entry. The separate SVG gallery from the desktop quick guide retains its original AccountOpening example. For a source audit, use the original archive for the HTML and images and the current `docs/UserManual.pdf` for `Help/UserManual.pdf`. The checker can also run without the ignored Help directory. The manifest records original Help checksums under `sha256` and the page and published image checksum for each PDF illustration under `pdf_figures`.

The HTML supplied related topics and the PDF added the page 44 zero-missing check. The cover's vector example is expressed in text and retained in the PDF. The [release](https://github.com/chris-day/ISO20022-Editor/releases/tag/2.10.0) models archive contains the practice file and the README corpus. Model data and binaries stay in releases.

The old inline styles, repeated running headers, printed page controls and in-document navigation were replaced with theme navigation, search and topic links. Desktop commands still describe the application. There was no site configuration, previous plugin stack, deployed page path, redirect, local wiki, private draft, filename collision or application test suite. The wiki feature was enabled but its Git endpoint returned repository not found and the web route redirected to the accessible project. This indicates an uninitialized wiki, with no authentication challenge or content to import. No GitHub Wiki URLs were changed. The additional requirements placeholder supplied no extra instructions.

## Privacy

[Native consent](https://zensical.org/docs/setup/data-privacy/) starts with GitHub unchecked. Manage settings exposes the option. Accept saves the selection, so accepting without selecting makes no optional requests. Reject clears the selection. The footer reopens saved settings. The theme stores the decision in local storage and caches repository metadata in session storage after opt-in. The test checks revocation again without the session cache.

Pages, scripts, styles, diagrams, favicon, search index and worker use the site origin. System fonts require no download. No analytics, embeds, Mermaid runtime, diagram CDN or third-party script is configured. The diagrams are static exports. No libraries were separately vendored. With consent, the browser requests the public repository and its latest release at api.github.com. Following links to GitHub separately opens GitHub. Review host logging, retention and applicable privacy obligations before launch.

## Hosting and rollback

GitHub Pages is configured for GitHub Actions at [the project URL](https://chris-day.github.io/ISO20022-Editor/) with enforced HTTPS and no custom domain. The URL still returned HTTP 404 before the first deployment. Keep the case-sensitive `/ISO20022-Editor/` prefix in `site_url`.

The [workflow](.github/workflows/documentation.yml) automatically publishes every push to `main` that passes the build and verification checks. Pull requests run the checks only. The build uploads the verified site as a Pages artifact. A separate deployment job depends on the successful build and uses the `github-pages` environment. Only this job receives Pages write and OIDC permissions.

To republish manually, open **Actions → Documentation → Run workflow**, select **main** and check **Publish the verified site to GitHub Pages from main**. Leaving the box unchecked runs verification only.

After deployment, check the project URL, the illustrated PDF, search, consent and [llms.txt](https://chris-day.github.io/ISO20022-Editor/llms.txt). Follow a Markdown link and confirm it stays under the project prefix.

To roll back a published update, revert the unwanted changes through review. The restored revision deploys automatically when it reaches `main` and passes verification. To undo the initial migration, compare against pre-migration revision `772ff818a94ccb04de322521ede8605174d206b2` and preserve unrelated changes. Reverting the workflow does not withdraw a published site. Unpublish separately with hosting approval if necessary. The original distribution help remains available in the linked release.
