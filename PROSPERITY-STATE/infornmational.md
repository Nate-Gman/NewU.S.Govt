# infornmational.md — Fact Base for the Prosperity Service State (PSS)

> **Purpose.** Goal.md says: *"use the infornmational.md to then refine the goal as is."* This file
> is that input. It is the grounded, checkable layer underneath the vision — the numbers, statutes,
> and physical constraints the design has to survive. Every figure here is an approximate
> public-record value with its source named in text. Where a figure in the original goal is wrong by
> a large factor, that is stated plainly rather than smoothed over.
>
> **Rule adopted from the reference engines** (`Radiant.py` SECTION 9, `N.E.P.A.py` header): a model
> may not report a number it cannot derive. Anything below marked **[CONSTRAINT]** is a hard wall
> the design must route around, not a detail to be waved off. Anything marked **[CORRECTION]**
> replaces a figure in the original Goal.md draft.

---

## 1. The population being moved

| Quantity | Approx. value | Note |
|---|---|---|
| U.S. state + federal **sentenced prison** population | ~1.2 million | BJS *Prisoners* series; this is the right denominator for PSS |
| Local **jail** population | ~660,000 | Mostly pretrial / unsentenced — **not eligible**, see §2 |
| Total incarcerated (all facility types) | ~1.9 million | The origin of the "1.8M" figure in the first draft |
| Federal (BOP) share of the sentenced total | ~155,000 (~13%) | The only share the federal government directly controls |
| State share | ~1.05 million (~87%) | Requires 50 separate state decisions — see §2 |

**[CORRECTION]** The draft's 1.8M was the all-confinement number. The correct planning population is
**~1.2M sentenced**, and realistically far fewer at the start (see §9, phasing).

**Demographics that drive the model.** Roughly a third of the sentenced population is serving time
for a violent offense involving a person; a meaningful fraction is over 55 or has a disabling
condition; a large share reads below a 9th-grade level. A design that assumes 1.2M able,
willing, factory-ready workers is assuming a workforce that does not exist. The model uses a
**work-capable fraction** parameter (default ~0.72) rather than 1.0.

**Recidivism baseline.** BJS's long-running follow-up studies find roughly **68% rearrested within
3 years** and ~44% within the first year. This is the number the PSS claims to improve. It is also
the number that makes the case: even a 10-point reduction is worth tens of billions in avoided
downstream justice cost.

---

## 2. Law — what actually permits and forbids this

This is the section that most changes the design.

### 2.1 The Thirteenth Amendment **permits** penal labor
> *"Neither slavery nor involuntary servitude, **except as a punishment for crime whereof the party
> shall have been duly convicted**, shall exist within the United States…"*

The Punishment Clause is the legal foundation of the entire PSS. Compulsory labor by **duly
convicted, sentenced** persons is constitutional at the federal level. Note the two limits inside
the clause itself:

- **"duly convicted"** — pretrial detainees cannot be compelled to work. This is why the ~660,000
  jail population is out of scope. **[CONSTRAINT]**
- Several states (Colorado, Nebraska, Utah, Alabama, Tennessee, Oregon, Vermont, Nevada, and
  others in recent cycles) have **amended their own constitutions to delete the exception**. Those
  states cannot compel labor from their prisoners even where federal law would allow it.
  **[CONSTRAINT]** — and note the irony that **Nevada, the proposed host, is one of them** (2024
  ballot Question 4). The host state can supply the *land* but not necessarily a compulsion regime.

### 2.2 Interstate commerce in prison-made goods is restricted
- **18 U.S.C. § 1761** (Ashurst-Sumners, with Hawes-Cooper before it) makes it a federal crime to
  transport prison-made goods in interstate commerce, with enumerated exemptions.
- The working exemption is **PIECP** — the Prison Industries Enhancement Certification Program.
  It lets prison-made goods enter interstate commerce **only if** the program: pays the **local
  prevailing wage** for comparable work, obtains **written union consultation**, does **not
  displace civilian workers**, provides **workers' compensation**, and takes deductions only within
  statutory caps (room/board, taxes, family support, and a **victim-compensation** slice).
  **[CONSTRAINT] — this single program is the hinge of the entire PSS economy.**
