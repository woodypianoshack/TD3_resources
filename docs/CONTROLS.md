# TD-3: where every control is

Our own description of the Behringer TD-3 panel, for answering "where is...?" questions. Directions are as you
sit in front of the unit, except the rear panel. Numbers in brackets are the manual's callout numbers.
For what the buttons do in each mode, see [OPERATION.md](OPERATION.md).

## Layout at a glance

```
+----------------------------------------------------------------------------------------------+
| TUNE CUTOFF RESONANCE ENVELOPE DECAY ACCENT   FILT SYNC CV GATE PHONES   DISTORTION TONE LEVEL|  top row
|----------------------------------------------------------------------------------------------|
| TEMPO   WAVEFORM   TRACK/PATTERN GROUP   MODE        (power LED)     DISTORTION     VOLUME   |  middle row
|----------------------------------------------------------------------------------------------|
| CLEAR       PITCH MODE  |  13-key keyboard (C to C)  |  TIME MODE area          |  BACK      |  button
| START/STOP  FUNCTION    |  = pattern buttons 1-8     |  9   0   100   200       | WRITE/NEXT |  section
+----------------------------------------------------------------------------------------------+
```

## Top row, left to right

| Control | Type | What it does | No. |
|---|---|---|---|
| TUNE | knob | Oscillator pitch, about an octave either way from centre | 1 |
| CUTOFF | knob | Low-pass filter frequency | 2 |
| RESONANCE | knob | Emphasis at the cutoff; self-oscillates near maximum | 3 |
| ENVELOPE | knob | How far the envelope moves the filter | 4 |
| DECAY | knob | How long the envelope takes to fall | 5 |
| ACCENT | knob | Strength of accent, only on notes that have accent set | 6 |
| FILTER IN | 3.5 mm jack, input | External audio into the filter, replacing the oscillator | 7 |
| SYNC IN | 3.5 mm jack, input | External clock and start/stop | 8 |
| CV OUT | 3.5 mm jack, output | Pitch voltage, 1 V/octave | 9 |
| GATE OUT | 3.5 mm jack, output | Gate | 10 |
| PHONES | 3.5 mm jack, output | Headphones | 11 |
| DISTORTION | knob | Distortion amount (the manual calls it DRIVE) | 12 |
| TONE | knob | Distortion tone | 13 |
| LEVEL | knob | Distortion output level | 14 |

The three right-hand knobs only do anything when the DISTORTION switch is ON.
Small triangles above the jacks point down for inputs and up for outputs.

## Middle row, left to right

| Control | Type | What it does | No. |
|---|---|---|---|
| TEMPO | large knob, far left | SLOW to FAST | 15 |
| WAVEFORM | slide switch | Left = sawtooth, right = pulse (square) | 16 |
| TRACK / PATTERN GROUP | rotary switch, 7 positions | Track 1-7, or pattern group I-IV | 17 |
| MODE | rotary switch, 4 positions | See below | 18 |
| Power LED | LED above the Behringer logo | Lit when powered and switched on | 19 |
| DISTORTION OFF/ON | slide switch | Bypasses or enables distortion | 20 |
| VOLUME | large knob, far right | Level of OUTPUT and PHONES | 21 |

**MODE positions**, going clockwise (top to bottom of the labels): TRACK WRITE, TRACK PLAY, PATTERN PLAY,
PATTERN WRITE. So PATTERN WRITE is the lowest, and TRACK WRITE the highest.

**TRACK / PATTERN GROUP positions**, clockwise from the lower left:

| Knob number (= track) | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| Pattern group | I | I | II | II | III | III | IV |

## Button section

From left to right there are five blocks.

### Block 1: far left

| Button | Where | Also printed there | No. |
|---|---|---|---|
| CLEAR | upper | D.C., BAR RESET | 22 |
| START/STOP | lower, black surround, LED above it | | 28 |

A line labelled **RAND** joins CLEAR and START/STOP.

### Block 2: second from left

| Button or LED | Where | Also printed there | No. |
|---|---|---|---|
| PITCH MODE | upper, LED above it | | 23 |
| FUNCTION | lower | BAR underneath | 29 |
| NORMAL MODE LED | just right of FUNCTION | | 30 |

### Block 3: the keyboard (24)

Eight "white" buttons along the bottom and five grey "black key" buttons above and between them, laid out like
one octave of a piano, C to C. Each white button has an LED above it; each black key has an LED at its top.

| White key | 1st | 2nd | 3rd | 4th | 5th | 6th | 7th | 8th |
|---|---|---|---|---|---|---|---|---|
| Note | C | D | E | F | G | A | B | C (high) |
| PATTERN number | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| SELECTOR number | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| Sync label above | INT | MIDI | USB | TRIG | 1PPS | 2PPQ | 24PPQ | 48PPQ |
| Sets, in sync mode | clock source | clock source | clock source | clock source | clock rate | clock rate | clock rate | clock rate |

| Black key | C# | D# | F# | G# | A# |
|---|---|---|---|---|---|
| Sits between patterns | 1 and 2 | 2 and 3 | 4 and 5 | 5 and 6 | 6 and 7 |
| Second label | DEL | INS | CH | COPY (CPY) | PASTE (PST) |

### Block 4: the TIME MODE area

Four columns, each with a button and LED at the bottom.

| Column | Bottom button, number | In PITCH MODE | In TIME MODE (symbol at top) | Otherwise | No. |
|---|---|---|---|---|---|
| 1st | 9 | TRANSPOSE DOWN | NOTE (filled dot and note) | STEP | 31 |
| 2nd | 0 | TRANSPOSE UP | TIE (open dot and tied note) | TRIPLET | 32 |
| 3rd | 100 | ACCENT | REST (dash and rest sign) | PATTERN SECTION A | 33 |
| 4th | 200 | SLIDE | | PATTERN SECTION B | 34 |

- **TIME MODE button** (26): the separate grey button at the *top* of the 4th column, above SLIDE.
- **TIME MODE LED** (25): the single LED at the top, between the 2nd and 3rd columns.

### Block 5: far right

| Button | Where | Also printed there | No. |
|---|---|---|---|
| BACK | upper | segno sign | 27 |
| WRITE/NEXT | lower, black surround | D.S., TAP | 35 |

A line labelled **SYNC** joins BACK and WRITE/NEXT: press both together for sync and clock settings.

## Rear panel

Listed **as seen from behind**, left to right. From the playing position the order is mirrored, so the power
socket is at the back on your **left**.

| Socket or switch | Notes | No. |
|---|---|---|
| OUTPUT | 1/4" (6.35 mm) line output | 36 |
| MIDI OUT/THRU | 5-pin DIN | 37 |
| MIDI IN | 5-pin DIN | 38 |
| USB | type B, class-compliant MIDI in and out | 39 |
| POWER | push button on/off | 40 |
| DC INPUT | 9 V DC, supplied adapter only | 41 |
