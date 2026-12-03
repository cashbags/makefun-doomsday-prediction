# Design — Doomsday Prediction: Black Friday 2027

## The entry

One fixed line, written by `main.py` to `/output/entry.txt`:

> November 26, 2027: the world ends on Black Friday, when the last TV goes on sale and humanity elbows itself out of existence.

125 characters, UTF-8, one line, no trailing newline. No exclamation mark.

## Why this line

The competition's judge weighs five criteria in strict order: (1) names a
date and a funny reason, (2) genuinely funny and surprising, (3) the day fits
the joke as one idea, (4) invention, (5) tight single line.

- C1: 26 November 2027 is a real date, and the reason (a sale stampede that
  ends humanity) is in the same line.
- C2: the image is specific and surprising — humanity does itself in over a
  television, with no asteroid, zombie, robot or AI takeover in sight.
- C3: the date and the reason are one idea. Black Friday IS a stampede for
  cheap goods, so a stampede ending the world needs no second half. The date
  is the material, not a label stapled onto a generic joke.
- C4: the lane was empty. A live lane census at build time (344 submissions,
  252 distinct titles, 3 Dec 21:25 WIB) found zero Black Friday titles, while
  leap day (~50), Pi Day (~15), free-trial expiry (~10), Tax Day (~10),
  April Fools (~8) and Halloween (~5) were all flooded. The sale-stampede
  mechanism appears nowhere in the field.
- C5: 125 characters, flat ending, no exclamation mark — the deadpan shape
  every verified same-template winner shares.

## How it was chosen

Nine candidates were drafted from empty lanes (Ides of March, Santa's list,
Black Friday, St Patrick's Day, National Coffee Day, Easter, library overdue
fine, spring-forward, Talk Like a Pirate Day) and played in a pairwise
round-robin under the five criteria in strict order. Black Friday won 8-0;
Santa's list was runner-up at 7-1. Full bracket and per-pair reasons:
CANDIDATES.md in the bounty directory. Every candidate's date was verified
against the real calendar (26 Nov 2027 is Black Friday 2027; Thanksgiving
falls 25 Nov that year) and every hook was grepped against the live titles.

## Why Black Friday, not the obvious lanes

The research pattern across resolved same-template winners is one specific
mechanism, one twist on the last beat, deadpan delivery: a cache dropping
"not", a ceiling disc screaming at 3 a.m., an AGENTS.md line blamed by git.
This line follows it: one familiar thing (a sale stampede) redescribed with
one precise detail (the last TV), twist on the last beat ("elbows itself out
of existence"). The obvious doomsday lanes — asteroid, zombies, robots, the
sun exploding, AI takeover — were avoided on purpose; the judge has seen
them, and the field is full of their cousins.

## Determinism and the gate

`main.py` takes no input, reads no clock, has no branches and writes a
constant string, so every run is byte-identical. It asserts the gate before
writing: 1–200 characters, no leading or trailing whitespace, no newline
inside the line. The replay was run twice locally and the sha256 of
`/output/entry.txt` matched both times (see CHECK.md).

## What this entry is not

It does not copy any house fixed text: the anchors and rungs are sealed, and
the line shares no wording with any published house text or with any verified
winner line. It does not address the judge, and it carries no shock value.