- **UNICOR / Federal Prison Industries** is the other lawful channel: a mandatory-source supplier
  to federal agencies, revenue on the order of a few hundred million dollars a year, ~1–2% of BOP
  inmates employed. It is small, and it is small *for statutory reasons*, not for lack of ambition.

**What this means.** The goal's framing — *"output goes to national needs, not private prison
operators"* — is not just ethically preferable, it is the **legally easier path**. Federal
procurement (UNICOR-style mandatory source) and public-benefit distribution avoid the § 1761 wall
that private-market sales run into. But PIECP-style **prevailing wage** obligations then collide
with the token-only compensation model. See §7.

### 2.3 Compelled patriotic display is unconstitutional
The theme calls for a **super-patriotic, decorative state**. One case governs it directly:

> **West Virginia State Board of Education v. Barnette (1943)** — the state may not compel a person
> to salute the flag or recite the Pledge. *"If there is any fixed star in our constitutional
> constellation, it is that no official, high or petty, can prescribe what shall be orthodox in
> politics, nationalism, religion, or other matters of opinion, or force citizens to confess by
> word or act their faith therein."*

**[CONSTRAINT]** The state may build the flags, paint the stripes, cast the eagles, play reveille,
and make the whole zone look like the Fourth of July from horizon to horizon. **Mandated
participation** — compelled salute, compelled recitation, punishment or lost release credit for
non-participation — is compelled speech and fails. The design resolves this by splitting
patriotism into two subsystems, and the model scores them separately:

- **`ENVIRONMENTAL` (lawful, unlimited)** — the built environment itself. Architecture, color,
  monuments, murals, flag arrays, band music, parade grounds, naming. No participation required.
- **`COMPELLED` (unlawful, modeled but flagged)** — required salute/oath/recitation tied to
  privileges or release credit. `ProsperityState.py` implements this as a switch that is
  **off by default** and that trips a `LEGAL` finding in the audit when turned on.

### 2.4 Moving people between jurisdictions
Transferring state prisoners to a facility in another state runs through the **Interstate
Corrections Compact** and requires the *sending* state's agreement, prisoner-by-prisoner or by
contract. There is no federal power to conscript 1.05M state prisoners into a Nevada zone.
**[CONSTRAINT]** — PSS is realistically **opt-in by state**, which is why §9 models phased,
voluntary-state adoption rather than a single national transfer.

### 2.5 Other live legal edges
- **Eighth Amendment** — conditions, heat, medical care. A Nevada desert zone with communal
  cooling has a real heat-exposure exposure. Design must show wet-bulb management.
- **Due process** — an **indeterminate** release keyed to a "value returned" score is the sharpest
  legal risk in the whole concept. Sentences are set by courts. A productivity score cannot
  *extend* a sentence past its judicial maximum. It can only **accelerate release within it**
  (good-time / earned-time credit, which is well-established). **[CONSTRAINT]** The model
  therefore treats the value score as an **earned-time accelerator bounded by the court term**,
  never as the term itself.
- **ILO Convention 29** exempts prison labor "under the supervision and control of a public
  authority," provided the person is **not hired to or placed at the disposal of private
  parties.** The U.S. has not ratified C29, but the distinction is the same one § 1761 draws, and
  it points the same direction: keep it public.

---

## 3. Land — Nevada

| Fact | Value |
|---|---|
| Federal share of Nevada land | ~80% (BLM alone ~63%) — highest of any state |
| Nevada total area | ~110,600 sq mi |
| Proposed PSS footprint | 800–1,000 sq mi (~0.8% of the state; ~ Rhode Island + a bit) |
| Comparable | Nellis Air Force Range / NTTR ≈ 4,500+ sq mi; NNSS ≈ 1,360 sq mi |

**Precedent is good.** The federal government already administers single contiguous Nevada
withdrawals *larger* than the whole PSS. Acquisition cost genuinely is near zero for BLM land under
a federal withdrawal. **This part of the original goal holds up.**

**[CONSTRAINT]** Withdrawal of >5,000 acres requires an **Act of Congress** (FLPMA §204), plus NEPA
review, plus Section 106 cultural review, plus consultation with affected Tribes. Call it a 5–10
year front-end on the land alone, before a foundation is poured.

---

## 4. Water — the real binding constraint

This is the constraint the original draft did not price.

