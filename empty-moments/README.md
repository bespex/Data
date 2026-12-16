# empty-moments

What Maillet (desktop and Android) shows when the inbox is empty: a stamp with a motif and a light saying. On festivals
and in the core of summer and winter the saying comes from somewhere in the world and carries one sentence of knowledge.
Data only: no instructions, no credentials, no personal data.

| Version | File | Used by |
|---|---|---|
| `v1/` | `moments.json` (schema: `moments.schema.json`) | Maillet (desktop and Android) |

Apps load `empty-moments/v1/moments.json` from the `main` branch, keep the last good copy and ship one for offline use.
The file with the newest `updated` counts; a broken one is ignored as a whole.

## How an app chooses

1. Periods that cover today (the date of the device, never its region): with `"use": "only"` (festivals) only their moments
   appear, several festivals share the day.
2. Else the moments of `always`, mixed with those of periods with `"use": "mix"` (10 January to 10 February and 10 July to
   10 August: somewhere it is high summer, somewhere deep winter).
3. A moment returns only when the others of the day have had their turn.

A period has exactly one kind of time: `yearly` (the same days every year), `easter` (days around western Easter Sunday) or
`dates` (festivals that move, the days of each year). **The `dates` are maintained up to 2030.**

## Add or change a moment

1. Edit `v1/moments.json` and set `updated` to today, or the apps keep their copy.
2. `text`: one or two short sentences in German and English, at most 50 characters each.
3. With a place also `place`, `fact` (one sentence, at most 100 characters) and `source`, a page that documents the fact.
4. `icon`: a name from `icons`; moments may share one. A new motif is the list of its SVG paths on a 24 x 24 grid
   (circles and rectangles written as paths).
5. Run `python3 scripts/validate.py` from the repository root (needs `jsonschema`).

## Rules

- The saying speaks **from the place, not about it**: what people do there is the normal thing. Not "In Japan they ...".
  Europe is one place among many. Explaining is left to `fact`.
- A place does not stand for a whole country; "many", not "all". Friendly about faith, no days of mourning.
- No fact without a source that was read.
- Apps skip fields they do not know, so `v1` may gain optional fields. Anything released apps must understand needs `v2/`.

The motifs are icons from [Lucide](https://lucide.dev), ISC License, see `LICENSE-lucide.txt`.
