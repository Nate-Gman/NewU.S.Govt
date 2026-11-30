# CONTRIBUTING.md — Working on the Engine and the Docs

*Docs rev 2026-11-29*

## The layout

| File | What it is |
|---|---|
| `NewU.S..py` | The whole model — one file, ~445KB: stated inputs → `solve()` → layers → reports. The single source of truth for every derived number |
| `newgovernment.md` | The charter — the full argument, hand-maintained |
| `PLAIN.md` | For everyone — the whole case in plain words, hand-maintained |
| `OVERVIEW.md` | The layer map, hand-maintained |
| `setupguide.md` | The transition manual, hand-maintained |
| `README.md` / `BRIEF.md` | Entry points, hand-maintained |
| `GAPS.md` | The open register, hand-maintained |
| `Militarycodeofethics.md` | The defense doctrine — hand-maintained, STATED throughout |
| `crossreference.md` | The doc↔engine map — hand-maintained, drift-checked by selftest |
| `REFERENCE.md` | **Generated** — every rendered view as one document. Do not hand-edit; regenerate with `--export-docs REFERENCE.md` |
| `state.json` | **Generated** — the complete solved state |
| `charts/` | **Generated** — six PNGs via `--charts` |

## The run surface

`python NewU.S..py --help` lists everything. The groups:

- **Reports:** `--report` `--audit` `--compare` `--branches` `--floor`
  `--time` `--vote` `--corps` `--hybrid` `--china` `--siphon` `--debt`
  `--money` `--downfalls` `--guards` `--martial` `--sovereign`
  `--sovereignty` `--security` `--fairness` `--perfection` `--legacy`
  `--why` `--glossary` `--doctrines` `--law` `--map` `--lifecycle`
  `--phases` `--sensitivity` `--optimize` `--maximize` `--frontier`
  `--montecarlo` `--all` `--gui`/`--no-gui`
- **Harness:** `--selftest` (213 checks — the only test suite; every
  derivation is checked here), `--export-json PATH`,
  `--export-docs PATH`, `--charts`
- **Counter-flags — the honest machinery:** each `--no-*`/`--*-law`
  flag exists *to show the channel it re-opens* — `--immunity`,
  `--capital-needs`, `--margin-cap`, `--opaque-vote`, `--no-sunset`,
  `--allow-siphon`, `--martial-law`, `--dossier-tally`, `--rigged-map`,
  `--war-of-choice`, `--eat-the-future`, etc. Some **void the run**
  (named downfall: DOSSIER-TALLY, REPRISAL-EXCESS, FINE-FARMED…);
  others warn and show what is lost. When you change a mechanism,
  its counter-flag must still prove the channel.

## Rules of the file

- **Stated inputs are marked.** Parameters (deterrence fractions,
  recovery rates, participation assumptions) live as named constants —
  the doctrine constants. Change one and `--sensitivity` should show
  whether it mattered.
- **Every figure must derive.** No literal headline numbers in report
  code — the selftest checks "the plain layer's counts are derived,
  not literals."
- **The selftest is the gate.** `python NewU.S..py --selftest` must
  print `ALL CHECKS PASS / 213 derivations verified` before a change
  lands. If you add a derivation, add its check — the check count is
  itself checked against the docs.
- **Exports regenerate together.** After an engine change:
  `--export-docs REFERENCE.md`, `--export-json state.json`,
  `--charts`. The selftest verifies docs' headline numbers match the
  live solve — drift fails the run.

## The docs

Hand-maintained: `newgovernment.md`, `OVERVIEW.md`, `setupguide.md`,
`README.md`, `PLAIN.md`, `BRIEF.md`, `GAPS.md`, `Militarycodeofethics.md`,
`crossreference.md`, `charts/README.md`. The discipline, in the charter's
own rule: **every claim is either derived by the engine or marked as
stated doctrine.** No invented numbers; figures must trace to the
live solve. Open items belong in `GAPS.md`, not footnotes.

The same discipline holds the optimality claim itself: the docs may
say "the optimal choice" only in its bounded form — *best among the
alternatives measured, on the indices measured, residuals printed,
defeat conditions named* (OVERVIEW, "Why this is the optimal
choice"). Never upgrade it to "proven," "perfect," or "the best
imaginable" — the claim's strength is that it survives its own
break-flags; overstating it in the docs is the one edit that would
make it false.

And the footing discipline holds every number the docs cite: each is
marked as one of three kinds — **anchored** (taken from the public
record and itemized in the charter's §XIII.B fact base: GAO improper
payments, OMB paperwork burden, FY2024 outlays, the debt), **stated**
(a modeling choice named with its reason — $34/hr wage anchor, the
20% engineered share, recovery fractions), or **derived** (everything
`solve()` produces). New claims in any doc must name which kind they
are; an unmarked number is a defect the register should catch.