- Nevada is the **driest state**: ~9–10 in/yr average precipitation; Great Basin valleys often less.
- **Most Nevada hydrographic basins are already fully or over-appropriated.** New large groundwater
  rights are generally unavailable, and pumping beyond perennial yield is what killed the Las Vegas
  rural-pipeline project. **[CONSTRAINT]**
- Demand, even at austere rates:
  - People: 1.2M × 40 gal/day (barracks-austere; U.S. residential average is ~80–100)
    ≈ 48 Mgal/day ≈ **53,800 acre-ft/yr**
  - Controlled-environment agriculture and industrial process water add substantially more.
- Nevada's entire **Colorado River allocation is 300,000 acre-ft/yr** — for the whole state,
  overwhelmingly committed to Las Vegas.

**Conclusion.** Water, not land or money, sets the ceiling on PSS population. The design must run
**closed-loop recycling at 90–95%** and still budget a makeup supply, and the model must fail the
feasibility audit when the water balance does not close. `ProsperityState.py` implements exactly
this as a hard gate.

---

## 5. Energy

**[CONSTRAINT] Power is 100% self-generated — no grid interconnect anywhere in this design.** The
model contains no other electricity source: every megawatt in the load table below is met by the
territory's own solar-plus-storage array, sized to that load and nothing else. "Near no electric
besides green/self-generated" is not an aspiration layered on top of the model — it is the only
power source `compute_energy()` and `compute_capital()` know how to price.

- Nevada solar resource is excellent: **~5.5–6.5 kWh/m²/day** GHI/DNI depending on latitude within
  the state; utility-scale PV capacity factor ~**26–30%**.
- Utility-scale PV installed cost ~**$1.00–1.30/W-dc**; 4-hour battery storage ~**$200–300/kWh**.
- Land use ~**5–8 acres per MW-ac**.
- Islanded solar (no grid to lean on for reliability) needs real oversizing — the model applies a
  **1.45×** factor on top of capacity-factor sizing, and **12 hours** of storage at average load,
  to carry the territory through cloudy stretches without an external backstop.

Load, as the model derives it (not asserted — see `--report`, section 6):

| Component | Load | Basis |
|---|---|---|
| Base / residential | **600 MW** | 0.50 kW/person at barracks density |
| Industrial | **1,686 MW** | 0.40 kWh per $ of value added (US mfg: ~1,000 TWh on ~$2.5T VA) |
| Controlled-environment agriculture | **1,201 MW** | 1.85 kWh/$VA — lighting and HVAC, the expensive sector |
| Water treatment & conveyance | **83 MW** | 3.5 kWh/m³ advanced recycle + lift |
| **TOTAL AVERAGE DRAW** | **3,570 MW** | **31.3 TWh/yr** |

At a 28% capacity factor with a 1.45× islanding oversize, that is **18.5 GW-dc of PV** and
**43 GWh of storage**: **~$21B for the array, ~$9.5B for storage, $30.7B for the energy island** —
close to the entire one-time capex figure in the original draft, for the power plant alone.

**Land is the tighter constraint here than money.** 18.5 GW-dc at 6 acres/MW-ac needs **144 sq mi**
against **170 sq mi** zoned. That 26 sq mi of slack is the real ceiling on output: push value added
25% above the design point and the array no longer fits. The territory's own zoning caps what it
can produce.

---

## 6. Productivity — what the labor is actually worth

The original draft claimed **$120–160B/yr gross**. Here is the honest derivation.

```
labor hours = 1.2M × work-capable 0.72 × 35 hr/wk × 48 wk = ~1.45 billion hours/yr
```

Value added per labor hour is the whole question:

| Comparison | Value added / labor hour | Why it does not transfer |
|---|---|---|
| U.S. manufacturing average | ~$110–130 | Rests on ~$2–3 trillion of installed capital and a selected, trained workforce |
| Labor-intensive assembly, modest automation | **$25–45** | This is the realistic PSS band |
| Current U.S. prison industries (UNICOR et al.) | ~$5–15 | Undercapitalized, small-batch, low-throughput |

The model runs the sector base rates through a saturating automation uplift (1.28× at the
$110k/worker design point) and a hard-capped learning curve, and lands at an **effective $34.83 per
labor hour → $50.6B/yr gross value added.** The Monte Carlo band is **$34.3B (p5) to $65.1B (p95)**.
There is no configuration in the model that reaches $120B.

