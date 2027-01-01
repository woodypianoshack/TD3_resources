# TD-3: operating the buttons

Our own summary of the sequencer controls, for answering "which button do I press?" questions. Where each one
sits is in [CONTROLS.md](CONTROLS.md). Page numbers (p.) are the printed pages of the Quick Start Guide.

## Quick finder

| I want to... | Use | Where |
|---|---|---|
| Play or stop | START/STOP | bottom far left |
| Get back to normal mode | FUNCTION | left, lower, next to the NORMAL MODE LED |
| Enter or check notes | PITCH MODE | left, upper, next to CLEAR |
| Enter or check timing | TIME MODE | top button above SLIDE |
| Step to the next note | WRITE/NEXT | bottom far right |
| Step back a note | BACK | far right, above WRITE/NEXT |
| Change octave | TRANSPOSE DOWN / UP | buttons 9 and 0 |
| Note / tie / rest | buttons 9 / 0 / 100 (TIME MODE) | TIME MODE area |
| Accent / slide | ACCENT / SLIDE | buttons 100 and 200 |
| Set pattern length | FUNCTION + STEP | FUNCTION and button 9 |
| Pick a pattern | PATTERN 1-8, then A or B | white keys, then buttons 100 / 200 |
| Pick a pattern group | PATTERN GROUP knob | middle row |
| Random pattern | START/STOP + CLEAR together (RAND), per Sweetwater | far left |
| Erase a pattern | PATTERN button + CLEAR | far left, upper |
| Tap in the timing | TAP (= WRITE/NEXT) | bottom far right |
| Delete / insert in a track | FUNCTION + DEL (C#) / INS (D#) | black keys |
| Change clock source or rate | FUNCTION, then BACK + WRITE/NEXT | far right |

## What the multi-use buttons mean, by context

| Button | PITCH MODE | TIME MODE | Normal / pattern | Track |
|---|---|---|---|---|
| 13 keys | enter a note | | white keys pick pattern 1-8 | hold PITCH MODE + key to transpose |
| 9 | transpose down | note | FUNCTION + press = steps | |
| 0 | transpose up | tie | triplet | |
| 100 | accent | rest | section A | |
| 200 | slide | | section B | |
| WRITE/NEXT | play next note | next step | TAP | add pattern to track |
| BACK | previous note | | | |
| CLEAR | | | erase held pattern; metronome for tapping | back to start; mark last pattern |

## How the patterns are organised

Four groups (I-IV), each with patterns 1-8 in sections A and B. A pattern has up to 16 steps (default 16th
notes). Seven tracks chain patterns: tracks 1-2 use group I, 3-4 group II, 5-6 group III, 7 group IV.

## Write a pattern (p.56-57)

1. MODE to PATTERN WRITE, pick the group with the GROUP knob.
2. Press FUNCTION (NORMAL MODE LED lights), press PATTERN 1-8, then A.
3. To start clean, hold the PATTERN button and press CLEAR.
4. Length: hold FUNCTION and press STEP once per step. Skip for 16.
5. Press PITCH MODE and play the notes. For another octave, hold TRANSPOSE DOWN or UP while pressing the note.
6. Press TIME MODE and enter one of NOTE, TIE or REST per step. It exits by itself after the last step.
7. Press FUNCTION, then START/STOP to hear it.

Notes and timing are separate: PITCH MODE holds the list of notes, TIME MODE says when they sound.

### Check and edit

- **Notes:** press PITCH MODE, then WRITE/NEXT to hear them one at a time. BACK returns to the last one; press
  the new note. Press PITCH MODE again to go back to the start, FUNCTION to leave.
- **Timing:** press TIME MODE, then WRITE/NEXT to step through, watching the LEDs. Re-enter to change.
- **Accent and slide:** in PITCH MODE, step to the note with WRITE/NEXT and *keep holding it*, press ACCENT
  and/or SLIDE (pressing again removes it), then release.

### Tap the timing instead

FUNCTION, START/STOP to play, press CLEAR for a metronome, then tap the rhythm on TAP. Hold TAP to sustain.

## Play patterns (p.58)

1. MODE to PATTERN PLAY (safer than PATTERN WRITE, where CLEAR can erase).
2. Pick the group, press FUNCTION, press PATTERN 1-8, then A or B, then START/STOP.

- Another PATTERN, A or B pressed while playing takes over when the current pattern finishes.
- Hold one PATTERN button and press another to play that whole range in order.
- Hold PITCH MODE and press a key to transpose from the next restart.

## Tracks (p.58-59)

**Write:** MODE to TRACK WRITE, pick track 1-7, press CLEAR (back to start), START/STOP (writing only works while
playing). For each entry: pick the pattern (number, then A or B), optionally hold PITCH MODE + key to transpose,
press WRITE/NEXT. On the last pattern press CLEAR before WRITE/NEXT. START/STOP to finish.

**Play:** MODE to TRACK PLAY, pick the track, CLEAR, START/STOP.

**Delete the 3rd entry:** in TRACK WRITE, FUNCTION + PATTERN 3 to select it, then FUNCTION + DEL (C#).

**Insert before the 5th:** FUNCTION + PATTERN 5, then FUNCTION + INS (D#).

## Sync and clock (p.38)

1. Stop the sequencer and press FUNCTION.
2. Press BACK and WRITE/NEXT together. You have about 3 seconds.
3. Keys 1-4 choose the source: INT, MIDI, USB, TRIG. Keys 5-8 choose the rate: 1PPS, 2PPQ, 24PPQ, 48PPQ.
4. Wait, or press another button, to save.

Leave the source on INT unless you really are using an external clock.

## Tune it (p.38)

MODE to PATTERN PLAY, hold PITCH MODE and press the A key (pattern 6), then each WRITE/NEXT sounds the note.
Turn TUNE until it reads 220 Hz. Notes sound an octave higher in this mode.

## Things the Quick Start Guide does not explain

These are printed on the panel, or asked for by the guide, without a clear description. Check on the unit
before relying on a guess.

- **RAND** (line joining CLEAR and START/STOP): not in the guide. Sweetwater's TD-3 getting started article says
  pressing both together makes a random pattern. Not yet tried on this unit.
- **CH, COPY, PASTE** (black keys F#, G#, A#): not mentioned. Community guides (e.g. joit.de, for the TD-3-MO)
  copy with FUNCTION + COPY and paste with FUNCTION + PASTE in PATTERN WRITE. Untested.
- **TRIPLET** (button 0): named, but no steps given. Community reports say FUNCTION + 0 in PATTERN WRITE, and
  that going back means clearing the pattern. Untested.
- **BAR** (under FUNCTION), **D.C., D.S., segno** and the 9 / 0 / 100 / 200 numbering: not explained. The
  numbers look like bar-number entry for tracks.
- The guide's step for an accent or slide on the last note of a pattern (p.58, steps 27-29) is garbled: it
  means a final slide carries into the next pattern, or back into itself if it is the only one.
