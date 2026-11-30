# Goal.md — The Prosperity Service State (PSS)

### *A Free-Roam Restorative Production Territory · The Ultra-American Decorative State*

> **Refined from the original draft using `infornmational.md`.** Where the fact base contradicted a
> figure in the first draft, the fact base won and the change is marked **[REVISED]**. Where the
> first draft was right, it is kept and the supporting fact is named. The vision is unchanged; the
> arithmetic and the law are now load-bearing.
>
> The executable model of everything below is `ProsperityState.py`. Every number in this charter is
> either derived by that model or is a stated input to it. Nothing here is asserted that the model
> cannot reproduce.

---

## I. THE CORE IDEA

Dedicate a large contiguous tract of federal land in a single state as a self-contained
**Free-Roam Prosperity Service Territory**. Sentenced people are transferred there from U.S.
prisons. Inside the boundary they are **free** — no cells, no lockdown, no cages, no counts by
bunk. They walk, work, eat, train, build, study, invent, and live in the open air of a district
they help maintain.

The single obligation is **structured productive work, 35 hours a week, for the term the court
set** — framed explicitly and literally as **repayment of the damage done**. Not as punishment
theater. Not as revenue for an operator. As a debt, on a ledger, that goes down.

When the debt is paid and the person is assessed as returned to value, they go home — **early**,
with the balance of their release account in hand, a trade in their hands, and a record of what
they built.

The whole territory is built and painted as **the loudest, proudest piece of America that
exists** — because an environment that treats people as future citizens produces different people
than one that treats them as inventory.

> **The founding sentence of the design:**
> *Structure people instead of breaking them.* The output is the second product. The first product
> is the person who walks back out.

---

## II. THE FIVE PILLARS THAT KEEP THIS A REPUBLIC'S INSTITUTION

**[REVISED]** from four pillars to five. The original draft ended on the right worry: *"there is no
difference than a foreign suppressed nation."* That worry is answered structurally, not
rhetorically. Five features separate a restorative production territory from a labor camp. Each is
testable. The model tests all five every run and scores them as the **Liberty Integrity Index
(LII)**. **A run that scores below 0.75 is not reported as a success — it is reported as a failure
with the failing pillar named.**

| | Labor camp | **PSS** |
|---|---|---|
| **1. TERM** | Indefinite; the operator decides | **Fixed by a court.** Work can only *shorten* the term, never extend it. **[REVISED]** |
| **2. LEDGER** | Output belongs to the operator | Output posts to **victim restitution → confinement offset → the worker's USD release account** |
| **3. EXIT** | Discretionary, opaque | **Published criteria, reviewable, appealable, with counsel** |
| **4. SPEECH** | Compelled loyalty display | **The environment is patriotic. Participation is not compelled.** *Barnette*, 1943. **[REVISED]** |
| **5. ROAM** | Locked, confined, architectural containment | **Free movement inside the boundary.** Containment is geography and perimeter, not cells. |

**[REVISED] — Pillar 1.** The first draft implied that the productivity score determined release.
It cannot: sentences are set by courts, and a score that could *extend* a term is a due-process
failure. The score is an **earned-time accelerator bounded by the judicial maximum** — a
well-established mechanism, applied at unprecedented scale. It can cut a term substantially. It can
never add a day.

**[REVISED] — Pillar 2.** As of §VI, the ledger is now two currencies. Only the **USD** side counts
toward this pillar — a forfeited, non-portable PSC balance is not "output belonging to the worker"
in the sense this pillar tests, and the model does not credit it as if it were.

**[REVISED] — Pillar 4.** *West Virginia State Board of Education v. Barnette* (1943) forbids
compelled salute, oath, or recitation. So the doctrine splits patriotism in two, and only one half
is legal:

- **`ENVIRONMENTAL` — lawful, unlimited, and the whole aesthetic of this project.** Build it.
  Flags to the horizon. Paint everything. This is the theme, and it is entirely permitted.
- **`COMPELLED` — unlawful.** Required salute, required oath, privileges or release credit tied to
  participation. The model implements this as a switch, **off by default**, that trips a `LEGAL`
  violation and drops the LII the moment it is turned on.