**[CORRECTION]** $120–160B/yr is **roughly 2–3× too high** as stated, because it implicitly assumed
free-market manufacturing productivity on a $35–45B capital base. Productivity of that kind is
*bought* with capital. You cannot have benchmark output per worker and a bargain-basement build.
The model enforces this structurally: the uplift curve is a function of equipment dollars per
worker, so claiming the output forces you to buy the capital, and the audit raises `CAP-FREE-LUNCH`
if anything tries to get the uplift for nothing.

**[CORRECTION] Capital cost.** The draft's **$35–45B** one-time is low by roughly **6×**. Derived
from unit costs rather than asserted. Housing is priced **minimal**, not merely austere — communal,
shared bath, no private utilities, $21,000/person rather than a $30,000 austere-but-conventional
baseline — because that is what a fully self-generated power and water budget (§5, §4) can actually
carry, not a cost-cutting theatric:

| Item | Basis | Derived |
|---|---|---|
| Housing (minimal, communal) | $21k/person × 1.2M | **$25.2B** |
| Production floorspace | 300 sq ft/worker × $180/sq ft (233M sq ft) | **$42.0B** |
| **Production equipment** | $110k × 777,600 production workers | **$85.5B** |
| Energy island (100% self-generated) | 18.5 GW-dc @ $1.15/W + 43 GWh @ $220/kWh | **$30.7B** |
| Water works | closed-loop treatment, storage, conveyance | **$12.0B** |
| Infrastructure | roads, rail spur, perimeter, comms, medical, command | **$25.0B** |
| **TOTAL** | | **$220.4B** |

Amortized over 25 years at 4% (capital recovery factor 0.064012): **$14.1B/yr.**

The gap between the draft and this is almost entirely **equipment** and the **energy island** — the
two things that actually buy the output the draft was claiming.

**[CORRECTION] Facility count.** "40–50 production facilities" for 1.1M workers implies ~25,000
workers per building. The largest factories on Earth run ~10–20k. Sizing from floorspace instead of
accepting a stated count gives **383 production halls** at 500k sq ft each — and **2,400 structures
in total**, against the draft's 450–550.

---

## 7. Compensation — PSC (the in-territory cryptocurrency) vs. PIECP

The design calls for an in-territory cryptocurrency (biometric wallets, in-state issuance only,
paid as basic income, **no balance kept at release**, and a one-way institutional export channel to
U.S. buyers only). That is a clean, buildable spec — but only if it is kept structurally separate
from the mechanism that actually reduces recidivism. Two things collide if it isn't:

1. **PIECP requires prevailing wage** for anything entering interstate commerce. A wallet that
   cannot leave the zone is not a prevailing wage. **[CONSTRAINT]** This forces the channel split
   the model already implements: **public-channel output** (federal procurement, disaster stock,
   public works materials) can run on PSC; **market-channel output** must run on PIECP wage rules,
   settled in USD. A currency denominated purely in residency benefit — not wages for labor — is
   also the design's cleanest argument for staying *outside* PIECP's wage machinery in the first
   place (see §2.2): compensation-in-kind for residency is not the same legal object as a wage.
2. **"No keep on release" removes the savings that reduce recidivism** — unless a *separate*
   mechanism supplies it. The strongest single predictor of successful reentry after housing is
   **money at the gate**, and a currency that is, by specification, forfeited cannot also be that
   money. The two claims are not in tension as long as they are never the same ledger entry.

**Design fix carried into Goal.md: two currencies, not one.**
- **PSC (PSS-CREDIT)** — biometric, in-state wallet only, no external address, **not convertible
  outside the territory**, forfeited (not cashed out) at release. Basic income (flat, monthly, to
  every resident, working or not) plus a productivity bonus on top. Funds a life inside the
  boundary. This *is* the crypto system as specified — issued as basic income, exported only at the
  institutional level, never kept by an individual at the gate.
- **RESTITUTION LEDGER (USD)** — non-spendable, permanent, the actual recidivism lever. Every hour
  worked posts value here, split three ways: **victim restitution → cost-of-confinement offset → a
  USD release account paid out at the gate.** This is what makes "repay the damage" literally true,
  and it is the part that survives the "no keep on release" rule intact, because it was never PSC
  to begin with.

