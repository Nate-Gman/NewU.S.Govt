# setupguide.md — Implementing the New United States

### *The transition, manual: what to pass, in what order, what it costs, what it proves, and what breaks it*

*Docs rev 2026-11-29*

> **Read this first — the accuracy claim.** This guide is as accurate as
> the charter it implements, no more: every step below is **statutory,
> not constitutional-amendment** (charter §VIII); every figure derives
> from `NewU.S..py` on a solved state you can reproduce with
> `python NewU.S..py --selftest` (213 checks); and the one input no
> document can supply is stated plainly rather than assumed —
> **political will is unpriced**. The machinery below is exact. Moving a
> legislature is work; this guide describes the work, including the part
> the machinery cannot do for you — which is what §4 (the citizen half)
> is for.
>
> The goal, stated once: a nation that no longer takes advantage of
> others is not a slogan in this design — it is a list of channels
> closed. The wedge closed ($1.33T/yr), the siphon banned ($1.17T/yr),
> betrayal reachable ($352.5B/yr), imposed hours booked ($987.6B/yr),
> posterity's drawdown ledgered ($27.5B/yr slowed). Each phase below
> names the channel it closes and the flag that proves the closure.

---

## 0. What you are actually installing

The New U.S. is the same Constitution, the same three branches, the same
fifty states — with machinery added that does one thing: **makes every
cost visible and every power reachable.** One loop:

1. A say you can check (verifiable count + continuous Life Vote) →
2. Law with a deadline (single subject, stated reasons, 10-year sunset)
   →
3. Conduct that pays (the Corps Code: right conduct is the measured,
   bonded, paid conduct) →
4. An economy split where refusal splits (needs floored at cost below,
   free markets above) →
5. Watchers that can't be bought or starved (Fourth Audit Branch, five
   guard layers, martial exemption closed) →
6. The public as owner (public stake + universal share voted by the
   count; dividends out of real recovery).

The result, derived not argued: **$3.84T/yr of drag → $1.86T recovered
→ $102.8B cost → +$1.75T/yr net** (+$1.11T conservative), freedom
0.31 → 0.86, submission 0.73 → 0.49, RII 0.94 — and the debt retired by
year 30 on the Debt Ledger path. You are not installing an ideology.
You are installing ledgers, forums, floors, and expiries — and the
citizen conduct that makes them real (§4). And you are installing
the option whose arithmetic survives 213 selftest checks on every
run: the bounded claim — *best among every alternative measured on
the same inputs* —
is argued in full in OVERVIEW's "Why this is the optimal choice";
this guide is what doing it looks like.

**The order is load-bearing.** The phases are not a menu; each layer
makes the next one enforceable:

| Before | After | Because |
|---|---|---|
| Ledgers | Forum | You cannot price betrayal until imposed costs are booked |
| Forum | Floor | A floor needs an enforcement that answers — a forum that can be reached |
| Floor | Republic | The conduct asks are only fair once refusal is survivable |
| Count | Everything | Every later reform is only as honest as the tally that carries it |

### Why this path is the optimal one — the transition, argued at full

"Optimal" in this guide means the same bounded thing it means in
OVERVIEW: best among the transition paths *that have been priced*,
with the arithmetic shown. Four priced reasons this path holds that
claim:

1. **It is statutory, not constitutional.** Every step in §2 is an
   ordinary act of Congress (Appendix A itemizes the legal wall) —
   the cheapest possible legal instrument: no amendment arithmetic,
   no convention, no ratification calendar. The design adds machinery
   to the Constitution the union already runs; it does not ask to
   re-found it. A harder legal path buys nothing the design needs.
2. **It is net-positive while it arrives.** The lifecycle nets
   **+$85.8B in year one** — the ledgers are the cheap part — and
   **+$8.69T cumulative** across the decade. A transition that only
   pays after a generation is asking for faith; this one is priced to
   refund its own cost from the first year, which is the only honest
   answer to "what does it cost me this year."
3. **It enters at the cheapest honest scale.** The county pilot
   (§4.9, Appendix J) is the smallest jurisdiction where the whole
   verifiable stack fits — margins of hundreds, not tens of
   thousands — and it exists to convert the first UNPROVEN in the
   register into the first measurement, with thresholds published
   *before* day one so the pilot is honest whichever way it reads.
   Cheaper proof does not exist; bigger proof is not needed first.
4. **It cannot arrive broken without saying so.** The interdependency
   rule (§2) orders the statutes so no funded instrument precedes
   the instrument that verifies it — floor never ahead of forum,
   forum never ahead of ledger, ledger never ahead of count — and
   each statute carries the six-gate form (Appendix F): stated
   purpose, stated harm, time-cost, sunset, checkable record, no
   profit to its own office. A transition that installs the
   verification before the instrument is the difference between a
   reform and a relabeled channel.

The unpriced remainder is the same as everywhere else in the stack:
political will. The path is optimal among the *priced* options; the
variable it cannot solve is conduct — which is why §4 exists and why
the guide says so about itself in §8.

---

## 1. Before step one — the prerequisites

**Read order.** `PLAIN.md` (no background needed) → `README.md` (30
seconds) → `OVERVIEW.md` → "READ THIS
FIRST" (the full case in plain words) → its "WHY THIS IS THE OPTIMAL
CHOICE" (the honest case, bounded — best among *measured* options,
never claimed as more) → `newgovernment.md` (the charter — §VIB is the
conduct half; §XII's closing answers "why optimal" from the proofs
table itself) → this file.

**Run the engine.** No install beyond Python:

```
python NewU.S..py --selftest    # 213 derivations re-checked — know what you are arguing for
python NewU.S..py --why         # the plain-language case: broken / moves / better
python NewU.S..py --lifecycle   # the decade you are about to run
python NewU.S..py --downfalls   # the 21 failure modes you are countering
```

**Know the ask.** The transition's binding constraint is enforcement
strength, not money (the floor is nearly transfer-neutral — it
re-prices transfers that already exist rather than adding new claims;
the reform funds itself out of recoveries — net positive in modeled
year one).
What it needs is what money cannot buy: filed hours, stated reasons,
jurors who show up, and votes cast on reasons. That is the citizen
half, §4 — and it runs in parallel from day one, no permission needed.

**Know what "broken" means — measurably.** A state (or the union) is
broken where the checklist fails: needs priced past refusal (submission
high), a count nobody can check, immunity intact, the map drawn past
the 0.08 efficiency gap, books closed, power without expiry. None of
these is a vibe; each is a number with a threshold in the charter.

### The map of this guide

| Section | What it is for |
|---|---|
| §0–1 | What you're installing and what to know before step one |
| §2 | The decade at federal scale — statutes, costs, proofs, and the order they must arrive in |
| §3 | The same machinery at state scale — where the moving vote works |
| §4 | **The citizen half** — two scales kept separate: §§4.1–4.5 the organization, §4.6 your household, §4.7 the legislature, §§4.8–4.15 the field craft (peace terms, county entry, Congress, the fund, communications, the end, the price, the route) |
| §§5–8 | Proof it works while it happens; the objections priced; the methods index; what this guide cannot do |
| §9 | **The master timeline** — the whole arc linearized: today → county → first move → first session → the widening → the federal decade → the ledger closed → terminal |
| Appendices A–J | The reference shelf — legal wall, scoreboard, glossary, FAQ, a worked household, the statute's form, the litigation playbook, the drafted seams, the whole's own form, the complete first pilot |

### The guide's vocabulary — the words as this guide uses them

| The word | Means here (never elsewhere by assumption) |
|---|---|
| **the whole** | the unified migrating group — an organization of residents who move, file, serve, and vote as one (never a party: no registry, label, or whip) |
| **a mover** | one member of the whole — a lawful resident, nothing more |
| **the checklist** | the published measurements that define *broken* and *set-straight* — the only platform the whole carries |
| **the floor** | needs priced at cost + capped margin — the basket a household can't be priced out of refusing |
| **the count** | the verifiable tally stack — verifies the vote, can never name the voter |
| **the books** | the open ledgers + the replication office re-deriving them under an independent budget |
| **the ledger** | a booked cost or claim — time ledger, attention ledger, debt ledger, authority ledger; "booked" means priced publicly |
| **the wedge** | market price minus production cost — the lever that prices needs past refusal ($1.33T/yr) |
| **the siphon** | engineered compulsion sold as attention/product — the harvest that takes the hour *and* the progress sense |
| **the drag** | the $3.84T/yr the current order spends without booking — time, betrayal, wedge, siphon, submission |
| **submission** | the index measuring unrefusable need — 0.73 → 0.49 |
| **RII** | Republic Integrity Index — the pillars' geometric mean, 0.94 at design point |
| **mannerisms** | the eight written-down behaviors the machinery's arithmetic assumes (§4.1) — self-directed, never other-directed |
| **stated reasons / stated harm** | every rule, vote, and act carries its factual basis — "stated harm" is the same requirement applied to what a rule stops |
| **sortition** | drawn by lot, like a jury — panels of citizens, not donors |
| **a bound** | a numeric limit a mechanism must stay inside (0.08 map gap, parity reprisal, stake below control) |
| **floored / capped** | the two bound directions: floored = guaranteed never below · capped = forbidden above |
| **break-flag** | the named condition that voids a run when a channel reopens — the design's own failure detector, printed not hidden |
| **residual** | the risk that remains after every counter — declared, never zero (1.35% capture, 2.52% dossier) |
| **derived vs. stated** | *derived* = computed by the engine; *stated* = doctrine argued, marked as such; the guide never cites one as the other |
| **set straight** | the checklist green — floor, count, reasons, books, map within bound; mechanically defined, not ideological |
| **dirt-poor** | arriving with nothing — the load-bearing case, because a migration only the funded can attempt is a rich person's lever |
| **the prosperity state** | the commons — three doors, never one: (a) the *destination*, places to stay with benefits, offered; (b) the creditor owed bounded service; (c) the *earned door* — the service credit. Bed never priced in hours; debt never paid in volunteered credit; credit never prices the bed |
| **the service credit** | voluntary community service banked on the ledger — a wallet, not a score: non-transferable, redeems margin never floor, and every member can earn it |
| **margin — three uses, three meanings:** | **(a)** the +15% price margin the floor caps · **(b)** the election margin the bloc is sized against · **(c)** the household surplus margin that makes refusal durable. Context names which; the three never mix |
| **adoption ~N%** | share of the full machinery live at that phase — the model's estimate of how much of the design is operating, not a popularity poll |
| **Life Vote** | the continuous counted say — citizens vote questions between elections on the same verifiable stack; it also casts the public seats' boardroom votes |
| **Corps Code** | the officials' conduct code — right conduct is measured, bonded, and *paid*, so the honest path is the profitable one |
| **the plain feed** | chronological, unoptimized feed — a right on request; the siphon's refusal option |
| **the basket** | the floored needs set — water, food, shelter, care, energy, connectivity — priced at cost |
| **at-cost** | production cost plus the capped margin — never the refusal-exploiting price |
| **clearing wage** | the wage derived to clear the at-cost basket: basket ÷ 2,080 hr = $16.21/hr |
| **the stake / public stake** | the public's 15% share of charter-critical enterprises — counted seats, bounded below operating control |
| **universal share** | the 30% public share across companies broadly — the say in all companies |
| **replication office** | an independent budget re-deriving 60% of the ledgers — two corrupt books must lie identically, in public |
| **the say** | a citizen's counted share of authority — the sovereignty ledger's name for it |
| **downtrade** | the index of living-below-your-means forced by price — 0.231 → 0.048 |
| **capture (Treasury)** | the share of recovery flowing to the Treasury for the Debt Ledger — $754.7B/yr |
| **hash chain / ElGamal** | the count's math: an unforgeable chain of custody + a tally you can verify without exposing your vote — the engine's spec for "checkable but anonymous" |
| **dividend** | the household's cash return from the stakes' recovery — ~$3,125/household |
| **enumerated** | written into the Constitution's text — the moving vote's legality rests on text (residence, suffrage, association), not interpretation |
| **the stack** | two uses, one meaning — (a) the doc set in read order (README → OVERVIEW → charter [→ doctrine, `Militarycodeofethics.md`] → this guide → register); (b) the count machinery that carries the tally and the Life Vote. Both are "the pile you read or verify" |
| **the bloc / movable bloc** | the whole's voters actually able to relocate — the number the route divides state margins by; tens of thousands in the smallest states, never millions |
| **the file** | the enemies-list dataset a purge requires — the doctrine's point is that none exists to make one from, because none is kept |

