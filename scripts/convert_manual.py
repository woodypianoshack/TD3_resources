#!/usr/bin/env python3
"""Convert the English parts of the TD-3 Quick Start Guide PDF to Markdown.

Needs poppler's pdftotext. The PDF is multilingual (spread pages, several columns), so the
English text is picked out by page and crop box. Layout is specific to this PDF edition.
Usage: python3 scripts/convert_manual.py   (run from anywhere)
"""
import html, pathlib, re, subprocess, sys, tempfile

BASE = pathlib.Path(__file__).resolve().parent.parent / "reference" / "behringer"
PDF = next(BASE.glob("*.pdf"))
OUT = BASE / "TD-3_Quick_Start_Guide_EN.md"

with tempfile.TemporaryDirectory() as t:
    xml = pathlib.Path(t, "b.html")
    subprocess.run(["pdftotext", "-bbox-layout", str(PDF), str(xml)], check=True)
    PAGES = re.findall(r"<page .*?</page>", xml.read_text(), re.S)

WORD = re.compile(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</word>')
out, source_words = [], []


def lines(page, x0, x1, y0, y1):
    k = 0.6  # crop boxes below are pixels of a 120 dpi render; PDF units are 72 dpi
    ws = [(float(a), float(b), float(c), float(d), html.unescape(e)) for a, b, c, d, e in WORD.findall(PAGES[page - 1])]
    ws = sorted((w for w in ws if x0*k <= w[0] < x1*k and y0*k <= w[1] < y1*k), key=lambda w: ((w[1]+w[3])/2, w[0]))
    rows = []
    for w in ws:
        cy = (w[1] + w[3]) / 2
        if rows and abs(cy - rows[-1][0]) < 3.2:
            rows[-1][1].append(w)
        else:
            rows.append([cy, [w]])
    return [(cy, " ".join(w[4] for w in sorted(r))) for cy, r in rows]


def text(page, box, gap, h2=(), h3=(), h4=()):
    """Reflow one column into paragraphs. h2/h3/h4 list the lines that are headings."""
    levels = {s: n for n, group in ((2, h2), (3, h3), (4, h4)) for s in group}
    blocks, prev, level = [], None, 0
    for cy, s in lines(page, *box):
        source_words.extend(s.split())
        lv = levels.get(s, 0)
        item = re.match(r"(\(\d+\)(?! is )|\d+\.|•|Caution:|Note:) ", s)
        if lv:
            if blocks and level == lv and prev is not None and cy - prev < 20:
                blocks[-1] += " " + s
            else:
                blocks.append("#" * lv + " " + s)
        elif not blocks or level or item or cy - prev > gap:
            blocks.append(s)
        else:
            glue = "" if re.search(r"(\w-|/|community\.)$", blocks[-1]) else " "
            blocks[-1] += glue + s
        prev, level = cy, lv
    for b in blocks:
        b = re.sub(r"^(\(\d+\)) (.+?) – ", r"**\1 \2** – ", b)
        b = re.sub(r"^• ", "- ", b)
        b = re.sub(r"^(Caution|Note|Important information):", r"**\1:**", b)
        out.append(b)


def md(s):
    out.append(s.strip("\n"))


def page(pdf, printed):
    md(f"<!-- PDF page {pdf}, printed {printed} -->")


md("""# Behringer TD-3 Quick Start Guide (English)

> Converted from `AE2_CREA-PROD_QSG_BE_0718-ABP_TD-3-BK_WW_2026-04-11.pdf` by `scripts/convert_manual.py`.
> © Empower Tribe. Local reference only: never commit or publish.
> English text only, word for word, including the original's typos (for example "1To change", "labled").
> Lines in *[square brackets]* are our notes on figures, not manual text.""")

page(1, "cover")
md("""## Quick Start Guide

**TD-3**

Analog Bass Line Synthesizer with VCO, VCF, 16-Step Sequencer, Distortion Effects and 16-Voice Poly Chain""")

page(2, "Safety Instruction")
S = dict(h2=("(EN) Safety Instructions", "LEGAL DISCLAIMER", "LIMITED WARRANTY"), h3=("Caution", "Warning"))
text(2, (45, 243, 45, 978), 9, **S)
text(2, (245, 443, 20, 978), 9, **S)
text(2, (444, 640, 20, 978), 9, **S)

page("8–9", "pp.14–17")
md("""## TD-3 Hook-up

### (EN) Step 1: Hook-Up

*[Diagrams only. Four set-ups:]*

- *[**Studio System:** desktop computer on USB B, MIDI keyboard into MIDI IN, audio interface and studio monitors, headphones, power adapter.]*
- *[**Band / Practice System:** MIDI keyboard into MIDI IN, computer on USB B, headphones, power adapter.]*
- *[**Live System:** laptop on USB B, MIDI keyboard (with footswitch and expression pedal) into MIDI IN, OUTPUT to mixing console and active loudspeakers, headphones, power adapter.]*
- *[**Poly Chain System:** MIDI keyboard MIDI OUT to the first TD-3's MIDI IN; each MIDI THRU to the next TD-3's MIDI IN; each OUTPUT to a mixing console with active loudspeakers and headphones.]*""")

page(10, "pp.18–19")
md("""## TD-3 Controls

*[Numbered drawing of the top panel, sequencer and rear panel, callouts (1) to (41). See `docs/CONTROLS.md`.]*""")

page(11, "pp.20–21")
md("### (EN) Step 2: Controls")
C = dict(h4=("Patchbay (3.5 mm TS input and output", "connections)", "Distortion Section", "General Controls",
             "Sequencer Section", "Rear Panel"))
for x0, x1 in ((45, 343), (345, 660), (705, 1010)):
    text(11, (x0, x1, 135, 960), 11, **C)

page(20, "pp.38–39")
md("## TD-3 Getting started\n\n### (EN) Step 3: Getting started")
G = dict(h4=("OVERVIEW", "CONNECTION", "SOFTWARE SETUP", "HARDWARE SETUP", "WARM UP TIME",
             "SETTING SYNC and CLOCK TYPE", "TUNING", "SIGNAL FLOW", "PATCH BAY SECTION", "SEQUENCER SECTION",
             "FIRMWARE UPDATE", "HAVE FUN"))
for x0, x1 in ((45, 343), (345, 660), (705, 1008), (1008, 1340)):
    text(20, (x0, x1, 135, 960), 11, **G)

page(29, "pp.56–57")
md("""## TD-3 Operation

*[Figure: labelled panel (TEMPO, TRACK/PATTERN GROUP, MODE, CLEAR, PITCH MODE, 13 KEY KEYBOARD, LED, TIME MODE, BACK, START/STOP, FUNCTION, LED, TRANSPOSE DOWN/STEP/NOTE, UP/TRIPLET/TIE, ACCENT/PAT A/REST, SLIDE/PAT B, WRITE/NEXT/TAP). See `docs/OPERATION.md`.]*""")
O = dict(h3=("OVERVIEW", "WRITING A PATTERN", "PLAYING A PATTERN", "TRACKS"),
         h4=("Writing the notes in PITCH MODE", "Checking and editing notes", "Writing the timing in TIME MODE",
             "Checking and editing timing", "Alternative timing method", "Adding or deleting ACCENT and SLIDE",
             "Playing Tracks", "Deleting Patterns from a Track", "Inserting Patterns into a Track",
             "Overwriting a Track"))
text(29, (45, 343, 405, 960), 11, **O)
text(29, (345, 660, 430, 785), 11, **O)
md("*[Figure: the TRANSPOSE DOWN and UP buttons (bottom of STEP/9 and triplet/0).]*")
text(29, (705, 1008, 90, 445), 11, **O)
md("*[Figure: TIME MODE button and LED; NOTE (9), TIE (0), REST (100).]*")
text(29, (705, 1008, 625, 960), 11, **O)
text(29, (1008, 1340, 90, 455), 11, **O)
md("*[Figure: the TAP button (WRITE/NEXT).]*")
text(29, (1008, 1340, 605, 960), 11, **O)

page(30, "pp.58–59")
md("## TD-3 Operation (continued)")
for x0, x1 in ((45, 343), (345, 660), (705, 1008), (1008, 1340)):
    text(30, (x0, x1, 90, 960), 11.5, **O)

page(47, "pp.92–93")
md("""## TD-3 Poly Chain Function

### System Mode

| POWER LED | Mode |
|---|---|
| Amber | Normal Mode |
| Red | Poly Chain Mode (not playing) |
| Green | Poly Chain Mode (playing) |""")
text(47, (45, 343, 225, 300), 11)

page(48, "pp.94–95")
md("""## MIDI information

### MIDI message

| | Status | Second | Third | Parameter | Description |
|---|---|---|---|---|---|
| Channel Message | 8n | kk | vv | [0, 7F] | Note Off |
| | 9n | kk | vv | [0, 7F] | Note On |
| | Bn | 7B | — | — | All Notes Off |
| | En | bb | bb | [0, 3FFF] | Pitch Bend |
| SysRT | F8 | — | — | — | Timing Clock |
| | FA | — | — | — | Start |
| | FB | | | | Continue |
| | FC | | | | Stop |

### Examples

| Function | Command(1) |
|---|---|
| Note on | 90 3C 64 |
| Note off | 80 3C 40 |
| All notes off | B0 7B |

Note: 1, MIDI input channel 1.""")

page(52, "p.103")
md("""## Specifications

| Synthesizer Architecture | |
|---|---|
| Number of voices | Monophonic |
| Type | Analog |
| Oscillators | 1 |
| VCF | 1 low pass |
| Envelopes | 1 |
| **Connectivity** | |
| Power input | DC input connector |
| Power switch | Push button on/off |
| MIDI In/Thru | MIDI In and MIDI Thru, 5-pin DIN |
| USB (MIDI) | USB 2.0, type B |
| Outputs | Line output: ¼" TRS, unbalanced, max. +8 dBu |
| Output impedance | 1.5 kΩ |
| Headphones | 3.5 mm TRS, max. 50 mW/32 Ω (1 KHz, 1% THD) |
| Headphones output impedance | 15 Ω |
| **USB** | |
| Type | Class compliant USB 2.0, type B |
| Supported Operating Systems | Windows 7 or higher<br>Mac OS X 10.6.8 or higher |
| **Inputs and Outputs (TS 3.5 mm)** | |
| Inputs | Filter in: +12 dBu<br>Sync in: More than: 2.5 V |
| Outputs | CV out: +1 V to +5 V (1 volt/oct)<br>Gate out: OFF: 0 V; ON: +12 V |
| **Power Requirements** | |
| External power adaptor (use only the supplied adapter) | 9 VDC 670 mA |
| Power consumption | 2 W Maximum |
| Indicator | Power LED |
| **Environmental** | |
| Operating temperature range | 5°C – 45°C (41°F – 113°F) |
| **Physical** | |
| Dimensions (H x W x D) | 56 x 305 x 165 mm (2.2 x 12 x 6.5") |
| Weight | 0.8 kg (1.8 lbs) |
| Shipping weight | 1.4 kg (3.1 lbs) |""")

page(69, "Safety Instruction")
md("## Other important information\n\n### Important information")
I = dict(h4=("1. Product Registration", "2. Technical Support and", "Malfunctions", "3. Unauthorized Repairs and",
             "Modifications", "4. Proper Use and", "Environment"))
text(69, (45, 246, 120, 978), 11, **I)
text(69, (246, 443, 90, 280), 11, **I)

page(72, "pp.106–107")
F = dict(h2=("FEDERAL COMMUNICATIONS", "COMMISSION COMPLIANCE", "INFORMATION"))
text(72, (45, 343, 40, 960), 10.5, **F)
md("*[CE mark]*")
text(72, (345, 660, 40, 960), 10.5)

page(73, "back page")
md("## We Hear You")

doc = "\n\n".join(out) + "\n"
OUT.write_text(doc)

# Check: every word taken from the PDF appears, in order, in the Markdown.
norm = lambda s: re.sub(r"[\s*#|•]|(?m:^- )", "", s)
flat, pos, missing = norm(doc), 0, []
for w in source_words:
    n = norm(w)
    i = flat.find(n, pos)
    if i < 0:
        missing.append(w)
    else:
        pos = i + len(n)
print(f"{OUT.name}: {len(doc.split())} words; {len(source_words)} extracted words checked, {len(missing)} missing {missing[:20]}", file=sys.stderr)