At the model's design point: PSC issuance runs **$4.9B/yr** territory-wide (**$3.7B** basic income +
**$1.2B** bonus), and a full term forfeits about **$18,800** per person in PSC — set aside, not
counted as a loss, because it was never portable. The USD release account pays **$17,000** per
person at the gate, which is the number that actually does the recidivism work.

---

## 7A. Self-governance — the operational science of "their own governors"

The request is for the territory to have its own elected governors, manage itself, "work like a
real state," while remaining under National Guard oversight. Taken at face value this is a
category error: no legislature elected by a population serving a court obligation can vote to
repeal the obligation that put its own electorate there, and no resident official can be handed
power over another resident's earned-time score without recreating the exact "operator decides"
failure that Pillar 1 (LII) exists to prevent. So the literal ask is engineered down to the shape
that is actually buildable and constitutionally sound:

**[CONSTRAINT] The federal-enclave municipality model.** The same relationship an incorporated town
has with the Army post it sits inside — civil self-government for daily life, federal control of
the perimeter and every coercive lever. This is not a novel legal theory; it is the ordinary
pattern for a federal reservation with civilian-style governance inside it, applied to a population
that did not choose to be there, which is exactly why the coercive levers stay federal.

**What residents actually run:** the 50 star districts double as 50 electoral wards, each electing
a Governor; the 50 Governors, seated together, are the Territorial Assembly. They run district
administration, municipal services, the library/maker halls, internal civil dispute resolution,
work-crew scheduling within an assigned sector, and an Ombuds office with standing to file the
published EXIT appeals Pillar 3 requires. Cost: **$40.8M/yr — $34/resident** — genuinely cheap
civics, priced separately from Guard oversight.

**What has to stay federal, and why:** perimeter security, admission, and transfer (National
Guard); earned-time scoring and the release calendar (an independent federal review board, **never**
an elected Governor — see the LII collision above); the PSC monetary base and the USD restitution
ledger (a federal treasury function); sentencing and the *Barnette* speech line (Congress and the
courts). Guard ratio in this design: **~1:38**, versus ~1:5 in traditional confinement — day-to-day
order is a municipal police function, resident-staffed, because free roam plus geography plus
incentive alignment removes most of what guarding is otherwise for.

---

## 7B. Compliance — "work is required, or sent back to real prison"

Modeled as an actual transfer pathway with a real population and cost line, not a policy sentence.
Two things had to be engineered to make this defensible rather than punitive:

1. **The line between underperformance and non-compliance.** People vary, jobs vary, training takes
   time — `EARNED_TIME.weights` already scores work performance on a curve. Treating a missed
   quota as grounds for transfer would collapse the design into exactly the "if they're assholes
   they may stay there" instinct the original goal draft raised and then explicitly walked back
   from (see §10 below). So non-compliance is narrowly defined: **refusal** to work, a violence or
   credible-threat finding, repeated safety violations, or smuggling that defeats the PSC closed
   loop. Falling short of a quota, disability, and declining *voluntary* off-shift programming are
   explicitly **not** grounds.
2. **Who decides.** A district Governor cannot be the one who sends a constituent back — that is
   the same self-governance collision as release scoring (§7A). The determination sits with the
   same independent federal review board that handles earned-time, not with resident government.

At the model's design point: **28,800 referrals/yr** (2.4% of residents), of which **15,840 (55%)**
transfer to traditional custody at baseline cost and terms; the remainder are resolved
in-territory. This costs the nation **$712.8M/yr** and removes **$667.4M/yr** of value added the
territory would otherwise have produced — both are subtracted from the national net position, not
absorbed into a rosier headline number. See §12 for how this changes the "max profit to America"
figure.

---

## 8. What the current system costs (the honest baseline)

- Total U.S. corrections spending across all levels: **~$80–90B/yr**.
- State prison spending alone: **~$45–57B/yr**; average **~$45,000 per prisoner-year**, ranging
  from ~$20k (Alabama, Arkansas) to **>$100k** (California, New York, Massachusetts).
- Current prison-industry output is on the order of **~$2B/yr** in goods and services nationally,
  much of it consumed internally.