**You can build the most patriotic place in America. You cannot make anyone salute it.** That
limit is not a compromise of the theme — it is the content of the theme.

**Pillar 5 is where self-governance (§VII) earns its keep.** A resident Assembly running civil life
does not, by itself, touch any of the five — but the moment a district Governor is handed power
over a neighbor's earned-time score, Pillar 1 collapses into "the operator decides" and the LII
caps at 0.50 regardless of the other four. §VII is written the way it is specifically so that
never happens.

---

## III. THE ULTRA-AMERICAN DECORATIVE STATE

The territory is not austere. Austerity is what the current system already does, and it produces
what it produces. The PSS is instead built as **civic maximalism** — the environment itself is the
rehabilitation instrument.

### The Decorative Ordinance

| Element | Standard |
|---|---|
| **Palette** | Old Glory Red `#B22234`, White `#FFFFFF`, Old Glory Blue `#3C3B6E`. Every structure. No exceptions, no grey. |
| **Colonnade Standard** | Every production hall fronted with a white colonnade and pediment. Federal-revival, in prefab. The factory looks like a courthouse. |
| **Flag Array** | 1 full-size flag per 40 residents, minimum. ~30,000 flags across the territory. Sunrise raise, sunset retire, floodlit if flown at night — full Flag Code compliance. |
| **The Grand Union Spire** | A 400-ft central monument at the district crossroads. Visible from every zone. The thing you orient by. |
| **Star Grid** | Residential districts laid out as a 50-star grid — 50 named districts, one per state, each with its own colors, seal, band, and standing rivalry. |
| **Stripe Roads** | 13 primary arterials, red-and-white paved, named for the original colonies. |
| **Eagle Standard** | A cast eagle at every hall entrance, every gate, every crossroads. ~2,000 castings — **produced inside the territory, by participants.** |
| **Muralization** | Every blank exterior wall carries a mural. Painted by participants. Subject matter chosen by the district, not assigned. |
| **The Cadence** | Reveille at 0530, Colors at 0600, Retreat at sunset, Taps at 2200. Live band where a district can field one. **Attendance voluntary. Always.** |
| **Naming** | No numbers on anything a person lives in. Districts, halls, and lines carry names. A person's address is a place, not an ID. |

### Why decoration is a line item and not a garnish

Environmental design is one of the few correctional interventions with real evidentiary support —
normative, non-institutional environments correlate with lower violence and better staff retention
in the Scandinavian and Halden-model literature. The model therefore treats decoration as a
**funded subsystem with a measured return**: it costs **~$180/participant/year**, and it feeds a
**Civic Morale Index** that drives violence rate, work throughput, program completion, and
ultimately recidivism.

**The model does not assume this works.** `--sensitivity` runs the morale coupling to zero, and the
program still clears its economics. Decoration is defensible on the numbers *and* it is not
load-bearing. That is the right place for it to sit.

---

## IV. LOCATION, SCALE, AND LAYOUT

**Nevada remains correct** — ~80% federally owned, the highest of any state; BLM withdrawal keeps
land acquisition near zero; excellent solar; low population density; existing rail and I-80/I-15
corridors. The federal government already administers single contiguous Nevada withdrawals larger
than the entire PSS (NTTR ≈ 4,500 sq mi; NNSS ≈ 1,360 sq mi). **This part of the first draft holds
up completely.**

**Territory: 650 sq mi** (~0.6% of Nevada; a little larger than Singapore).

**The territory is laid out as the flag itself.** The residential zone is the **canton** — Old Glory
Blue, carrying fifty white star districts in the true 6-5-6-5-6-5-6-5-6 field, one per state. The
**thirteen stripe arterials** run red and white across the full thirty-mile width. From the air the
Prosperity Service State *is* an American flag, thirty miles on a side, and every part of that
pattern is a functioning piece of infrastructure rather than decoration laid on top.