*(Formal definitions with live values: Appendix C glossary, or
`python NewU.S..py --glossary`.)*

### The notation — how the numbers read

| As written | Read as |
|---|---|
| `$1.33T` / `$598.5B` / `$4.0B` | trillions / billions, *annual* — every dollar figure is a yearly flow unless marked one-time |
| `0.73 → 0.49` | baseline → design point: what the index reads before, what the machinery derives it reaches |
| `~` | approximately — an estimate honest about its own precision, not a hedge |
| `×` | multiplier — 3.0× personal share, the reprisal tiers, the fund paying for itself 2.7× |
| `pp` | percentage points — index moves are absolute, not percent-of-percent |
| `/hh` | per household — dollar figures divided across ~132M households |
| `§VIB`, `§IIIE` | charter sections — the doctrine, `newgovernment.md` |
| `§4.6`, `§2`, `Appendix G` | this guide — roman-numeral sections are the charter, arabic are here |
| `--flag` | a model lever — run it on the engine to see the design with that mechanism removed |

---

## 2. THE FOUR PHASES — the decade, operationalized

Mirrors charter §IX. Each phase lists: the statutes in order · the
funding lines · what it proves · the break-flags that void it.
*Reading a phase table: the left column is the act's order, the
middle what it does, the right its funded line — "inside §x.y" means
already paid for by that earlier statute, not free.*

### Phase I — THE LEDGERS (years 1–2 · adoption ~10%)

*Book the costs before moving anything. The books are the reform's
own proof.*

| Step | The statute | Funded line |
|---|---|---|
| 1.1 | **Time Ledger** — every imposed hour (forms, holds, queues, compliance) booked at median wage on a public ledger; agencies carry time budgets; every bill's time-cost printed in its header beside its dollar cost | Sunset review corps $0.6B/yr |
| 1.2 | **Audit Branch** — the fourth branch: subpoena power over all three, findings published, funding **floored at 0.06% of outlays (~$4.0B/yr)** so it cannot be starved; officers removable only for cause, by supermajority, through integrity courts | $4.0B/yr |
| 1.3 | **Verifiable count** — signed vote tokens, hash chain, ElGamal end-to-end tally, risk-limiting audits, paper backing, spoil-and-revote, recall + initiative | $0.95B/yr annualized |
| 1.4 | **Stated-reasons office** — every rule, order, and official act carries a stated factual basis and reason, reviewable for coherence | $0.8B/yr |

**Proves:** the count itself — books open before anything else moves.
**Modeled:** year one already nets **+$85.8B** (the ledgers are cheap).
**Voids if:** `--no-time-budget` · `--no-audit-branch` · `--opaque-vote`.

**What a citizen notices:** every form prints what your hour costs
beside its fee; your ballot comes with a receipt *you* can verify;
officials' acts carry their stated reasons in the record.

*"Voids if," plainly — read once, applies to every phase:* each flag
is the model's own failure detector. Remove that mechanism and the
engine declares the design broken, because the channel it re-opens is
fatal, not partial. Flags printed, never hidden — the design's honesty
applied to itself.

### Phase II — THE FORUM (years 2–4 · adoption ~35%)

*Make betrayal reachable — the action that cost the actor nothing gets
a price.*

| Step | The statute | Funded line |
|---|---|---|
| 2.1 | **Immunity settlement** — qualified immunity abolished by statute; sovereign shield waived for betrayal-of-trust claims (FTCA mechanism, extended) | — |
| 2.2 | **Fidelity bonds** — mandatory for 1,499,000 elected + sworn + senior career officials, ~$2,000/yr premium; personal share 10% of award, capped $25K | $3.0B/yr |
| 2.3 | **Integrity courts** — the dedicated forum betrayal claims file into; remedy bounded at 18 months | $1.4B/yr |
| 2.4 | **Betrayal-of-trust statute** — the chargeable offense, so the conduct civil awards cannot reach is still reached | — |
| 2.5 | **Corps Code** — dignity is duty; orders lawful/fair/necessary and appealable; rank follows published service metrics; advancement-by-betrayal chargeable; refusal of a betraying order rewarded; the service bonus actually paid | $0.4B/yr |
| 2.6 | **Martial bound** — coercive authority carries the aggravated tier (3.0× personal share, $75K cap, full bond forfeit, criminal referral, permanent office bar); posse comitatus hardened; no citizen tribunals; habeas unsuspendable; **emergency powers expire in 7 days** | uplift derived |

*Row 2.6's legal words, plainly:* **posse comitatus** = the military may
not police citizens — the bound hardens it so no emergency can re-arm
it · **habeas corpus** = the jailed person's right to a court's answer
— "unsuspendable" means no suspension, ever, even mid-crisis ·
**citizen tribunals** = courts for the public run by coercive forces —
"no" means every citizen keeps the civilian forum.

**Proves:** a proven betrayal reaches a remedy — the first real
recoveries land ($83.8B/yr accountability channel; +8% Corps Code
deterrence uplift; 39% of betrayal events never happen).
**Voids if:** `--immunity` · `--martial-law` · `--beyond-the-eye` ·
`--fine-farming`.

**What a citizen notices:** a proven betrayal finally reaches a
courtroom — the settlement lands on a public ledger with a name and a
bond behind it; and the emergency that used to renew itself dies in
seven days unless re-argued with a stated harm.

### Phase III — THE FLOOR (years 4–7 · adoption ~65%)

*Decouple survival from money-dependence — refusal restored is the
reform's engine.*

| Step | The statute | Funded line |
|---|---|---|
| 3.1 | **Needs floor** — the basket (water, food, shelter, care, energy, connectivity) provided at cost with an at-cost option always present; margin capped at **+15%**; payable share capped at 50% of disposable income; communal layer bounded at ~3.2% of GDP — free markets untouched above | Floor increment $15.1B/yr net |
| 3.2 | **Fair wage** — clearing wage derived, not set: at-cost household basket ÷ 2,080 hr → **$16.21/hr**; wage ledger + inspectors recover stolen wages | inside fairness offices |
| 3.3 | **Siphon bans** — compulsion mechanics regulated as hazards (infinite scroll, loot loops, autoplay defaults, daily-grind mechanics); **Attention Ledger** — platforms report engineered hours; **the plain feed** — chronological, unoptimized, a right on request | Attention regulator $0.8B/yr |
| 3.4 | **Autonomy program** — extension services + tool libraries so households can produce part of their own basket (self-provided share 3.6% → $181.4B/yr relief + $32.3B/yr floor offset) | $12.0B/yr — pays for itself 2.7× |
| 3.5 | **Fairness offices** — wage ledger; restitution-first (victim made whole before the state takes anything); forfeiture only of proven proceeds; no fine may feed the collector | $2.6B/yr + $4.0B/yr repriced-hours drag booked honestly |

**Proves:** submission 0.73 → **0.49**; downtrade 0.231 → **0.048**;
the wedge compresses ($598.5B/yr closed) and the labor market reprices
honestly for the first time.
**Voids if:** `--capital-needs` · `--margin-cap 1.0` · `--allow-siphon` ·
`--no-wage-floor` (warns) · `--no-autonomy` (warns).

**What a citizen notices:** the staple basket rings up at cost in your
own store; a full-time wage clears it; the feed has a plain option;
and the household can produce part of its own basket — the margin
stays home.

### Phase IV — THE REPUBLIC (years 7–10 · adoption ~100%)

*Power decays unless re-earned; the people outrank the servant in
arithmetic.*

| Step | The statute | Funded line |
|---|---|---|
| 4.1 | **Sunset machinery** — all law and every agency expires in 10 years unless re-passed; single-subject rule; the learning loop (measured effect beside stated reason; a miss accelerates the sunset) | inside §1.1 lines |
| 4.2 | **Fair maps** — independent districting, compact commission-drawn, reviewed every cycle; **efficiency gap ≤ 0.08** | inside perfection offices $2.7B/yr |
| 4.3 | **Guard layers** — five independent counters on the watchers themselves: sortition juries (55%), replication office (60%), whistleblower bounty (50%), hash-chained ledgers (70%), rotation + for-cause removal (50%) → residual capture risk **1.35%** | $1.65B/yr |
| 4.4 | **The secured count** — anonymous tally (verifies the vote, never the voter); reproducible open builds; source-fed ledgers; air-gapped aggregation + paper; cleared classified audit; revolving-door cooling → dossier residual **2.52%** | $3.3B/yr |
| 4.5 | **Public stake + universal share + Life Vote** — 15% of charter-critical enterprises, 30% universal share, bounded below operating control; every seat's votes cast by the continuous counted Life Vote, never by officials → **$412.5B/yr dividends** to the Treasury (~$3,125/household) | platform $1.2B + stewardship $1.5B + $16.5B dilution drag booked |
| 4.6 | **World ledger** — force bounded to defense; war powers sunset like every other power; the intergenerational ledger books posterity's drawdown | $25.8B/yr — deters $74.5B/yr |
| 4.7 | **Debt Ledger** — Treasury capture (**$754.7B/yr**: federal-channel recoveries + dividends + 17% capture on the rest) applied to principal | — |

**Proves:** RII **0.94**; freedom **0.86**; debt/GDP ≤60% by **year 14**,
principal retired by **year 30**; cumulative **+$8.69T** over the decade.
**Voids if:** `--no-sunset` · `--rigged-map` · `--no-guards` ·
`--dossier-tally` · `--no-security` · `--state-supremacy` ·
`--war-of-choice` · `--eat-the-future` · `--no-life-vote` (warns) ·
`--no-universal-say` (warns).

*The guard-layer percentages, plainly:* each number is that layer's
independent resilience contribution — the five multiply to the 1.35%
residual, because capture requires all five failing simultaneously and
identically, in public. And **dilution drag** is the honest cost of
the public's shares: new equity issued to fund the stake shrinks
existing shares — priced at $16.5B and booked, not hidden.

**What a citizen notices:** laws arrive with expiry dates; the map
can't be drawn around you; the boardroom seat votes your counted say;
and a dividend lands from real recovery while the debt clock runs
toward zero.

### The interdependency rule — which statutes must co-arrive

The phases are ordered for a reason: every funded instrument is a
cost until the instrument that *verifies* it exists. Skip a
dependency and you haven't adopted a partial design — you've opened
a channel with a funded cost attached:

