# TD3_resources

Helping the owner learn and use the **Behringer TD-3** (analog bass line synth and 16-step sequencer, a clone of
the Roland TB-303), plus an HTML cheat sheet published on GitHub (public repo woodypianoshack/TD3_resources and
GitHub Pages, like the other *_resources repos).

## Layout

```
README.md            Public description of the repo.
CLAUDE.md            This file.
docs/                Our own notes (committed, public). No copied manual text.
  CONTROLS.md          Where every knob, switch, button, LED and socket is.
  OPERATION.md         Which buttons to press: quick finder, modes, procedures, gaps in the manual.
scripts/
  convert_manual.py    PDF -> Markdown, English sections only (needs poppler's pdftotext).
  convert_web.py       Saved web pages / one-page PDFs -> Markdown (needs markdownify, beautifulsoup4).
reference/           GITIGNORED. Manufacturer material, local only.
  behringer/
    AE2_CREA-PROD_QSG_..._TD-3-BK_WW_2026-04-11.pdf   Quick Start Guide (multilingual).
    TD-3_Quick_Start_Guide_EN.md                      English text, word for word, with page markers.
    CONTROLS.png, OPERATION.png                       Panel pictures grabbed from the PDF.
  web-articles/        Third-party guides, saved with their Markdown conversions.
    sweetwater-td3-getting-started.md   Setup, sync, patterns, tracks, random pattern.
    TD-3-Programming.md                 One-page pattern writing guide (airainfo.org).
index.html           The public page (guide, cheatsheet, panel map, search); hand-edited, self-contained.
                     Data is in the JS: CTL (controls), PARTS and OTHER (pattern programming guide), SHEET (cheatsheet).
                     Live (once pushed): https://woodypianoshack.github.io/TD3_resources/
```

## Rules

- **Always trust the manual over web resources** (the owner's rule). Use web guides only to fill gaps the manual
  leaves, and name the source.
- **Never commit anything from `reference/`** (or any PDF or panel screenshot): it is Behringer copyright. Check
  `git status` before any commit.
- `docs/` and the cheat sheet are public: write in our own words, never paste manual text.
- Don't commit, push or create the GitHub remote unless the owner asks.
- The public README and cheat sheet need a disclaimer: unofficial, not affiliated with Behringer, made with Claude.

## Answering the owner's questions

- "Where is X?": `docs/CONTROLS.md`. Give the physical position ("bottom row, far right") as well as the name.
- "How do I...?": `docs/OPERATION.md` first, then the manual conversion in `reference/behringer/` for the exact
  wording. Cite the printed page (from the `<!-- PDF page ... -->` markers).
- The guide is only a Quick Start Guide and leaves gaps (listed at the end of `docs/OPERATION.md`). Say when an
  answer is not in it; check online if needed and say where the answer came from.
- `reference/web-articles/` fills some gaps; name the source. Where it disagrees with the manual, trust the manual:
  Sweetwater says TRANSPOSE UP enters notes and DOWN triplets in TIME MODE, but the manual and the airainfo sheet
  have DOWN/STEP = note, UP/TRIPLET = tie, button 100 = rest.
- The manual has some slips: it calls the DISTORTION knob DRIVE.

## Rebuilding the manual conversion

`python3 scripts/convert_manual.py`. Page numbers and crop boxes are specific to this PDF edition; the script
reports any extracted words that did not reach the Markdown. Figures are described in *[brackets]*.

## Phone access

Copies of these notes are kept in the owner's claude.ai project "TD-3 resources" so questions can be asked with
the Mac off. After changing `docs/` or this file, refresh those copies.
