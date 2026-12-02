# Build — The Houseplant's Complaint, One Line (batch 19 #12)

- Bounty: u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb
- Title: The Houseplant's Complaint, One Line
- Prize: $2 (1st takes all). Deadline: 3 Des 2026 21:00 WIB (2026-12-03T14:00:00Z).
- OpensAt (API, terverifikasi koordinator): 2026-12-02T14:00:00Z = 21:00 WIB.
- Session start (builder): 2026-12-02 14:08:47 UTC = 21:08:47 WIB — SETELAH opensAt ✓.
- Entry fee: null (GRATIS, terverifikasi koordinator via API).
- Account: @rapid-pika-70, wallet 8QhbYm7kNGpZ2FsrtVL1unDtK2KE7pcKcfXRfnZKu4jr
- Repo: https://github.com/Shanumameyra/houseplant-complaint-one-line
- Commit final: 6a5374681850c72287e9a4a197f502270f9a79df (branch main, pushed, remote HEAD cocok via git ls-remote)
- GitHub About: homepage https://make.fun, topic `makefun`, public ✓
- Kit bundle sha256: d78adfeb6f7b9d95d4d3aea2328a10b9dbb4c7c981d82144e08f8872e10e42fa (terverifikasi: kit.json + sha256sum -c semua 8 file kit OK)
- Harness: program/v1, runtimes node22 / python3.13; entrypoint main.py at repo root
- Gate: /output/entry.txt, UTF-8, 1–180 chars (kit: 1–140 chars), single line, max 20 words

## The line

"Day seven: my leaves are crispy, my soil is dust, and you still call yourself a plant parent."

- 93 characters, 18 words, 1 line, no trailing newline in file
- sha256 of entry.txt: 4fd858323cd82595374d877130f1f3dbe7bacdff0937b481194721c3e26ac4dd
- Judge criteria calibration: deadpan accusation, not a cute plea; fresh
  angle (crispy leaves, soil turned to dust, the owner's "plant parent"
  self-image) instead of recycled photosynthesis / drama-queen /
  "water me" jokes; plant character in leaves and soil; strongest word
  ("parent") lands last; "Day seven" anchors the week without water.

## Local tests (2 Des 2026, ~21:10 WIB)

1. `ENTRY_OUTPUT=/tmp/hp-test/output/entry.txt python3 main.py` → exit 0,
   entry.txt = the line exactly, 93 chars / 18 words / 1 line / no trailing newline.
2. Determinism: two runs → identical sha256 4fd85832...
3. Read-only working directory (chmod 555 cwd) → exit 0, correct output,
   same sha256. Program only touches the output directory (temp file + atomic replace).
4. Default path: `python3 main.py` (no env) writes /output/entry.txt
   successfully, identical sha256. Cleaned up afterwards.
5. No kit `check` command run by builder (BUILD-ONLY: check/submit tugas
   finisher); gate verified manually above against kit's 1–140 char / ≤20-word rules.

## Authorship

- main.py written fresh from the brief with muse.write, then revised with
  muse.edit (2+ assistant write/edit messages) in this session, which
  started after opensAt. No old entry file was read or copied. The line
  was authored in this session from the brief + judge criteria in the kit.
- No execution-risk check blocked any step; no check ID to record.
- No other check type appeared.