| If you install | without | You get |
|---|---|---|
| The floor | the ledgers | an unfunded promise — the drag it would recover is unbooked, so it pays out of nothing |
| The floor | stated reasons | a mandate the wedge lobbies around — a rule that can't state what it stops |
| The count | the books | a verifiable tally of unpriced law — honest votes on dishonest arithmetic |
| Dividends | the stake | a promise without a claim — there is no share to pay out of |
| The forum | the count | remedies the public can't check — justice by announcement |
| Sunsets | the learning loop | law re-passed on autopilot — a sunset that never reads its own measure |
| Service sentences | the ledger + the collector guard | the service bench — sentenced labor farmed for whoever assigns it |

**The rule, one line:** never install a funded instrument ahead of
the instrument that verifies it. A phase adopted out of order is not
progress at lower speed — it is the old order's favorite argument
("the reform costs and delivers nothing") funded by the reform's own
budget.

---

## 3. A state-level version — the same machinery, smaller blast radius

*"Smaller blast radius" means: the machinery works at state scale
under powers states already hold — and a design error at county or
state scale costs a county, not a union.* Every phase runs at state
scale first — which is exactly what the moving vote (§4) exploits. A
state that adopts the machinery independently:

- passes its own time ledger, stated-reasons office, and verifiable
  count (no federal permission needed — most state constitutions
  already carry single-subject rules);
- waives its own sovereign immunity for betrayal claims and bonds its
  own officials;
- floors its own basket within its jurisdiction (utility regulation is
  a state power by origin);
- opens its books to a replication office and sortition juries.

The state that does this becomes **the proof the union reads**: a floor
that stands, a count that verifies, and a net position to point at —
which is the argument the other forty-nine cannot answer with a label.

And it returns a federal dividend: each repaired state also seats a
delegation — two senators, its House seats — elected on the
verifiable count by an electorate running the conduct. The federal
phases of §2 need a Congress; the maintenance schedule is how that
Congress is built — state by state, without a national wave, because
the Senate is a state-by-state instrument by construction. The state
repair is the federal phase's on-ramp.

---

## 4. THE CITIZEN HALF — what a person does while the statutes move

*Who each part of this section serves — read your row, then the
neighbors:*

| If you are… | Start at |
|---|---|
| one person, unmoving | §4.1 (the mannerisms) · §4.3 (first hundred days) · §4.4 (score your state) |
| a household deciding whether to move | §4.5 (one arc) · §4.6 (the field kit) · §4.14 (the real price) |
| the whole's organizers | §4.2 (the mechanics) · §4.9 (county first) · §4.15 (the route) · Appendix I (the form) |
| the whole's spokespeople / treasurer | §4.11 (the fund) · §4.12 (communications discipline) |
| the state's incumbents or residents | §4.8 (the peace terms — what you are offered) |
| the newly seated legislature | §4.7 (the set-straight session — the seven acts in order) |
| the federal delegation | §4.10 (the whole at Congress scale) |
| anyone asking "when does this end" | §4.13 (the terminal checklist) |

The machinery is the state's half. This is yours. Charter §VIB derives
why: every figure in the ledger is a sum of conduct, the machinery
bounds harm but cannot produce it, and defectors subsidized by the
well-behaved are the drag itself.

### 4.1 The conduct checklist — the mannerisms, as instructions

1. **Book your hours.** Every hour the state imposes on you — a form, a
   hold, a queue — goes on the ledger. An unreported cost stays free to
   impose.
2. **State your reasons.** For what you ask of law and what you ask of
   neighbors. A position that cannot state its harm is a position that
   cannot be defended — the know-nothing test applies to citizens too.
3. **Refuse the compulsion.** Take the plain feed; leave the engineered
   pool. The siphon starves on refusal, not on outrage — and the
   compulsion game is its flagship: the hour gone *and* the progress
   faked. Chosen leisure stays free; the ledger only books what the
   mechanics engineered.
4. **File honestly.** The ledgers price what is written; a filed lie is
   a defection with a signature on it.
5. **Serve when drawn.** Sortition juries and audit panels only work if
   the name drawn shows up and reads.
6. **Vote the reason, not the color.** You do not have a party — you
   have conduct, and the count cannot see colors anyway. It can only be
   wasted on them.
7. **Hold a surplus.** Needs met plus a margin is the success standard —
   the surplus is refusal made durable: the household that can weather
   a month can say no to the bad wage, the wedge price, the siphon's
   pull.
8. **Produce what you can.** The household that makes part of its own
   basket is a floor that cannot be repriced — garden calories, repair,
   tool libraries, working for yourself at home. And a job for another
   is a means to the basket, not the measure of a life — once needs are
   met at home, employment is a choice; the leverage was always in the
   price of needs, never in the dignity of work.

*Why the mannerisms are the fuel — the little red hen, plainly:* corn
unplanted is starvation in winter no matter what anyone believes —
production is the season's arithmetic, not an ideology. The
mannerisms are that arithmetic as conduct: book the hours (the wheat
counted), hold the surplus (the granary), produce the share (the
planting). The burden of the untrained waste — hours engineered away
from producing, the downtrading the whole economy absorbs — is real
and it is in the drag numbers. But the design's reading corrects the
fable's cruelty: the idle were *manufactured* by an engineered pool
that books their winter as revenue, so the remedy is un-training —
the siphon bans, the plain feed, the autonomy program — never the
hen's starvation sentence. The floor feeds everyone; the mannerisms
are self-directed, not a license to audit a neighbor's garden.
Charter §VIB carries the full reading.

*The ninth item, banked:* the eight above are the floor of conduct;
**voluntary service beyond the draw** is the surplus — and the design
makes it bookable. Serve the commons' works freely and the ledger
banks a **service credit** in your name (charter §IV — the earned
door): a wallet, not a score — non-transferable, redeemable in
hardship for margin (tools, training, relocation aid, extra draw),
never the price of the bed itself. The member who falls on hard times
arrives at the destination not as a case but as a creditor — and every
member of the union can earn it, because the work is the only test.

### 4.2 The moving vote — the migration that sets a state straight

**The premise.** Fifty states are fifty small countries under a federal
unionship, and a state's politics is its electorate. Change who lives
there and you change the state — legally, through residency and a count
that verifies. This is the democratic behavior of people who care:
move to the broken land as they vote, stay until it stands, then move
to fix the next one. A nation is rebuilt one small country at a time.

It is **not defection and not an overthrow** — it is a manual group
transition for the greater good, run entirely through lawful
instruments: residency, suffrage, association. Protest asks the broken
machinery to fix itself; defection exits the count; an overthrow
removes the count. A transition *moves into* the count — nothing is
seized, no election is voided, elections are held; the electorate
changes by the lawful act of residence. And the greater good is
checkable: the repaired machinery serves the people who already lived
there first, and remains after the movers leave.

**Step by step:**

1. **Choose the target on the checklist, not the vibes.** Submission
   priced high · count unverifiable · no floor · immunity intact · map
   past the bound · books closed. Brokenness is measurable; pick where
   the measurements fail.
2. **Organize as a unified whole.** Association is enumerated liberty —
   an organization that moves even while dirt-poor, to simply vote as
   one, is the U.S. freedom doing its sole intended job. No registry,
   no label, no party file: conduct is the platform, and the platform
   is the conduct. **Appendix I gives the founding form** — adopt it
   before the first move so the coalition is itself governed by the
   discipline it exists to install.
3. **Move — and establish residency under the same rules as anyone.**
   The floor is what makes landing survivable: basket at cost, clearing
   wage derived, so the two-year stay is affordable by construction,
   not by donation. A migration only the funded can attempt would be a
   rich person's lever; this one is not.
4. **File, serve, vote.** Report your imposed hours; serve the
   sortition panels you are drawn for; vote every race on stated
   reasons. **One election plus the session that follows it ≈ two
   years** — the honest estimate for a state whose electorate just
   changed, because the map cannot be re-rigged past 0.08, the tally
   cannot be hidden, and law without a stated reason does not pass.
5. **Verify "set straight" — mechanically, not ideologically:**

   | Element | The broken state | The set-straight state |
   |---|---|---|
   | Needs | priced past refusal | basket at cost, margin capped, at-cost option present |
   | The count | cannot be checked end-to-end | verifies publicly; the voter checks their own |
   | The law | omnibus, unread, reasons unstated | single subject, stated harm, 10-year sunset |
   | The books | self-reported, closed | source-fed ledgers, replication office, open builds |
   | The map | drawn to predetermine | efficiency gap ≤ 0.08 |
   | Betrayal | immunity closes the forum | bonded officials, integrity court, bounded personal share |
   | The feed | compulsion unbooked | engineered hours on the Attention Ledger; plain feed a right |

6. **Move to the next broken land.** The migration is the union's
   maintenance schedule — repeating is the point, not the exception.

**The arithmetic — how big a whole does the target need?** The bloc
aims at the margin, not the population: measure the last two deciding
races (general and the primary that actually chose the winner), take
the expected margin, and add a working buffer. In the smallest states
that scale runs in the tens of thousands:

| The measure | Illustrative scale (public figures; pull the real ones for the real target) |
|---|---|
| Population, smallest states | ~600K–900K |
| Ballots in a governor's race | ~200K–350K |
| Recent winning margins | ~20K–120K |
| Primaries that decide them | settled in the tens of thousands |
| **Unified whole needed** | **tens of thousands, not millions** |

The floor is what makes that number reachable: the mover needs to be
movable, not funded — dirt-poor is a survivable landing, not a
disqualification. Target selection therefore runs on two numbers: the
brokenness checklist says *where*, and margin ÷ movable-bloc says
*which is cheapest to fix first*. The bound runs the other way too —
a whole sized for a small state cannot capture a large one, so repair
proceeds one small country at a time by construction. *(Illustrative
orders of magnitude, stated not derived — the model prices machinery,
not logistics.)*

**The honest bound.** The channel is open to everyone — including
people who would migrate to break rather than fix. What narrows it to
repair: the machinery is uniform, a rule aimed at movers cannot state
its harm, and "set straight" is a checklist of mechanics, not an
ideology. A migration that arrived to install extraction would find the
instruments harder to wield than the ones it came to fix — and
movement itself is untouchable: a republic that decides who may move
has become the thing this design exists to prevent.

### 4.3 The first hundred days — the concrete start

The transition does not begin with a bill; it begins with a person
running the checklist. The opening moves, in order:

| Days | The move | What it produces |
|---|---|---|
| 1–14 | Read the stack in order — `README.md`, `OVERVIEW.md` "READ THIS FIRST", `newgovernment.md` §VIB–§VIC — and run `python NewU.S..py --selftest` and `--why` | The numbers you will argue from, verified on your own machine |
| 15–30 | Score your own state on the brokenness checklist (§4.4); if it fails, your state is the target — if it passes, the target is the nearest state that fails | A chosen target, chosen on measurements |
| 30–60 | Begin the mannerisms at home — book imposed hours, take the plain feed, file honestly, state reasons for every ask, start the surplus | The conduct the model sums — running before any statute moves |
| 60–100 | Organize or join the unified whole — open deliberation, stated reasons, the shared checklist; if migrating, plan the move and the residency clock | The coalition, bound by measurements not a label |

None of it needs permission. Every item is legal conduct today, and
each one is a term the model already counts on.

*"Residency clock," plainly:* the time a state requires to count you
as a resident for voting — pulled from the target's election code
(durational-residency requirements beyond ~30–50 days for voting were
struck in *Dunn v. Blumstein*; the Appendix G playbook carries it).
The two-year stay is built to exceed any reading of it.

### 4.4 Measuring a state — the brokenness checklist, with the numbers to pull

"Broken" is a score, not a feeling. Pull each item; where the
measurement fails, the state's machinery is the explanation:

