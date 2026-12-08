[README.md](https://github.com/user-attachments/files/36048023/README.md)
# charleswarren.com — engineering portfolio

Static site. No build step, no dependencies, no framework. Four pages, one stylesheet, one small script.

```
index.html                  home
about.html                  about + capability matrix
resume.pdf                  your résumé, linked from every page
work/fatigue-tester.html    the capstone case study
assets/css/styles.css       all styling
assets/js/app.js            mobile menu, sticky header, rail highlight
assets/img/                 favicon, placeholders, your photos later
tools/images.py             photo → WebP pipeline
tools/check.py              link / anchor / alt-text checker
tools/resume.py             builds both résumé variants
```

## Preview locally

A server is already running: <http://127.0.0.1:8000>

To start it again later:

```
& "C:\Users\charl\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe" `
  -m http.server 8000 --bind 127.0.0.1 `
  --directory "C:\Users\charl\Documents\deepseek-harness\default-workspace"
```

Opening `index.html` directly by double-click also works — every path is relative.

## Publishing

Any static host, free tier is enough. Cloudflare Pages is the cheapest long-term because you can buy the domain at cost in the same account.

1. Push this folder to a Git repository (GitHub, GitLab, whatever the host supports), **or** drag the folder into the host's dashboard.
2. Build command: none. Output directory: `/`.
3. Buy `charleswarren.com` (~$10–12/year; hosting stays free), point it at the host, enable HTTPS.

Do not upload `.dsh/` — it holds DSH session state and scratch files, not website content. The included `.gitignore` already excludes it for Git-based deploys; if you drag-and-drop, upload only the pages, `assets/`, and nothing else.

After the domain resolves, three small edits finish the sharing setup — they are deliberately left out now because each needs a real URL:

```html
<!-- in <head> of every page -->
<link rel="canonical" href="https://charleswarren.com/…">
<meta property="og:url" content="https://charleswarren.com/…">
<meta property="og:image" content="https://charleswarren.com/assets/img/machine-featured.webp">
<meta property="og:image:alt" content="The rotating-bending fatigue testing machine.">
```

`og:image` needs to be absolute, which is why there is no share image yet. Add it once the photo exists — it is what makes a LinkedIn or Slack paste show a picture.

## Photos

Five photographs are installed, cropped to the slots they serve. The full-resolution originals are kept in `assets/img/src/`; the site uses the WebP versions.

| File | Where it appears | Source |
|---|---|---|
| `machine-guard.webp` | home hero, case study Fig. 4 | through the acrylic guard |
| `machine-overhead.webp` | home featured band, case study Fig. 2 | overhead of the whole rig |
| `machine-rig.webp` | About featured panel | drive end, driver, load frame |
| `specimen-level.webp` | About intro, case study Fig. 5 | specimen with the level across it |
| `ui-results.webp` | case study Fig. 7 | results screen, 14,569 cycles |

**Three slots still show `IMAGE REQUIRED`**, and each says what is needed:

| Slot | What to shoot |
|---|---|
| Fig. 3 — CAD | isometric SolidWorks assembly render, exported as PNG at 2000 px on white. Do not photograph the screen. |
| Fig. 6 — electronics | the inside of the control box: driver, Mega, HX711, wiring. Honest is better than tidy. |
| Fig. 8 — fracture | macro of the failed specimen's fracture surface. Highest-value photo left. |

To add or replace one:

1. Put the original in `assets/img/src/`.
2. Run `python tools/images.py` — it prints the `<img>` tag with the right width and height.
3. Paste that tag over the placeholder tag in the page.

Export CAD as PNG from SolidWorks at 2000 px or wider on white. Everything else straight off the phone is fine — full resolution, no filters.

## Résumé

`resume.pdf` sits in the project root and every Résumé link points at it directly, opening in a new tab.

There are two versions of the same document, and one source for both:

| File | Has phone number | Where it lives |
|---|---|---|
| `resume.pdf` | no | the site |
| `Charles_Warren_Resume_11-2026_revised.pdf` | yes | `Documents/`, for direct applications |

Both are generated from `tools/resume.py`. To change the wording, edit that file's content block and rebuild:

```
python tools/resume.py
```

Then print each variant (headless Edge is the only PDF printer on this machine; `--headless=old` is required — the new headless mode hangs on print-to-pdf):

```
& "C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe" --headless=old --disable-gpu `
  --no-pdf-header-footer --print-to-pdf=".dsh\scratch\resume-site.pdf" `
  "http://127.0.0.1:8000/.dsh/scratch/resume-site.html"
```

Repeat with `resume-personal`, then copy the output over `resume.pdf`. If the page count grows past one, trim a bullet rather than shrinking the type below 9.5pt.

The site version omits the phone number on purpose. Keep it that way unless you decide you want the number public.

## Expanding the case study

Each section in `work/fatigue-tester.html` is `<section id="…">`. To add material:

- **New section:** add `<section id="slug">` with an `<h2>`, then add a matching line to the rail `<nav class="rail">` and the mobile `.jump` list. Keep the numbering consistent — the numbers are a real sequence, not decoration.
- **New figure:** copy a `<figure>`, increment `Fig. N`, and number sequentially down the page. Captions state units.
- **Drawings, BOM, firmware, CSV:** put files in `assets/files/` and link them from section 13. Only publish drawings or firmware you have the right to publish.
- **Diagrams:** built as HTML (`.diagram`), not images — they reflow on mobile and stay readable to screen readers. The one exception is Fig. 9, an inline SVG schematic.

## Checks

```
python tools/check.py     # internal links, anchors, duplicate ids, missing alt text
python tools/images.py    # photo conversion + size report
```

Both exit non-zero on problems. Run `check.py` after any content edit.

## Deliberately absent

Nothing on this site is invented. Where a fact does not exist yet, the page says so or omits it:

- no fabricated measurements, alloy, tolerance or performance figures — specimen material is stated as **aluminum, alloy unverified**
- no S-N curve — one contaminated run is reported as a system validation, not material data
- no teammate names until they confirm
- no GPA, no city, no street address
- no FEA claim (the About page says it's the next thing being learned)
- no fabricated credentials — the CSWA is real and the certificate ID is deliberately not published
- no stock photography, no generated images

## Notes

- **Fonts** load from Google Fonts (Barlow Condensed, IBM Plex Sans, IBM Plex Mono). If you'd rather self-host for privacy or offline builds, download the `.woff2` files into `assets/fonts/` and swap the `<link>` for `@font-face` rules — same families, same sizes.
- **Print** stylesheet is included: printing the case study hides chrome and prints link URLs inline, so a recruiter's PDF still works.
- **JavaScript** is optional; the site reads and navigates fine with it disabled. It only drives the mobile menu, the sticky-header rule, and the rail highlight.