| Zone | Area | Contents |
|---|---|---|
| Residential / civic (the canton) | 170 sq mi | 50 star-grid districts, halls, greens, parade grounds, libraries, maker halls |
| Production | 380 sq mi | Manufacturing halls, agri-complexes, processing, the Forge |
| Energy island | 170 sq mi | **18.5 GW-dc PV + 43 GWh storage — [REVISED]**, sized by the model; needs 144 of the 170 sq mi zoned |
| Water works | 25 sq mi | Closed-loop treatment, recycling, storage, conveyance |
| Buffer / perimeter / logistics | 155 sq mi | Roads, rail spur, Guard posts, the buffer that makes free roam workable |

> **[REVISED] — a ceiling nobody wrote down.** The model found this one on its own: raising output
> 25% above the design point **fails the audit**, because more output means more electricity means
> more panels, and the energy island runs out of zoned land (174 sq mi needed against 170 available)
> before the economics run out of room. **The territory's own land allocation is a hard ceiling on
> its output.** Either the zone grows, the sector mix shifts toward low-power work, or the output
> stops. Nothing in the first draft anticipated that trade.

### Self-sufficiency doctrine — stated once, because it drives everything above

| | Doctrine |
|---|---|
| **Power** | **100% self-generated.** Solar plus storage, sized to the territory's own load — there is no grid interconnect anywhere in this design. "Near no electric besides green/self-generated" is not an aspiration here; it is the only power source the model contains. |
| **Food** | **Self-farmed** for everything a greenhouse and vertical farm can grow — fresh produce and protein, with a genuine surplus (§V). **Staple calories are imported** — grain, rice, oil — because that is what growing wheat in a greenhouse actually costs, and pretending otherwise is exactly the kind of claim this charter exists to refuse. |
| **Housing** | **Minimal, not merely austere. [REVISED]** from $30,000 to **$21,000 per participant** — communal, shared bath, no private utilities. This is not a cost-cutting theatric; it is what a fully self-generated power and water budget can actually carry at this population. |

**Buildings: 2,400 structures — [REVISED] from "450–550."** That count came from an implied 25,000
workers per factory; the largest factories on Earth run 10–20k. Sized properly from floorspace per
worker:

- **1,446** residential halls (open bunk, 830/hall, shared commons)
- **383** production halls (500k sq ft each, colonnaded)
- **111** agri-complexes (greenhouse + vertical)
- **460** support: dining, medical, shower/sanitary houses, **libraries and maker halls**,
  commissaries, education centers, Guard posts

Total building footprint: **15.6 sq mi — 1.7% of the territory.** The other 98% is open ground,
solar, and desert. That ratio is what "free roam" means in practice.

**Free roam is real.** Containment is geographic (Great Basin desert), perimeter-monitored, and
incentive-based — not architectural. Nobody is locked in a room. The buffer zone and the desert do
what walls do, without being walls.

---

## V. THE WORK — AND WHAT IT IS WORTH

### Sector mix

| Share | Sector | Output |
|---|---|---|
| **52%** | Manufacturing & assembly | Solar panels and racking, battery modules, transformers and grid hardware, e-waste and rare-earth recovery, recycled textiles, durable goods |
| **18%** | Controlled-environment agriculture | Greenhouse and vertical produce, protein. **[REVISED]** — see the food finding below; this sector turns out to work in the *opposite* direction from what the draft assumed. |
| **12%** | Construction & fabrication | The territory builds itself, then builds for the nation — modular housing, bridge components, prefab civic structures |
| **10%** | Facility maintenance & logistics | Keeping 650 sq mi running |
| **8%** | **The Forge** | **See below.** |

> **[REVISED] — the food finding, and it is not the one the draft expected.** The first draft
> claimed the territory would be "primarily self-produced" on food. It cannot be, and it is also
> something better. At 18% of the workforce, CEA produces **4.67 Mt/yr** of produce and protein.
> The territory eats **0.29 Mt** of that and **exports 4.37 Mt — about $5.5B/yr at farm gate.**
> But greens run ~250 kcal/kg and wheat runs 3,400 kcal/kg on cheap rainfed acreage nobody has to
> light, so calorie self-sufficiency is only **11%**: the territory imports **324,000 t/yr of
> staples.** It is a large net **exporter of fresh food** and a net **importer of calories**, both
> at once. That is a more interesting result than the draft's claim, and it is the true one.
>
> The model flags a second-order consequence the draft never reached: shipping 4.37 Mt of produce
> into U.S. markets is exactly the civilian-worker displacement PIECP forbids. The surplus has to
> move through public-benefit channels — school nutrition, federal feeding programs, strategic
> reserve — or the CEA share has to come down. `--optimize` chooses the latter, every time.