So the comparison the PSS should be judged against is: **~$54B/yr in, ~$2B/yr out.** Any credible
PSS number beats that. It does not need inflated figures to win the argument.

---

## 9. Phasing — the number that makes it real

A single 1.2M-person transfer is not achievable legally (§2.4), hydrologically (§4), or
financially (§6). The realistic path is a ramp:

| Phase | Years | Population | What it proves |
|---|---|---|---|
| **I — Charter Camp** | 1–6 | 15,000 (BOP volunteers only) | The build, the water loop, the token/ledger, the earned-time math |
| **II — Compact** | 6–12 | 120,000 (federal + 3–6 opt-in states) | Interstate compact mechanics; first real production lines |
| **III — Districts** | 12–20 | 450,000 | Full energy island; import substitution measurable |
| **IV — National** | 20–30 | 900,000–1.2M | The design as originally stated |

The model runs any phase and defaults to the full build so both views are visible.

---

## 10. The comparison the goal raises directly

The draft closes with: *"the reality is there is not difference than a foreign suppressed nation."*

That is the correct thing to be worried about, and it deserves a direct answer rather than a
dismissal. Structurally, **five features** separate a restorative production zone from a labor camp,
and the presence or absence of each is testable — so the model tests them, as a scored index:

| Feature | Labor camp | PSS as designed |
|---|---|---|
| **Term** | Indefinite; set by the operator | Fixed by a court; work can only *shorten* it, never extend it |
| **Ledger** | Output belongs to the operator | Output posts to victim restitution + a USD release account the worker keeps |
| **Exit** | Discretionary, opaque | Published criteria, reviewable, appealable, with counsel |
| **Speech** | Compelled loyalty display | Environment is patriotic; **participation is not compelled** (§2.3) |
| **Roam** | Locked, architectural confinement | Free movement inside the boundary; geography and perimeter, not cells |

`ProsperityState.py` computes this as the **Liberty Integrity Index (LII)** and refuses to report a
"success" run when it falls below threshold — the same way `Radiant.py` refuses to report
over-unity. **The decorative state can be as loud as it likes; the five columns above are what keep
it a republic's institution rather than the thing the goal is worried about being.**

**The same discipline resolved a second instinct in the draft** — *"while they are assholes they may
stay there."* An indefinite hold on assessed attitude is indefinite detention by another name, and
it collapses the Term pillar the same way an operator-scored release would. The design keeps the
underlying concern (work is genuinely required; refusal or a serious safety/violence finding has a
real consequence — §7B) but routes it through a **fixed-term transfer to traditional custody**
determined by an independent review board, never an open-ended stay decided by anyone inside the
territory. That is the version of the instinct that survives contact with Pillar 1.

---

## 11. Figures carried into the model as defaults

These are the **inputs**. Everything in §12 is derived from them.

```
POP_SENTENCED_US        1_200_000     WORK_CAPABLE_FRAC       0.72
PSS_AREA_SQMI           900           WORK_HR_WK              35
FED_LAND_NV_FRAC        0.80          WORK_WK_YR              48
MEAN_TERM_YR            4.6           ASSESSED_DAMAGE_USD     31_000

sector base value added per labour hour (BEFORE automation and learning):
  MFG 27 · CEA 16 · CONSTRUCTION 25 · MAINT 11 · FORGE 36
  shares  0.52 / 0.18 / 0.12 / 0.10 / 0.08
AUTOMATION_UPLIFT       1.00 at $0/worker → 1.28 at $110k → 1.55 asymptote
LEARNING_CURVE          capped at 1.12 (continuous intake re-teaches the line)

HOUSING_PER_CAP         21_000  <- minimal, communal   EQUIPMENT_PER_WORKER    110_000
PROD_SQFT_PER_WORKER    300           PROD_COST_PER_SQFT      180
AMORT_YEARS             25            DISCOUNT_RATE           0.04
OPEX_PER_CAP_USD        14_500        OVERSIGHT_RATIO         1:38
DECOR_PER_CAP_USD       180           FORGE_PER_CAP_USD       95
GOVERNANCE_COST_PER_CAP 34            <- elections, Assembly, Ombuds

SOLAR_CF                0.28          SOLAR_OVERSIZE          1.45
WATER_GPD_PER_CAP       40            WATER_RECYCLE_FRAC      0.93
WATER_RIGHTS_AF_YR      15_000        STORAGE_HOURS           12
POWER_SOURCE            100% self-generated -- no grid interconnect

PSC_BASIC_INCOME_MO     260           PSC_BONUS_MAX_MO         180
PSC_CONVERTIBLE_OUTSIDE False         PSC_FORFEITED_AT_RELEASE True
SPLIT_VICTIM 0.45 · SPLIT_CONFINEMENT 0.40 · SPLIT_RELEASE 0.15  (USD, portable)
LEDGER_CREDIT_RATE      0.42          EARNED_TIME_CAP         0.45

ASSEMBLY_SEATS          50 (1 per district)   GOVERNOR_TERM   18 mo / 3-term limit
COMPLIANCE_REFERRAL_FRAC 0.024         COMPLIANCE_TRANSFER_FRAC 0.55

BASELINE_COST_PER_CAP   45_000        BASELINE_RECIDIVISM     0.68
LII_MIN_PASS            0.75          COMPELLED_SPEECH        False
EARNED_TIME_CAN_EXTEND_TERM           False   <-- asserted in the audit
RELEASE_SCORING_STAYS_FEDERAL         True    <-- asserted in the audit
```

