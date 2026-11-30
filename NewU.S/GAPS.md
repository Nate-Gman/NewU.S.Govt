# GAPS.md — The Open Register

*Docs rev 2026-11-29*

> **What this file is:** every item in the New U.S. documentation set
> that is missing, open, assumed rather than derived, or decided but
> unpriced — stated plainly, in the charter's own currency. A design
> that hides its gaps is running the dossier pattern on itself; this
> register is the honest ledger for the documentation set.
>
> Each entry carries a **status**, and each status carries an
> obligation:
> - **DECLARED** — the design itself reports it (residuals,
>   assumptions). Not a flaw to fix — a bound to watch. The obligation
>   is to keep reporting it, never to round it away.
> - **STATED** — a doctrine asserted, not derived by the engine. It
>   stands on argument, not arithmetic. The obligation is never to
>   cite it as a derived figure.
> - **UNMODELED** — the engine does not compute it at all. The
>   obligation is to say "no number exists" wherever one is claimed.
> - **UNDECIDED** — an edge the charter leaves to a later authority.
>   The obligation is to name who decides, before someone unnamed
>   does.
> - **UNWRITTEN** — documentation that does not exist yet. The
>   obligation is this register: nothing unwritten stays unnamed.
>
> This register is also part of the optimality claim itself. "Best
> among the options measured" only means something coming from a
> design that publishes what it cannot do — a 'best' with hidden
> margins is marketing; a 'best' with an open register is a claim
> you can check. Every section that says *optimal* elsewhere in the
> stack means exactly this: better than the measured alternatives,
> with everything below still printed.
> - **UNPROVEN** — no empirical data exists; model-derived only. The
>   obligation is to price the difference between a model and a field.
>
> Pointer column gives where the item is discussed, if anywhere.
> The registers are now also enumerable inside the engine —
> `STATED_DOCTRINES`, `MANNERISMS`, `UNMODELED_ITEMS`,
> `DECLARED_LIMITS`, and `OPEN_SEAMS` render via `--doctrines`, the
> Doctrines tab, the Overall ledger, and `state.json`;
> `crossreference.md` is the doc↔engine map that keeps this register
> machine-checked.

---

## 1. Declared residuals and assumptions — the design's own honesty

The machinery's self-reported bounds. These are not gaps in the design
— they are the design's honesty, and the register keeps them because
the first failure mode of an honest system is quietly dropping the
honest numbers.

| The item | Where | Status | What would change it |
|---|---|---|---|
| Capture residual — **1.35%** of the ledger escapes even the replication office (two corrupt books agreeing identically, in public) | §IIIB, §VII | DECLARED | Nothing — the design prices residuals rather than pretending zero. Watch the number; if it grows, the counter is failing, and the selftest's capture-channel checks are the early warning |
| Dossier residual — **2.52%** linkage risk remains after every measure multiplies | §IIIC | DECLARED | Same — "priced and reported," never zero. The bound that keeps the privacy component honest is that nobody gets to claim the file can't form |
| Life Vote participation **~60%** | §VI, guide §6 | DECLARED assumption | Conduct showing up — there is no machinery substitute, and the docs say so. If real participation runs lower, every figure that assumes the say arrives smaller, and the model does not hide that |
| Guards' resilience **98.65%** | §III, MACHINE UNDER FIRE | DECLARED | A product of independent layer failures — nonzero by construction. The 1.35% is the price of the design's honesty about itself |
| The ~2-year set-straight estimate | §VIB, guide §4.2 | DECLARED estimate | Field data from a real migration — currently "one election + the session that follows," honestly estimated, not derived |
| Migration arithmetic (bloc = tens of thousands, margin-sized) | §VIB, guide §4.2 | STATED — illustrative public figures | Actual margins pulled per target; the guide instructs the pull. The mechanics (bloc aims at margin) are sound; the per-state numbers are placeholders by design |
| The 21 downfall counters are live — but their deterrence fractions are stated parameters, not measurements | §IIB, REFERENCE | DECLARED | Empirical measurement against a pilot; until then they are doctrine constants that the selftest holds internally consistent |
| Every bottom-line figure is a model output, not a field measurement | §VII | UNPROVEN | A pilot state — one county, one floor item, one verifiable count, measured. Until then the charter's numbers are the model's word for the world, and the register says so |
| The $34/hr wage anchor is labeled "median wage" but sits between the BLS median full-time hourly wage (~$30/hr) and average hourly earnings (~$36/hr) | §XIII.B `NATION` | DECLARED — stated input, adjustable | A re-anchoring decision: booking imposed time at the higher anchor slightly raises the time channel's dollar figure — the hours (15.9B) are the load-bearing quantity, the wage is the price tag on it. Change the constant and the time channels re-solve; the case stands on the hours either way |

