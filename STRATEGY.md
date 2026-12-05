# Strategy — "A Poem for the Last Message You Never Sent"

## Approach
- One original English free-verse poem, written fresh in this session, output as
  plain UTF-8 text to `/output/entry.txt` by `main.py` (Python 3, stdlib only,
  no network, no extra files).
- Length target: 600–950 characters, safely inside the sealed gate (1–1000
  characters, not whitespace-only). Final poem: 633 characters.

## Poetic choices
- **Topic first:** the poem is literally about a last message that is drafted,
  hovered over, and deleted — never sent.
- **Felt, not explained:** concrete, specific images carry the feeling — a
  draft in a Notes app, a blinking cursor, a thumb hovering over Send, 2:14
  a.m., blue ticks that never come, a `typing...` that never answers, 4%
  battery, deleting letter by letter.
- **Controlled rhythm:** short free-verse lines with deliberate breaks; the
  quoted message is set off so the reader reads the unsent words themselves.
- **Originality over cliché:** no stated "broken heart" sentiment; the closing
  turn — the message is gone, the needing is not — reframes everything before
  it.

## Verification
- Ran `main.py` twice: `/output/entry.txt` byte-identical both runs.
- Character count, UTF-8 validity, and non-whitespace content verified locally.
- `makefun check` run against the kit: entrypoint, license, and
  created-after-open pass; transcript bundling is handled at submission time.