---

## 12. What the model derives from them

Run `python ProsperityState.py --report` (add `--governance` for the self-governance/PSC/compliance
detail). Reproduced here so the two documents can be checked against each other:

| Derived | Value |
|---|---|
| Labour hours | **1.452 billion/yr** |
| Effective value added | **$34.83 / labour-hour** |
| Gross value added | **$50.6B/yr** (Monte Carlo p5 $34.3B · p95 $65.1B) |
| One-time capital | **$220.4B** → **$14.1B/yr** amortized (housing now $25.2B, minimal) |
| Operating | **$21.5B/yr** ($17,880/participant) |
| Governance (civic) | **$40.8M/yr** ($34/participant) |
| Compliance transfers | **15,840/yr** → **$712.8M/yr** to the nation's tab (baseline terms) |
| **Total cost** | **$36.3B/yr** ($30,300/participant-yr, vs $45,000 today) |
| Downstream justice savings | **$10.2B/yr** |
| **Net to the nation** | **$24.5B/yr** |
| **Swing vs. the current system (actual)** | **$76.5B/yr · $1.91T over 25 years** |
| **Max profit to America (ceiling, zero compliance loss)** | **$77.8B/yr · $1.95T over 25 years** |
| PSC issued | **$4.9B/yr** ($3.7B basic income + $1.2B bonus); **$18,800** forfeited/person/term |
| USD release account at the gate | **$17,000** (vs $40 today) — the currency that actually leaves |
| Energy | 3,570 MW avg · 18.5 GW-dc PV · 43 GWh · 144 of 170 sq mi zoned · **100% self-generated** |
| Water | 168,400 AF gross · 11,788 AF makeup · 3,212 AF headroom · **closes** |
| Food | 4.67 Mt/yr CEA output · 4.37 Mt exported · 11% calorie self-sufficiency · staples imported |
| Structures | 2,400 (1,446 residential · 383 production · 111 agri · 460 support) |
| Flags | 30,000 · 50 districts (= 50 Assembly seats) · 13 arterials · one 400-ft Spire |
| Civic Morale Index | 0.950 → ×1.090 on output · violence 11.5/1k/yr vs ~28 baseline |
| Mean served | **2.85 yr** of a 4.60-yr term — **638 days earlier** |
| Victim restitution | **$31,000** own damage discharged + $19,900 to the state fund |
| 3-yr recidivism | **48.7%** vs 68.0% baseline |
| Liberty Integrity Index | **1.00** (pass ≥ 0.75, five pillars incl. ROAM) |
| Verdict | **FEASIBLE WITH WARNINGS** — one WARN: CEA export displacement |

Every one of those is reproducible from the inputs above, and `--selftest` checks all 70
derivations (up from 53 — 17 new checks cover self-governance, PSC, and compliance). The audit's
job is to tell you which inputs do not survive contact — try `--recycle 0.90` (water fails),
`--compel` (the run is void), or `--sensitivity`.