### The Forge — the part the original draft was right about

> *"they are able to use computers, code, create and more to attempt create value for America…
> innovations or inventions on paper or and more in library working environments in time off."*

This is elevated from an aside to a **funded sector.** Every district has a **maker hall** and a
**library hall** with terminals, offline development environments, CAD, patent-search corpora,
drafting tables, and machine-shop access.

- **On-shift:** 8% of the workforce works in the Forge full-time — process engineering, tooling,
  software, industrial design — selected on demonstrated output, open to anyone.
- **Off-shift:** open to **everyone**, unlimited, no cost. Off-shift is a person's own time.
- **Invention Ledger:** anything created is docketed with the participant named as inventor.
  Assignment terms are published in advance. Revenue splits **participant / victim restitution /
  territory**. **A patent that issues to a named participant is the single strongest reentry
  credential this country could hand someone.**
- Network access is offline-mirrored and audited — this is the one place the design accepts a hard
  security constraint and a real cost to run.

### What the labor is actually worth — [REVISED], the biggest correction

```
1.2M sentenced × 0.72 work-capable × 35 hr/wk × 48 wk/yr  =  1.45 billion labor hours/yr
1.45B hours × $34.83/hr effective value added             =  $50.6B/yr gross value added
```

**The first draft's $120–160B/yr was 2–3× too high.** It assumed U.S. manufacturing benchmark
productivity (~$110–130 value added per hour) — a figure that rests on two to three *trillion*
dollars of installed capital and a selected, trained workforce. **You cannot buy benchmark
productivity with a bargain capital base.** The model's Monte Carlo puts the optimistic end at
**$65B/yr (p95)** and the pessimistic end at **$34B/yr (p5)**. There is no configuration that
reaches $120B.

### And what it costs — [REVISED]

Housing is priced **minimal, not merely austere** — communal, shared bath, no private utilities —
because that is what a self-generated power and water budget can actually carry, not a cost-cutting
theatric. **[REVISED]** from $30,000/participant to **$21,000/participant**:

| | First draft | Derived by the model |
|---|---|---|
| One-time capex | $35–45B | **$220B** — housing $25B (minimal, communal) · production floorspace $42B · **equipment $86B** · energy island $31B (100% self-generated) · water works $12B · infrastructure $25B |
| Amortized (25 yr @ 4%) | ~$2.2B/yr | **$14.1B/yr** |
| Annual operating | $10–14B | **$21.5B/yr** ($17,880/participant: $17.4B base · $3.7B Guard oversight · $0.2B decorative ordinance · $0.1B the Forge) |
| Governance (elections, Assembly, Ombuds) | — | **$40.8M/yr** ($34/participant — see §VII) |
| Non-compliance transfers (baseline terms) | — | **$712.8M/yr** (15,840 people/yr — see §VII) |
| **Total annual** | — | **$36.3B/yr** |

### The comparison that actually matters

Judge it against **the system we have**, not against zero:

| | Current U.S. corrections | **PSS at full build** |
|---|---|---|
| Annual cost | **$54.0B/yr** (~$45,000/prisoner-yr) | **$36.3B/yr** all-in ($30,300/participant-yr) |
| Annual output | **$2.0B/yr** | **$50.6B/yr** gross value added |
| **Net position** | **−$52.0B/yr** | **+$24.5B/yr** (incl. $10.2B downstream justice savings) |
| Recidivism | 68% at 3 years | modeled **48.7%** |
| In a work program | 6% | 72% |
| Money at the gate (USD, portable) | $40 | **$17,000** |
| In-territory basic income | n/a | PSC 260/mo — forfeited at release, not portable |

**Net swing to the United States: $76.5B per year.** Over 25 years, **$1.91 trillion** — as real
goods, real infrastructure, real domestic supply chain, and fewer people coming back. That figure
already has the non-compliance transfer cost subtracted from it — it is the honest number, not the
best case.