| Check | What to pull | The failure reading |
|---|---|---|
| Submission proxy | basket cost vs. bottom-40% disposable income | needs priced above what the bottom can pay — refusal closed |
| The count | whether ballots are end-to-end verifiable (published spec, risk-limiting audits on the books) | a tally that must be trusted, not checked |
| Immunity | qualified/sovereign immunity doctrine as applied | betrayal with no forum — the ACCOUNT pillar closed |
| The map | the efficiency gap of the last drawn map | past 0.08 — the election rigged at draw time |
| The books | audit publication, settlement payouts, self-reported inputs | the fox auditing the henhouse |
| Power expiry | whether major agencies and rules carry sunset review | permanent power accumulating |
| The siphon | platform compulsion mechanics unbooked | engineered hours free to harvest (a federal-layer item) |

*The terms plainly:* **submission proxy** = whether the bottom 40% can
afford the basket at all — if not, refusal is priced out and
submission is the reading. **Efficiency gap** = how lopsided the
"wasted votes" are between sides — a map that packs one side's voters
into few districts measures high; 0.08 is the charter's bound.
**Risk-limiting audits** = statistical recounts that check the tally
itself — their presence on the books is the verifiability reading.

A state that fails the checklist is a target; a state that passes it is
a proof — and the union needs both.

### 4.5 One migration, worked end to end — an illustrative arc

The mechanics, made concrete on one hypothetical cycle. The numbers
here are illustrative — the checklist measurements are the real ones:

- **The target.** A mid-size state fails four of seven checklist items:
  count unverifiable, immunity intact, map at 0.14, books closed. The
  whole numbers 9,000 households — sized to the state's actual margin,
  not a slogan.
- **Months 0–3.** The move: households land across the state's metros
  and counties — not one city, because the checklist needs the state,
  not a district. Residency established under ordinary rules; the
  floor items available today are used where they exist.
- **Months 3–12.** Filing, serving, reading: sortition panels answered,
  imposed hours logged, open deliberation on stated reasons — the
  whole's positions published as checklists, not platforms. Local
  races first: the count and the books are county machinery.
- **The election.** The unified vote lands where the checklist pointed:
  verifiable-count legislation, the immunity settlement, the floor
  pilot. Not a party — positions, each carrying its stated harm.
- **Months 12–24.** The session that follows: statutes pass or fail
  publicly; the whole reads the new checklist. Map redrawn inside the
  bound? Books opened? Where the list is green the state is
  set-straight; where it isn't, the checklist names what remains.
- **Month 24.** The whole splits honestly: some stay — they live there
  now, and that is legal too — most re-form around the next target.
  The schedule repeats; that is what a schedule is.

What it is *not*: not an occupation — no law was broken and residency
was equal; not a party — nothing was registered; not a guarantee —
the honest failure modes of §6 apply throughout.

### 4.6 The mover's field kit — one household's move, step by step

§4.2–4.5 run at the organization's scale; this is the same arc at the
kitchen table, for the household that moves *dirt-poor* — which is the
load-bearing case, since a migration only the funded can attempt is a
rich person's lever.

**Before you move:**
- Run the checklist yourself — your household should be able to name
  the measurements that failed in the target state, because those
  numbers are why you're moving and how you'll know you're done.
- Sell what won't carry; keep what the basket needs. The floor makes
  the landing survivable, not luxurious — arrive light.
- Pull the target state's residency rules *before* arriving: voter
  registration deadlines, ID and license requirements, any durational
  rule that still stands. The vote is the point of the move — its
  paperwork is the first job.
- Inventory the floor that exists *today*: SNAP, Medicaid where
  expanded, library internet, free tax filing — partial floor items
  already law in most states, usable the day you land.

**The landing month:**
- Roof, then paper: a lease or a couch with a provable address, then
  the license, then the registration — residency under the same rules
  as anyone, because equal residency is what makes the vote legal and
  the move undeniable.
- Work at whatever honest wage exists; the clearing wage is the
  design point, not necessarily the landing wage — the surplus comes
  later, the refusal comes first.
- File from day one: imposed hours logged, the count's feed read,
  your household's brokenness measurements confirmed on the ground.

**The two years — the household cadence:**
- Log every imposed hour; serve every panel you're drawn for — the
  drawn name that shows up is the machinery staffed.
- Deliberate in the open with the whole; vote every race, stated
  reasons only — the local ones first, since counts and books are
  county machinery.
- Produce what you can — garden, repair, the self-provided share —
  every produced item is a floor that cannot be repriced and a month
  the migration can afford to last.

**What the whole owes you, and what you owe the whole:** you owe your
honest filing, your service when drawn, and your vote on stated
reasons — nothing else. No dues, no label, no registry, no whip; a
coalition bound by measurements cannot bill you. The whole owes you
the checklist, the count, and the honest reading when it's done.

**Departure.** When the checklist reads green your household decides —
stay and live there, which is legal and common, or re-form around the
next target. Both are honest; the decision is yours, which is the
point of a coalition bound by measurements rather than orders.

### 4.7 The set-straight session — the first legislature's agenda

The migration wins the election; then the machinery must actually be
installed. The order of business is mechanical, not ideological —
each bill exists because the checklist named it, each is drafted in
the Appendix F form, and the sequence matters:

| # | The act (Appendix F form) | Why it goes in this slot |
|---|---|---|
| 1 | **The verifiable count act** — hash chain + paper backing + open builds; the count cannot name names | First — everything after must be checkable, and the mover's own vote must verify |
| 2 | **The books-opened act** — source-fed ledgers + a replication office at state scale | Second — everything after must be priced by two books that can't quietly agree to lie |
| 3 | **The floor pilot** — one basket item at cost + capped margin, county scale | Third — everything after needs refusal to be possible; start where the wedge is worst |
| 4 | **The immunity settlement** — bonded officials, an integrity forum, bounded personal share | The forum the old immunity closed |
| 5 | **The map bound** — efficiency gap ≤ 0.08; independent commission under the stated-reasons rule | So the next election can't be drawn around the whole that won this one |
| 6 | **The time ledger pilot** — state agencies book imposed hours at the median wage | The cost that was free becomes someone's line |
| 7 | **The plain feed right** — state-granted; engineered hours reportable | The siphon's first booking at state scale |

The session ends when the checklist reads green, not when the calendar
does — and the whole reads the same checklist to decide it. Honest
bound: a legislative majority is required, which is what the whole's
votes were *for*; where a bill fails, the checklist keeps its red cell
and the failure reads as arithmetic, not betrayal.

### 4.8 The peace terms — what the broken state's people are offered

A migration that arrives to repair and offers no settlement invites a
siege. The terms the whole offers the target state's incumbents,
officials, and old winners — and this is the load-bearing point — are
**not negotiated; they are architectural.** The offer is what the
machinery already is, which is why no majority can walk it back:

- **No file.** The design keeps no registry — not of the movers, and
  not of the incumbents who ran the broken state. There is no enemies
  list because there is no list; the dossier cannot form against the
  defeated any more than against the arrivals.
- **No retroactive law.** The machinery governs forward: new floors,
  new bounds, new books. The old order's conduct is judged only where
  an existing statute already made it chargeable — the bounded
  reprisal applies to provable betrayal under law that already
  exists, never to a law written backward.
- **Bounded reprisal, restitution-first.** Where provable betrayal
  exists, the remedy is capped at the measured harm, victims first —
  an eye for an eye and never anything more, applied to the powerful
  exactly as to anyone.
- **The floor covers them too.** The defeated official's household
  gets the same at-cost basket, the same clearing wage, the same
  verifiable count — the repaired machinery serves the people who
  broke the old state, because it is machinery, not a verdict.
- **Service where the eye is too much.** Even where the harm calls
  for remedy, the prosperity sentence stands: work owed to the
  commons where restraint isn't required — offered to the old order's
  offenders exactly as to anyone's.

This is why the moving vote is a transition and not a conquest
rehearsed: a conquest arrives with a file and a purge; the whole
arrives with a checklist and no file at all — and the defeated keep
the floor, the count, and their freedom, because the design cannot
take them.

### 4.9 The county first — the cheapest machinery in the country

The register's honest line — *a field unwalked* — has a cheapest
answer: the county. Counts and books are county machinery; a county
commission seat is a margin of hundreds or thousands of votes, not
tens of thousands; and almost everything in Appendix F runs at county
scale with no permission from anyone:

- **The count** — a county can publish its tally methodology, open
  its election records, and run the voter-verifiable practices state
  law already allows; the registrar and the clerk are the verifiable
  stack's home address.
- **The books** — open ledgers, published line items, a volunteer
  replication audit under an independent budget: two books that must
  lie identically, at county scale, is a checkable discipline a
  county can adopt by resolution.
- **The form** — ordinances in the Appendix F shape: one subject,
  stated harm, priced cost, bound, sunset. A county commission can
  legislate in the form today and the form itself is the argument.