## 2. The doctrine layer — stated, never derived

The engine does not prove any of these; they stand or fall on
argument. The charter marks each one, and the obligation on the whole
documentation set is that a stated doctrine is never cited where a
derived figure is expected.

| The doctrine | Where | Status | What would count as evidence |
|---|---|---|---|
| Party is a behavior, not a choice | §VIB | STATED | A definitional commitment — the count keeps no registry, so identity resolves to conduct by construction. Not empirical; the "evidence" is the machinery working without the file |
| All must behave — the arithmetic assumes conduct | §VIB | STATED | The payoff quadrant is argued, not computed — no conduct-sensitivity curve exists in the engine (see §3); what would firm it is the sensitivity table |
| Compulsion games/digital goods negate progress | §VIB, §VA | STATED | The mechanic taxonomy is asserted; the engine books engineered hours, not the "counterfeit progress" claim — that second half is doctrine |
| Success = needs met + surplus, not money | §VIB, §VIC, guide §4.1 | STATED | A definition defended against the capitalist one — the indices measure it that way, but the *choice* to measure it that way is stated |
| The moving vote as repair doctrine | §VIB, guide §4 | STATED | One completed field cycle — a state measured broken, repaired, and re-measured green |
| Disarmed, not banned (stock/money/crypto/job) | §VIC | STATED | The channel-closings are designed and priced; that closing a channel suffices — that the instrument left free stays free — is asserted |
| Transition, not overthrow — the greater good | §VIB, guide §4.2/§6 | STATED | The legal instruments (residency, suffrage, association) are real and enumerated; the moral framing is argued |
| The eight mannerisms | §VIB, guide §4.1 | STATED | The etiquette of the republic — written down as instructions, each mapped to a mechanism that assumes it; not derived |
| The prosperity sentence — service to the prosperity state when the eye is too much | §IIIE | STATED | The ceiling is derived (parity, 0.09); the redirection — work instead of a cage where restraint isn't required — is doctrine, and its parameters are open (see §3) |
| The prosperity destination — places to stay, offered | §IV | STATED | The shelter line's price is inside the basket's $897B gross; the destination doctrine (offered, with benefits, never sentenced) and the two-doors separation are stated, not derived — parameters in §3 |
| The two-doors rule — destination never fused with sentence | §IV, §IIIE | STATED | The poorhouse channel stated as closed: different registries, funding lines, thresholds; the bed never priced in service hours — a design rule, argued not computed |
| The service credit — voluntary service banked, redeemable in hardship | §IV | STATED | The earned door: conduct made a claim. Bounds stated by rule — wallet not score, non-transferable, margin not floor, never substitutes for owed service; denomination, catalog, and caps are open (see §3) |
| The military ethic — force bounded to stopping intended worse | `Militarycodeofethics.md`, §IIIG | STATED | The doctrine file states the whole layer: the good/bad/evil axiom and Δorder calculus, heaven/hell as organized-vs-decayed order, the rebuild-debt rule and self-defeat proof, forced help (sustain/build/join tiers — incl. the unionship offer, offered-never-imposed, counted by the region's own tally), the provision-first precedence (unless wared upon), the negation-only lethal gate at parity with its inequality and reviewable filing, first-world behavior as strength-as-rate. The empire-bound figures it cites ($27B waste + $20B blowback deterred) are derived; the ethic itself is stated |
| Equity as the control variable — the stake as capitalism's own check | §IIID | STATED | The stake's percentages, dividends, and dilution drag are derived; the framing — that equity ownership is the check the market system already answers — is doctrine, and "enough" (15%/30%) is a stated bound, not an optimum |
| The cheap republic — governing is cheap, extraction is the expensive part | §IIID, §VII | STATED | $102.8B/yr machinery cost is derived; the reading — that the current order's trillions are the drag's circulation rather than the cost of governing — is the doctrine's interpretation of its own books |
| "A weapon needs an instrument and a target that cannot refuse" | §VIC | STATED | Aphorism — the design's closing line, not a theorem |
| The optimality claim — "the best choice for humanity" | OVERVIEW "Why this is the optimal choice", README | STATED | Bounded on purpose: better than every *measured* alternative on the measured indices (compare/China/downfalls are derived) — never claimed as proven-in-field, perfect, or incorrigible. The claim's strength is that it names its own bound |

## 3. Unmodeled — things the engine does not compute

The largest honest category: places where the documentation is
careful to say "no number exists." Each of these is a candidate for
the engine's next derivation — or a permanent declaration that some
things stay unpriced.

| The item | Where discussed | Status | What would close it |
|---|---|---|---|
| **Political will** — the entire adoption path's price | guide §8 | UNMODELED (stated as unpriced) | Nothing prices it — that is the honest state. The moving vote is the conduct answer and the federal bridge the structural one; the register keeps the open line because a "plan" that pretends willpower is free is the old order's pitch |
| **The destination's parameters** — capacity, benefit levels, operating cost of the prosperity state's offered door | §IV | UNMODELED | The shelter line's price is inside the basket gross, but beds, benefits, staffing, and the uptake curve are unpriced — the county destination pilot (guide §4.9) is the first measurement path; the offered-door separation rule is the testable claim |
| **The service credit's parameters** — denomination (verified hours vs. clearing-wage units), redemption catalog, accrual cap, redemption mechanics at the earned door | §IV | UNMODELED | A session's decision plus a ledger table; the credit's behavioral effect (does a banked claim raise voluntary service?) is a conduct-curve item the sensitivity spec could jitter |
| **Forced-help logistics** — airlift capacity, seed/materiel stock, defended-perimeter cost of the military ethic's delivery tactic | `Militarycodeofethics.md` | UNMODELED | No engine line prices compelled provision — the empire-bound side is derived, the help side is a logistics estimate awaiting a real cost model |
| **The recruitment-channel effect** — how much violence survives a filled basket | `Militarycodeofethics.md` | UNMODELED | The conduct curve, abroad: the doctrine's premise (violence as unmet needs first) is argued, not computed — the field measurement is any defended-delivery mission's published tonnage vs. incident rate |
| **Conduct sensitivity** — how the $1.86T recovery degrades at 90/70/50% citizen adherence | §VIB ("sums of conduct") | UNMODELED | `--sensitivity` exists but sweeps *machinery levers* (wedge/time recovery, enforcement, margin cap — the wedge dominates). The buildable extension: jitter the conduct-encoded inputs — siphon-hours fraction, filing honesty, Life Vote participation, sortition service rate — and report recovery vs. adherence. Buildable today — the cleanest engineering item in this register |
| **The federal bridge timeline** — how many state repairs assemble a working Senate bloc | §VIB compound return + guide §3 | UNMODELED | Illustrative arithmetic now written (§VIB 'bridge arithmetic' + this register's note): ~25–26 states for a Senate bloc; the schedule is a multiple of wholes fielded — the timeline is a conduct curve, which is why it stays UNMODELED |
| **Life Vote agenda-setting** — who writes the questions; the agenda power is the presidency of a continuous vote | §VI/§VIA | UNDECIDED | A named authority + a stated-harm rule for question-writing; currently the design prices participation, not agenda control |
| **Coercion of a continuous vote** — a daily say is a larger vote-buying surface than a biennial one | §VI partially (privacy component) | DRAFTED (App H) | The count's own property answers most of it: an unprovable vote cannot be sold — the buyer can't check the goods; residual abstention-coercion watched by the participation floor. Model still owed |
| **Emergency enforcement** — the 7-day expiry is law; what physically happens when the holder ignores it | MACHINE UNDER FIRE, move 4 | DRAFTED (App H) | The procedure written: count keeps counting, replication keeps publishing, drilled succession routes around the holder, stated-harm review voids the extension — the emergency ends in arithmetic |
| **Basket authority** — who sets the basket's items and updates them, on what cadence | §IV | UNDECIDED | A named maintainer (drawn panel?) + a stated-harm rule for additions/removals; the floor is only as honest as its item list |
| **"Plain feed" certification** — who decides a feed is plain vs. engineered | §VA | UNDECIDED | A standards office + published criteria + an appeal path |
| **Mechanic classification** — who rules a compulsion mechanic vs. play; analog edge cases (loot mechanics outside games, casino-floor mechanics in apps) | §VIB siphon | UNDECIDED | A classification body + criteria; the siphon doctrine bans mechanics, so the boundary office carries real power |
| **"Charter-critical" boundary** — which enterprises the 15% stake reaches | §IIIB/§IIID | UNDECIDED | A classification list + review cadence; the boundary is itself a capture target, so it needs the same stated-harm discipline |
| **Governance friction** — the Life Vote seat vs. the private majority on company boards | §IIID | DRAFTED (App H) | Seat bounded below operating control so friction can't deadlock; votes stated-harm positions; conflicts resolved by stated reasons, checkable record |
| **Crypto's externality** — the mining bill is named as the asset's nature but booked nowhere | §VIC, SEVEN THINGS (token) | DRAFTED (App H) | Both honest options written (energy ledger line vs. stated exclusion); the decision itself is still owed |
| **Partial-adoption hazards** — floor without ledger = cost without recovery; the sequencing risk *inside* each phase | guide §2 ordering implied; hazards unstated | CLOSED — moved to §7 | — |
| **Workforce transition** — the existing civil service under the Corps Code; incumbents vs. new officials | §IIIA (the Code exists) | DRAFTED (App H) | Code applies forward: incumbents re-oath or serve out stated terms under old accountability; the paid path recruits, no purge |
| **Secession/exit** — a state refusing the union during or after transition | nowhere | UNMODELED | A stated doctrine; the design assumes the union holds and should say so explicitly |
| **Hostile-federal action mid-transition** — federal power used against a migrating whole before the federal machinery exists | guide §6 partially (state retaliation only) | CLOSED — moved to §7 | — |
| **Serial-migration cost** — burnout, family, schooling across cycles of the moving vote | guide §4.14 (accounting written) | CLOSED — moved to §7 | — |
| **Service-sentence conversion** — how a measured harm becomes service hours (rate, cap, category) | §IIIE new | UNDECIDED | A published conversion table bounded at parity — the parameter is open, the bound is not |
| **Service supervision** — which office schedules and verifies the hours owed to the commons | §IIIE new | UNDECIDED | A named office + a verification trail on the same ledger discipline as everything else |
| **The service bench** — sentenced labor farmed for revenue is fine-farming in overalls | §IIIE new (named as the channel to watch) | UNDECIDED | The same no-feed-the-collector rule applied to service: hours may not fund whoever assigns them |
| **Communications** — how the whole explains itself publicly; the cultism reading in the wild | guide §4.12 (written) | CLOSED — moved to §7 | — |

## 4. Undecided edges — the charter's own seams

**The authority pattern — how a seam gets decided.** The charter is
deliberately quiet on *who*, but never on *how*: every authority
named to fill a seam must satisfy the same five-part discipline the
rest of the machinery runs — **(a) named** in law, not implied;
**(b) bounded by the stated-harm rule** (its rules state what they
stop); **(c) replicable** (its computations re-derived under an
independent budget); **(d) sunset or reviewable** on a schedule;
**(e) unable to profit from its own decisions** — the
no-feed-the-collector rule applied to every office, which is why
the service bench is a named hazard, not an afterthought. The seams
below await bodies built to this pattern; deciding *who* before
deciding the pattern is how seams become channels. **Draft proposals
for every seam now live in `setupguide.md` Appendix H — proposals,
not rulings; the session that will live under them still owes the
decision.**

Places where the charter is deliberately quiet. Each is small in the
text and large in consequence — the seams are where a later capture
attaches, which is why they are registered rather than forgotten.

| The seam | Where | Status | The decision owed |
|---|---|---|---|
| Panel vs. chamber final authority — when a drawn panel's computation and a chamber's vote disagree | §III, §VI, ONE LAW | UNDECIDED | Which decides, and who reviews the decider — the current docs trace both halves without ruling the tie |
| Charter amendment mechanics — how this design changes itself | nowhere | UNWRITTEN | A stated process with the same stated-harm discipline; every other republic carries one, and silence here is the widest single seam |
| Office terms — laws sunset; do offices? | §III | UNDECIDED | Term doctrine for the new branches — rotation, sortition refresh, or stated-terms; undecided |
| Branch dispute resolution — the four branches disagreeing | §III | UNDECIDED | A named court-of-last-instance for the machinery itself |
| Territories, DC, tribal nations — the union's non-state members | nowhere | UNWRITTEN | Whether the machinery — and the moving vote — extends there; the fifty-countries doctrine currently has no answer for the members who are not countries |
| Municipal/county entry — counts and books live at county level | guide §4.9 (written) | CLOSED — moved to §7 | — |
| The service sentence's administration — which body owns the calendar of owed work | §IIIE new | UNDECIDED | Named in §3 as open; the seam is the administrative owner |

## 5. Implementation gaps — what the guide does not yet cover

**Empty — all entries closed.** The guide now covers the peace terms
(§4.8), county entry (§4.9), congressional coordination (§4.10), the
mover's fund (§4.11), communications discipline (§4.12), the terminal
checklist (§4.13), and the litigation playbook (Appendix G). See §7.

## 6. Documentation gaps — the set itself

| The item | Status | What would close it |
|---|---|---|
| `GAPS.md` — this register | exists | Itself — and the discipline to keep it current |
| `REFERENCE.md` staleness — regenerated from the engine; drifts when the .py changes | DECLARED | Regenerate on engine change: `--export-docs REFERENCE.md`; the selftest already checks that headline numbers match the live solve |

## 7. Closed since the register opened — the proof the register works

| The item | How it closed |
|---|---|
| The federal bridge — how state repairs reach Congress | Documented: §VIB "the compound return" + guide §3 — each repaired state seats its delegation on a verifiable count; the Senate is a state-by-state instrument, so the federal majority is assembled one small country at a time. Timeline still UNMODELED (§3) |
| The transition/overthrow distinction | Documented: §VIB "what it is not" + guide §4.2/§6 + proofs row — transition joins the count; overthrow removes it |
| The bloc-size question | Documented: §VIB "the arithmetic of the whole" + guide §4.2 table — aim at the margin, not the state; tens of thousands, illustratively |
| Justice revision — service when the eye is too much | Documented: §IIIE "the prosperity sentence" — the redirection stated, the parity ceiling derived; its parameters registered open above |
| Opposition peace terms — what the broken state's people are offered | Written: guide §4.8 — the terms are architectural, not negotiated: no file, no retroactive law, bounded reprisal, the floor covers the defeated too, service where the eye is too much. A transition arrives with a checklist, not a purge |
| County-scale entry — the cheapest real machinery | Written: guide §4.9 — the county is the verifiable stack's home address; margins of hundreds, not tens of thousands; the pilot that converts the first UNPROVEN into the first measurement |
| Congressional coordination — the delegation's discipline | Written: guide §4.10 — the whole at Congress scale: the checklist travels, stated reasons published, no whip no file, the only recall is the next verifiable count |
| The mover's fund — the move's own cost | Written: guide §4.11 — voluntary, published to the dollar, disbursed by stated need, bounded small so it cannot become a treasury with a boss |
| Communications discipline — how the whole is seen | Written: guide §4.12 — the checklist is the spokesperson; measurements out, never identity; no symbols, no colors, no anthem, no leader |
| Terminal checklist — when the whole dissolves | Written: guide §4.13 — the union reads green; the whole sunsets by published rule and re-forms only if a measurement fails — the alarm is the checklist itself |
| Litigation playbook — hostile-state challenges | Written: guide Appendix G — domicile doctrine, *Dunn v. Blumstein*, equal-protection answers, the stated-harm trap, counsel funded inside the mover's fund discipline |
| Chart captions | Written: `charts/README.md` — one line per figure + regeneration note |
| The migration's route — "then they do it again" ordered | Written: guide §4.15 — margin ÷ bloc, worst-brokenness reachable, adjacency; re-computed each cycle from published numbers so the route can't be gamed |
| The organization's founding document | Written: `setupguide.md` Appendix I — the whole's own six-gate form: stated purpose, the checklist as platform, membership-without-registry, the fund, leaderless deliberation, stated sunset |
| First pilot — documentation half | Written: `setupguide.md` Appendix J — one county, one basket item, one honest count: the act, pre-registered thresholds, the measurement calendar, the green/red reads, the publish-everything rule. The field still owes the data — that half is now the only half left |
| Busybody objection to the conduct layer | Written: §IXA counter-case #10 — mannerisms are self-directed, never other-directed; no registry exists for a neighbor to report to |
| Serial-migration cost | Accounted honestly: guide §4.14 — six years priced in the household's ledger, what makes it payable, and the doctrine's own bound (the schedule takes turns; it doesn't keep permanent movers) |
| Undecided seams have no proposals | Drafted: `setupguide.md` Appendix H — every seam given a proposal on the authority pattern, marked draft; decisions still owed to the first session |
| Pilot measurement method | Written: guide §4.9 measurement protocol — pre-registered thresholds so the first pilot is honest whatever it reads |
| Prosperity-sentence objection unaddressed | Written: §IXA counter-case #9 — forced-labor objection steelmanned and answered in the doctrine's own bounds |
| Partial-adoption hazards | Written: guide §2 "the interdependency rule" — the co-arrival table + the one-line rule: never install a funded instrument ahead of the instrument that verifies it |
| Hostile-federal action mid-transition | Written: guide §6 objection row — the honest bound stated (the shields are proposed machinery) + what protects today and the checklist reading of the escalation itself |
| Bridge timeline | Illustrative arithmetic written: §VIB "the bridge arithmetic" — ~25–26 states for a Senate bloc; timeline = multiple of wholes fielded; stays UNMODELED because the input is conduct |
| Five seams without proposals | Drafted: App H second table — emergency enforcement, workforce transition, governance friction, crypto externality, continuous-vote coercion |
| One-page brief | Written: `BRIEF.md` — the whole design on one page, in the charter's voice |
| The case for everyone — no background assumed | Written: `PLAIN.md` — the whole argument with zero jargon: what was taken, what it does, what you get back, what "best" means here, the defeat conditions, and the three-kind footing |
| Contributor guide | Written: `CONTRIBUTING.md` — layout, full run surface, counter-flag discipline, the four rules of the file, docs discipline |
| Version stamps | Written: `*Docs rev 2026-11-29*` header on every hand-maintained doc |
| Doc self-check | Closed as stated process: `CONTRIBUTING.md` fixes the discipline — every claim derived or marked stated; `GAPS.md` holds open items; the selftest keeps headline numbers honest |

---

## The honest summary

**Not missing:** the machinery (213 selftested checks), the conduct
doctrine (stated and marked), the disarmed instruments (tabulated),
the implementation path (phases → state → citizen half → field →
legal wall), the counter-case, and — now — this register.

**Genuinely open, organized by what would move it:**

- *A number that does not exist:* political will; the conduct
  sensitivity curve; the federal bridge's timeline; the service
  conversion rate. Each is a buildable engine extension — the
  register's most concrete to-do list.
- *A decision not yet made:* basket authority, agenda authority,
  plain-feed and mechanic classification, charter-critical boundary,
  amendment mechanics, office terms, the court-of-last-instance.
  Each needs a named body under stated-harm discipline — and naming
  it is itself a capture target, which is why the naming is
  deliberate, not deferred.
- *A field that hasn't been walked:* every figure is model-derived;
  zero pilot data exists. The smallest honest pilot — one county, one
  basket item at cost, one verifiable count — would convert a column
  of UNPROVEN into the first measurement. (Guide §4.9 now maps exactly
  that entry point.)
- *A writing still owed:* nothing — §5 and §6 are empty. The manual,
  the brief, the contributor guide, the captions, the stamps, and the
  register are all written. What remains open is what only field data
  or a named authority can close — which is the honest place for a
  register to end up.

The register exists so none of these are ever hidden — that is the
whole design principle, applied to the documents themselves.