**Max profit to America — the ceiling.** If zero output were ever lost to a transfer back to
traditional custody, the same design runs **$77.8B/yr, $1.95 trillion over 25 years.** The gap
between the actual number and this ceiling — **$34.5 billion over 25 years** — is the full,
itemized price of the compliance mechanism in §VII: every person the review board sends back costs
the nation their share of that gap. Reporting both numbers, rather than only the more favorable
one, is the same discipline the honesty layer applies everywhere else in this document.

In the Monte Carlo, **100% of runs beat the current system**, including every run where the
decorative state is modeled as doing nothing at all.

**That number is lower than the first draft's, and it is the stronger argument, because it
survives contact with the fact base.** The case does not need inflation. The current system spends
$54B a year to produce $2B of output and a 68% failure rate. Almost anything coherent beats it.

---

## VI. THE ECONOMY INSIDE — TWO CURRENCIES, NEVER ADDED TOGETHER

**[REVISED]** The first draft asked for an in-state cryptocurrency issued to in-state wallets, paid
as basic income, non-convertible outside the territory, with **no balance kept at release** — and
for the territory's trade with the rest of the country to run one-way, out only, to U.S. buyers.
That is a coherent design, but only if it is kept **structurally separate** from the mechanism that
actually reduces recidivism (money in a released person's pocket). Building both into a single
token would either break PIECP or quietly delete the strongest reentry lever this design has. So
there are two currencies, and the model never lets them touch:

### 1. PSC (PSS-CREDIT) — *the in-territory basic income, forfeited at release*

A closed-loop cryptocurrency, in the shape the draft asked for:

- **Wallet.** Biometric, issued in-state, with no external address — there is nowhere to send it.
  It is not mined, bought, bridged, or listed anywhere.
- **Basic income, not a wage.** Every resident draws a flat **PSC 260/month**, working or not —
  because that is what a state actually does for its residents. Productivity bonuses (up to
  **PSC 180/month**) ride on top; they do not replace it.
- **Forfeited, not cashed out, at release.** "No keep on release" is the rule exactly as given: the
  wallet and its balance both end at the gate. PSC is a residency benefit, the same legal shape as
  military BAH or company-town scrip — it was never a savings account.
- **Export-only, at the treasury level, not the wallet level.** The territory's institutional
  treasury converts PSC-denominated production value into USD **only through sale to U.S. buyers
  outside the boundary** — a one-way valve, exactly as specified. No individual wallet ever
  converts to USD; that channel does not exist.

At full build, PSC issuance runs **$4.9B/year** (**$3.7B** basic income + **$1.2B** productivity
bonus) — and every resident forfeits roughly **$18,800** of it over a full term. That number is
reported and then set aside: it is not a loss to be recovered, because it was never portable, and
counting it as one would misstate what "no keep on release" means.

### 2. THE RESTITUTION LEDGER — *USD, and the only thing that actually leaves*

Because PSC cannot travel, the recidivism-reducing gate payment has to live somewhere else, in a
currency that can. Every hour worked posts value here, split three ways:

```
   45%  →  VICTIM RESTITUTION      paid out to identified victims / state victim funds
   40%  →  CONFINEMENT OFFSET      repays the public cost of the person's own term
   15%  →  RELEASE ACCOUNT         USD. The person's own. Paid at the gate. In full.
```

The ledger is visible to the participant daily. **The debt has a number on it, and the number goes
down.** A full term of work produces a **USD** release account of about **$17,000**, and pays
**$31,000** against the participant's own assessed damage — discharging it in about **2.8 years**,
inside the mean term. Nobody walks out with a bus ticket and $40, and nobody walks out believing a
forfeited crypto balance was ever going with them.

**[REVISED] — where the surplus goes.** A full term earns a victim slice of roughly **$50,900**,
more than the **$31,000** mean assessed damage. The participant's own assessed damage is paid
first, and the **$19,900 surplus is directed to the state victim-compensation fund** — the same
destination PIECP deductions already use. The model raises an audit finding whenever this
over-collection occurs, so the design has to say where the money goes rather than let the label
carry it.

---

## VII. SELF-GOVERNANCE AND OVERSIGHT

**[REVISED]** The draft asks for the territory to "have their own governors representing
themselves… manage themselves and work like a real state while overseer by National Guard." Taken
literally, "a real state" is a category error — nobody elected into a legislature can vote to
repeal the court obligation that put its own electorate there, and nobody in it can be handed power
over a neighbor's earned-time score without recreating exactly the "operator decides" failure
Pillar 1 forecloses. So the design engineers this down to the shape that actually works: a
**federal-enclave municipality** — the same relationship an incorporated town has with an Army post
it sits inside. Residents genuinely govern their own daily lives. The perimeter and the coercive
levers stay federal, because the population did not choose to be there.

### What residents run

The 50 star districts double as 50 electoral wards. Each elects a **Governor**; the 50 Governors,
seated together, are the **Territorial Assembly**, electing their own Speaker. Residents run:
district administration, dining/sanitation/recreation, the library and maker halls, internal civil
dispute resolution, work-crew scheduling inside an assigned sector, mural and cadence programming,
and an **Ombuds office** with standing to file the Pillar-3 EXIT appeals. Civic cost: **$40.8M/yr**
— **$34 per resident** — genuinely cheap self-rule.

### What stays federal, and why

Perimeter security, admission, and transfer stay with the **National Guard**. Earned-time scoring
and the release calendar stay with an **independent federal review board** — never an elected
Governor, because a resident grading a neighbor's way out the door is the exact failure this
design's four pillars exist to prevent. The PSC monetary base and the USD restitution ledger are a
federal treasury function. Sentencing, earned-time law, and the *Barnette* line on speech are set by
Congress and the courts, not the Assembly.

Guard ratio: **~1:38**, far leaner than the ~1:5 of traditional confinement — day-to-day order is a
**municipal** function, resident-staffed, under district government, the same as any town. The
Guard is the boundary, not the beat cop.

### Work is required, or the option is real prison

**[REVISED]** The draft is explicit: *"work is required or sent back to real prison… more so if
they do not benefit anyone or are a serious issue."* This is built as an actual pathway, not a
threat in the prose — modeled with a real population and a real cost line — and it is deliberately
narrow:

**Grounds for transfer** (an independent review-board *finding*, never a district Governor's):
refusal to work, violence or a credible threat, repeated safety violations, or smuggling that
defeats the PSC closed loop.

**Explicitly not grounds:** falling short of a production quota, disability or medical incapacity,
declining voluntary off-shift programming, or a single infraction without a safety finding — people
vary, jobs vary, training takes time, and `EARNED_TIME.weights` already scores performance on a
curve rather than a pass/fail line.

At full build: **28,800 referrals/year** (2.4% of residents), of which **15,840 (55%)** are
transferred to traditional custody at baseline cost and terms; the rest are resolved in-territory
(reassignment, program, a second review). Transfer costs the nation **$712.8M/yr** and removes
**$667.4M/yr** of value added the territory would otherwise have produced — both are subtracted
from the national position in Section XII, not hidden from it.

---

## VIII. RELEASE — "VALUE RETURNED"

Reviewed quarterly against **published, appealable** criteria:

| Weight | Factor |
|---|---|
| 30% | Restitution ledger progress against assessed damage |
| 25% | Work performance and reliability |
| 20% | Skill and credential acquisition (certified, portable, real) |
| 15% | Behavioral record |
| 10% | Community contribution — mentoring, district service, Forge output |

Reaching threshold triggers **earned-time release within the court's term.** **[REVISED]** — the
score accelerates release; it can never extend a sentence past the judicial maximum, and the model
enforces that bound in code.

Post-release: the release account, the credentials, the work record, and — for some — a patent with
their name on it.

> **On "while they are assholes they may stay there."** The draft's instinct is understandable and
> the design deliberately does not implement it. A term that stretches on assessed attitude is
> indefinite detention by another name, and it is precisely the thing that collapses Pillar 1 and
> turns the territory into what the draft itself was worried about. Behavior is 15% of the
> *acceleration* score. Bad conduct costs someone their early release. **It never costs them a day
> beyond what a court imposed.** That line is what keeps this constitutional — and it is what makes
> everything else in the design defensible.

---

## IX. PHASING — [REVISED]

A single 1.2M transfer is impossible legally, hydrologically, and financially. ~87% of the
sentenced population is in **state** custody; there is no federal power to conscript them. Transfer
runs through the Interstate Corrections Compact and is **opt-in, state by state.**

| Phase | Years | Population | What it proves |
|---|---|---|---|
| **I — Charter Camp** | 1–6 | 15,000 (BOP volunteers) | The build, the water loop, the two-account ledger, the earned-time math |
| **II — Compact** | 6–12 | 120,000 (federal + 3–6 states) | Compact mechanics; first real production lines |
| **III — Districts** | 12–20 | 450,000 | Full energy island; measurable import substitution |
| **IV — National** | 20–30 | 900,000–1.2M | The design as stated |

Add 5–10 years in front of Phase I for the FLPMA §204 congressional withdrawal, NEPA review,
Section 106 cultural review, and Tribal consultation.

---

## X. THE THREE HARD CONSTRAINTS

Named in front, because a design that hides its walls is not a design.

1. **WATER — the real ceiling.** Nevada is the driest state (~9.5 in/yr) and most basins are
   fully or over-appropriated. 1.2M people at an austere 40 gal/day is 53,804 acre-ft/yr before a
   single industrial or agricultural gallon. Nevada's *entire* Colorado River allocation is 300,000
   acre-ft/yr and is spoken for. **Water, not land or money, sets the population ceiling.**

   At 93% closed-loop the numbers are: gross demand **168,400 AF/yr**, makeup **11,788 AF/yr**
   against a **15,000 AF/yr** right — **3,212 AF/yr of headroom, and the population ceiling is
   1,526,981.** The whole design hangs on one decimal place:

   | recycle | makeup | verdict | population ceiling |
   |---|---|---|---|
   | 88% | 20,208 AF/yr | **FAILS** | 890,738 |
   | 90% | 16,840 AF/yr | **FAILS** | 1,068,886 |
   | 93% | 11,788 AF/yr | closes | 1,526,981 |
   | 95% | 8,420 AF/yr | closes | 2,137,773 |

   Drop three points of recycle efficiency and the territory cannot hold the population it was
   designed for. In the Monte Carlo, **19.7% of runs fail on water alone.** The model refuses to
   report a passing run when the loop does not close — try `--recycle 0.90`.

2. **§ 1761 and PIECP.** Prison-made goods in interstate commerce are federally restricted.
   The lawful channels are federal procurement (UNICOR-style mandatory source) and PIECP
   certification, and PIECP demands prevailing wage, union consultation, and no displacement of
   civilian labor. **The first draft's instinct — output to national needs, not private operators —
   is not just ethically better, it is the legally easier path.** Output splits into a
   **public channel** (token-compensated, federal and public-benefit distribution) and a
   **market channel** (PIECP wage rules, capped by displacement limits).

3. **NEVADA DELETED ITS OWN PUNISHMENT CLAUSE.** The Thirteenth Amendment's exception permits
   compulsory penal labor federally — but Nevada, along with Colorado, Alabama, Oregon, Vermont,
   Tennessee, Utah, and others, has amended its state constitution to remove it. **The proposed
   host state cannot compel labor from its own prisoners.** The territory must therefore operate
   under **federal** jurisdiction on withdrawn federal land, and the model flags any configuration
   that assumes otherwise.

---

## XI. THE MODEL

`ProsperityState.py` — single-file, standalone, ~4,700 lines, in the architecture of the reference
engines (`GmansRunV1.17.py`, `SE.py`, `Radiant.py`, `flysuit.py`): real derivations, a bounded
optimizer, a Monte Carlo, an interactive to-scale 3D visualization of the territory, and an
**honesty layer** that refuses to report a passing run when the water balance fails, the LII drops
below 0.75, self-governance crosses into the release calendar, PSC is configured convertible, or
compelled-speech mode is enabled. `--selftest` verifies all **70** derivations.

```
python ProsperityState.py                  # interactive to-scale 3D territory (pygame)
python ProsperityState.py --report         # full derived economic + civic report
python ProsperityState.py --feasibility    # constraint audit: water, energy, capital, law, time
python ProsperityState.py --governance     # self-governance, PSC, and the compliance pathway
python ProsperityState.py --compare        # PSS vs. the system we have + max-profit ceiling
python ProsperityState.py --decor          # the decorative ordinance, costed
python ProsperityState.py --law            # the legal wall, itemized
python ProsperityState.py --lifecycle      # one cohort, cradle to gate
python ProsperityState.py --optimize       # search the sector mix inside its real bounds
python ProsperityState.py --montecarlo     # 20,000-run uncertainty band
python ProsperityState.py --sensitivity    # which assumptions actually matter
python ProsperityState.py --phases         # all four build phases
python ProsperityState.py --selftest       # verify every derivation
python ProsperityState.py --all            # every text report, in order

python ProsperityState.py --recycle 0.90   # watch the water balance fail the run
python ProsperityState.py --compel         # watch Barnette void the run
```

**The interactive view** opens on the territory at true horizontal scale — the canton with its
fifty star districts, the thirteen stripe arterials, the colonnaded production halls, the energy
island, the water works, and the Grand Union Spire. Vertical exaggeration is stated on screen in
every view (×45 in the overview, ×6 in a district, ×2.2 in a production line, and **true scale**
in the Spire showcase), because a 400-ft tower on a thirty-mile square is otherwise a sub-pixel.
Keys `1`–`4` switch views, `L` opens the ledger (now PSC + the USD restitution ledger, kept
separate), `A` the audit, `I` the decorative ordinance, self-sufficiency doctrine, and the law,
`SPACE` toggles night — when the flags and the Spire finial floodlight.

### What the model found that the drafting did not

Five results came out of the code rather than the prose, and all five are now in this charter:

1. **The energy island's zoning is the ceiling on output** (§IV) — not labor, not capital, not
   demand.
2. **The territory is a net food EXPORTER and a net CALORIE importer, simultaneously** (§V) — and
   the export volume trips PIECP displacement.
3. **A full term over-collects against assessed damage** (§VI) — so the design has to name where
   the surplus goes instead of letting the word "restitution" carry it.
4. **PSC and the USD release account cannot be added together** (§VI) — a "no keep on release"
   currency and a portable one are different claims, and conflating them would overstate what a
   participant actually leaves with.
5. **Self-governance has exactly one hard line** (§VII) — the Assembly runs civil life, but release
   scoring stays federal, or the Governors become the "operator" the LII pillars were built to
   rule out.

---

## XII. THE CLOSING POSITION

The United States spends **$54 billion a year** to hold **1.2 million people** in conditions that
return **68% of them to custody within three years**, and extracts about **$2 billion** in output
for the trouble. That is the baseline. It is a fiscal loss, a human loss, and a security loss, all
at once.

The Prosperity Service State proposes that the same population, in the open air, under a flag,
governing its own daily life through 50 elected district Governors, powered entirely by what it
generates itself, farming its own food, paid a basic income in a currency that never leaves and a
restitution ledger that does — holding a trade and a debt that goes down, on land the nation
already owns — could instead produce **$50.6 billion a year** in things America needs to stop
importing, for **$36.3 billion** all in, and send people home **638 days earlier**, with $17,000 in
USD, a trade, $31,000 of their debt to their victims discharged, and for some, a patent with their
name on it. Anyone who refuses the terms outright, or is found by an independent board — not a
neighbor — to be a genuine danger, goes back to the system we have today. That option was never
removed; it was simply made the fallback instead of the default.

**The actual net swing to the United States is $76.5 billion a year — $1.91 trillion over 25
years — after the cost of every person the review board sends back is already subtracted.** The
ceiling, if none ever were, is $77.8 billion a year. The gap between those two numbers is the honest
price of the compliance mechanism, and it is reported rather than absorbed into a single, more
flattering figure.

**Structure people instead of breaking them.** The goods are the second product.
The citizen is the first.

---

*Refined from the original draft against `infornmational.md`. Figures marked **[REVISED]** were
corrected downward — and the case is stronger for it, because the corrected version is the one
that holds.*

NOTE as request super american themed state