- **The floor pilot** — the one-basket-item-at-cost provision is
  already written at county scale (Appendix F's worked example).
- **The destination pilot** — the prosperity state's other door is
  also county machinery: an offered place to stay with the basket
  in-house is a shelter line a county can provision and publish —
  and the offered-door rule is testable at county scale before
  anywhere else (registry separate from any service ledger, the bed
  never priced in hours).
- **The margin** — county races are the smallest real margins in the
  union: a unified whole of hundreds can cover them, which makes the
  county the moving vote's practice field before the state is its
  field of work.

One county run honestly is the pilot the whole register waits on: a
floor item measured, a count checked by its own voters, books two
audits deep — the first UNPROVEN converted to the first measurement.

**The measurement protocol — write the test before the run.** The
statute form's sixth gate applies to the pilot itself: *before* the
county adopts a thing, the whole publishes the expected numbers —
the item's current price-cost gap, the count's verifiability rate,
participation, basket uptake — and the thresholds that will read as
success or failure. A pilot whose test was written after its results
is the old order's evidence; pre-registered thresholds make the first
measurement honest by construction, whatever it reads.

### 4.10 The federal delegation — the whole, at Congress scale

§3 named the return: every repaired state seats a federal delegation
on the new machinery. The discipline those delegations run in
Congress is the whole's, unchanged — because there is still no party:

- **The checklist travels.** The delegation's positions are the
  state's checklist items carried to federal scale: floor, count,
  reasons, books — the §2 phases voted on stated harms, exactly as
  the whole deliberated them.
- **Stated reasons, published.** Every floor vote carries its stated
  reason into the record — the delegation is readable the way the
  machinery is, and a vote that cannot state its harm stands out in
  the delegation precisely because the delegation is what stands out.
- **No whip, no file.** The delegation holds by measurement, not
  discipline — a senator whose votes stopped matching the checklist
  is answerable to the electorate that can *check*, which is the only
  recall the design builds: the next verifiable count.
- **The arithmetic is slow on purpose.** Twenty-five repaired states
  are fifty senators; the bridge assembles the federal majority one
  small country at a time — and a majority built of measured states
  is the first majority that cannot be whipped, because none of its
  members are wearing anything.

### 4.11 The mover's fund — mutual aid without a boss

The landing is survivable by design; the *move itself* still costs —
gas, a deposit, the first month's overlap. The whole's answer is a
mutual-aid pool run on the same ledger discipline as everything else:

- **Voluntary, never dues.** Dues are a filter — a dirt-poor move that
  requires a fee is a rich person's lever again. Contribution is
  asked, never priced into membership.
- **Published to the dollar.** Every source and every disbursement on
  the open ledger — the fund is the books-opened discipline practiced
  on the organization itself.
- **Disbursed by stated need.** A moving expense is granted on a
  stated need, in the open — never on seniority, never on standing,
  because there is no standing to have.
- **Bounded small on purpose.** The pool caps at the cycle's moving
  costs; surplus rolls to the next cycle by published rule or returns.
  A fund large enough to be a payroll is a party with bank accounts —
  keep it a revolving pool, never an endowment, so there is nothing to
  capture and no treasurer who matters.

### 4.12 The communications discipline — how the whole is seen

A body that moves together and votes together will be called a cult,
an invasion, a party by another name. The answer is the same
discipline the machinery runs — **publish the measurements and
nothing else:**

- **The checklist is the spokesperson.** Why this state: the failed
  items. How many: the margin. What "done" means: the checklist
  green. Every question answered with a measurement is a question the
  accusation cannot live in — a symbol can be hated; a measurement
  can only be answered.
- **No symbols, no colors, no anthem, no leader.** A coalition with no
  figurehead cannot be caricatured or decapitated — there is nothing
  to caricature. The whole's public face is a checklist on a page.
- **Never communicate an identity.** Not even a good one. The moment
  the whole speaks as "who we are" instead of "what is measured," the
  cultism vector has a surface again. The discipline is one rule:
  measurements out, never identity.
- **Say the honest bound out loud.** The movers say it themselves:
  the channel is open to everyone, what narrows it to repair is that
  "set straight" is defined mechanically. Stating your own bound is
  the fastest answer to "what are you really after" — the answer is
  on the checklist, and it is checkable.

### 4.13 The terminal checklist — when the whole dissolves for good

The maintenance schedule is permanent; the organization is not. The
whole exists to make itself unnecessary, and its end is stated up
front — **the union reads green:**

- Every state floored, counted, reasoned, booked, mapped within the
  bound — the state-level checklist green across the fifty;
- The federal phases passed and self-funding — the machinery standing
  without the whole's presence;
- The indices holding at measured values for two consecutive cycles —
  not a good year, a *standing* reading.

When the checklist reads green, the whole sunsets like the machinery
it installed: it dissolves by published rule, checkably, done — and it
re-forms only if a measurement fails again, because the checklist
itself is the alarm clock. An organization with no terminal checklist
is a career; this one wrote its own sunset the day it formed, which is
the same rule it spent its life installing.

### 4.14 The real price — serial migration, costed honestly

The doctrine asks a real price, and the guide does not launder it.
Three cycles is roughly six years: roots pulled up twice and three
times, children's schooling interrupted, careers restarted on each
landing, the next unknown state. That is what "the migration
continues" costs in a household's ledger, and the honest words for it
are the ones the design uses for everything else — it is a price,
booked against the repair it buys.

What makes it payable anyway, mechanically:

- **The floor follows.** The basket at cost and the clearing wage are
  the machinery the whole installs — each repaired state lands softer
  than the last, and the household's refusal survives the move.
- **The work is portable.** The mannerisms are conduct, not
  credentials — filing, serving, deliberating, voting on reasons are
  skills that transfer whole on day one of any landing.
- **Nobody moves alone.** The coalition is the carry — a household
  that moves inside the whole arrives already organized.
- **The terminal checklist bounds it.** The commitment is a schedule,
  not a sentence — §4.13's sunset is the honest bound on how much
  can ever be asked.

And the honest bound on the doctrine itself: the arithmetic assumed
tens of thousands *movable at any cycle* — not the same tens of
thousands every cycle. Participation thins across cycles; a mover's
second and third moves are decisions, not momentum. The migration
sustains because the union keeps producing citizens willing to take
their turn — the same way it produces citizens willing to serve a
drawn panel — and a doctrine that depends on permanent movers is a
doctrine that burns its own people. The schedule takes turns; that is
the honest version of "then they do it again."

### 4.15 The route — a fifty-state maintenance order, illustrative

"Then they do it again" needs an order, and the order is arithmetic,
not preference. The whole picks the next state on three numbers — the
same three every time, published before the pick:

1. **The margin divided by the movable bloc.** The cheapest repair
   goes first — the state where the next deciding margin is smallest
   against the bloc the whole can field. Cheap repairs fund the next
   ones: every finished state is a demonstration that recruits the
   next cycle's movers.
2. **Brokenness where margins allow.** The checklist's own reading —
   among states the bloc can reach, take the worst-measured first.
   The route is a triage, not a tour.
3. **Adjacency for the movers' ledger.** Where two targets cost the
   same, take the one the current movers can reach without another
   uprooting — the fund and the families both travel better over
   shorter distances.

What the route looks like in shape *(illustrative, stated not
derived)*: the smallest-margin states first — a handful of the fifty
small countries where tens of thousands cover the margin — then the
route widens as each repair publishes its proof and each whole splits
into the next two. The House follows the same arithmetic by district;
the Senate ticks up two seats per green state. And the honest bound
is the doctrine's own: **the route is re-computed each cycle from
published numbers** — a route declared in advance forever would be a
plan someone could game; a route re-derived each time is just
arithmetic anyone can check.

---

## 5. Verification — proving it works while it happens

```
python NewU.S..py --audit       # the honesty layer — findings + verdict, every run
python NewU.S..py --lifecycle   # the decade model — where the position should be by year
python NewU.S..py --phases      # adoption phases vs. the table in §2
python NewU.S..py --compare     # vs. the current order, the PSS, and China
python NewU.S..py --report      # the full derived position
```

**The indices to watch:** submission (0.73 → 0.49) · downtrade
(0.231 → 0.048) · freedom (0.31 → 0.86, hard floor 0.80) · RII (≥0.75
required; 0.94 at design point) · the two nets ($1.75T / $1.11T) ·
debt/GDP (≤60% by year 14 on the Ledger path).

**The honest failure signals** — audit findings that mean *stop and
fix before claiming progress*, not explain away. Each names the
channel it found open:

| The finding | What it is telling you |
|---|---|
| SUNSET-OFF | a power went permanent — law or agency running on autopilot |
| SUBMISSION-HIGH | the bottom is still priced past refusal — the floor isn't holding |
| GUARDS-REMOVED | a watcher layer is missing — capture risk climbing toward 1.35% and beyond |
| PEOPLE-SLIPPING | the state/popular authority ratio is drifting toward parity — the share's custody is slipping to officials |
| DOSSIER-TALLY | a tally is being linked to identity — the dossier channel is open |
| MARTIAL-IMMUNITY | coercive power outranks its accounting — the aggravated tier is off |
| FINE-FARMED | a collector is feeding on its own fines — forfeiture is funding the forfeit |
| REPRISAL-EXCESS | a punishment exceeded the measured harm — the parity bound broke |
| BUDGET-NOCLOSE | the books don't reconcile — a claim is running on unbooked arithmetic |

A run that voids is the model refusing to lie for you — treat it the
same way in the field.

### The charts, mechanism by mechanism — how every figure happens

`python NewU.S..py --charts` draws six PNGs. This subsection walks each
one bar by bar: which statute produces which number, and why the shape
is what it is. Everything below is derived — `NewU.S..py --report`
prints the same arithmetic in text.

**`01_scorecard.png` — the three indices, then the six pillars.**

- *Freedom 0.31 → 0.86.* The baseline is today's geometric mean of nine
  components — and the geometric mean is the honest choice: multiply a
  zero in anywhere and the whole index goes to zero, which is what
  "your liberty is intact except speech" actually means. The bars move
  because five of the nine components were structurally suppressed —
  consent defaulted off, prohibition untested, time unbooked, attention
  siphoned, privacy unwatched — and each statute removes its own
  suppression (component detail in `04_freedom.png` below).
- *Submission 0.73 → 0.49.* Submission measures whether the bottom can
  refuse. Today 0.73 — nearly three-quarters priced past the point
  where "no" is available. The design's floor puts refusal back at
  0.49 — not zero, because the model refuses to claim perfection:
  residual binding at 0.49 is what remains priced when the wedge is
  closed and the floor holds.
- *Downtrade 0.231 → 0.048.* The wedge's share of income — the part of
  earnings spent paying markups to reach needs that should be priced
  at cost. At-cost provisioning collapses it to under a nickel on the
  dollar.
- *The RII panel.* Six pillars, four at 1.00 — EQUAL, LIMIT, VOICE,
  TIME — with ACCOUNT at 0.92 and **FLOOR at 0.70, below the 0.75 pass
  line and drawn in orange on purpose.** The audit reports the weakest
  pillar, not the average: the floor is the last thing stood up in the
  phase order (§2), so at design point it is still the thinnest layer.
  The chart does not hide it; neither should you.

**`02_money.png` — the waterfall, channel by channel.**

The first bar, **−$3.84T/yr**, is today's drag — what the current
order costs in imposed time, priced-past-refusal needs, siphoned
attention, betrayed office, and captured production. Every green step
after it is one channel closing, drawn at its modeled size:

| Step | /yr | The machinery that produces it |
|---|---|---|
| imposed time | $413.4B | the Time Ledger — imposed hours booked, budgeted, and refused |
| betrayal | $83.8B | the record — office-holders answerable for what they did with it |
| needs wedge | $598.5B | the floor — needs priced at cost instead of past refusal |
| siphon (hours) | $409.7B | the attention ledger — 86.1B engineered hours returned |
| self-provision | $181.4B | the autonomy clause — what people make and grow unharassed, net of the floor's offset |
| capture deterred | $23.0B | the watcher layers — bribery priced above its return |
| universal say | $13.8B | the Life Vote — the dilution drag on the public's share, returned |
| security | $9.1B | the parity bound — coercion that pays for itself stopped |
| fairness | $36.1B | repriced hours — understaffed public work resorted to need |
| perfection | $12.5B | dead rules sunset; map-capture deterred |
| legacy | $74.5B | unspent mandates, stranded programs, wound down honestly |

The stack tops at **$1.86T recovered**, then **−$102.8B/yr reform
cost** (the whole machinery — ledgers, forum, floor administration,
the Life Vote — itemized at $302/person/yr), landing at **+$1.75T net**.
The dashed line at **$1.11T** is the conservative net — the same
arithmetic with the wedge's transfer share zeroed, so the claim
survives even if you count every dollar of the wedge as redistribution
rather than recovery. The figure you cite publicly is the lower one;
the upper one is what the model derives.

**`03_life.png` — what it means at one address.**

Four panels, all per-year:

- *Household gain:* $13.3K/yr net per household (the net divided by
  131M households); $3.1K in Treasury dividends; $28.6K/yr lift per
  covered household at the bottom-40 margin; $0.9K/yr per person in
  self-provision relief.
- *Time back:* imposed hours per adult fall 61 → 33 hr/yr — 7.2B
  booked hours a year returned to the people they were taken from.
- *The cost:* $302/person/yr, $392/adult — drawn next to the gains so
  the invoice is visible, not hidden in a footnote.
- *The wedge, priced:* $18,180 the at-cost basket vs $24,700 the market
  basket — the $6,520/person difference is the markup that prices a
  person past refusal; closing it returns $598.5B/yr — the largest
  single step in the waterfall above.

**`04_freedom.png` — the index, opened.**

Nine paired bars, each with its delta underneath. The three smallest
baselines explain the whole chart: **time 0.05 → 0.84** (the most
suppressed component — hours nobody books are hours nobody misses),
**attention 0.10 → 0.80** (the siphon, ledgered), **needs 0.27 → 0.51**
(the weakest design-point component, annotated on the chart itself —
the floor's margin cap is the thinnest mechanism, and the model says
so). The dotted lines are the two geometric means — today's index at
0.31 sits *below most of its own components*, which is the geometric
mean doing its job: a weak axis drags the whole, and the design's job
is removing weak axes, not averaging them away.

**`05_debt.png` — the two paths.**

The red line is today's arithmetic: $36.2T principal plus the baseline
deficit, compounding against GDP — 129% rising past 178% of GDP by
year 30. The green line applies **$754.7B/yr of Treasury capture to
principal**, after which interest compounds against a shrinking base.
The shaded area between them is *interest never billed* — the gap is
the claim, not a projection of optimism. The vertical markers: the
green line crosses ≤60% of GDP in **year 14**, and the principal is
retired in **year 30**. The divergence bracket on the right edge is
178 points of GDP — one budget cycle's discipline vs. one generation's
default.

**`06_decade.png` — the same arc, with the calendar on it.**

- *Left panel:* annual net bars under the cumulative line. **Year 1 is
  already +$85.8B** — net-positive before the forum even opens, because
  Phase I's ledgers cost $6.9B while the first channels close at 5%
  adoption. The running total reaches **$8.69T by year 10** with
  $1.75T/yr arriving steady-state.
- *Right panel:* freedom 0.34 → 0.86 and submission 0.72 → 0.49 over
  the shaded adoption ramp (5% → 100%), with the RII dotted — crossing
  its own 0.75 pass line at **year 8**, the year sunset machinery and
  the verifiable vote go nationwide. Read it against §2's phase table:
  the curve is not a wish — each year's position is the adoption
  fraction times the channels that phase's statutes open. A year that
  skips its statutes skips its step on the curve.

---

## 6. In the field — objections answered, failures priced

**The objections the moving vote draws, answered in mechanics:**

- *"That's importing voters — invasion by ballot."* Residency is equal
  law and the oldest fact of the union: Americans move and vote where
  they land. The migrants arrive under the same rules as anyone —
  which is precisely why rules aimed at movers cannot state their
  harm.
- *"You're buying elections."* No money is the mechanism — bodies,
  ballots, and conduct, all public. A purchased election needs a count
  that can be bent; the whole plan stands on a tally the mover can
  check.
- *"It's a party by another name."* No registry, no label, no ballot
  line, no whip — a coalition bound by a measurable checklist. The
  test that dissolves the accusation: name the party file. There
  isn't one.
- *"The state will retaliate."* Residency-punishing law cannot state
  its harm, so it cannot survive the stated-reasons review — and where
  no such review exists yet, its absence is itself on the checklist
  that made the state a target.
- *"It's an overthrow — a coup with paperwork."* An overthrow removes
  the count; this *holds* the count. Nothing is seized, no election is
  voided, no law is broken: residency, suffrage, and association are
  enumerated lawful instruments. It is a manual group transition —
  and the greater good is measurable: the state's own residents keep
  the floor, the count, and the books after the movers have gone.
- *"The federal government will intervene mid-transition."* The
  honest bound, stated plainly: the shields the charter names are
  *proposed* machinery — they do not exist federally yet. What
  protects today is what has always protected: equal law, the
  enumeration itself, the Appendix G playbook, and the fact that a
  union using federal power to stop lawful residents from voting is
  itself the largest checklist failure on the board — it becomes the
  next repair target by definition, reachable through the same
  channel the doctrine names. The doctrine's price is at its highest
  in this scenario, and §4.14's accounting applies at union scale.

**The honest failure modes — what goes wrong, and the priced answer:**

- **Participation thins.** ~60% Life Vote participation is an
  assumption, not a guarantee; a migration that votes below its
  numbers is a smaller lever. The answer is the conduct section: show
  up, file, serve — there is no machinery substitute.
- **The coalition fractures.** Bound by measurements, the whole holds
  only while the measurements point the same way. That is a feature:
  a coalition that cannot be re-aimed by a symbol also cannot be held
  by one — it re-forms around the checklist or it dissolves, and both
  outcomes are honest.
- **The state is fixed and the group stays.** A machine that completed
  its repair and stays is a fixture seeking a purpose — the honest
  move is the next broken land. The maintenance schedule repeats
  because that is what a schedule is.
- **Residual capture remains.** 1.35% is not zero: a fixed state can
  drift back. The count that verifies and the juror who shows up are
  the standing counter — which is why the mannerisms are a habit, not
  a campaign.

---

## 7. The methods index — every mechanism, where it lives, what it closes

*How to read: each row is one mechanism — what it is, the charter
section that derives it, and the channel it exists to close. If a
channel in the right column is still open somewhere, the mechanism in
the left column is the statute that was skipped.*

Every instrument in the design, in one table — the what, the where,
and the channel it closes. Derived figures are live from the solved
state (`--selftest` re-checks all 213 derivations on every run).

| Method | Charter | What it closes |
|---|---|---|
| Verifiable count (signed tokens, hash chain, ElGamal, RLA, paper) | §VI | unchecked consent — the managed democracy |
| Recall + initiative | §VI | consent limited to election day |
| Life Vote — the continuous counted say | §IIIB | democracy that only speaks every two years |
| Single-subject + read-aloud bound | §III | the omnibus hiding place |
| Stated reasons on every rule | §III | the know-nothing legislature |
| 10-year sunset on all law and agencies | §III | permanent power; guesses made permanent |
| The learning loop — measured effect beside stated reason | §IIIF | the deaf state |
| Fourth Audit Branch, funding floored at 0.06% | §III | the branches auditing themselves |
| Five guard layers → 1.35% residual | §III | the captured watchdog |
| Immunity settlement — bonds, bounded personal share | §III | betrayal with no forum |
| Betrayal-of-trust statute + integrity courts | §III | the conduct civil awards cannot reach |
| Corps Code — conduct scored, bonded, paid | §IIIA | virtue asked, vice paid |
| Martial bound — aggravated tier, 7-day expiry | §III | the emergency that never ends |
| Needs floor — basket at cost, +15% cap | §IV | the levy priced as commerce |
| Fair wage — clearing wage derived ($16.21/hr) | §IIIE | the full-time job that cannot clear the floor |
| Restitution-first + proven-proceeds + no fine-feeds-collector | §IIIE | the extraction bench |
| Time Ledger — imposed hours booked | §V | the unbooked cost, maximized |
| Siphon bans + Attention Ledger + plain feed | §VA | engineered compulsion dressed as leisure |
| Autonomy program — the self-provided share | §VA | the store-dependency flaw |
| The Hybrid — communal floor, free markets above | §VIA | the false choice of whole-economy systems |
| Public stake (15%) + universal share (30%), Life-Vote-cast | §IIIB/§IIID | the unbought boardroom; capture rent |
| Authority ledger — state strictly below parity | §IIID | the servant above the served |
| Secured count — anonymous tally, open builds | §IIIC | the dossier that names names |
| Fair maps — efficiency gap ≤ 0.08 | §IIIF | the election rigged at draw time |
| Drilled devolution ladder | §IIIF | the order that dies with its keeper |
| Remedy bounded at 18 months | §IIIF | the late remedy is the denied one |
| Force bounded to defense; war powers sunset | §IIIG | the empire abroad |
| Intergenerational ledger | §IIIG | the spent posterity |
| Debt Ledger — Treasury capture to principal | §VII | the debt-spiral inheritance |
| Party-as-behavior — no registry, conduct read | §VIB | the label that stands in for the record |
| The common behavior — the mannerisms written | §VIB | the unpriced citizen input |
| The moving vote — migration as repair | §VIB | the unreachable broken state |
| Compulsion-game bans; digital goods booked as nothing | §VIB/§VA | progress counterfeited |
| Success = basket + surplus | §VIB | the receipt measured as the meal |
| Stock control — counted seats in every boardroom | §VIC/§IIID | the market pointed at the refusal-less |
| Money kept as the honest receipt | §VIC/§ON MONEY | the claim standing between citizen and basket |
| Crypto disarmed — desperation closed, claims booked as nothing | §VIC | the claim-chain fed by the levered |
| Employment as means — the four instruments | §VIC | labor compelled by impossible refusal |

---

## 8. What this guide cannot do — stated plainly

- **Political will is unpriced.** The guide supplies the machinery and
  the order; it cannot cast the votes that pass it. That is what the
  conduct half — and the moving vote — is for. The model says this
  about itself (§VIII.1); the guide inherits the honesty.
- **Residuals never reach zero.** 1.35% capture risk, 2.52% dossier
  risk — reported, not rounded away. The last layer of every guard is
  a person behaving as if the count matters.
- **"No longer takes advantage of others" is a checklist, not a
  slogan.** It means: the wedge closed, the siphon banned, betrayal
  reachable, imposed hours booked, the reprisal bounded at the harm,
  force bounded at defense, posterity's drawdown ledgered. Each item has
  a drag line it zeroes and a break-flag that proves the zero. If a
  channel is open, the guide does not claim the nation is finished —
  and neither should you.
- **What this guide installs is the option with the best measured
  numbers, not a proven one.** Its premise is bounded exactly as the
  design's own claim is
  (OVERVIEW, "Why this is the optimal choice"): better than every
  alternative *measured on the same inputs*, residuals printed, zero
  field data claimed. You are not installing a fact — you are
  installing the option whose arithmetic survives the most checks.
  Argue for it that way and no one can catch you overstating it.
- **This list is not everything.** `GAPS.md` keeps the full register —
  every unmodeled quantity, undecided seam, and unwritten piece of
  this guide, each marked open/stated/undecided with what would close
  it. Read it before you claim more than the machinery earns.

*The republic, derived — and now, phased.*

---

## 9. THE MASTER TIMELINE — the arc from today to terminal, step by step

*The whole guide, linearized. Every step already lives somewhere in
§§0–8 and the appendices — this section is the order, the clock, and
the pointer. Dates are illustrative orderings (adoption is a conduct
curve — §8), not promises: the machinery's sequence is fixed; the
calendar is yours.*

| Step | When | The move | What it produces | Lives in |
|---|---|---|---|---|
| **0** | Today | Stand where you are — nothing needs permission | the start | §§0–1 |
| **1** | Days 1–100 | Read the stack → score your state → begin the mannerisms → join or form the whole | a person running the checklist; a target chosen on measurements | §4.3 |
| **2** | Months 4–12 | The county practice field: count methodology, open books, form-shaped ordinances, floor item, destination pilot — thresholds published *before* day one | the first measurement; the route's working exhibit | §4.9, App J |
| **3** | Months 12–18 | Compute and publish the route → adopt the whole's own form → the fund → move → residency clock → file, serve, vote | a lawful electorate changed, on the ledger | §§4.2, 4.6, 4.15, App I |
| **4** | ~Year 2 | The election on the verifiable count → the set-straight session — the seven acts in order | a state whose legislature now legislates in the form | §§4.5, 4.7 |
| **5** | ~Year 3 | Re-measure the checklist green → peace terms held → next route computed → the whole splits | a repaired state, a readable margin, a next target | §§4.4, 4.8 |
| **6** | Years 4–20 | The widening — serial cycles per whole (~6 yr per 3 cycles), wholes splitting in parallel | Senate bloc ~25–26 repaired states; House follows by district | §§4.14, 4.15, charter §VIB |
| **7** | Years 1–10, in parallel | The federal decade rides the delegation — Phase I ledgers (yr 1–2) → II forum (2–4) → III floor (4–7) → IV republic (7–10) | the union's machinery, statute by statute, each in the six-gate form | §2, §4.10, App B |
| **8** | Years 14 & 30 | The long ledger closes — debt/GDP ≤60% by yr 14 → principal retired yr 30 | the debt-spiral inheritance, zeroed | App B, charter §VII |
| **9** | Terminal | The union reads green two consecutive cycles → the whole dissolves — re-forms only on a failed measurement | an organization that ends, by rule | §4.13 |

**The fixed clocks the plan rides on** — these are the calendar's real
constraints, and none of them are negotiable:

- **The residency clock** — the move must precede the election by the
  state's residency requirement; the two-year stay is built to exceed
  any reading of it (§4.3).
- **The election clock** — federal races every two years; each cycle
  is one repair window (the ~2-year-per-state estimate is one election
  plus the session that follows it, §4.2).
- **The emergency clock** — 7 days: coercive power expires unless
  re-argued with a stated harm, mid-transition included (§2, Phase II).
- **The sunset clock** — 10 years on every statute, machinery included:
  the plan re-earns its own laws on a deadline (§2, Phase IV).
- **The audit clock** — quarterly reads on the pre-registered
  thresholds; a missed milestone is a diagnosis, not a verdict (§4.9,
  App B).

**The honest bound, one more time:** the arithmetic that holds is the
*order* — floors before reprisals, counts before laws, the checklist
before the move. The arithmetic that doesn't is the *calendar* — the
bridge estimates (one whole ≈ 50 yr serial · three ≈ 17 · five ≈ 10 ·
ten ≈ 5) are illustrative because the variable is conduct, and no
engine prices willpower. What the timeline buys you is not a date; it
is a **sequence you cannot get wrong**: each step makes the next one
legal, funded, or survivable — and a step skipped is not a shortcut,
it is the interdependency rule's hazard with a calendar on it.

*The arc in one line: **behave at home · prove it in a county · move
as one · legislate in the form · verify green · split · repeat until
the union reads green — then dissolve.***

---

## APPENDIX A — THE LEGAL WALL, ITEMIZED

Every step in §2 is statutory. This table names the doctrine each
statute stands on — and flags the litigation risk honestly where it is
real. (The engine's own version: `python NewU.S..py --law`.)
*Acronyms as used: OMB — the budget office; FTCA — the Federal Tort
Claims Act (1946 waiver precedent); CBO/GAO — Congress's existing
scorekeeper and auditor, the pattern hardened; TARP — the 2008
bailout warrants, the equity-condition precedent; FTC — the trade
commission whose unfair-practice authority the siphon bans ride on.*

| Step | The legal basis | The honest risk |
|---|---|---|
| Time Ledger | The hours are already counted — the Paperwork Reduction Act makes OMB book federal paperwork burdens; the statute publishes them at wage value and budgets them per agency | low — reporting and budgeting are ordinary law |
| Audit Branch | Article I constitution of bodies — Congress creates offices, sets subpoena power, and floors funding by statute (the CBO/GAO pattern, hardened) | low — removal-for-cause clauses are tested doctrine and hold |
| Immunity settlement | Qualified immunity is judicially created (Pierson v. Ray 1967, Harlow 1982) — the same authority that made it unmakes it; sovereign shield waived by statute, FTCA 1946 precedent | moderate — courts revisit the doctrine's scope; the statute survives because it creates the forum, not the outcome |
| Corps Code | Conditions of federal employment and office — conduct standards, bonding, and promotion metrics are ordinary personnel law | low — the chargeable-finding tier rides on the betrayal statute |
| Needs floor | Public-utility regulation — the oldest pro-market doctrine; margin caps on refusal-less goods are ordinary rate regulation | moderate — takings claims are the expected fight; cost-plus margin is the answer (a regulated return, not a confiscation) |
| Siphon bans | Unfair-and-deceptive-practice authority (the FTC pattern) plus disclosure law — dark patterns regulated as the hazards they are | moderate — First Amendment claims arrive; the defense is that mechanics are regulated, not speech |
| Verifiable count | Elections Clause — Congress sets the manner of federal elections; open reproducible builds are procurement policy | low — paper backing moots the constitutional attack surface |
| Fair maps | Elections Clause again — districting criteria for federal seats; state commissions already prove the mechanism | moderate — partisan-gerrymander doctrine is unsettled; a numeric bound is cleaner law than a subjective one |
| Sunset clauses | Ordinary legislative drafting — expiry is as old as statutes | none — re-passage is the burden of proof moved, not a new power |
| Public stake | The charter is the state's grant — equity conditions on charters, contracts, and bailouts are ordinary bargaining (TARP warrants are the precedent) | moderate — dilution challenges arrive; bounded-below-control is the defense (a shareholder, not a commissar) |
| Secured count | Same Elections Clause authority — anonymous tally, open builds, paper redundancy as election administration | low — anonymity *increases* the count's defensibility |
| Martial bound | Posse comitatus and habeas are statutory; a 7-day emergency expiry with re-passage is ordinary sunsetting applied to the oldest abuse channel | low-to-moderate — courts defer in real emergencies, which is why the expiry is statutory, not interpretive |
| Debt Ledger | Appropriations — dedicating Treasury capture to principal is a budget rule, the least contestable step here | none legal; the risk is discipline, stated plainly |

---

## APPENDIX B — THE TRANSITION SCOREBOARD

The milestones, by year, each tied to the index that proves it — the
field version of `--lifecycle`:

| Year | The milestone | The index that proves it |
|---|---|---|
| 1–2 | Ledgers chartered: Time Ledger + Audit Branch + stated-reasons office live | first-year net already positive (+$85.8B modeled); the books public |
| 2–4 | Forum reachable: immunity settled, officials bonded, integrity courts filing | accountability channel opening; deterrence climbing toward 39% |
| 4–7 | Floor standing: basket at cost, cap held, clearing wage derived | submission falling toward 0.49; downtrade toward 0.048 |
| 7–10 | Republic machinery: sunsets, guards, secured count, Life Vote seats | freedom toward 0.86; RII ≥ 0.75 required, 0.94 at design point |
| 14 | Debt/GDP ≤ 60% | the Debt Ledger's safety mark — the debt small before it is zero |
| 30 | $36.2T principal retired | the payoff scenario's outer bound — capture-only still honestly reported as insufficient |

Miss a milestone: the phase table (§2) says which channel is behind,
and the break-flags say which failure it resembles — a finding is a
diagnosis, not a verdict on the project.

---

## APPENDIX C — THE GLOSSARY

The guide's terms in one line each (the engine's own version:
`python NewU.S..py --glossary`, every term against its live value):

| Term | One line |
|---|---|
| The basket | the needs list — water, food, shelter, care, energy, connectivity — priced at cost under the floor |
| The wedge | price-minus-cost on needs — $1.33T/yr of extraction booked as commerce |
| Submission | the share of the basket priced past refusal — 0.73 baseline, 0.49 at design point |
| Downtrade | needs-crowding-out index — households cutting everything else first; 0.231 → 0.048 |
| The siphon | engineered compulsion harvesting attention — 86.1B engineered hours/yr, $1.17T booked |
| The floor | needs at cost + capped margin, with an at-cost option always present — refusal made possible |
| Clearing wage | the derived full-time wage that clears the at-cost basket — $16.21/hr |
| The count | the verifiable tally — verifies the vote, cannot name the voter |
| Life Vote | the continuous counted say between elections — casts the public share's boardroom votes |
| The dossier | the identity-linked tally that must never form — 2.52% residual risk by construction |
| The ledger(s) | Time, Attention, Intergenerational, Debt — costs made visible so they stop being free to impose |
| The forum | the integrity courts + the waived immunities — where betrayal reaches a remedy |
| Break-flag | a lever that removes one protection so the audit can show the loss it guards — 35 of them |
| RII | Republic Integrity Index — the six pillars scored every run; below 0.75 the run is not a success |
| The whole | the moving-vote coalition — bound by the checklist and stated reasons, not a label |
| The checklist | the measurable set-straight standard — floor, count, reasons, books, map, forum, feed |
| Claim-chain | a claim priced by the next claim — mined crypto, the secondary ticker, digital goods |
| Disarmed | an instrument whose weaponization channel is closed — free to hold, unable to be pointed at the refusal-less |
| Mannerisms | the written-down citizen conduct the arithmetic assumes — §VIB's eight items |
| Surplus | needs met plus a margin — refusal made durable; the success standard's second half |

---

## APPENDIX D — THE FIELD FAQ

| The question | The answer |
|---|---|
| Can one person do this? | The mannerisms are single-person by design; the migration needs a whole — join one, or score your own state first |
| Do I need money to move? | Landing dirt-poor is the design assumption — the floor exists so the two-year stay is survivable by construction |
| Is any of this illegal? | Nothing in this guide is — residing, voting, associating, filing, serving are the oldest legal acts in the union; the guide is conduct, not evasion |
| What if my state already passes? | Then it is the proof — point the other forty-nine at it; the union needs both targets and proofs |
| What if the migration fails? | The checklist names what failed; the machinery that lost is the next session's agenda — a failed cycle is a measurement, not a verdict |
| What about my job? | Employment is a means — the checklist travels with you; the floor and clearing wage are what make the move survivable |
| Does the whole answer to anyone? | To its checklist — stated reasons and open tallies; a leadership that cannot state its reasons dissolves honestly |
| Is this really the best choice for humanity? | The bounded claim: best among every alternative *measured on the same inputs* — argued in full in OVERVIEW's "Why this is the optimal choice"; every input named in the charter's fact base if you want to push back; `--selftest` if you want to check |
| How do I know it is working? | The scoreboard (Appendix B) — indices, not adjectives |

---

## APPENDIX E — ONE HOUSEHOLD'S LEDGER, WORKED

The indices are aggregates; this is one household under both orders.
Figures illustrative, terms derived — the arithmetic of what changes:

| Line | Old order | New U.S. |
|---|---|---|
| Full-time wage | whatever the levered market offers | clearing wage derived — $16.21/hr ≈ $33.7K |
| The basket | at market — priced where refusal can't reach | at cost — $33.7K household basket |
| The wedge share | paid — part of the $1.33T | closed — margin capped at +15% |
| Imposed hours | free to impose, unbooked | booked at median wage — fewer exist |
| Attention | harvested unbooked | plain feed; engineered hours reported |
| The dividend | — | a share of production, ~$3,125/household |
| **The margin** | arrears, hunger, downtrading — the bottom-40% reading | wage − basket + dividend ≈ a real surplus |

The arithmetic of it: under the old order the same household's wage
chases a basket priced past its reach — submission is the name of the
gap, and the gap is worked off in arrears, hunger, and downtrading.
Under the floor the wage is derived to clear the basket, the dividend
is margin on top, and the produced share — garden, repair, the
self-provided 3.6% — shrinks the spend the wedge fed on. The
difference is not a raise; it is the removal of the lever: the
household can refuse now, and refusal is the beginning of every
honest price in this design.

## APPENDIX F — THE STATUTE'S FORM

Every law in this design walks the same six gates — harm, measure,
panel, stated-reasons vote, booked cost, sunset. A legislature does
not need the new machinery to legislate *in its form*: any state can
pass single-subject acts with stated findings, priced costs, bounds,
and sunset dates **today** — which makes the form the cheapest piece
of the design to adopt and the first thing a set-straight legislature
should run on. The template:

```
ACT [name] — one subject only: [the subject]
1. STATED HARM  — what this stops, in measurable terms: who is
   harmed, how, priced where a price can be derived. An act that
   cannot complete this section does not proceed.
2. INSTRUMENT   — which lever it pulls: a floor item, a ledger line,
   a bound, a forum, a stake — one mechanism, named.
3. COST BOOKED  — the funded line: $/yr, the budget that carries it,
   the recovery or revenue it draws on. No booked cost, no force.
4. BOUND        — what the act may not do: the margin it caps, the
   gap it must stay within, the channel it must not reopen.
5. SUNSET       — the re-pass date and the re-examined question: not
   "renew the act" but "does the stated harm still exist, and did the
   measure move?"
6. TEST         — the index that moves if it works; the reading that
   honestly says it failed.
```

**Worked, illustratively** — a state-level at-cost floor on one basket
item, which needs no federal machinery at all:

```
ACT — the county bread provision — one subject: the staple loaf
1. STATED HARM  — the loaf is priced [X]% over production cost in
   [counties]; refusal is impossible where eating is not optional.
2. INSTRUMENT   — an at-cost option + a capped margin: every seller
   of the staple offers it at cost + ≤15%, or shows its cost books.
3. COST BOOKED  — inspection + the basket survey: $[Y]/yr on the
   agriculture line, drawn on existing staff.
4. BOUND        — caps the margin only; sets no production, owns no
   bakery, picks no seller.
5. SUNSET       — [date]; re-pass requires the wedge to still exist.
6. TEST         — the staple's price-cost gap narrows toward the cap;
   failure reads as empty shelves or a vanished at-cost option —
   the act reports its own failure either way.
```

That is the whole discipline: six questions the old form never asked.
A set-straight legislature adopting this form voluntarily is the
republic arriving early — the machinery follows, but the conduct can
start the first day the gavel falls.

## APPENDIX G — THE LITIGATION PLAYBOOK

Counsel-level material for the challenges a hostile state will run
against a migrating whole. Orientation, not legal advice — each
mover's counsel is their own.

**The posture.** Every mover is a lawful resident exercising
enumerated instruments — residency, suffrage, association. The
defense is built on *equality*: the mover asks for nothing any other
resident isn't owed.

*The legal words plainly:* **domicile** = where you actually live plus
intend to stay — the residency test for voting. **Equal protection** =
the state may not aim a rule at a class of lawful residents.
**Rational basis** = the lowest bar a law must clear — a rule aimed
at movers fails even it. **Standing** = who may sue: each challenged
registration is that mover's own case, which is why the defense is
distributed, not centralized.

**The challenges, and the answers:**

| The challenge a hostile state runs | The answer on the law |
|---|---|
| Durational residency requirements for registration | Struck for voting decades ago (*Dunn v. Blumstein*, 1972) — a state may require only a bona fide residence and a modest registration period (~30 days) |
| "Bona fide residence" attacks run at scale | Residency for voting is domicile — presence + intent to remain. The §4.6 paper trail *is* the defense: lease, license, registration, work, enrollment — document the intent and the attack has nothing to bite |
| Selective residency audits aimed at movers | Equal protection — an audit class aimed at a class of lawful residents must state a non-discriminatory basis; "they moved here to vote" is not one, because moving to vote is the enumerated instrument itself |
| Challenges over out-of-state ties (prior registration, driver's license) | Intent-to-remain doctrine — prior ties are history, not domicile; the documented present intent governs |

**The stated-harm trap.** Where a stated-reasons review exists, a
rule aimed at movers cannot state its harm and dies there. Where it
doesn't exist yet, the same rule still fails rational-basis review —
a classification written to catch lawful residents doing a lawful
thing. The retaliatory rule is caught by both forms of the same test.

**The logistics.** Counsel is funded inside the mover's fund
discipline (§4.11) — published, bounded, never a war-chest with a
boss. Standing is individual: each challenged registration is that
mover's own case. And the whole publishes the challenge map — no
mover faces a novel challenge unbriefed, because the briefing is a
checklist like everything else.

**The honest bound.** Litigation is the cost of the channel being
legal — if moving to vote weren't lawful, there would be nothing to
litigate. Expect the challenges; each one defeated on the record is
precedent the next whole inherits.

## APPENDIX H — THE UNDECIDED EDGES, DRAFTED

GAPS.md §4 registers the seams the charter leaves open. This appendix
drafts each one — **a proposal, not a ruling**: the republic's first
session decides; what follows is a legislature's menu, each draft
built on the authority pattern (named · stated-harm bounded ·
replicable · sunset/reviewable · unable to profit from its own
decisions). A draft is the honest form of "undecided" — the seam is
open, but never empty.

| The seam | The draft (proposal only) |
|---|---|
| Panel vs. chamber final authority | **Functions, not hierarchy:** drawn panels *compute* (their figures are binding evidence, replicable); chambers *decide* (the vote, stated reasons); replication *checks* both. No tie exists because no two bodies own the same act |
| Charter amendment mechanics | Amendment requires a **stated harm against the current text**, passage in **two consecutive sessions**, and the amendment itself **sunsets** at the next cycle — the charter changes the way everything else does: on stated reasons, reviewably, never permanently by accident |
| Office terms | Drawn panels refresh on a **staggered sortition schedule** (the institution keeps memory without keeping persons); elected offices carry stated terms bounded like laws — no office permanent, no person load-bearing |
| Branch dispute resolution | The **integrity court** sits as last instance for machinery-vs-machinery disputes; its rulings carry stated reasons and are replicable like everything else — the court that binds the machinery is bound by the same rules |
| Territories, DC, tribal nations | The machinery extends to **every member of the union** on the same terms; tribal sovereignty is honored *as sovereignty* (nation-to-nation terms, not state terms); territories and DC get the full machinery and a stated path to the full count |
| The service sentence's administration | The **restitution office** administers the calendar of owed work — it already exists to pay victims first; hours verified on the ledger; the office may not fund itself from assigned hours (the service-bench guard) |
| Basket authority | A drawn **Basket Panel**, annual cadence, additions/removals by stated harm, cost books re-derived by replication — the item list is a public computation, not a lobby's prize |
| Life Vote agenda | Question-writing by a **rotating drawn panel** under stated-harm rule, **plus a universal filing channel**: any citizen may file a harm the agenda must answer — the agenda cannot be captured while the filing door is open to everyone |
| "Plain feed" certification | A **standards office** publishes the plain-feed criteria; certification is replicable (any auditor can check against the criteria); appeal path to the integrity forum |
| Mechanic classification | A **classification body** under stated-harm rule publishes the compulsion-mechanic test; boundary cases (loot mechanics outside games) resolve by the published test, not case-by-case discretion |
| "Charter-critical" boundary | The classification list **published with stated reasons per entry**, reviewed on a cadence; an enterprise enters or exits by stated harm, never by negotiation |
| Secession/exit | Stated doctrine: the union holds by consent; a state may examine exit **only through the stated-harm process** (what harm does exit remedy, and who consents) — never by unilateral capture of the federal machinery within it |
| Emergency enforcement | When a holder ignores the 7-day expiry: the **count keeps counting** (the tally needs no emergency's permission), the **replication office keeps publishing** (the books outlive the claim), **drilled succession passes the office around the holder**, and the stated-harm review voids the extension publicly — the emergency ends in arithmetic, not in a standoff the stronger arm wins |
| Workforce transition | The **Corps Code applies forward**: incumbent officials re-oath under it or serve out stated terms under the old accountability and leave; the code's paid-path does the recruiting — the machinery converts the workforce by making the honest path the paid one, not by purge |
| Governance friction (Life Vote seat vs. private majority) | The seat is **bounded below operating control** precisely so friction can't deadlock the firm — the seat votes stated-harm positions (wedge, conduct, the ledger's measures) and cannot unilaterally run the company; conflicts resolve by the same rule as law: stated reasons, checkable record |
| Crypto's externality | Draft decision owed between two honest options: **an energy ledger line** (the mining bill booked like imposed hours — a stated cost on the attention ledger's sibling) **or a stated exclusion** (declared outside the books, with the reason written down). What is not allowed is the current state: named as a channel, priced nowhere |
| Coercion of the continuous vote | The defense is the count's own property: **the tally verifies the vote and cannot prove it** — an unprovable vote cannot be sold, because the buyer can never check the goods. Coercion without proof is the weakest market; the residual is coercion of *abstention*, which the participation floor watches |

The pattern is the point: none of these drafts invents a new
mechanism — each names a body built the way every body in the design
is built. What remains genuinely owed is the decision, and it is
owed to the session that will live under it.

## APPENDIX I — THE WHOLE'S OWN FORM

Appendix F gave the statute's shape; this gives the organization's —
the founding document a unified whole adopts before its first move,
in the same six-gate style, so the coalition is itself governed by
the discipline it exists to install. A whole without this form is a
crowd with a direction; with it, the coalition is checkable.

```
THE WHOLE — [cycle name, e.g., "the third whole"]
1. STATED PURPOSE  — repair the states the checklist marks broken,
   by lawful residence and a counted vote, then move on. One
   sentence; anything broader is a party forming.
2. THE CHECKLIST   — the published measurements that define broken
   and set-straight; the only platform the whole has. Amendments to
   it carry stated reasons, in the open.
3. MEMBERSHIP      — you owe your honest filing, your service when
   drawn, and your vote on stated reasons. Nothing else: no dues,
   no label, no registry, no oath of loyalty.
4. THE FUND        — per §4.11: voluntary, published to the dollar,
   disbursed by stated need, bounded at the cycle's moving costs.
5. DELIBERATION    — open; positions adopted by stated reasons
   tallied on the same verifiable stack, never by acclamation or
   leader. No office of leader exists to hold.
6. SUNSET          — the terminal checklist (§4.13): the union reads
   green, the whole dissolves by published rule, and it re-forms
   only if a measurement fails. Stated on day one.
```

Two properties the form buys and a crowd cannot: **unaimability** —
with no leader and no treasury that matters, there is nothing to
seize; and **readability** — anyone can check the whole against its
own published checklist, which is the same property the machinery
has and the only credential the doctrine runs on.

## APPENDIX J — THE FIRST PILOT, COMPLETE

GAPS.md's top open item is *a field unwalked*. This is the executable
half of closing it: one county, one basket item, one honest count —
the smallest pilot that produces the first field measurement. The
other half remains owed to the field itself.

**The site.** A county the checklist reads worst on the items a
county controls — books closed, staple priced past refusal, count
unchecked — and small enough that the whole's practice-field margin
(§4.9) covers it. Prefer a county whose seat is already friendly or
reachable; the pilot measures the machinery, not the fight.

**The instrument.** Appendix F's worked act, filed as drafted — the
county bread provision: at-cost option + ≤15% margin on one staple,
inspection + basket survey funded on an existing line, bound to the
margin only, sunset dated, test declared.

**The pre-registered numbers** *(write before the run — §4.9's
protocol)*: the staple's current price-cost gap; the county's
basket-survey baseline; the count's current verifiability reading;
participation in the last two county races. Thresholds declared
publicly: what gap-narrowing reads as success; what empty shelves or
a vanished at-cost option reads as failure — both published before
day one so the result can never be repositioned.

**The measurement calendar.** Quarterly reads for four quarters: the
gap, the at-cost option's presence, uptake (share of staple sold at
the floored price), and the funded line's actual cost vs. booked.
The replication is the discipline: a second household-scale survey
re-derives the gap independently — two books, one public.

**The green read.** Gap narrows toward the cap, option present,
uptake real, cost inside its line → the floor works at scale zero,
and the publish-everything rule ships the ledger to every county
that asks. **The red read.** Empty shelves or a vanished option →
the act reports its own failure by its own TEST section — publish
that too; a pilot that can only publish success is the old order's
evidence with a new label.

**What it converts.** A green pilot turns the register's UNPROVEN
column into its first measurement and gives the route (§4.15) a
working exhibit; a red one tells the whole which dependency the
interdependency rule (§2) was missing. Either way the field has been
walked once — and the doctrine's demand on itself is the same one it
makes of every statute: measured, published, checkable.
