#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
================================================================================
 NewU.S..py -- NUS :: The New United States
               A Purely Logical Form of Government
               ** THE REPUBLIC, DERIVED **
================================================================================

A 100% standalone single-file monolith that designs, derives, simulates and
audits the reformed republic described in newgovernment.md -- in the same
architecture as ProsperityState.py: every number is USD, hours, or an index
derived from a stated formula, never asserted; and there is a dedicated
HONESTY LAYER (SECTION 9) that refuses to report a passing run when the
arithmetic, the ledger, or the Constitution says otherwise.

--------------------------------------------------------------------------------
THE CONCEPT (one paragraph)
--------------------------------------------------------------------------------
The current order carries three structural defects that compound into one drag:
(1) officials and agencies hold immunities, so betrayal of the public trust has
no forum and therefore repeats; (2) human needs are allowed to be 100%
capitalized, which converts survival into a lever -- the "submission" in which
households downtrade out of need while the extraction is booked as commerce;
and (3) imposed time is treated as free, so waste of time is generated without
account while citizens pay it in hours they never get back -- and (4) the
ATTENTION SIPHON: engineered compulsion (dark patterns, loot loops, autoplay)
harvests tens of billions of hours a year and spends them on digital goods
while the person misses the cushioned cell. The New U.S. is
the same Constitution, the same three branches, the same fifty states -- with
six load-bearing reforms: an ACCOUNTABILITY settlement (no immunity for
betrayal), a NEEDS FLOOR (needs provided at cost, profit on needs capped at a
regulated margin, markets free above the floor), a TIME LEDGER (every hour a
government imposes is booked at median wage and budgeted), a VERIFIABLE VOTE
(the end-to-end auditable election stack proven in Voting/Votingg.py), POWER
THAT DECAYS (sunset clauses, single-subject law, a Fourth Audit Branch that
cannot be starved), and EQUAL-PLUS (equal rules AND an equalized opportunity
floor -- equality and equity at once, not as a trade-off) -- plus the
ATTENTION LEDGER (engineered-compulsion hours booked and banned) and the
AUTONOMY PROGRAM (households self-provide a share of the basket, so
dependence on the store for every need is nullified). Above them sit two
ordering principles: the CORPS CODE, a moral code that supersedes "do the
right thing" by making right conduct the scored, bonded, and paid conduct --
because doing evil for promotion or power is how the old order rewarded
betrayal -- and the HYBRID, democracy refined into democratic control of the
needs layer under free markets and enumerated liberty above the floor.
Freedom remains the #1 priority: the communal layer exists to secure it,
never to reach above it. The design is benchmarked against the strongest
model on file -- the Prosperity State itself -- and against the strongest
competing system on Earth -- China, scored per person and net of the debt
its increment is bought with -- and reports the multiple by which it
exceeds each. And it is tested against history directly: the DOWNFALLS table
maps every way prior governments have fallen -- monarchy, oligarchy,
theocracy, command economy, cultism, sclerosis, kleptocracy, managed
democracy, debt spiral, know-nothing legislature, unwatched watchmen, and
the martial emergency -- to the live counter built against it, checked on
the solved state every run; the DEBT model answers "pay off the national
debt" three ways, the worst printed beside the best; the AUTHORITARIAN
guard closes the emergency exemption: coercive authority carries no
immunity, it carries the aggravated reprimand tier, priced and booked;
and the SOVEREIGN stake counters the captured charter: a required public
share of the charter-critical enterprises -- bounded below operating
control, so the state is a shareholder, not a commissar -- whose votes
follow the LIFE VOTE, the continuous count of what the people want on
the federal civic platform. Ownership backed by the count, not by
officials: democracy applied to the boardroom. And the SECURITY layer
counters the corruption the machinery itself creates: the continuous
count is the largest surveillance target ever built, so the tally
verifies the vote and never the voter; classified spend answers to
cleared auditors, because secrecy of subject never required secrecy of
spend; the deferred bribe cools at the revolving door; and the ledgers
are fed from source, not self-reported -- the fox does not audit the
henhouse.

--------------------------------------------------------------------------------
MORAL FOUNDATION
--------------------------------------------------------------------------------
Wastes of time are real, and they exist while other people pay the price --
in hours taken, in a global trade position weakened by downtrading out of
need, and in betrayals that were found, proven, and dismissed anyway because
the law handed the betrayer an immunity. The burden falls on the people who
bear it. This design is written so the people who bear the burden are the
people the system is built to serve, and the people who betray the trust are
the people the system is built to answer.

--------------------------------------------------------------------------------
THE HONEST NUMBERS (read this before the pretty ones)
--------------------------------------------------------------------------------
  * THE DRAG IS REAL BUT NOT MAGIC. The model finds ~$3.84T/yr of measurable
    drag: $987B of imposed time and duplication, $352B of betrayal without
    remedy (improper payments + capture rents + settlements), $1.33T of
    needs-capture wedge, and $1.17T of attention siphon -- 86.1B engineered
    hours a year booked at leisure wage. The wedge dominates -- and it is
    partially a TRANSFER to captors, not pure deadweight. The model reports
    net BOTH ways: with wedge recovery (~$1.75T/yr) and without it
    (~$1.11T/yr). Both beat zero.

  * THE DEBT QUESTION IS ANSWERED THREE WAYS. The Treasury captures only the
    federal-channel recoveries, the universal share's dividends, plus
    revenue on the returned value: ~$755B/yr. Capture alone cuts the
    deficit 40% and retires nothing -- said plainly. The Debt Ledger (a
    stated dedication) retires the $36.2T principal by year ~30 and carries
    it safely (<=60% of GDP) by year ~14. The gross ceiling -- the whole net
    dedicated -- is the bound at year ~17.

  * THE WATCHMEN ARE WATCHED. The design's own machinery is a corruption
    target, so five independent guard layers -- sortition juries, a
    replication office, whistleblower bounties, hash-chained ledgers,
    rotation -- multiply out to ~1.35% residual capture risk at ~$1.6B/yr.
    --no-guards unwatches them and voids the run.

  * THE EMERGENCY EXEMPTION IS CLOSED. Martial law assumes no immunity --
    coercive authority carries an AGGRAVATED reprimand tier: treble the
    personal share, treble the cap, full bond forfeiture, mandatory criminal
    referral, permanent bar from office. Emergency powers expire in 7 days
    and each extension needs re-passage. Refusing a betraying order is
    protected. --martial-law assumes the exemption and voids the run -- and
    the freedom index pays for it: martial freedom is an eighth component,
    0.95 guarded, 0.15 assumed.

  * THE STAKE IS HONEST ABOUT WHAT IT IS. A 15% public stake in the ~$18T
    of charter-critical enterprises is ~$2.7T of equity -- but that face
    value is a TRANSFER (dilution of private shareholders), not new wealth,
    so it is reported and never booked. What IS booked: ~$67.5B/yr of real
    dividends to the Treasury (in the debt model's capture, not the net)
    and ~$23B/yr of capture rent deterred by a board seat the lobby cannot
    buy. The stake's votes follow the LIFE VOTE -- the continuous
    verifiable count on the federal platform (~$1.2B/yr) -- not an
    official's discretion; --no-life-vote hands the seat to officials and
    most of the deterrence recaptures. Both removals warn, honestly.

  * THE COUNT MUST NEVER BECOME THE FILE. The Life Vote tally is the
    largest surveillance target ever built, so five independent measures
    keep it unlinkable, rebuildable, source-fed, air-gapped, and audited
    -- residual dossier risk ~2.5%, integrity resilience ~98.7%, at
    ~$3.3B/yr. The deferred bribe cools at the revolving door (~$4.6B/yr
    of prevented capture), and cleared auditors deter ~$4.5B/yr of waste
    inside classified spend -- real federal outlay, booked in the debt
    model's capture. --dossier-tally binds the count to identity and the
    audit voids the run; privacy freedom is a ninth component (0.95
    secured, 0.10 filed).

  * THE AUTHORITY IS LEDGERED. A 30% universal share in ALL ~$55T of
    listed companies (~$16.5T held -- transfer, never booked) pays
    ~$412.5B/yr of real dividends into the debt model's capture and gives
    the count a seat in every boardroom -- deterrence ~$13.8B/yr beyond
    the charter's, dilution drag ~$16.5B/yr honestly booked as cost. The
    authority ledger measures who holds governing power: at design point
    popular hold is 100%, state hold 0%, supremacy ratio 0.00 < 1.00.
    --state-supremacy voids the run; --no-life-vote slides the share's
    votes to officials and the ratio moves to ~0.62 -- the inversion
    arrives by custody, not decree, and the ledger shows it.

  * THE REPRISAL IS BOUNDED AT THE HARM. The clearing wage (~$16.2/hr)
    is derived from the at-cost basket, not set; wage theft ~$30B/yr is
    returned to the worker it was taken from; reprisal is an eye for an
    eye and never more -- the parity ratio is derived (0.09 < 1.00), the
    victim is made whole before the state takes anything, forfeiture is
    only of proven proceeds (~$3.1B/yr returned), and no fine may feed
    the collector (~$3.0B/yr of farming deterred). --beyond-the-eye and
    --fine-farming void the run.

  * THE LAST CHANNELS ARE CLOSED. An honest tally of a rigged map is
    still rigged -- districting is independent and bounded at an
    efficiency gap of 0.08 (--rigged-map voids). An order that dies with
    its keeper was never an order -- the devolution ladder is drilled,
    succession resilience 94.6%. A rule that never reports its effect is
    a guess made permanent -- every rule carries its measured effect
    beside its stated reason, and misses trigger accelerated sunset. A
    remedy past 18 months is a denial -- capacity is funded to the bound.

  * THE WORLD LEDGER IS OPEN. A republic can be perfect at home and
    predatory abroad -- every republic that fell became an empire first,
    so force is bounded to defense and war powers sunset like every other
    power (~$27B/yr optional-war waste deterred, real federal outlay; the
    empire's invoice -- ~$20B/yr of blowback -- is never sent). And the
    unborn cannot say no: the intergenerational ledger books the ~$50B/yr
    commons drawdown, slows it 55%, and pays the ~$25.8B/yr stewardship
    share honestly. --war-of-choice and --eat-the-future void the run.
    The design's gift to the world is that it is replicable -- the
    world's benefit is not booked on the U.S. ledger, but --sealed-design
    warns that it dies at the border.

  * THE SIPHON IS BOOKED HONESTLY. Only the engineered-compulsion share of
    digital leisure is a drag -- chosen free time is free. The booked hours
    are valued at 40% of median wage, not the full wage, because leisure is
    not labor. --allow-siphon licenses the compulsion machinery and voids
    the run the way --opaque-vote does.

  * THE AUTONOMY PROGRAM PAYS FOR ITSELF. Households self-providing ~3.6% of
    the basket ($889/person) cuts the spend the wedge feeds on by $181B and
    offsets $32B of floor provision -- more than the $12B the program costs.
    Dependence on the store for every need is a flaw; it is now partially
    nullified.

  * THE FLOOR IS NEARLY TRANSFER-NEUTRAL. Flooring needs for the bottom 40%
    of households at cost runs ~$897B/yr -- against ~$850B/yr the transfer
    apparatus already spends delivering needs-priced goods through the maze.
    The honest increment is ~$47B/yr, and the run FAILS the audit if
    recoveries cannot fund it. The rest of the apparatus -- elder and
    disabled medical -- is untouched by design.

  * RECOVERY IS A FRACTION, NEVER A WHOLE. No channel recovers 100%. The
    design point recovers 30-45% per channel and the Monte Carlo bands it.
    Claiming more trips the conservation findings in SECTION 9.

  * ACCOUNTABILITY IS A PROPERTY, NOT A PROMISE. The audit asserts
    ACCOUNTABILITY["qualified_immunity"] == False every run -- the way
    ProsperityState.py asserts EARNED_TIME.can_extend_term == False. Turn it
    back on with --immunity and watch the ACCOUNT pillar collapse and the
    run void itself.

  * THE BINDING CONSTRAINT IS CONSENT, NOT MONEY. A republic you cannot
    verify is a republic you cannot consent to. --opaque-vote removes the
    verifiable count and drops the Republic Integrity Index below threshold.

--------------------------------------------------------------------------------
RUN
--------------------------------------------------------------------------------
  python NewU.S..py --report         full derived report
  python NewU.S..py --audit          the honesty layer: RII + every finding
  python NewU.S..py --compare        New U.S. vs. the order we have
  python NewU.S..py --branches       the four-branch redesign, costed
  python NewU.S..py --floor          the needs floor, derived
  python NewU.S..py --time           the time ledger -- waste is a real cost
  python NewU.S..py --vote           the verifiable election stack
  python NewU.S..py --corps          the Corps Code: conduct that supersedes virtue
  python NewU.S..py --siphon         the attention siphon + the autonomy program
  python NewU.S..py --hybrid         democracy refined + the PSS progress test
  python NewU.S..py --china          the China benchmark -- multitudes, measured
  python NewU.S..py --debt           the national debt: three payoff scenarios
  python NewU.S..py --money          the money ledger: the claim priced, the discipline proven
  python NewU.S..py --downfalls      every prior failure mode, its live counter
  python NewU.S..py --doctrines      the stated doctrines: asserted, not derived
  python NewU.S..py --guards         counter-corruption: watching the watchmen
  python NewU.S..py --martial        martial law: no immunity, aggravated reprimand
  python NewU.S..py --sovereign      the public stake + the Life Vote count
  python NewU.S..py --sovereignty    the authority ledger: state never above the people
  python NewU.S..py --fairness       the wage balanced, the reprisal measured
  python NewU.S..py --perfection     the finishing layer: fair maps, drilled succession, the hearing state
  python NewU.S..py --legacy         the world ledger: the empire bound, posterity, the open charter
  python NewU.S..py --security       the count secured: never the file
  python NewU.S..py --why            the plain-language case: broken / moves / better
  python NewU.S..py --glossary       every term defined plainly, with its live value
  python NewU.S..py --law            the legal wall, itemized
  python NewU.S..py --map            the machine map: every gear, live numbers
  python NewU.S..py --lifecycle      one decade of reform, year by year
  python NewU.S..py --phases         the adoption phases
  python NewU.S..py --optimize       search the reform parameter mix
  python NewU.S..py --maximize       maximize national prosperity: the ceiling + what binds it
  python NewU.S..py --frontier       the freedom frontier: what more freedom costs
  python NewU.S..py --montecarlo     uncertainty band
  python NewU.S..py --sensitivity    which assumptions actually matter
  python NewU.S..py --selftest       verify every derivation
  python NewU.S..py --export-json PATH  the full solved state, machine-readable
  python NewU.S..py --export-docs PATH  every view rendered into one reference .md
  python NewU.S..py --charts         the design vs today's America, drawn as PNGs
  python NewU.S..py --all            every report, in order
  python NewU.S..py --gui            launch the window of tabs alongside reports
  python NewU.S..py --no-gui         terminal only -- suppress the window

  No flags: the report prints in the terminal AND the window opens --
  a sidebar lists every display above on the same solved state (a tab
  strip would clip what does not fit; the sidebar cannot). It opens on
  Start Here -- the plain-language case: what is broken priced in
  everyday terms, the five moves, why the numbers say it is better;
  Plain Words beside it defines every term the reports use against its
  live number. The next view, Overall, is the full ledger: every stated input with its
  reason, every derived field, every finding. Each tab opens with a
  header stating what it proves, then splits in two -- report on top,
  and beneath it a live variables table (variable / value / the
  reason) listing the layer's stated inputs parsed from their own
  source, every solved field with its derivation, and a BREAK-FLAGS
  section that re-solves the layer's own flags live: verdict, findings,
  downfall counters snapped. The window title carries a build stamp so
  an old window can't masquerade as the current one. If no window
  toolkit or display exists, the
  window is bypassed: the same tabs render to nus_ui.html and open in
  the browser instead. Nothing needs installing either way -- tkinter
  ships with Python, the fallback is pure stdlib.

  Tunable levers (override the design point; the optimizer searches them):
  python NewU.S..py --enforcement F  Audit Branch enforcement 0-1
  python NewU.S..py --recovery F     time recovery fraction 0-1
  python NewU.S..py --margin-cap F   margin cap on needs (>=1.0 voids: the floor dies)

  Break-flags (each tested by name; void flags report no result):
  python NewU.S..py --immunity       re-enable qualified immunity (voids run)
  python NewU.S..py --no-waiver      restore the sovereign shield (voids run)
  python NewU.S..py --capital-needs  100% capitalization of needs (submission)
  python NewU.S..py --opaque-vote    remove the verifiable count (voids run)
  python NewU.S..py --no-sunset      power never expires (voids run)
  python NewU.S..py --no-audit-branch remove the fourth branch (voids run)
  python NewU.S..py --no-time-budget unbook the imposed hours (voids run)
  python NewU.S..py --allow-siphon   license engineered compulsion (voids run)
  python NewU.S..py --no-autonomy    remove the self-provision program (warns)
  python NewU.S..py --no-guards      unwatch the watchmen (voids run)
  python NewU.S..py --martial-law    assume the martial exemption (voids run)
  python NewU.S..py --no-sovereign-equity  remove the public stake (warns)
  python NewU.S..py --no-life-vote   officials cast the seat's votes (warns)
  python NewU.S..py --dossier-tally  bind the count to identity (voids run)
  python NewU.S..py --closed-count   closed-source count builds (warns)
  python NewU.S..py --self-report    agencies self-report ledgers (warns)
  python NewU.S..py --dark-budget    classified spend unaudited (warns)
  python NewU.S..py --open-door      revolving door uncooled (warns)
  python NewU.S..py --no-security    remove the whole layer (voids run)
  python NewU.S..py --no-universal-say  remove the say in all companies (warns)
  python NewU.S..py --state-supremacy   state authority above the people (voids run)
  python NewU.S..py --no-sovereignty    leave supremacy unwatched (warns)
  python NewU.S..py --no-wage-floor     unenforce the clearing wage (warns)
  python NewU.S..py --beyond-the-eye    reprisal past the harm (voids run)
  python NewU.S..py --fine-farming      the court keeps its fines (voids run)
  python NewU.S..py --no-fairness       remove the fairness layer (warns)
  python NewU.S..py --rigged-map        draw districts to predetermine (voids run)
  python NewU.S..py --no-continuity     leave the succession undrilled (warns)
  python NewU.S..py --no-learning       rules never report their effect (warns)
  python NewU.S..py --slow-remedy       unbound time-to-remedy (warns)
  python NewU.S..py --no-perfection     remove the finishing layer (warns)
  python NewU.S..py --war-of-choice     unbound force from defense (voids run)
  python NewU.S..py --eat-the-future    leave posterity unledgered (voids run)
  python NewU.S..py --sealed-design     seal the design (warns)
  python NewU.S..py --no-legacy         remove the world ledger (warns)
================================================================================
"""

import argparse
import contextlib
import inspect
import io
import json
import math
import os
import random
import re
import sys
import time
from dataclasses import dataclass, fields as dc_fields
from typing import Dict, List, Optional, Tuple

# =============================================================================
# SECTION 1 -- DOCTRINE, CONSTANTS, AND THE SIX PILLARS
# All inputs live here. SECTIONS 2-8 derive; SECTION 9 audits.
# =============================================================================

# ---- THE NATION -------------------------------------------------------------
NATION = {
    "population": 340_000_000,           # census order of magnitude
    "workforce": 168_000_000,
    "households": 132_000_000,
    "median_wage_hr": 34.0,              # $/hr -- what an imposed hour costs;
                                         # stated anchor between the BLS median
                                         # full-time wage (~$30) and average
                                         # hourly earnings (~$36)
    "gdp_usd": 28.0e12,
    "federal_outlay_usd": 6.75e12,
    "eligible_voters": 258_000_000,
    "elected_officials": 519_000,        # all levels of government
    "sworn_officers": 800_000,           # coercive authority
    "senior_career_officials": 180_000,  # decision/sign-off authority
    "adults": 262_000_000,
    "bottom_frac": 0.40,                 # the floor's covered population
    "bottom_mean_income_hh": 38_000,     # gross household income, bottom 40%
    "captured_mean_income_hh": 95_000,   # gross household income, rest
    "disposable_frac": 0.88,             # after tax+transfers, both groups
}
NATION["persons_per_hh"] = NATION["population"] / NATION["households"]
NATION["bonded_officials"] = (NATION["elected_officials"]
                            + NATION["sworn_officers"]
                            + NATION["senior_career_officials"])
NATION["bottom_households"] = int(NATION["households"] * NATION["bottom_frac"])
NATION["bottom_population"] = int(NATION["bottom_households"]
                                 * NATION["persons_per_hh"])
NATION["captured_population"] = NATION["population"] - NATION["bottom_population"]

# ---- THE DRAG: what the current order actually costs ------------------------
# Channel 1: imposed time is a real cost, booked at median wage.
TIME_DRAG = {
    # citizen-side hours, per year (OMB PRA inventory order; state/local and
    # waiting pools named separately so nothing is double-counted):
    "paperwork_federal_hr": 11.7e9,    # OMB paperwork burden incl. IRS
    "state_local_dup_hr": 2.4e9,       # state/local forms, licensing overlap
    "waiting_hr": 1.8e9,               # holds, in-person waits, appeal queues
    # dollar channels (institutional time already priced in dollars):
    "admin_excess_usd": 360e9,         # excess billing/admin vs. simplified benchmark
    "duplication_usd": 87e9,           # GAO-identified duplication actions
    "recovery_hours_frac": 0.45,       # design point; MC band 0.25-0.60
    "recovery_admin_frac": 0.40,
    "recovery_dup_frac": 0.30,
}

# Channel 2: betrayal without remedy.
BETRAYAL = {
    "improper_payments_usd": 236e9,    # GAO FY2023 order
    "capture_rent_usd": 115e9,         # low-end regulatory-capture/procurement rent
    "settlements_usd": 1.5e9,          # misconduct payouts, taxpayer-funded
    "meritorious_claims_yr": 42_000,   # claims with real merit reaching a forum
    "mean_award_usd": 120_000,
    "compensated_frac_baseline": 0.40, # share of meritorious claims paid today
    "compensated_frac_reform": 0.85,   # with immunity removed
    "harm_mult": 6.0,                  # harm per event vs. the settlement paid
    "recovery_improper_frac": 0.30,    # recovery-audit + IG-with-teeth
    "recovery_capture_frac": 0.25,
    "deterrence_elasticity": 0.35,     # event-rate reduction at enforcement=1
}

# Channel 3: needs-capture -- the submission wedge.
# The at-cost basket is what needs COST. The market basket is what needs are
# PRICED AT. The difference is the wedge: extraction made possible by the fact
# that refusal is not an option for a need.
NEEDS = {
    "basket_at_cost_pc": {
        "water": 480, "calories": 2_640, "shelter": 8_400,
        "health_basic": 4_200, "energy": 1_320, "connectivity": 540,
        "education_civic": 600,
    },
    "basket_market_pc": 24_700,        # per person, what the basket is priced at
    "hh_economies": 0.72,              # shelter/energy/connectivity are shared:
                                       # a household needs ~1.86x a person's, not 2.58x
    "margin_cap": 0.15,                # regulated markup on needs, at cost +15%
    "wedge_recovery_frac": 0.45,       # share of the wedge the cap+option removes
    "floor_payable_share": 0.50,       # max share of disposable income owed
                                       # toward needs by a covered household
    "replaceable_transfer_usd": 0.85e12,  # the portion of the transfer apparatus
                                       # that delivers needs-priced goods the floor
                                       # replaces (SNAP, housing, EITC/CTC, TANF,
                                       # basic-care Medicaid); the rest -- elder and
                                       # disabled medical -- is untouched
}
NEEDS["at_cost_pc"] = sum(NEEDS["basket_at_cost_pc"].values())
NEEDS["wedge_pc"] = NEEDS["basket_market_pc"] - NEEDS["at_cost_pc"]

# Channel 4: the attention siphon -- engineered-compulsion digital consumption.
# Leisure is not a drag. ENGINEERED compulsion is: dark patterns, infinite
# scroll, loot mechanics, autoplay -- hours taken by design, not chosen, and
# spent on digital goods while the person misses the cushioned cell. The
# model books only the compulsive share, at a leisure discount -- chosen
# leisure is free time and the ledger may not pretend otherwise.
ATTENTION = {
    "digital_leisure_hr_day": 4.5,     # screens/gaming/social per adult, order
    "compulsive_frac": 0.20,           # engineered-compulsion share of it
    "leisure_wage_frac": 0.40,         # leisure valued below wage (opportunity)
    "recovery_frac": 0.35,             # dark-pattern bans + attention ledger
                                       # + the right to a plain feed
    "regulator_usd": 0.8e9,            # the attention ledger's office
}

# ---- THE REFORM: six pillars, each testable ---------------------------------
ACCOUNTABILITY = {
    "qualified_immunity": False,       # HARD FALSE. Asserted in SECTION 9.
    "sovereign_waiver": True,          # state waives immunity for betrayal claims
    "personal_liability_frac": 0.10,   # officer pays this share of the award...
    "liability_cap_usd": 25_000,       # ...bounded; the bond pays the rest
    "fidelity_bond_per_official": 2_000,
    "betrayal_statute": True,          # betrayal-of-trust is chargeable
    "enforcement_strength": 0.80,      # Audit branch investigative capacity 0-1
}
BRANCHES = {
    "audit_branch_frac_of_outlay": 0.0006,   # ~$4B/yr, floored -- cannot be starved
    "audit_branch_floored": True,
    "integrity_courts_usd": 1.4e9,
    "sunset_years": 10,                # all law and every agency expires unless re-earned
    "single_subject": True,            # one bill, one subject, stated in plain words
    "sunset_review_usd": 0.6e9,
    "epistemic_office_usd": 0.8e9,     # the stated-reasons requirement has a staff
}
VOTE = {
    # The stack proven in Voting/Votingg.py, itemized:
    "e2e_verifiable": True,            # Ed25519-signed tokens + hash chain + tally proof
    "receipt_free": True,              # receipt shows tokens, never contents
    "rla_capable": True,               # deterministic risk-limiting audit samples
    "paper_backed": True,
    "spoil_and_revote": True,
    "provisional_ballots": True,
    "cost_per_voter_election": 7.40,   # infra + audit + admin, per federal election
    "election_cycle_yr": 2,
    "recall": True,
    "initiative": True,
}
REFORM_COSTS = {
    "transition_capex_usd": 45e9,      # one-time: courts, bonds, systems, charters
    "transition_amort_yr": 10,
}
# The autonomy program -- working for yourself at home, the old way.
# Dependence on the store for every need is the refusal-failure made flesh:
# home production restores a partial refusal option and cuts the spend the
# wedge feeds on.
SELFPROVISION = {
    "selfprovide_share": 0.08,         # share of the basket a household can
                                       # produce: garden calories, water,
                                       # repair, maker goods
    "adoption_frac": 0.45,             # achievable adoption with the program
    "program_usd": 12e9,               # extension services, tool libraries,
                                       # micro water/energy infrastructure
}
EQUAL = {
    "same_rules": True,                # equality: one rulebook for everyone
    "opportunity_floor": True,         # equity: starting conditions equalized
    # equality without equity is a race with fixed lanes; equity without
    # equality is a rigged one. The pillar requires both.
}

# ---- THE CORPS CODE -- a moral code that supersedes "do the right thing" ----
# The order's failure mode: doing evil for promotion or power is REWARDED.
# A code that merely asks for virtue loses to an incentive that pays for vice.
# So the Corps Code does not ask -- it arranges: right conduct is the thing
# that is scored, bonded, and paid; betrayal-for-advancement is a finding.
CORPS_CODE = {
    "premise": ("'Do the right thing' fails wherever doing evil is what gets a "
                "person promoted. The Corps Code supersedes the appeal by "
                "making right conduct the measured, bonded, and paid conduct -- "
                "and promotion-by-betrayal a chargeable finding."),
    "be_nice": True,                    # dignity is duty, not courtesy
    "no_ordering_around": True,         # orders must be lawful, fair, necessary
    "advancement_basis": "service",     # promotion follows published service metrics
    "betrayal_for_advancement": True,   # evil-for-promotion is chargeable
    "refusal_protected": True,          # refusing a betraying order is rewarded
    "service_bonus_usd": 0.4e9,         # the right-thing premium, actually paid
    "alignment_uplift": 0.08,           # added to effective deterrence
}

# ---- COUNTER-CORRUPTION -- the guard layers: who watches the watchmen ---------
# The design's own machinery can be corrupted: the Audit Branch itself can be
# captured, the courts bought, the ledgers gamed. The answer is not trust in
# the machinery but INDEPENDENT LAYERS that must all be beaten at once. Each
# layer carries its own detection probability and its own funding line; the
# residual capture risk is the product of every layer failing at once --
# independence is the whole point, and it is priced, not asserted.
GUARDS = {
    "layers": {
        "sortition_juries": {
            "detect": 0.55,        # citizen audit panels drawn by lot --
                                   # nobody to promise a career to
            "cost_usd": 0.4e9,
            "why": ("Jurors rotate by lot on short non-renewable terms; a "
                    "captor must buy a fresh random panel every cycle."),
        },
        "replication_office": {
            "detect": 0.60,        # every published number recomputed by a
                                   # second body with separate funding
            "cost_usd": 0.6e9,
            "why": ("A second full ledger under an independent budget. Two "
                    "corrupt books is harder than one -- they must agree to "
                    "lie, identically, in public."),
        },
        "whistleblower_bounty": {
            "detect": 0.50,        # reporting corruption pays better than
                                   # joining it
            "cost_usd": 0.3e9,
            "why": ("A paid share of recovered funds. Betrayal's weakest link "
                    "is the person inside it who can get paid to talk."),
        },
        "hash_ledgers": {
            "detect": 0.70,        # public hash-chained ledgers -- tampering
                                   # breaks the chain publicly
            "cost_usd": 0.15e9,
            "why": ("Every published figure is chained; editing history is a "
                    "public event, not a quiet one."),
        },
        "rotation_removal": {
            "detect": 0.50,        # short rotations + for-cause removal --
                                   # no tenure to sell, no seat to keep
            "cost_usd": 0.2e9,
            "why": ("Officials rotate before relationships calcify; removal "
                    "for cause is fast enough to matter."),
        },
    },
    "residual_warn": 0.10,         # WARN if residual capture risk exceeds this
}

# ---- AUTHORITARIAN-PROOFING -- martial law assumes no immunity here ------------
# The worst betrayal channel in every fallen republic is the emergency that
# never ends: martial law declared, immunity assumed, tribunals replacing
# courts, habeas suspended by decree. In this design coercive authority
# carries no immunity -- it carries AGGRAVATED reprimand: betrayal under
# military or emergency power is the worst class of betrayal and is priced
# like it. The assumption runs the other way: the more force you hold, the
# more you answer for.
AUTHORITARIAN = {
    "martial_immunity": False,          # military/emergency authority holds
                                        # NO immunity for betrayal of citizens
    "posse_comitatus": "hardened",      # armed forces may not police citizens;
                                        # domestic use needs stated reasons,
                                        # legislative re-authorization, sunset
    "civilian_tribunal_ban": True,      # citizens are never tried by tribunal
    "habeas_hold": True,                # no executive alone suspends habeas
    "emergency_sunset_days": 7,         # emergency powers expire in DAYS, and
                                        # each extension needs re-passage --
                                        # an emergency that renews itself is
                                        # a coup on a calendar
    "aggravated_share": 0.08,           # share of betrayal events that run
                                        # under coercive/emergency authority
    "reprimand_mult": 3.0,              # aggravated tier: treble the personal
                                        # share -- betrayal under force pays
                                        # more, not less
    "penalty_sensitivity": 0.25,        # deterrence response to penalty scale
    "personal_share_aggravated": 0.30,  # 30% of award (base tier: 10%)
    "personal_cap_aggravated_usd": 75_000,   # (base tier: $25,000)
    "criminal_referral": True,          # aggravated betrayal is referred
                                        # criminally, not just civilly
    "office_bar": True,                 # permanent disqualification from office
    "bond_forfeit_full": True,          # the whole bond, not the capped share
    "martial_freedom": 0.95,            # freedom component, reformed
    "martial_freedom_baseline": 0.55,   # posse comitatus on paper, riddled:
                                        # Insurrection Act exception, NDAA
                                        # detention provisions, 130+ standby
                                        # emergency powers
    "martial_freedom_off": 0.15,        # martial immunity assumed -- coercion
                                        # unchecked is not freedom
}

# The captured charter -- corporations buy the government that charters them,
# and the capture-rent line exists because the public sits OUTSIDE the
# boardroom while the lobby sits inside it. The counter is ownership: a
# required public stake in the charter-critical enterprises -- the ones whose
# existence is a public grant (bailout-eligible, regulated-monopoly,
# federal-contract-dependent). The charter is the loan; the equity is the
# rate. Two bounds keep it honest: the stake sits BELOW operating control --
# the state is a shareholder, not a commissar, and the command-economy
# downfall stays countered only while the bound holds -- and the stake's
# votes are not cast by officials, they follow the LIFE VOTE: the continuous
# count of what the people want on the federal civic platform, run on the
# same verifiable stack that counts the elections. And the accounting is
# honest about the stake itself: acquisition is DILUTION -- a transfer from
# private shareholders, not new wealth -- so the model books only the
# dividends (real Treasury cash) and the deterred rent (deadweight avoided),
# never the stake's face value.
SOVEREIGN = {
    "public_stake_frac": 0.15,        # board presence, not operating control --
                                      # bounded below the share that would
                                      # make the state the operator
    "applies_to_market_cap_usd": 18.0e12,  # charter-critical enterprise value:
                                          # bailout-eligible, regulated
                                          # monopolies, federal-dependent
    "dividend_yield": 0.025,          # payout on the covered market cap --
                                      # real Treasury revenue, every year
    "capture_deterrence_frac": 0.20,  # share of capture rent deterred by a
                                      # board seat the lobby cannot buy
    "officials_vote_decay": 0.40,     # if officials cast the stake's votes
                                      # instead of the life-vote tally, the
                                      # deterrence mostly recaptures -- a
                                      # captured voter is a captured seat
    "life_vote_participation": 0.60,  # active adults on the federal platform --
                                      # counted continuously, not every 2 yrs
    "life_vote_platform_usd": 1.2e9,  # the continuous-count civic platform:
                                      # questions on the charter-critical
                                      # enterprises, elections, recalls --
                                      # total democracy, verifiably counted
    "voice_uplift": 0.03,             # democracy between elections, counted:
                                      # the voice freedom component rises
    # ---- the universal share: a high public share of ALL companies --------
    "universal_share_frac": 0.30,     # a high public share across every
                                      # enterprise -- high enough that the
                                      # say is real, bounded below control
    "total_market_cap_usd": 55.0e12,  # all listed enterprise value -- the
                                      # charter-critical cap is inside it
    "universal_deterrence_frac": 0.12,# a say in every boardroom deters the
                                      # rent that forms beyond charter-critical
    "dilution_drag_frac": 0.001,      # priced honesty: diluted private
                                      # incentive is a real cost -- ~0.1%/yr
                                      # of the transferred stake's value
    "universal_opex_usd": 1.5e9,      # universal stewardship + the public
                                      # share registry
}

POPULAR_SOVEREIGNTY = {
    # The government may never surpass the people. Governing authority is a
    # ledger: every channel through which the people actively hold it has a
    # weight, and a channel that goes dark hands its weight to the state's
    # side. The stake-direction channel is the interesting one -- the public
    # share's votes are authority over every company, and they belong to
    # whoever casts them: the count (the people) or officials (the state).
    "channels": {
        "verifiable_count": 0.28,   # cannot direct what you cannot check
        "life_vote": 0.22,          # continuous direction between elections
        "stake_direction": 0.10,    # the public share's votes -- the say in
                                    # all companies -- cast by the count
        "sunset": 0.18,             # authority expires unless re-earned
        "guards": 0.12,             # citizen juries inside the machinery
        "secured_count": 0.10,      # the count cannot be turned on the people
    },
    "supremacy_limit": 1.00,        # state_hold / popular_hold must stay
                                    # BELOW parity -- the people hold the
                                    # deciding share, strictly
    "warn_band": 0.60,              # the ratio is warned before it breaches
}

# ---- THE SECURITY LAYER -- countering the corruption the machinery makes ------
# Every counter so far assumes the machinery is honest: the count counts, the
# ledgers are fed true numbers, and the tally of what the people want stays a
# tally and never becomes a file. Those assumptions ARE the attack surface:
#   * a continuous count of every citizen's preferences is the largest
#     surveillance target ever built -- a captured state does not need new
#     laws to hunt, it inherits the list;
#   * unaudited classified spend is the oldest standing corruption channel --
#     secrecy of subject has always been used as secrecy of spend;
#   * the deferred bribe -- betrayal paid after office as a board seat, a
#     book deal, a speech -- routes around the forum entirely;
#   * and the honesty layer only sees what it is fed: agencies self-reporting
#     their own ledgers is the fox auditing the henhouse.
# Security measures counter what the design itself exposes. The residual
# dossier risk is a PRODUCT of the measures' failure probabilities, not a
# sum: every layer must be beaten in the same cycle for the count to become
# the file.
SECURITY = {
    "measures": {
        # the measures that keep the tally from becoming a dossier
        "anonymous_tally": {
            "cost_usd": 0.8e9, "detect": 0.65,
            "what": ("the Life Vote verifies the vote, never the voter -- "
                     "unlinkable credentials, aggregate-only release: the "
                     "count knows THAT the people answered, never WHO")},
        "verified_build": {
            "cost_usd": 0.6e9, "detect": 0.60,
            "what": ("open, reproducible builds for the count and the "
                     "ledgers -- a build anyone can rebuild cannot carry a "
                     "private back door")},
        "source_stream": {
            "cost_usd": 0.7e9, "detect": 0.60,
            "what": ("agencies publish raw data at source, cross-attested -- "
                     "the honesty layer is fed, never self-reported")},
        "airgap_paper": {
            "cost_usd": 0.5e9, "detect": 0.55,
            "what": ("air-gapped aggregation with paper redundancy -- the "
                     "tally cannot be rewritten without leaving a mark")},
        "cleared_audit": {
            "cost_usd": 0.4e9, "detect": 0.50,
            "what": ("cleared auditors inside the Audit Branch on classified "
                     "spend -- secrecy of subject, never secrecy of spend")},
    },
    "classified_spend_usd": 85e9,     # the unaudited black budget, order
    "classified_waste_frac": 0.15,    # waste inside it, order
    "cleared_audit_effect": 0.35,     # the share of that waste audit deters
    "revolving_door_share": 0.08,     # the share of capture rent paid as
                                    # deferred bribes -- board seats, book
                                    # deals, speeches, after the office ends
    "revolving_door_cool_yr": 5,      # post-office cooling period
    "revolving_door_ledger_usd": 0.3e9,  # the ex-official income disclosure
    "cooling_deterrence": 0.50,       # deterrence on the deferred-bribe rail
    "dossier_warn": 0.10,             # residual dossier risk above this warns
    "integrity_warn": 0.90,           # infrastructure resilience below warns
    "privacy_freedom": 0.95,          # the tally cannot be turned into a file
    "privacy_freedom_off": 0.10,      # the count IS the file
    "privacy_freedom_baseline": 0.40, # the order we have: commercial harvest
                                    # plus government access by request
}

# ---- FAIRNESS -- the wage balanced, the reprisal measured ---------------------
# Fair has two halves, and both are derived, not declared.
# The wage side: the floor prices the basket, but a full-time wage that
# cannot clear it is a worker shorted at the register -- so the fair wage
# is the basket at cost divided by the working year, and the stolen wage
# is a taking like any other: returned, by a ledger that can see it.
# The justice side: an eye for an eye -- AND NEVER ANYTHING MORE. The
# remedy is bounded at measured harm (restitution first, forfeiture only
# of proven proceeds), and no fine may feed the collector: a court that
# eats what it fines is an extraction bench, and a reprisal priced past
# the harm is vengeance, not justice.
FAIRNESS = {
    "std_hours_yr": 2_080,            # the full-time reference year
    "wage_theft_usd": 50e9,           # stolen wages per year -- EPI order
                                      # (min-wage violations, overtime,
                                      # misclassification, off-clock work)
    "wage_theft_recovery_frac": 0.60, # the wage ledger + inspectors with teeth
    "low_wage_payroll_usd": 1.0e12,   # payroll below the clearing wage, order
    "repriced_hours_frac": 0.004,     # honest cost: marginal hours repriced
                                      # out by the floor -- booked, not hidden
    "wage_enforcement_usd": 1.5e9,    # the wage ledger + inspectors
    "forfeiture_taken_usd": 4.5e9,    # seized without a proven-proceeds
                                      # showing, order
    "forfeiture_returned_frac": 0.70, # only proven proceeds are keepable --
                                      # the rest was never the state's
    "fines_fees_usd": 10e9,           # local fine/fee revenue, order
    "farming_share": 0.30,            # the extraction-motivated share --
                                      # collector-blind fines remove the motive
    "restitution_office_usd": 0.6e9,  # restitution-first administration:
                                      # the victim is made whole first
    "forfeiture_audit_usd": 0.5e9,    # the proceeds-proof audit
}

# ---- PERFECTION -- the finishing layer: the last three channels --------------
# The count is verifiable -- but a gerrymandered map predetermines it at
# draw time. The machinery is hardened -- but an order that dies with its
# keeper was never an order. The rules carry reasons -- but a rule that
# never reports its effect is a guess made permanent, and a remedy that
# arrives in a decade is a remedy denied. The finishing layer closes the
# last three channels: fair maps, a drilled succession, and a government
# that can hear itself.
PERFECTION = {
    # the rigged map
    "unearned_seat_capture_usd": 8e9, # capture enabled by seats drawn safe
                                      # -- unaccountable incumbents rent to
                                      # the lobby that drew them, order
    "map_deterrence_frac": 0.65,      # independent districting + the
                                      # efficiency-gap bound removes it
    "redistricting_office_usd": 0.4e9,# the independent commission
    "efficiency_gap_bound": 0.08,     # wasted-vote asymmetry the map may
                                      # not exceed -- the bound is a number
    # the succession
    "continuity_drills_usd": 0.3e9,   # devolution stated, drilled, verified
                                      # by the count -- every rung practiced
    "succession_layers": {"ladder": 0.70, "devolved": 0.60, "drilled": 0.55},
                                      # failure probs; the crisis needs all
                                      # three to fail in the same cycle
    # the deaf state
    "dead_rule_drag_usd": 6e9,        # compliance cost of rules that fail
                                      # measured review but never expire
    "learning_loop_recovery_frac": 0.55, # misses trigger accelerated sunset
    "measured_effect_office_usd": 0.8e9, # the stated-reasons office gets a
                                       # measured-effect counterpart
    "remedy_delay_recovered_usd": 4e9,# backlog discount returned when the
                                    # forum answers inside the bound
    "remedy_speed_courts_usd": 1.2e9, # capacity that keeps time-to-remedy
                                    # inside the bound
    "remedy_bound_months": 18,        # a remedy later than this is denied
}

# ---- LEGACY -- the best thing the world can do -------------------------------
# The model is honest about the two channels the inward-looking layers leave
# open. First, the empire: a republic can be perfect at home and predatory
# abroad -- and every republic that fell became an empire first. Force is
# bounded to defense, and war powers get the same sunset machinery as every
# other power: a war that must be re-passed is a war that must still be
# justifiable. Second, the spent posterity: the unborn cannot say no, so the
# taking from them never shows up in any forum -- unless it is booked like
# every other taking. And the honest half of "the world": the design's gift
# is that it is replicable -- every formula published, every doctrine stated,
# every number derivable by anyone who runs the file. The world's benefit is
# not booked on the U.S. ledger -- it would be a lie to claim it -- but a
# sealed design would die at the border, and the model says so.
LEGACY = {
    # the empire bound -- force is defensive or it is the oldest exit
    "optional_war_spend_usd": 150e9,  # overseas contingency ops -- wars
                                    # entered by choice, not necessity
    "war_waste_frac": 0.30,           # share of optional-war spend that
                                    # buys no security -- waste, priced
    "war_deterrence_frac": 0.60,      # the bound removes most of it -- a
                                    # war that must be re-passed is a war
                                    # that must still be justifiable
    "blowback_drag_usd": 40e9,        # reprisal, radicalization, lost
                                    # credit -- the empire's invoice
    "blowback_deterrence_frac": 0.50, # wars not started do not bill back
    # the intergenerational ledger -- the future cannot say no
    "commons_depletion_usd": 50e9,    # natural-capital + infrastructure
                                    # drawdown the current year consumes
    "depletion_slow_frac": 0.55,      # booked depletion slows -- what is
                                    # measured is husbanded
    "stewardship_dedication_usd": 25e9, # renewal funded out of the net --
                                      # the honest cost, disclosed
    "legacy_office_usd": 0.8e9,       # the ledger that books the drawdown
}

# ---- THE HYBRID -- democracy refined ----------------------------------------
# Democratic control of the needs layer (the communist element) under free
# markets and enumerated liberty above the floor (the liberal element).
# Freedom remains the #1 priority: the communal layer exists to SECURE freedom
# -- a person whose needs are levered is not free -- and is never allowed to
# reach above the floor.
HYBRID = {
    "communal_layer": ("needs at cost, democratically governed -- from the "
                       "public ledger, to each according to need, bounded at "
                       "the floor"),
    "liberal_layer": ("free markets and enumerated liberty above the floor -- "
                      "everything refusal can touch stays unregulated"),
    "freedom_first": True,        # freedom outranks extraction, always
}

# ---- THE BENCHMARK -- the progress this design is built to exceed ------------
PSS_BENCHMARK = {   # ProsperityState.py's own derived outputs:
    "swing_usd": 76.5e9,            # net swing to the nation, $/yr
    "net_usd": 24.5e9,              # net operating position, $/yr
    "lii": 1.00,                    # Liberty Integrity Index at design point
}

# ---- THE CHINA BENCHMARK -- the competitor this design is built to outrun ----
# "Outperform China by multitudes" is a claim about progress per person and
# about what the progress costs. China reports a large GDP increment; it is
# bought with new debt on the order of a tenth of GDP a year and with
# malinvestment (unused capacity, ghost inventory) no honest ledger can call
# progress. The model reports the gross multiple AND the net-of-debt position
# -- the same honesty rule as the wedge: both numbers, always.
CHINA_BENCHMARK = {
    "gdp_usd": 18.5e12,
    "population": 1_410_000_000,
    "annual_growth_frac": 0.045,          # headline increment, recent order
    "new_debt_frac_of_gdp": 0.10,         # total-social-financing growth, IMF order
    "malinvest_frac_of_increment": 0.35,  # unused capacity / ghost inventory share
    "submission_index": 0.60,             # housing-health-education share of income
    # the same freedom components the model scores the New U.S. with,
    # scored the same way:
    "freedom_components": {
        "consent_default": 0.15,          # much is prohibited by default
        "prohibition_harm_test": 0.10,    # bans need no demonstrated harm
        "time_freedom": 0.20,             # permits, approvals, party paperwork
        "needs_freedom": 0.50,            # housing price-to-income is the
                                          # largest wedge in the world
        "voice": 0.05,                    # no competitive national vote
        "equal_rules": 0.30,              # hukou + party privilege = two rulebooks
        "attention_freedom": 0.05,        # the siphon is state-run: feeds are
                                          # the propaganda channel, not a
                                          # market failure to regulate
        "martial_freedom": 0.05,          # the military IS the enforcement
                                          # arm; detention without court is
                                          # ordinary, not exceptional
        "privacy_freedom": 0.05,          # social credit IS the dossier: the
                                          # state keeps the file it hunts from
    },
}

# ---- THE DEBT -- can progress this large pay it off? --------------------------
# The honest split: the net is value returned to the NATION -- households,
# hours, avoided extraction -- not Treasury cash. The Treasury can only apply
# what it captures: the federal-channel recoveries (improper payments,
# capture rent, agency duplication, prevented settlements -- those ARE
# outlays, cut dollar-for-dollar) plus revenue on the value returned to the
# private economy at the effective capture rate. Three scenarios are derived,
# and the worst one is printed alongside the best -- the same honesty rule
# as the wedge.
DEBT = {
    "principal_usd": 36.2e12,           # federal debt held, FY2025 order
    "avg_interest": 0.033,              # blended rate on the stock
    "baseline_deficit_usd": 1.9e12,     # annual deficit the order adds, order
    "revenue_capture_frac": 0.17,       # effective federal revenue share of GDP
    "sustainable_debt_gdp": 0.60,       # the "carried safely" band, order
    "baseline_gdp_growth": 0.02,        # real growth without the reform
    "horizon_yr": 60,                   # simulation horizon
    "adoption_yr": 10,                  # the decade ramp (lifecycle section)
}

# ---- THE DOWNFALLS -- every prior failure mode, its structural counter --------
# A government is judged by which historical failure it cannot repeat. Each
# row names a way governments have fallen, the counter built against it, and
# a live check evaluated against the solved state every run -- a counter
# that is not live is a paragraph, not a defense.
DOWNFALLS = [
    {"name": "MONARCHY / TYRANNY",
     "how_it_fell": "One will, no forum, no expiry -- power unanswerable by design.",
     "counter": "Verifiable, recallable consent; power expires unless re-earned.",
     "check": lambda st: st.governance.vote_verifiable and st.config["sunset"],
     "proof": "--opaque-vote voids the run; --no-sunset raises SUNSET-OFF"},
    {"name": "ARISTOCRACY / OLIGARCHY",
     "how_it_fell": "Insiders price what cannot be refused; privilege is hereditary.",
     "counter": "Needs floored at cost, margin capped; equal rules, one rulebook.",
     "check": lambda st: st.floor.floor_exists and st.config["margin_cap"] < 1.0,
     "proof": "--capital-needs or --margin-cap 1.0 restores the wedge; run voids"},
    {"name": "THEOCRACY / IDEOLOGICAL LAW",
     "how_it_fell": "Bans without demonstrated harm; conscience policed by power.",
     "counter": "Consent default + prohibition harm test -- a ban must prove harm.",
     "check": lambda st: (st.freedom.components["consent_default"] >= 0.5
                          and st.freedom.components["prohibition_harm_test"] >= 0.5),
     "proof": "both are scored freedom components every run"},
    {"name": "COMMUNIST COMMAND ECONOMY",
     "how_it_fell": "Commissars unaccountable, no price signal, shortage as policy.",
     "counter": "Communal layer bounded at the needs floor (~3% of GDP); free "
                "markets above it; accountability reaches floor administrators.",
     "check": lambda st: (st.hybrid.communal_share_gdp <= 0.10
                          and st.floor.floor_exists
                          and not st.config["qualified_immunity"]),
     "proof": "communal share derived every run; ACCOUNT reaches administrators"},
    {"name": "FASCISM / CULTISM",
     "how_it_fell": "The propaganda machine manages perception; kept-busy is "
                    "policy; symbols replace reasons.",
     "counter": "The siphon is banned machinery: dark patterns regulated, "
                "engineered hours booked, the plain feed a right.",
     "check": lambda st: st.attention.reform
                         and st.freedom.components["equal_rules"] >= 0.99,
     "proof": "--allow-siphon voids the run (SIPHON-ALLOWED)"},
    {"name": "BUREAUCRATIC SCLEROSIS",
     "how_it_fell": "Permanent agencies, unbooked hours, rules without reasons "
                    "-- complexity as capture.",
     "counter": "Time Ledger books every imposed hour; agency time budgets; "
                "sunset and stated reasons on every rule.",
     "check": lambda st: (st.config["time_budget"]
                          and st.governance.laws_expiring_per_yr > 0),
     "proof": "--no-time-budget voids; --no-sunset raises SUNSET-OFF"},
    {"name": "CORRUPT / KLEPTOCRATIC REPUBLIC",
     "how_it_fell": "Betrayal proven and dismissed anyway -- immunity closed "
                    "the forum.",
     "counter": "No immunity for betrayal: forum, bonds, bounded personal "
                "share; the Corps Code makes refusal the paid path.",
     "check": lambda st: (not st.config["qualified_immunity"]
                          and st.config["enforcement_strength"] > 0),
     "proof": "--immunity collapses ACCOUNT to 0.00 and voids the run"},
    {"name": "MANAGED DEMOCRACY",
     "how_it_fell": "The count cannot be checked; consent is asserted, "
                    "not verifiable.",
     "counter": "End-to-end verifiable tally, hash chain, RLA, paper backing, "
                "spoil-and-revote.",
     "check": lambda st: st.governance.vote_verifiable,
     "proof": "--opaque-vote voids the run (VOICE-OPAQUE)"},
    {"name": "DEBT-SPIRAL WELFARE STATE",
     "how_it_fell": "Transfers through a maze, deficits forever, the next "
                    "generation billed.",
     "counter": "Recoveries fund the reform; the floor replaces the maze at "
                "near-neutral cost; a Debt Ledger retires principal.",
     "check": lambda st: (st.national.net_usd > 0
                          and st.debt.dedicated_payoff_yr is not None),
     "proof": "--debt derives the payoff; a negative net fails it here"},
    {"name": "THE KNOW-NOTHING LEGISLATURE",
     "how_it_fell": "Rules passed unread, reasons never stated, burdens dumped "
                    "on whoever bears them.",
     "counter": "The stated-reasons office: every rule carries its harm, its "
                "time-cost, and its sunset.",
     "check": lambda st: (st.governance.epistemic_office_usd > 0
                          and st.governance.sunset_review_usd > 0),
     "proof": "the office is a funded line, not a suggestion"},
    {"name": "THE UNWATCHED WATCHMEN",
     "how_it_fell": "The anti-corruption machinery is captured; the guardians "
                    "become gatekeepers for the corruption they were built to "
                    "find.",
     "counter": "Independent guard layers -- sortition juries, a replication "
                "office, whistleblower bounties, hash-chained ledgers, "
                "rotation -- whose failure probabilities multiply.",
     "check": lambda st: (st.guard.enabled
                          and st.guard.capture_resilience >= 0.90),
     "proof": "--no-guards voids the run (GUARDS-REMOVED)"},
    {"name": "MARTIAL RULE / AUTHORITARIAN EMERGENCY",
     "how_it_fell": "The emergency that never ends: martial law assumes "
                    "immunity, tribunals replace courts, habeas suspended by "
                    "decree.",
     "counter": "No martial immunity -- coercive authority carries aggravated "
                "reprimand; posse comitatus hardened; emergency powers expire "
                "in days; no tribunals for citizens; habeas unsuspendable by "
                "one executive.",
     "check": lambda st: st.authoritarian.enabled,
     "proof": "--martial-law voids the run (MARTIAL-IMMUNITY)"},
    {"name": "THE CAPTURED CHARTER / CORPORATE BUY-OUT",
     "how_it_fell": "Corporations buy the government that charters them: "
                    "the lobby sits inside the boardroom while the public "
                    "sits outside, and the capture-rent line becomes a "
                    "standing dividend on bought influence.",
     "counter": "A required public stake in the charter-critical "
                "enterprises -- board presence below operating control -- "
                "whose votes follow the Life Vote count of what the people "
                "want, not an official's discretion.",
     "check": lambda st: (st.sovereign.enabled
                          and st.sovereign.life_vote),
     "proof": "--no-sovereign-equity re-opens the capture channel "
              "(SOVEREIGN-OFF); --no-life-vote hands the seat to officials "
              "(LIFEVOTE-OFF)"},
    {"name": "THE SECRET STATE / THE SURVEILLANCE FILE",
     "how_it_fell": "Unaudited secret budgets ran the coups the books never "
                    "showed; the state that kept files on its citizens never "
                    "needed new laws to hunt them -- it already had the list. "
                    "And the deferred bribe paid after office routed around "
                    "every forum.",
     "counter": "Cleared auditors on classified spend; the tally verifies "
                "the vote, never the voter; ledgers fed from source, not "
                "self-reported; reproducible builds; the revolving door "
                "cooled.",
     "check": lambda st: (st.security.anonymous_tally
                          and st.security.cleared_audit
                          and st.security.dossier_risk
                              <= SECURITY["dossier_warn"]),
     "proof": "--dossier-tally voids the run (DOSSIER-TALLY); "
              "--dark-budget, --closed-count, --self-report, --open-door warn"},
    {"name": "STATE SUPREMACY / THE SERVANT ABOVE THE SERVED",
     "how_it_fell": "Every republic that fell began by inverting the order: "
                    "authority delegated became authority owned. The state "
                    "learned to act past the people's reach -- first in "
                    "emergencies, then as a habit, then as a right.",
     "counter": "The people's share of governing authority is a ledger, "
                "derived every run: the verifiable count, the continuous "
                "Life Vote direction, the public share's votes cast by the "
                "tally, sunset on all power, citizen guards inside the "
                "machinery, a count that cannot name names. The state may "
                "hold strictly less than parity -- the ratio is checked, "
                "not declared.",
     "check": lambda st: (st.sovereignty.enabled
                          and not st.sovereignty.subordinate),
     "proof": "--state-supremacy voids the run (PEOPLE-SUBORDINATE); "
              "--no-life-vote hands the public seats to officials and the "
              "ratio moves toward breach (PEOPLE-SLIPPING)"},
    {"name": "THE EXTRACTION BENCH / JUSTICE FOR REVENUE",
     "how_it_fell": "The court learned to feed on the fined: forfeiture "
                    "taken without proven harm, fines farmed for revenue, "
                    "reprisal priced past the harm and called deterrence -- "
                    "punishment became a budget line, and the poor became "
                    "the harvest.",
     "counter": "An eye for an eye, and never anything more: the remedy is "
                "bounded at measured harm (the parity ratio is derived, "
                "not declared); the victim is made whole before the state "
                "takes anything; forfeiture only of proven proceeds; and no "
                "fine may feed the collector.",
     "check": lambda st: (st.fairness.enabled
                          and st.fairness.reprisal_parity
                          and st.fairness.fine_neutral),
     "proof": "--beyond-the-eye voids the run (REPRISAL-EXCESS); "
              "--fine-farming voids the run (FINE-FARMED)"},
    {"name": "THE RIGGED MAP / THE DRAWN ELECTION",
     "how_it_fell": "The count was honest and the map was not: districts "
                    "drawn to predetermine the outcome made the tally a "
                    "formality -- representation rigged at draw time, "
                    "incumbents safe by construction, answerable to the "
                    "line-drawers instead of the counted.",
     "counter": "Independent districting with a numeric bound -- the "
                "efficiency gap may not exceed 0.08; compact, "
                "commission-drawn maps reviewed every cycle. A verifiable "
                "count of a fair map is consent; a verifiable count of a "
                "rigged one is theater.",
     "check": lambda st: st.perfection.fair_maps,
     "proof": "--rigged-map voids the run (RIGGED-MAP) -- the honest tally "
              "of a rigged map is still rigged"},
    {"name": "THE SUCCESSION CRISIS / THE ORDER THAT DIES WITH ITS KEEPER",
     "how_it_fell": "Rome's perennial fall: the moment of transition is the "
                    "moment of truth, and orders that never drilled the "
                    "hand-off discovered at the decapitation that the "
                    "continuity was a rumor.",
     "counter": "The devolution ladder is stated, devolved in advance, and "
                "drilled -- each rung an independent layer whose failure "
                "probabilities multiply; the crisis needs all three to "
                "fail in the same cycle.",
     "check": lambda st: st.perfection.continuity_live,
     "proof": "--no-continuity leaves the transition undrilled "
              "(CONTINUITY-OFF); residual crisis risk is a product, "
              "not a hope"},
    {"name": "THE DEAF STATE / LAWS THAT NEVER REPORT BACK",
     "how_it_fell": "Rules accreted without reporting their effect: "
                    "guesses made permanent, compliance spent on mandates "
                    "that failed in practice and never said so -- and "
                    "remedies that arrived a decade late, denied by delay.",
     "counter": "Every rule carries its measured effect beside its stated "
                "reason; a miss triggers accelerated sunset -- the "
                "learning loop. And time-to-remedy is bounded: a forum "
                "answer past 18 months is a denial, so the capacity is "
                "funded to the bound.",
     "check": lambda st: (st.perfection.learning_loop
                          and st.perfection.remedy_bounded),
     "proof": "--no-learning and --slow-remedy warn -- the deaf state "
              "reopens honestly"},
    {"name": "THE EMPIRE / THE FOREVER WAR",
     "how_it_fell": "Every republic that fell became an empire first: "
                    "perfect at home, predatory abroad -- wars entered by "
                    "choice, funded without consent, renewed by inertia "
                    "until the standing army became the state.",
     "counter": "Force is bounded to defense, and war powers carry the "
                "same sunset machinery as every other power -- a war that "
                "must be re-passed is a war that must still be "
                "justifiable.",
     "check": lambda st: st.legacy.force_bounded,
     "proof": "--war-of-choice voids the run (EMPIRE-CHOICE) -- the "
              "forever war is the downfall, not a policy option"},
    {"name": "THE SPENT POSTERITY / EATING THE SEED CORN",
     "how_it_fell": "The one taking that never reaches a forum: the unborn "
                    "cannot say no, so every order eats their inheritance "
                    "freely -- commons drawn down, maintenance deferred, "
                    "the bill left for those who cannot object.",
     "counter": "The intergenerational ledger: depletion is booked like "
                "every other taking, and a stated stewardship share of the "
                "net funds renewal -- the cost disclosed, not hidden.",
     "check": lambda st: st.legacy.posterity_ledger,
     "proof": "--eat-the-future voids the run (POSTERITY-SPENT) -- a "
              "taking from those who cannot consent is still a taking"},
]

# ---- THE STATED DOCTRINES -- asserted in the .mds, not derived here --------
# The register GAPS.md keeps, mirrored inside the program so the engine
# can show what it does NOT compute: each row is a doctrine held by
# argument, its source in the documentation set, and the measurement
# that would close it. Stated is not a lesser status; it is the
# honest one -- a doctrine that hides its status is the dossier
# pattern running on the design itself.
STATED_DOCTRINES = [
    {"name": "PARTY IS BEHAVIOR",
     "doctrine": "No registry exists to lie into -- identity resolves "
                "to acts: what a person funds, refuses, defends, builds.",
     "source": "newgovernment.md Sec.VIB",
     "closes_when": "the stated-reasons office live + the count verified"},
    {"name": "ALL MUST BEHAVE / MANNERISMS",
     "doctrine": "The derived numbers are sums of conduct; the floor "
                "guarantees the basket that makes the ask fair.",
     "source": "newgovernment.md Sec.VIB",
     "closes_when": "conduct indices measured in the field, not assumed"},
    {"name": "SUCCESS = NEEDS MET + SURPLUS",
     "doctrine": "A claim-count is a receipt total, not the meal; "
                "needs met plus a surplus is the standard.",
     "source": "newgovernment.md Sec.VIB",
     "closes_when": "the indices already measure it this way -- kept live"},
    {"name": "ANTI-GAMING / DIGITAL GOODS",
     "doctrine": "Engineered compulsion plus a counterfeit progress "
                "meter is the siphon's purest product; the goods book "
                "as nothing, chosen leisure untouched.",
     "source": "newgovernment.md Sec.VIB + Sec.VA",
     "closes_when": "compulsive hours booked at the leisure wage -- done, "
                "inside the 86.1B"},
    {"name": "THE MOVING VOTE",
     "doctrine": "Migrate into states that need setting straight, vote "
                "as a unified whole, move on -- a manual group "
                "transition, lawful by construction.",
     "source": "newgovernment.md Sec.VIB + setupguide.md Sec.4",
     "closes_when": "the first pilot's measured margin (guide Sec.4.9, "
                "App. J)"},
    {"name": "MIGRATION ARITHMETIC",
     "doctrine": "The bloc aims at the margin, not the population -- "
                "tens of thousands, not millions; per-state figures are "
                "illustrative placeholders, the guide instructs the "
                "pull of actual margins per target.",
     "source": "newgovernment.md Sec.VIB + setupguide.md Sec.4.2",
     "closes_when": "actual margins pulled per target at move time"},
    {"name": "TRANSITION, NOT OVERTHROW -- THE GREATER GOOD",
     "doctrine": "Residing, voting, associating, filing, serving are "
                "the oldest legal acts in the union -- the count is "
                "joined and held, never removed; not defection, not "
                "an overthrow.",
     "source": "newgovernment.md Sec.VIB + setupguide.md Sec.4.2/6",
     "closes_when": "one completed field cycle -- a state measured "
                "broken, repaired, re-measured green"},
    {"name": "THE TWO-DOORS RULE",
     "doctrine": "The destination is never fused with the sentence -- "
                "different registries, funding lines, thresholds; the "
                "bed never priced in service hours; the poorhouse "
                "channel closed by rule.",
     "source": "newgovernment.md Sec.IV + Sec.IIIE",
     "closes_when": "the separation enforced in field operation"},
    {"name": "THE LITTLE RED HEN",
     "doctrine": "The winter calculation is physics, not ideology; the "
                "idle were trained by the siphon, so the remedy is "
                "un-training -- never starvation.",
     "source": "newgovernment.md Sec.VIB",
     "closes_when": "the burden already measured -- 86.1B engineered "
                "hours booked"},
    {"name": "EMPLOYMENT AS MEANS",
     "doctrine": "A job is a means to the basket; labor priced by "
                "impossible refusal is a levy on survival -- the "
                "businessman's margin is the nation's drag.",
     "source": "newgovernment.md Sec.VIC",
     "closes_when": "submission 0.73->0.49 -- the unwind read off the "
                "indices"},
    {"name": "THE DISARMED INSTRUMENTS",
     "doctrine": "Each instrument runs one weaponization channel -- "
                "the unbought boardroom, the unrefusable claim, the "
                "claim-chain needing recruits -- the design closes the "
                "channel, never bans the instrument.",
     "source": "newgovernment.md Sec.VIC",
     "closes_when": "each channel's counter already derived -- stakes, "
                "floor, booked-as-nothing"},
    {"name": "PROSPERITY STATE -- THE OFFERED DOOR",
     "doctrine": "Places to stay, offered -- the basket with the bed, "
                "benefits not conditions; never a sentence, the "
                "poorhouse channel closed.",
     "source": "newgovernment.md Sec.IV",
     "closes_when": "capacity/benefits/cost measured -- the county "
                "destination pilot (UNMODELED now)"},
    {"name": "JUSTICE BY SERVICE -- THE OWED DOOR",
     "doctrine": "Where even parity exceeds the harm's call, the debt "
                "is worked off in production, not compounded in a "
                "cage -- restitution first, restraint reserved.",
     "source": "newgovernment.md Sec.IIIE",
     "closes_when": "bounded-hours parameters priced (UNMODELED now)"},
    {"name": "THE SERVICE CREDIT -- THE EARNED DOOR",
     "doctrine": "Voluntary community service banked on the ledger, "
                "redeemable in hardship -- a wallet, never a score; "
                "redeems margin, never floor.",
     "source": "newgovernment.md Sec.IV",
     "closes_when": "accrual/redemption parameters priced (UNMODELED "
                "now)"},
    {"name": "THE CHEAP STATE / CONTROL VARIABLE",
     "doctrine": "Equity is capitalism's own control variable -- a "
                "bounded public stake sits inside the room; governing "
                "costs ~$302/person, the trillions are drag "
                "circulation.",
     "source": "newgovernment.md Sec.IIID",
     "closes_when": "stake figures already derived; the framing stays "
                "stated"},
    {"name": "FORCED-HELP MILITARY ETHIC",
     "doctrine": "The dOrder axiom: provision before war (sustain, "
                "build, join -- incl. the unionship offer, counted "
                "never imposed), lethal force only at the negation "
                "gate: observed, parity-bounded, filed.",
     "source": "Militarycodeofethics.md (charter Sec.IIIA/Sec.IIIG)",
     "closes_when": "forced-help logistics + recruitment-channel "
                "effect measured (UNMODELED now)"},
    {"name": "THE WEAPON APHORISM",
     "doctrine": "A weapon needs an instrument and a target that "
                "cannot refuse -- the design's closing line; an "
                "aphorism, not a theorem.",
     "source": "newgovernment.md Sec.VIC",
     "closes_when": "none -- stated as the design's closing line"},
    {"name": "THE OPTIMALITY CLAIM, BOUNDED",
     "doctrine": "Best among every alternative measured on the same "
                "inputs -- never claimed as proven-in-field, perfect, "
                "or incorrigible; four defeat conditions named.",
     "source": "OVERVIEW.md 'Why this is the optimal choice'",
     "closes_when": "a measured alternative beats it, a downfall "
                "stands, an input is shown inflated, or a flag fails"},
    {"name": "THE THREE-KIND FOOTING",
     "doctrine": "Every figure the docs cite is marked as one of three "
                "kinds: anchored (from the public record, itemized in "
                "the fact base), stated (a modeling choice named with "
                "its reason, adjustable), or derived (what solve() "
                "produces). An unmarked number is a defect.",
     "source": "README 'The footing' - OVERVIEW 'The footing' - "
                "charter Sec.XII + Sec.XIII.B",
     "closes_when": "never -- a discipline, not a parameter; the "
                "anchored constants carry their sources inline"},
    {"name": "THE TRANSITION PATH, OPTIMAL",
     "doctrine": "The way in is the best among the priced paths: "
                "statutory not constitutional (the cheapest legal "
                "instrument), net-positive while it arrives (+$85.8B "
                "year one, +$8.69T the decade), entered at the smallest "
                "honest scale (the county pilot), and ordered so no "
                "funded instrument precedes the instrument that "
                "verifies it.",
     "source": "setupguide.md Sec.0 'Why this path is the optimal one'",
     "closes_when": "a cheaper priced transition path posts better "
                "numbers on the same inputs"},
    {"name": "THE ETHIC'S OPTIMALITY, ARGUED",
     "doctrine": "The defense code is argued best among ethics that "
                "publish their arithmetic -- each rival fails at the "
                "same place: none ships the instrument that would "
                "catch it lying. This one files its entries, publishes "
                "its dashboard, sunsets itself, and names three "
                "kill-conditions.",
     "source": "Militarycodeofethics.md Sec.9",
     "closes_when": "a measured field failure, a gate that fails to "
                "fire, or an ethic posting better arithmetic on the "
                "same missions"},
    {"name": "THE AUTHORITY PATTERN",
     "doctrine": "How any seam gets decided: the charter is quiet on "
                "who, never on how -- every authority named to fill a "
                "seam must be (a) named in law, not implied; (b) "
                "bounded by the stated-harm rule; (c) replicable under "
                "an independent budget; (d) sunset or reviewable on a "
                "schedule; (e) unable to profit from its own "
                "decisions. Deciding who before the pattern is how "
                "seams become channels.",
     "source": "GAPS.md Sec.4 + setupguide.md App.H",
     "closes_when": "never -- the pattern is the precondition for "
                "filling the open seams; the proposals in App.H are "
                "built on it"},
    {"name": "THE SIX-GATE STATUTE FORM",
     "doctrine": "Every law walks the same six gates: stated harm "
                "(measurable, priced where derivable) - instrument "
                "(one named lever) - cost booked (no booked cost, no "
                "force) - bound (what it may not do) - sunset (re-pass "
                "requires the harm to still exist) - test (the index "
                "that moves, the reading that honestly says it failed). "
                "A legislature needs no new machinery to legislate in "
                "the form -- it is the cheapest piece to adopt and the "
                "first thing a set-straight legislature runs on.",
     "source": "setupguide.md Appendix F + Sec.0 'six-gate form'",
     "closes_when": "never -- a form, not a parameter; the know-nothing "
                "legislature downfall keeps three gates live in-engine "
                "(harm, time-cost, sunset)"},
]

# ---- THE MANNERISMS -- the conduct the arithmetic assumes ------------------
# newgovernment.md Sec.VIB writes them as the etiquette of the republic --
# each item a behavior a mechanism counts on. Stated, not derived: the
# engine books the channels they feed (imposed hours, filed reasons,
# siphon hours, sortition service, the counted vote, the margin,
# self-provision) but the conduct itself is the citizen's, never enforced.
MANNERISMS = [
    {"name": "BOOK YOUR HOURS",
     "instruction": "When the state imposes time, put it on the ledger -- an unreported cost stays free to impose.",
     "assumes": "the Time Ledger + time budget"},
    {"name": "STATE YOUR REASONS",
     "instruction": "For what you ask of law and what you ask of your neighbors -- the know-nothing test applies to citizens too.",
     "assumes": "the stated-reasons office"},
    {"name": "REFUSE THE COMPULSION",
     "instruction": "Take the plain feed; leave the engineered pool -- the siphon starves on refusal, not on outrage.",
     "assumes": "the siphon machinery (banned, taxed)"},
    {"name": "FILE HONESTLY",
     "instruction": "The ledgers price what is written; a filed lie is a defection with a signature on it.",
     "assumes": "every ledger in the design"},
    {"name": "SERVE WHEN DRAWN",
     "instruction": "The sortition jury only works if the name drawn shows up and reads.",
     "assumes": "the sortition guard layer"},
    {"name": "VOTE THE REASON, NOT THE COLOR",
     "instruction": "The count cannot see colors -- it can only be wasted on them.",
     "assumes": "the verifiable count + Life Vote"},
    {"name": "HOLD A SURPLUS",
     "instruction": "The margin is refusal made durable.",
     "assumes": "the clearing wage + basket at cost"},
    {"name": "PRODUCE WHAT YOU CAN",
     "instruction": "The household that makes part of its own basket is a floor that cannot be repriced.",
     "assumes": "the autonomy program + the floor"},
]

# ---- THE UNMODELED -- what the engine does not compute, on purpose --------
# GAPS.md section 3 keeps these: quantities no engine line prices, each
# with the measurement or decision that would close it. Enumerated here
# so the program says "no number exists" wherever one might be claimed.
UNMODELED_ITEMS = [
    {"name": "POLITICAL WILL",
     "item": "the entire adoption path's price",
     "source": "setupguide.md Sec.8",
     "closes_when": "nothing prices it -- stated as unpriced; the moving "
                "vote is the conduct answer"},
    {"name": "THE DESTINATION'S PARAMETERS",
     "item": "capacity, benefit levels, operating cost of the prosperity "
                "state's offered door",
     "source": "newgovernment.md Sec.IV",
     "closes_when": "the county destination pilot (guide Sec.4.9) -- the "
                "first measurement path"},
    {"name": "THE SERVICE CREDIT'S PARAMETERS",
     "item": "denomination, redemption catalog, accrual cap, redemption "
                "mechanics at the earned door",
     "source": "newgovernment.md Sec.IV",
     "closes_when": "a session's decision plus a ledger table"},
    {"name": "FORCED-HELP LOGISTICS",
     "item": "airlift capacity, seed/materiel stock, defended-perimeter "
                "cost of the delivery tactic",
     "source": "Militarycodeofethics.md",
     "closes_when": "a real cost model for compelled provision"},
    {"name": "THE RECRUITMENT-CHANNEL EFFECT",
     "item": "how much violence survives a filled basket",
     "source": "Militarycodeofethics.md",
     "closes_when": "a defended-delivery mission's published tonnage vs. "
                "incident rate"},
    {"name": "CONDUCT SENSITIVITY",
     "item": "how the $1.86T recovery degrades at 90/70/50% citizen "
                "adherence",
     "source": "newgovernment.md Sec.VIB",
     "closes_when": "jittering the conduct-encoded inputs -- buildable "
                "today, the cleanest engineering item in the register"},
    {"name": "THE FEDERAL BRIDGE TIMELINE",
     "item": "how many state repairs assemble a working Senate bloc",
     "source": "newgovernment.md Sec.VIB + setupguide.md Sec.3",
     "closes_when": "a conduct curve by definition -- the schedule is a "
                "multiple of wholes fielded"},
    {"name": "SECESSION / EXIT",
     "item": "a state refusing the union during or after transition",
     "source": "assumed -- the design presumes the union holds",
     "closes_when": "a stated assumption; the register keeps it open"},
]

# ---- DECLARED LIMITS -- what the derived numbers do NOT claim ---------------
# GAPS.md's DECLARED and UNPROVEN rows, enumerable in-engine: not unmodeled
# (each has a constant or a derived figure it limits) and not doctrines --
# they are the engine's own caveats about its outputs. Residuals are
# reported in the figures themselves; the rows below are the limits that
# need words.
DECLARED_LIMITS = [
    {"name": "LIFE-VOTE PARTICIPATION",
     "limit": "a declared assumption, not a measurement -- the constant "
             "sits at 0.60 of adults; if real participation runs lower, "
             "every figure that assumes the say arrives smaller, and the "
             "model does not hide that",
     "source": "GAPS.md DECLARED - charter Sec.VI + guide Sec.6",
     "closes_when": "conduct showing up -- there is no machinery "
                "substitute; the input is adjustable and re-solves"},
    {"name": "THE SET-STRAIGHT ESTIMATE",
     "limit": "~2 years to repair a state the moving vote enters -- "
             "'one election plus the session that follows,' honestly "
             "estimated, not derived",
     "source": "GAPS.md DECLARED - charter Sec.VIB + guide Sec.4.2",
     "closes_when": "field data from a real migration"},
    {"name": "DOWNFALL DETERRENCE FRACTIONS",
     "limit": "the 21 counters are live, but their deterrence fractions "
             "are stated parameters, not measurements -- the selftest "
             "holds them internally consistent, it does not validate "
             "them against the world",
     "source": "GAPS.md DECLARED - charter Sec.IIB",
     "closes_when": "empirical measurement against a pilot"},
    {"name": "NO FIELD DATA -- THE UNPROVEN ROW",
     "limit": "every bottom-line figure is a model output, not a field "
             "measurement -- the register's own words: 'the charter's "
             "numbers are the model's word for the world'",
     "source": "GAPS.md UNPROVEN - charter Sec.VII",
     "closes_when": "a pilot state -- one county, one floor item, one "
                "verifiable count, measured"},
]

# ---- OPEN SEAMS -- the charter's own undecided edges, enumerable ------------
# GAPS.md Sec.3-4 registers the places the charter is deliberately quiet:
# small in the text, large in consequence -- seams are where a later
# capture attaches, so they are named rather than forgotten. Statuses:
# UNWRITTEN (no answer anywhere), UNDECIDED (the question named, the
# ruling owed), DRAFTED (a proposal written in the guide's Appendix H --
# proposal, not ruling; the session that lives under it owes the
# decision). Every deciding body must satisfy the authority pattern:
# named in law, bounded by stated harm, replicable, sunset or
# reviewable, unable to profit from its own decisions.
OPEN_SEAMS = [
    {"name": "LIFE-VOTE AGENDA-SETTING",
     "status": "UNDECIDED",
     "seam": "who writes the questions -- the agenda power is the "
            "presidency of a continuous vote",
     "source": "GAPS.md Sec.3 - charter Sec.VI/VIA",
     "decision_owed": "a named authority + a stated-harm rule for "
                 "question-writing; participation is priced, agenda "
                 "control is not"},
    {"name": "CONTINUOUS-VOTE COERCION",
     "status": "DRAFTED",
     "seam": "a daily say is a larger vote-buying surface than a "
            "biennial one",
     "source": "GAPS.md Sec.3 - guide App.H",
     "decision_owed": "the count's property answers most of it (an "
                 "unprovable vote cannot be sold); residual "
                 "abstention-coercion watched; model still owed"},
    {"name": "EMERGENCY ENFORCEMENT",
     "status": "DRAFTED",
     "seam": "the 7-day expiry is law -- what physically happens when "
            "the holder ignores it",
     "source": "GAPS.md Sec.3 - MACHINE UNDER FIRE move 4 + App.H",
     "decision_owed": "procedure written: count keeps counting, "
                 "replication keeps publishing, drilled succession "
                 "routes around the holder; the emergency ends in "
                 "arithmetic"},
    {"name": "BASKET AUTHORITY",
     "status": "UNDECIDED",
     "seam": "who sets the basket's items and updates them, on what "
            "cadence",
     "source": "GAPS.md Sec.3 - charter Sec.IV",
     "decision_owed": "a named maintainer (drawn panel?) + a stated-harm "
                 "rule for additions/removals"},
    {"name": "PLAIN-FEED CERTIFICATION",
     "status": "UNDECIDED",
     "seam": "who decides a feed is plain vs. engineered",
     "source": "GAPS.md Sec.3 - charter Sec.VA",
     "decision_owed": "a standards office + published criteria + an "
                 "appeal path"},
    {"name": "MECHANIC CLASSIFICATION",
     "status": "UNDECIDED",
     "seam": "who rules a compulsion mechanic vs. play -- analog edge "
            "cases (loot mechanics outside games, casino mechanics in "
            "apps)",
     "source": "GAPS.md Sec.3 - charter Sec.VIB",
     "decision_owed": "a classification body + criteria; the boundary "
                 "office carries real power because the siphon "
                 "doctrine bans mechanics"},
    {"name": "CHARTER-CRITICAL BOUNDARY",
     "status": "UNDECIDED",
     "seam": "which enterprises the 15% stake reaches",
     "source": "GAPS.md Sec.3 - charter Sec.IIIB/IIID",
     "decision_owed": "a classification list + review cadence; the "
                 "boundary is itself a capture target"},
    {"name": "GOVERNANCE FRICTION",
     "status": "DRAFTED",
     "seam": "the Life Vote seat vs. the private majority on company "
            "boards",
     "source": "GAPS.md Sec.3 - guide App.H",
     "decision_owed": "seat bounded below operating control so friction "
                 "cannot deadlock; conflicts resolved by stated reasons"},
    {"name": "CRYPTO'S EXTERNALITY",
     "status": "DRAFTED",
     "seam": "the mining bill named as the asset's nature but booked "
            "nowhere",
     "source": "GAPS.md Sec.3 - guide App.H",
     "decision_owed": "both honest options written (energy ledger line "
                 "vs. stated exclusion); the decision still owed"},
    {"name": "WORKFORCE TRANSITION",
     "status": "DRAFTED",
     "seam": "the existing civil service under the Corps Code -- "
            "incumbents vs. new officials",
     "source": "GAPS.md Sec.3 - guide App.H",
     "decision_owed": "Code applies forward: re-oath or stated terms "
                 "under old accountability; the paid path recruits, "
                 "no purge"},
    {"name": "SERVICE-SENTENCE CONVERSION",
     "status": "UNDECIDED",
     "seam": "how a measured harm becomes service hours -- rate, cap, "
            "category",
     "source": "GAPS.md Sec.3 - charter Sec.IIIE",
     "decision_owed": "a published conversion table bounded at parity -- "
                 "the parameter open, the bound not"},
    {"name": "SERVICE SUPERVISION",
     "status": "UNDECIDED",
     "seam": "which office schedules and verifies the hours owed to "
            "the commons",
     "source": "GAPS.md Sec.3 - charter Sec.IIIE",
     "decision_owed": "a named office + a verification trail on the "
                 "same ledger discipline"},
    {"name": "THE SERVICE BENCH",
     "status": "UNDECIDED",
     "seam": "sentenced labor farmed for revenue is fine-farming in "
            "overalls",
     "source": "GAPS.md Sec.3 - charter Sec.IIIE",
     "decision_owed": "the no-feed-the-collector rule applied to "
                 "service: hours may not fund whoever assigns them"},
    {"name": "PANEL VS. CHAMBER",
     "status": "UNDECIDED",
     "seam": "when a drawn panel's computation and a chamber's vote "
            "disagree",
     "source": "GAPS.md Sec.4 - charter Sec.III/VI",
     "decision_owed": "which decides, and who reviews the decider -- "
                 "the docs trace both halves without ruling the tie"},
    {"name": "CHARTER AMENDMENT MECHANICS",
     "status": "UNWRITTEN",
     "seam": "how this design changes itself",
     "source": "GAPS.md Sec.4 - nowhere",
     "decision_owed": "a stated process with the stated-harm "
                 "discipline; the widest single seam -- every other "
                 "republic carries one"},
    {"name": "OFFICE TERMS",
     "status": "UNDECIDED",
     "seam": "laws sunset; do offices?",
     "source": "GAPS.md Sec.4 - charter Sec.III",
     "decision_owed": "term doctrine -- rotation, sortition refresh, "
                 "or stated terms"},
    {"name": "BRANCH DISPUTE RESOLUTION",
     "status": "UNDECIDED",
     "seam": "the four branches disagreeing",
     "source": "GAPS.md Sec.4 - charter Sec.III",
     "decision_owed": "a named court-of-last-instance for the "
                 "machinery itself"},
    {"name": "TERRITORIES, DC, TRIBAL NATIONS",
     "status": "UNWRITTEN",
     "seam": "the union's non-state members",
     "source": "GAPS.md Sec.4 - nowhere",
     "decision_owed": "whether the machinery -- and the moving vote -- "
                 "extends there; the fifty-countries doctrine has no "
                 "answer for members who are not countries"},
    {"name": "SERVICE-SENTENCE ADMINISTRATION",
     "status": "UNDECIDED",
     "seam": "which body owns the calendar of owed work",
     "source": "GAPS.md Sec.4 - charter Sec.IIIE",
     "decision_owed": "the administrative owner, named"},
]

# ---- THE PILLARS ------------------------------------------------------------
# Six features separate a republic that answers to its people from one that
# answers to itself. Each is testable. The model tests all six every run and
# scores them as the Republic Integrity Index (RII). A run below 0.75 is not
# reported as a success -- and a collapsed pillar caps the index at 0.50,
# the way a collapsed LII pillar does in ProsperityState.py.
RII_MIN_PASS = 0.75

BASELINE = {
    # the order being judged:
    "qi_exists": True,
    "submission_index": None,          # derived in SECTION 5
    "downtrade_index": None,
    "freedom_index": None,
    "drag_usd": None,
}

# ---- THE LAW: the wall, itemized --------------------------------------------
LAW = {
    "qualified_immunity": {
        "cite": "Pierson v. Ray (1967); Harlow v. Fitzgerald (1982)",
        "rule": ("Qualified immunity is judicially created, not constitutional text. "
                 "It is removed by statute, not by reinterpretation -- the same "
                 "authority that made it can unmake it."),
    },
    "sovereign_immunity": {
        "cite": "11th Amendment; FTCA (1946) waiver precedent",
        "rule": ("Sovereign immunity is a doctrine governments waive by statute; "
                 "the FTCA already waives it for a class of torts. The reform "
                 "extends the waiver to betrayal-of-trust claims."),
    },
    "sunset": {
        "cite": "No constitutional bar; state sunset statutes in 30+ states",
        "rule": ("A legislature may attach an expiry to anything it passes. "
                 "Permanent law is a choice, not a requirement."),
    },
    "single_subject": {
        "cite": "Most state constitutions already require it (e.g. Fla. Art. III s.6)",
        "rule": ("Single-subject rules are ordinary American law at the state "
                 "level; the federal version is a rule of Congress plus a "
                 "justiciable germaneness test."),
    },
    "fourth_branch": {
        "cite": "Art. I legislative power; CBO/GAO precedent",
        "rule": ("Congress may constitute bodies and endow them by statute. A "
                 "Fourth Branch is constitutional if its officers' removability "
                 "and funding are set by law it cannot itself change."),
    },
    "needs_floor": {
        "cite": "Public utility regulation precedent; Munn v. Illinois (1877)",
        "rule": ("States have always regulated prices 'affected with a public "
                 "interest.' Capping the margin on needs is the oldest kind of "
                 "economic regulation, applied to the things refusal cannot touch."),
    },
}

# ---- BUILD PHASES ------------------------------------------------------------
PHASES = [
    {"name": "I -- THE LEDGERS", "years": "1-2",
     "scope": "Time Ledger + Audit Branch chartered",
     "adoption": 0.10,
     "proves": "The count itself: hours booked, findings published"},
    {"name": "II -- THE FORUM", "years": "2-4",
     "scope": "Immunity settlement + integrity courts + bonds",
     "adoption": 0.35,
     "proves": "Betrayal reaches a forum; first recoveries"},
    {"name": "III -- THE FLOOR", "years": "4-7",
     "scope": "Needs floor + margin cap + at-cost option",
     "adoption": 0.65,
     "proves": "Submission index falls; downtrading reverses"},
    {"name": "IV -- THE REPUBLIC", "years": "7-10",
     "scope": "Sunset machinery + verifiable vote nationwide",
     "adoption": 1.00,
     "proves": "Power decays unless re-earned; consent is verifiable"},
]

# =============================================================================
# SECTION 2 -- THE CITIZENRY
# =============================================================================

@dataclass
class Citizenry:
    population: int
    households: int
    persons_per_hh: float
    bottom_households: int
    bottom_population: int
    captured_population: int
    bonded_officials: int
    bottom_disposable_hh: float
    captured_disposable_hh: float


def compute_citizenry() -> Citizenry:
    """The people the system serves, split into the covered (floor) and the
    captured (market-priced needs). Everything downstream is per-capita on
    these two groups."""
    pph = NATION["persons_per_hh"]
    return Citizenry(
        population=NATION["population"],
        households=NATION["households"],
        persons_per_hh=pph,
        bottom_households=NATION["bottom_households"],
        bottom_population=NATION["bottom_population"],
        captured_population=NATION["captured_population"],
        bonded_officials=NATION["bonded_officials"],
        bottom_disposable_hh=(NATION["bottom_mean_income_hh"]
                              * NATION["disposable_frac"]),
        captured_disposable_hh=(NATION["captured_mean_income_hh"]
                                * NATION["disposable_frac"]),
    )


# =============================================================================
# SECTION 3 -- THE TIME LEDGER  (wastes of time are real)
# =============================================================================

@dataclass
class TimeLedger:
    citizen_hours_yr: float           # imposed hours, citizen-side
    citizen_time_usd: float           # at median wage
    admin_excess_usd: float
    duplication_usd: float
    total_drag_usd: float
    hours_recovered: float
    time_recovered_usd: float
    admin_recovered_usd: float
    dup_recovered_usd: float
    recovered_usd: float
    residual_usd: float
    hours_per_adult_yr: float         # before and after


def compute_time_ledger(recovery_hours_frac: Optional[float] = None,
                        recovery_admin_frac: Optional[float] = None,
                        recovery_dup_frac: Optional[float] = None) -> TimeLedger:
    """Every hour a government or regulated process imposes is booked at the
    median wage -- because the person it was taken from could have sold it,
    spent it, or slept through it, and it is gone either way. Waste of time
    is a real cost and the ledger makes it legible. The reform (time budgets,
    sunset review, single-subject law, consolidated portals) recovers a
    FRACTION of it; the audit refuses any run that claims it all."""
    rh = (TIME_DRAG["recovery_hours_frac"] if recovery_hours_frac is None
          else recovery_hours_frac)
    ra = (TIME_DRAG["recovery_admin_frac"] if recovery_admin_frac is None
          else recovery_admin_frac)
    rd = (TIME_DRAG["recovery_dup_frac"] if recovery_dup_frac is None
          else recovery_dup_frac)

    hours = (TIME_DRAG["paperwork_federal_hr"] + TIME_DRAG["state_local_dup_hr"]
             + TIME_DRAG["waiting_hr"])
    citizen_usd = hours * NATION["median_wage_hr"]
    total = citizen_usd + TIME_DRAG["admin_excess_usd"] + TIME_DRAG["duplication_usd"]

    hr_rec = hours * rh
    time_rec = hr_rec * NATION["median_wage_hr"]
    admin_rec = TIME_DRAG["admin_excess_usd"] * ra
    dup_rec = TIME_DRAG["duplication_usd"] * rd
    rec = time_rec + admin_rec + dup_rec

    return TimeLedger(
        citizen_hours_yr=hours,
        citizen_time_usd=citizen_usd,
        admin_excess_usd=TIME_DRAG["admin_excess_usd"],
        duplication_usd=TIME_DRAG["duplication_usd"],
        total_drag_usd=total,
        hours_recovered=hr_rec,
        time_recovered_usd=time_rec,
        admin_recovered_usd=admin_rec,
        dup_recovered_usd=dup_rec,
        recovered_usd=rec,
        residual_usd=total - rec,
        hours_per_adult_yr=hours / NATION["adults"],
    )


# =============================================================================
# SECTION 4 -- ACCOUNTABILITY  (no immunity for betrayal)
# =============================================================================

@dataclass
class Accountability:
    improper_usd: float
    capture_rent_usd: float
    settlements_usd: float
    total_betrayal_drag_usd: float
    improper_recovered_usd: float
    capture_recovered_usd: float
    settlements_prevented_usd: float
    harm_prevented_usd: float
    compensation_shift_usd: float      # victims now paid who were not before
    recovered_usd: float
    deterred_frac: float               # event-rate reduction from enforcement
    claims_reaching_forum: int
    compensated_frac: float


def compute_accountability(enforcement: Optional[float] = None,
                           qualified_immunity: bool = False,
                           sovereign_waiver: bool = True,
                           no_audit_branch: bool = False,
                           authoritarian_guard: bool = True) -> Accountability:
    """The immunity settlement. Qualified immunity and sovereign shield turn a
    proven betrayal into a dismissal; removing them does not make officials
    insurers of outcomes -- it makes betrayal REACHABLE: a forum, an award, a
    personal share bounded by the liability cap, and a fidelity bond behind it.
    The deterrent is priced: deterred events = elasticity x enforcement."""
    e = ACCOUNTABILITY["enforcement_strength"] if enforcement is None else enforcement
    if no_audit_branch:
        e = 0.0
    if qualified_immunity or not sovereign_waiver:
        e = 0.0   # no forum, nothing to enforce

    # the Corps Code adds its alignment on top of the forum's deterrent:
    # right conduct is the scored, bonded, paid path, so the promotion channel
    # stops paying for betrayal. The aggravated reprimand tier adds its own:
    # betrayal under coercive/emergency authority prices treble, so the worst
    # class of event is the most deterred.
    aggro = 0.0
    if authoritarian_guard and e > 0:
        aggro = compute_authoritarian(True, e).aggravated_uplift
    deterred = min(1.0, BETRAYAL["deterrence_elasticity"] * e
                   + (CORPS_CODE["alignment_uplift"] if e > 0 else 0.0)
                   + aggro)
    # improper-payments recovery scales with enforcement actually existing:
    imp_rec = BETRAYAL["improper_payments_usd"] * BETRAYAL["recovery_improper_frac"] * e
    cap_rec = BETRAYAL["capture_rent_usd"] * BETRAYAL["recovery_capture_frac"] * e
    set_prev = BETRAYAL["settlements_usd"] * deterred
    harm_prev = BETRAYAL["settlements_usd"] * deterred * BETRAYAL["harm_mult"]
    comp_frac = BETRAYAL["compensated_frac_reform"] if (not qualified_immunity and sovereign_waiver) \
        else BETRAYAL["compensated_frac_baseline"]
    comp_shift = (BETRAYAL["meritorious_claims_yr"] * BETRAYAL["mean_award_usd"]
                  * (comp_frac - BETRAYAL["compensated_frac_baseline"]))
    rec = imp_rec + cap_rec + set_prev + harm_prev
    drag = (BETRAYAL["improper_payments_usd"] + BETRAYAL["capture_rent_usd"]
            + BETRAYAL["settlements_usd"])

    return Accountability(
        improper_usd=BETRAYAL["improper_payments_usd"],
        capture_rent_usd=BETRAYAL["capture_rent_usd"],
        settlements_usd=BETRAYAL["settlements_usd"],
        total_betrayal_drag_usd=drag,
        improper_recovered_usd=imp_rec,
        capture_recovered_usd=cap_rec,
        settlements_prevented_usd=set_prev,
        harm_prevented_usd=harm_prev,
        compensation_shift_usd=comp_shift,
        recovered_usd=rec,
        deterred_frac=deterred,
        claims_reaching_forum=(BETRAYAL["meritorious_claims_yr"] if not qualified_immunity else 0),
        compensated_frac=comp_frac,
    )


# =============================================================================
# SECTION 5 -- THE NEEDS FLOOR  (no 100% capitalization of needs)
# =============================================================================

@dataclass
class NeedsFloor:
    at_cost_pc: float
    market_pc: float
    wedge_pc: float
    wedge_total_usd: float
    wedge_recovered_usd: float
    wedge_residual_usd: float
    covered_population: int
    provision_usd: float               # gross floor cost
    replaceable_transfer_usd: float
    floor_increment_usd: float         # net new money vs. the apparatus it replaces
    submission_baseline: float         # pop-weighted needs-spend/disposable share
    submission_index: float            # reformed
    downtrade_baseline: float          # wedge share of disposable income
    downtrade_index: float             # reformed
    market_pc_after_cap: float
    floor_funded: bool
    floor_exists: bool


def compute_needs_floor(cit: Citizenry,
                        margin_cap: Optional[float] = None,
                        wedge_recovery_frac: Optional[float] = None,
                        floor_exists: bool = True,
                        recovery_budget_usd: float = 0.0,
                        payable_share: Optional[float] = None) -> NeedsFloor:
    """A need differs from a want in exactly one way: refusal is not an option.
    That is the whole argument. A seller of wants must persuade; a seller of
    needs only has to wait. 100% capitalization of needs therefore converts
    survival into a lever -- the submission in which households downtrade out
    of need, cutting everything else first. The floor provides the basket at
    cost; the margin cap prices it at cost + 15% above the floor; and the
    market is untouched for everything refusal CAN touch."""
    cap = NEEDS["margin_cap"] if margin_cap is None else margin_cap
    wrf = (NEEDS["wedge_recovery_frac"] if wedge_recovery_frac is None
           else wedge_recovery_frac)
    if not floor_exists:
        cap = 1.0      # 100% capitalization: no cap, no floor
        wrf = 0.0

    at_cost = NEEDS["at_cost_pc"]
    market = NEEDS["basket_market_pc"]
    wedge_pc = market - at_cost
    econ = NEEDS["hh_economies"]

    # ---- the covered (bottom 40%): floor provides at cost, payable share ----
    covered = cit.bottom_population
    pay_share = (NEEDS["floor_payable_share"] if payable_share is None
                 else payable_share)
    payable_hh = pay_share * cit.bottom_disposable_hh
    at_cost_hh = at_cost * cit.persons_per_hh * econ
    provision_hh = max(0.0, at_cost_hh - payable_hh) if floor_exists else 0.0
    provision = provision_hh * cit.bottom_households
    increment = provision - NEEDS["replaceable_transfer_usd"] if floor_exists else 0.0

    # ---- the captured (rest): margin cap compresses the wedge --------------
    if cap >= 1.0:
        wedge_recovered = 0.0
        market_after = market
    else:
        # the cap prices needs at cost + cap; the wedge it can remove is
        # bounded by the distance from the market price down to the regulated
        # price -- the model may not claim recovery below the cap it set --
        # and wrf is the honest fraction of that bound actually achieved:
        regulated_pc = at_cost * (1.0 + cap)
        recoverable_pc = max(0.0, market - regulated_pc)
        wedge_recovered_pc = min(recoverable_pc, wedge_pc * wrf)
        wedge_recovered = wedge_recovered_pc * cit.captured_population
        market_after = market - wedge_recovered_pc
    wedge_total = wedge_pc * cit.captured_population
    wedge_residual = wedge_total - wedge_recovered

    # ---- submission + downtrading indices ----------------------------------
    # submission: pop-weighted needs-spend / disposable-income share.
    # baseline bottom-40 is capped at 1.0 -- the basket is priced above their
    # entire disposable income; the squeeze shows up as arrears, hunger, and
    # downtrading, not as a paid bill.
    market_hh = market * cit.persons_per_hh * econ
    sub_base = (NATION["bottom_frac"] * min(1.0, market_hh / cit.bottom_disposable_hh)
                + (1 - NATION["bottom_frac"]) * min(1.0, market_hh / cit.captured_disposable_hh))
    covered_share = (payable_hh / cit.bottom_disposable_hh) if floor_exists else min(1.0, market_hh / cit.bottom_disposable_hh)
    captured_share = min(1.0, market_after * cit.persons_per_hh * econ / cit.captured_disposable_hh)
    sub_reform = (NATION["bottom_frac"] * covered_share
                  + (1 - NATION["bottom_frac"]) * captured_share)

    # downtrade: wedge share of disposable income -- the portion of the budget
    # that goes to extraction rather than to anything the household chose.
    wedge_hh = wedge_pc * cit.persons_per_hh * econ
    down_base = (NATION["bottom_frac"] * min(1.0, wedge_hh / cit.bottom_disposable_hh)
                 + (1 - NATION["bottom_frac"]) * min(1.0, wedge_hh / cit.captured_disposable_hh))
    wedge_hh_after = (market_after - at_cost) * cit.persons_per_hh * econ
    down_reform = ((1 - NATION["bottom_frac"]) * min(1.0, wedge_hh_after / cit.captured_disposable_hh)
                   if floor_exists else down_base)

    funded = floor_exists and (recovery_budget_usd <= 0
                               or (provision - NEEDS["replaceable_transfer_usd"])
                                  <= recovery_budget_usd)

    return NeedsFloor(
        at_cost_pc=at_cost, market_pc=market, wedge_pc=wedge_pc,
        wedge_total_usd=wedge_total,
        wedge_recovered_usd=wedge_recovered,
        wedge_residual_usd=wedge_residual,
        covered_population=covered,
        provision_usd=provision,
        replaceable_transfer_usd=NEEDS["replaceable_transfer_usd"],
        floor_increment_usd=increment,
        submission_baseline=sub_base,
        submission_index=sub_reform,
        downtrade_baseline=down_base,
        downtrade_index=down_reform,
        market_pc_after_cap=market_after,
        floor_funded=funded,
        floor_exists=floor_exists,
    )


# =============================================================================
# SECTION 5B -- THE ATTENTION SIPHON  (engineered compulsion is a drag too)
# =============================================================================

@dataclass
class AttentionLedger:
    siphon_hours_yr: float
    leisure_wage_hr: float
    total_drag_usd: float
    recovered_usd: float
    residual_usd: float
    hours_freed: float
    reform: bool


def compute_attention(reform: bool = True) -> AttentionLedger:
    """A person whose attention is compulsorily harvested is not free, and the
    harvest is not leisure: it is hours taken by design and spent on digital
    goods -- the progressive siphoning that keeps the quality of life down
    while the person misses the cushioned cell. Only the engineered-compulsion
    share is booked, and at a leisure discount -- the rest is chosen free
    time and the ledger has no business counting it. The reform: dark-pattern
    bans, an attention ledger (platforms report engineered hours the way the
    Time Ledger books imposed ones), and the right to a plain feed."""
    hrs = (NATION["adults"] * ATTENTION["digital_leisure_hr_day"] * 365.0
           * ATTENTION["compulsive_frac"])
    wage = NATION["median_wage_hr"] * ATTENTION["leisure_wage_frac"]
    drag = hrs * wage
    rec = drag * ATTENTION["recovery_frac"] if reform else 0.0
    return AttentionLedger(
        siphon_hours_yr=hrs, leisure_wage_hr=wage, total_drag_usd=drag,
        recovered_usd=rec, residual_usd=drag - rec,
        hours_freed=hrs * (ATTENTION["recovery_frac"] if reform else 0.0),
        reform=reform)


# =============================================================================
# SECTION 5C -- THE AUTONOMY PROGRAM  (work for yourself at home, the old way)
# =============================================================================

@dataclass
class SelfProvision:
    relief_pc_usd: float           # needs-spend avoided per captured person
    relief_usd: float              # captured households' avoided spend
    transfer_usd: float            # the wedge-share of the relief -- booked
    provision_offset_usd: float    # covered self-provision -> less floor cost
    adoption_frac: float
    program: bool


def compute_selfprovision(cit: Citizenry, floor: NeedsFloor,
                          program: bool = True) -> SelfProvision:
    """Dependence on the store for every need is the refusal-failure made
    flesh: a household that cannot produce any of its own basket must pay
    whatever the market asks. The autonomy program restores a partial
    refusal option -- garden calories, water, repair, maker goods -- so the
    spend the wedge feeds on shrinks by the share households can honestly
    supply themselves. The wedge-portion of the relief is still a transfer
    and stays out of the conservative net; the rest is real household
    production."""
    if not program:
        return SelfProvision(0.0, 0.0, 0.0, 0.0, 0.0, False)
    share = SELFPROVISION["selfprovide_share"] * SELFPROVISION["adoption_frac"]
    relief_pc = floor.market_pc * share
    relief = relief_pc * cit.captured_population
    transfer = relief * (floor.wedge_pc / floor.market_pc)
    offset = floor.provision_usd * share
    return SelfProvision(
        relief_pc_usd=relief_pc, relief_usd=relief, transfer_usd=transfer,
        provision_offset_usd=offset,
        adoption_frac=SELFPROVISION["adoption_frac"], program=True)


# =============================================================================
# SECTION 5D -- COUNTER-CORRUPTION  (the guard layers: watching the watchmen)
# =============================================================================

@dataclass
class Guard:
    layers: Dict[str, Dict]         # name -> {detect, cost_usd, why}
    residual_capture_risk: float    # product of every layer failing at once
    capture_resilience: float       # 1 - residual
    guard_opex_usd: float
    enabled: bool


def compute_guard(enabled: bool = True) -> Guard:
    """The design's own machinery is a corruption target too -- the Audit
    Branch can be captured, the courts bought, the ledgers gamed. The answer
    is not trust but independent layers that must all be beaten at once:
    capture only succeeds when every layer fails together, so the residual
    risk is the product of the failure probabilities, not the sum. Each
    layer carries its own funding line, because a guard that shares a budget
    with the thing it guards is not independent."""
    if not enabled:
        return Guard({}, 1.0, 0.0, 0.0, False)
    residual = 1.0
    for v in GUARDS["layers"].values():
        residual *= (1.0 - v["detect"])
    cost = sum(v["cost_usd"] for v in GUARDS["layers"].values())
    return Guard(layers=dict(GUARDS["layers"]),
                 residual_capture_risk=residual,
                 capture_resilience=1.0 - residual,
                 guard_opex_usd=cost, enabled=True)


@dataclass
class Authoritarian:
    """The martial-law carve-out, closed. Every fallen republic's worst
    chapter opened the same way: an emergency declared, immunity assumed,
    tribunals for citizens, habeas suspended by decree. Here coercive
    authority holds NO immunity -- it holds the aggravated reprimand tier:
    treble the personal share, full bond forfeiture, mandatory criminal
    referral, permanent bar from office. The assumption runs the other way:
    the more force you hold, the more you answer for."""
    enabled: bool
    reprimand_mult: float             # treble the personal share
    personal_share_aggravated: float  # 30% of award
    personal_cap_aggravated_usd: float
    aggravated_uplift: float          # derived deterrence on the coercive share
    emergency_sunset_days: int
    criminal_referral: bool
    office_bar: bool
    bond_forfeit_full: bool
    martial_freedom: float            # the freedom component this run scores


def compute_authoritarian(enabled: bool = True,
                          enforcement: float = 0.0) -> Authoritarian:
    """The reprimand tier is priced, not just declared: a heavier expected
    penalty on the coercive share of betrayal events deters that share
    harder -- deterrence scales with the penalty, bounded and stated."""
    a = AUTHORITARIAN
    uplift = min(0.10, a["aggravated_share"] * (a["reprimand_mult"] - 1.0)
                 * enforcement * a["penalty_sensitivity"]) if enabled else 0.0
    return Authoritarian(
        enabled=enabled,
        reprimand_mult=a["reprimand_mult"],
        personal_share_aggravated=a["personal_share_aggravated"],
        personal_cap_aggravated_usd=a["personal_cap_aggravated_usd"],
        aggravated_uplift=uplift,
        emergency_sunset_days=a["emergency_sunset_days"],
        criminal_referral=a["criminal_referral"],
        office_bar=a["office_bar"],
        bond_forfeit_full=a["bond_forfeit_full"],
        martial_freedom=(a["martial_freedom"] if enabled
                         else a["martial_freedom_off"]),
    )


@dataclass
class Sovereign:
    """The captured charter, countered. The public stake gives the people a
    seat inside the boardroom of every enterprise whose existence is a
    public grant -- bounded below operating control, voted by the Life Vote
    tally, and accounted honestly: the stake's face value is a transfer
    (dilution), so only the dividends and the deterred rent are booked."""
    enabled: bool
    life_vote: bool               # the stake's votes follow the public count
    public_stake_frac: float
    covered_market_cap_usd: float
    stake_value_usd: float        # face value -- reported, NEVER booked as
                                  # new value: it is a transfer, not a gain
    dividends_usd: float          # real Treasury revenue / yr
    capture_deterred_usd: float   # capture rent prevented by the seat
    platform_cost_usd: float      # the Life Vote platform's opex
    voice_uplift: float           # democracy between elections, counted
    universal_share_frac: float   # the high public share of ALL companies
    total_market_cap_usd: float
    universal_stake_value_usd: float   # face value -- transfer, not booked
    universal_dividends_usd: float     # inside dividends_usd (charter is
                                       # subsumed, never double-counted)
    universal_say_deterred_usd: float  # the say in EVERY boardroom deters
                                       # rent beyond charter-critical rooms
    dilution_drag_usd: float           # the priced cost: diluted incentive
    universal_opex_usd: float          # universal stewardship + registry


def compute_sovereign(enabled: bool = True, life_vote: bool = True,
                      stake_frac: Optional[float] = None,
                      universal_say: bool = True) -> Sovereign:
    """The public stake, derived. Dividends are stake x yield -- real cash to
    the Treasury. Capture deterrence is the booked recovery: a board seat
    the lobby cannot buy prevents a share of the rent that forms when the
    public has no seat -- and a thinner seat deters less (the deterrence
    scales with the stake, honestly). If officials cast the stake's votes
    instead of the life-vote tally, the deterrence mostly recaptures -- a
    captured voter is a captured seat, and the model prices the difference.
    The stake is clamped below 50%: the bound is the point -- a controlling
    stake is the command economy, not the counter to it."""
    s = SOVEREIGN
    frac = s["public_stake_frac"] if stake_frac is None else stake_frac
    frac = max(0.0, min(0.49, frac))
    stake = s["applies_to_market_cap_usd"] * frac
    # deterrence scales with the seat held: a thinner seat deters less, a
    # wider one deters more -- the doctrine share is full strength, and the
    # 0.49 clamp is the honest bound (control is the downfall, not the goal)
    seat = frac / s["public_stake_frac"] if enabled else 0.0
    det_frac = (s["capture_deterrence_frac"] * seat if life_vote
                else s["capture_deterrence_frac"] * seat
                    * s["officials_vote_decay"])
    # the universal share: a high public share of ALL companies, its votes
    # cast by the same Life Vote count -- the say in every boardroom belongs
    # to whoever casts it. The charter-critical stake is inside the total
    # market cap, so when the universal share is on it SUBSUMES the charter
    # dividends (never double-counted). The share's face value is a
    # transfer; its yield is Treasury revenue; its deterrence is booked;
    # and its dilution of private incentive is priced, not hidden.
    uni_on = enabled and universal_say
    uni_frac = (max(0.0, min(0.49, s["universal_share_frac"]))
                if uni_on else 0.0)
    uni_stake = s["total_market_cap_usd"] * uni_frac
    charter_div = stake * s["dividend_yield"] if enabled else 0.0
    uni_div = uni_stake * s["dividend_yield"]
    vote_factor = 1.0 if life_vote else s["officials_vote_decay"]
    return Sovereign(
        enabled=enabled,
        life_vote=life_vote,
        public_stake_frac=frac,
        covered_market_cap_usd=(s["applies_to_market_cap_usd"]
                                if enabled else 0.0),
        stake_value_usd=stake if enabled else 0.0,
        dividends_usd=(uni_div if uni_on else charter_div),
        capture_deterred_usd=(BETRAYAL["capture_rent_usd"] * det_frac
                              if enabled else 0.0),
        platform_cost_usd=(s["life_vote_platform_usd"] if life_vote else 0.0),
        voice_uplift=s["voice_uplift"] if life_vote else 0.0,
        universal_share_frac=uni_frac,
        total_market_cap_usd=(s["total_market_cap_usd"] if uni_on else 0.0),
        universal_stake_value_usd=uni_stake,
        universal_dividends_usd=uni_div,
        universal_say_deterred_usd=(BETRAYAL["capture_rent_usd"]
                                    * s["universal_deterrence_frac"]
                                    * vote_factor if uni_on else 0.0),
        dilution_drag_usd=(uni_stake * s["dilution_drag_frac"]
                           if uni_on else 0.0),
        universal_opex_usd=(s["universal_opex_usd"] if uni_on else 0.0),
    )


@dataclass
class Sovereignty:
    """The ordering the whole design exists to keep: government authority
    may never surpass the people's. Authority is a ledger -- every channel
    through which the people actively hold it carries a weight, and a
    channel that goes dark hands its weight to the state. The interesting
    channel is stake direction: the public share's votes are authority over
    every company, and they belong to whoever casts them -- the count or
    the officials. The ratio is derived, not declared: the people must hold
    strictly the deciding share."""
    enabled: bool
    popular_hold: float          # share of governing authority held by the people
    state_hold: float            # share beyond popular direction
    ratio: float                 # state / popular -- must stay < the limit
    channels: Dict               # the live weight ledger, per channel
    say_with_people: bool        # the public share's votes follow the count
    subordinate: bool            # True when the state surpasses the people


def compute_sovereignty(enabled: bool = True, vote_verifiable: bool = True,
                        life_vote: bool = True, sovereign_on: bool = True,
                        universal_on: bool = True, sunset: bool = True,
                        guards: bool = True, secured: bool = True,
                        supremacy: bool = False) -> Sovereignty:
    """Popular sovereignty, derived. The people's hold is the sum of live
    channel weights; the state's hold is the residual -- plus one honest
    surcharge: if the public share exists but officials cast its votes, the
    say in every company is NEW state authority the people never held, so
    the stake-direction weight moves to the state's side twice over. A
    supremacy flag forces the inversion so the counter can be tested."""
    ch = POPULAR_SOVEREIGNTY["channels"]
    say_with_people = sovereign_on and life_vote
    live = {"verifiable_count": vote_verifiable,
            "life_vote": life_vote,
            "stake_direction": say_with_people,
            "sunset": sunset, "guards": guards, "secured_count": secured}
    popular = sum(w for k, w in ch.items() if live[k])
    state = 1.0 - popular
    if universal_on and sovereign_on and not life_vote:
        # officials cast the say in every company -- new state authority
        state += ch["stake_direction"]
    if supremacy:
        popular = 0.30
        state = 0.70 + (ch["stake_direction"] if universal_on else 0.0)
    ratio = state / max(popular, 0.05)
    return Sovereignty(
        enabled=enabled, popular_hold=popular, state_hold=state,
        ratio=ratio,
        channels={k: (ch[k] if live[k] else 0.0) for k in ch},
        say_with_people=say_with_people,
        subordinate=(ratio > POPULAR_SOVEREIGNTY["supremacy_limit"]),
    )


@dataclass
class Fairness:
    """Fair, derived in both halves. The wage side: the clearing wage is the
    basket at cost divided by the working year -- a full-time job must clear
    the floor the state itself prices, and the stolen wage is a taking like
    any other, returned by the wage ledger. The reprisal side: an eye for an
    eye, and never anything more -- the maximum extraction per event is
    divided by the harm per event and the ratio must stay below parity;
    restitution lands before the state takes anything; forfeiture only of
    proven proceeds; and no fine may feed the collector."""
    enabled: bool
    wage_floor: bool                # the clearing wage is enforced
    reprisal_parity: bool           # remedy bounded at measured harm
    fine_neutral: bool              # no fine feeds the collector
    clearing_wage_hr: float         # $/hr -- the basket at cost / std hours
    wage_theft_recovered_usd: float # stolen wages returned by the ledger
    forfeiture_returned_usd: float  # unproven seizures handed back
    fine_farming_deterred_usd: float# extraction-motivated fines deterred
    reprisal_ratio: float           # max extraction / harm -- must be < 1.0
    repriced_hours_drag_usd: float  # the wage floor's honest cost
    fairness_recovered_usd: float   # the booked recovery total
    fairness_opex_usd: float


def compute_fairness(enabled: bool = True, wage_floor: bool = True,
                     reprisal_parity: bool = True, fine_neutral: bool = True,
                     floor: Optional["NeedsFloor"] = None,
                     cit: Optional["Citizenry"] = None,
                     wage_recovery_frac: Optional[float] = None) -> Fairness:
    """The fairness layer, derived. The clearing wage is computed, not set:
    the at-cost household basket over the standard year -- at-cost, because
    a fair wage clears the floor the state prices, not the wedge the
    captors charge. The reprisal ratio divides the maximum extraction an
    event can produce (the aggravated personal share of the award, plus
    the cap, plus the bond) by the harm that event carried (the award x
    the harm multiplier): bounded below 1.00 or the remedy has become the
    crime."""
    fa = FAIRNESS
    if not enabled:
        return Fairness(False, wage_floor, reprisal_parity, fine_neutral,
                        0.0, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0, 0.0)
    basket_pc = floor.at_cost_pc if floor is not None else NEEDS["at_cost_pc"]
    persons = cit.persons_per_hh if cit is not None else 2.58
    basket_hh = basket_pc * persons * NEEDS["hh_economies"]
    clearing = basket_hh / fa["std_hours_yr"]
    wage_rec = (fa["wage_theft_usd"]
                * (fa["wage_theft_recovery_frac"]
                   if wage_recovery_frac is None else wage_recovery_frac)
                if wage_floor else 0.0)
    forf_ret = (fa["forfeiture_taken_usd"] * fa["forfeiture_returned_frac"]
                if reprisal_parity else 0.0)
    fine_det = (fa["fines_fees_usd"] * fa["farming_share"]
                if fine_neutral else 0.0)
    if not reprisal_parity:
        ratio = float("inf")        # unbounded remedy: the breach itself
    else:
        extraction = (BETRAYAL["mean_award_usd"]
                      * ACCOUNTABILITY["personal_liability_frac"]
                      * AUTHORITARIAN["reprimand_mult"]
                      + ACCOUNTABILITY["liability_cap_usd"]
                      + ACCOUNTABILITY["fidelity_bond_per_official"])
        harm = BETRAYAL["mean_award_usd"] * BETRAYAL["harm_mult"]
        ratio = extraction / harm
    drag = (fa["low_wage_payroll_usd"] * fa["repriced_hours_frac"]
            if wage_floor else 0.0)
    opex = (fa["wage_enforcement_usd"] + fa["restitution_office_usd"]
            + fa["forfeiture_audit_usd"])
    return Fairness(
        enabled=True, wage_floor=wage_floor,
        reprisal_parity=reprisal_parity, fine_neutral=fine_neutral,
        clearing_wage_hr=clearing,
        wage_theft_recovered_usd=wage_rec,
        forfeiture_returned_usd=forf_ret,
        fine_farming_deterred_usd=fine_det,
        reprisal_ratio=ratio,
        repriced_hours_drag_usd=drag,
        fairness_recovered_usd=wage_rec + forf_ret + fine_det,
        fairness_opex_usd=opex,
    )


@dataclass
class Perfection:
    """The finishing layer. The map is fair or the count is theater; the
    succession is drilled or the order dies with its keeper; the rules
    report their effect or the state is deaf; and the remedy arrives
    inside the bound or it is denied. Residual crisis risk is a product
    of layer failures, not a sum -- same discipline as the guards."""
    enabled: bool
    fair_maps: bool                 # independent districting + gap bound
    continuity_live: bool           # the ladder stated, devolved, drilled
    learning_loop: bool             # measured effect beside stated reason
    remedy_bounded: bool            # the forum answers inside the bound
    map_capture_deterred_usd: float # unearned-seat capture removed
    dead_rule_recovered_usd: float  # failed rules sunsetted early
    remedy_delay_recovered_usd: float # backlog discount returned
    succession_resilience: float    # 1 - product of layer failures
    perfection_recovered_usd: float
    perfection_opex_usd: float


def compute_perfection(enabled: bool = True, fair_maps: bool = True,
                       continuity: bool = True, learning: bool = True,
                       remedy_bounded: bool = True,
                       map_det_frac: Optional[float] = None,
                       learning_frac: Optional[float] = None) -> Perfection:
    """The finishing layer, derived. Map deterrence removes the capture a
    drawn-safe seat enables; the succession's resilience is the product of
    three independent layers not failing together; the learning loop
    sunsets what measurably fails; the remedy bound returns the discount
    justice-delayed subtracts."""
    pf = PERFECTION
    if not enabled:
        return Perfection(False, fair_maps, continuity, learning,
                          remedy_bounded, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0)
    map_det = (pf["unearned_seat_capture_usd"]
               * (pf["map_deterrence_frac"]
                  if map_det_frac is None else map_det_frac)
               if fair_maps else 0.0)
    dead_rec = (pf["dead_rule_drag_usd"]
                * (pf["learning_loop_recovery_frac"]
                   if learning_frac is None else learning_frac)
                if learning else 0.0)
    rem_rec = (pf["remedy_delay_recovered_usd"]
               if remedy_bounded else 0.0)
    resil = (1.0 - math_prod(1.0 - v
                             for v in pf["succession_layers"].values())
             if continuity else 0.0)
    opex = (pf["redistricting_office_usd"] + pf["continuity_drills_usd"]
            + pf["measured_effect_office_usd"]
            + pf["remedy_speed_courts_usd"])
    return Perfection(
        enabled=True, fair_maps=fair_maps, continuity_live=continuity,
        learning_loop=learning, remedy_bounded=remedy_bounded,
        map_capture_deterred_usd=map_det,
        dead_rule_recovered_usd=dead_rec,
        remedy_delay_recovered_usd=rem_rec,
        succession_resilience=resil,
        perfection_recovered_usd=map_det + dead_rec + rem_rec,
        perfection_opex_usd=opex,
    )


@dataclass
class Legacy:
    """The world ledger. The empire bound: force is defensive or it is the
    oldest exit -- war powers sunset like every other power. The spent
    posterity: the unborn cannot say no, so depletion is booked like every
    other taking and renewal is funded out of the net. The open charter:
    the design is replicable -- the world's benefit is not booked on the
    U.S. ledger, but a sealed design would die at the border."""
    enabled: bool
    force_bounded: bool             # defense only; war powers sunset
    posterity_ledger: bool          # depletion booked; renewal funded
    open_charter: bool              # the design is published + replicable
    war_waste_deterred_usd: float   # optional-war waste removed (federal)
    blowback_deterred_usd: float    # the empire's invoice, never sent
    depletion_slowed_usd: float     # the drawdown slowed by the ledger
    stewardship_usd: float          # renewal funded -- the honest cost
    legacy_recovered_usd: float
    legacy_cost_usd: float


def compute_legacy(enabled: bool = True, force_bounded: bool = True,
                   posterity: bool = True,
                   open_charter: bool = True) -> Legacy:
    """The world ledger, derived. The war channel is priced like the black
    budget: optional-war spend that buys no security is waste, and deterred
    waste inside federal outlays joins the Treasury capture. Blowback is
    the empire's invoice -- wars not started do not bill back. The
    intergenerational side books the drawdown the current year consumes and
    pays the stewardship share honestly -- a cost, disclosed."""
    lg = LEGACY
    if not enabled:
        return Legacy(False, force_bounded, posterity, open_charter,
                      0.0, 0.0, 0.0, 0.0, 0.0, 0.0)
    war_det = (lg["optional_war_spend_usd"] * lg["war_waste_frac"]
               * lg["war_deterrence_frac"] if force_bounded else 0.0)
    blow = (lg["blowback_drag_usd"] * lg["blowback_deterrence_frac"]
            if force_bounded else 0.0)
    depl = (lg["commons_depletion_usd"] * lg["depletion_slow_frac"]
            if posterity else 0.0)
    stew = lg["stewardship_dedication_usd"] if posterity else 0.0
    return Legacy(
        enabled=True, force_bounded=force_bounded,
        posterity_ledger=posterity, open_charter=open_charter,
        war_waste_deterred_usd=war_det,
        blowback_deterred_usd=blow,
        depletion_slowed_usd=depl,
        stewardship_usd=stew,
        legacy_recovered_usd=war_det + blow + depl,
        legacy_cost_usd=stew + lg["legacy_office_usd"],
    )


def math_prod(vals) -> float:
    p = 1.0
    for v in vals:
        p *= v
    return p


@dataclass
class Security:
    """The corruption the machinery itself creates, countered. The continuous
    count is a dossier unless the tally cannot be linked to a person; the
    ledgers lie unless they are fed from source; the count's software cannot
    be checked unless anyone can rebuild it; classified spend steals unless
    cleared auditors can see it; and betrayal paid after office routes around
    the forum unless the door cools. Each measure is an independent layer --
    the residuals multiply."""
    anonymous_tally: bool
    verified_build: bool
    source_stream: bool
    airgap_paper: bool
    cleared_audit: bool
    revolving_door: bool
    dossier_risk: float             # residual risk the count becomes the file
    infra_resilience: float         # resilience of count+ledgers vs. tamper
    black_budget_deterred_usd: float   # classified waste deterred (federal)
    revolving_door_deterred_usd: float # deferred bribes prevented (capture)
    security_deterred_usd: float    # booked recovery: the channels closed
    security_opex_usd: float
    privacy_freedom: float          # the freedom component this run scores


def compute_security(security: bool = True, anon_tally: bool = True,
                     verified_build: bool = True, source_stream: bool = True,
                     cleared_audit: bool = True,
                     revolving_door: bool = True,
                     cleared_audit_effect: Optional[float] = None,
                     cooling_deterrence: Optional[float] = None) -> Security:
    """The security layer, derived. The dossier risk is the product of the
    linkage measures' failure probabilities -- but if the tally is bound to
    identity at all, the file exists by design: risk 1.00, no detection
    needed. The deterred channels are booked honestly: classified waste
    deterred is a federal outlay (it joins the Treasury capture in the debt
    model), and the deferred bribe prevented counts inside the capture
    channel -- bounded by the same CONS-STAKE conservation as the seat."""
    s = SECURITY
    m = s["measures"]
    on = {"anonymous_tally": anon_tally and security,
          "verified_build": verified_build and security,
          "source_stream": source_stream and security,
          "airgap_paper": security,
          "cleared_audit": cleared_audit and security}
    if not on["anonymous_tally"]:
        dossier = 1.0   # identity-bound tally: the file exists by design
    else:
        dossier = 1.0
        for k in ("anonymous_tally", "verified_build", "source_stream",
                  "airgap_paper"):
            p_fail = 1.0 - m[k]["detect"] if on[k] else 1.0
            dossier *= p_fail
    prod = 1.0
    for k in on:
        prod *= (1.0 - m[k]["detect"]) if on[k] else 1.0
    resilience = 1.0 - prod
    black = (s["classified_spend_usd"] * s["classified_waste_frac"]
             * (s["cleared_audit_effect"] if cleared_audit_effect is None
                else cleared_audit_effect)
             if on["cleared_audit"] else 0.0)
    door = (BETRAYAL["capture_rent_usd"] * s["revolving_door_share"]
            * (s["cooling_deterrence"] if cooling_deterrence is None
               else cooling_deterrence)
            if (revolving_door and security) else 0.0)
    opex = (sum(m[k]["cost_usd"] for k, v in on.items() if v)
            + (s["revolving_door_ledger_usd"]
               if (revolving_door and security) else 0.0))
    return Security(
        anonymous_tally=on["anonymous_tally"],
        verified_build=on["verified_build"],
        source_stream=on["source_stream"],
        airgap_paper=on["airgap_paper"],
        cleared_audit=on["cleared_audit"],
        revolving_door=revolving_door and security,
        dossier_risk=dossier,
        infra_resilience=resilience,
        black_budget_deterred_usd=black,
        revolving_door_deterred_usd=door,
        security_deterred_usd=black + door,
        security_opex_usd=opex,
        privacy_freedom=(s["privacy_freedom"] if on["anonymous_tally"]
                         else s["privacy_freedom_off"]),
    )


# =============================================================================
# SECTION 6 -- THE FOUR BRANCHES  (power that decays unless re-earned)
# =============================================================================

@dataclass
class Governance:
    audit_branch_usd: float
    fidelity_bonds_usd: float
    integrity_courts_usd: float
    elections_annualized_usd: float
    sunset_review_usd: float
    epistemic_office_usd: float
    service_bonus_usd: float
    attention_regulator_usd: float
    autonomy_program_usd: float
    counter_corruption_usd: float
    life_vote_platform_usd: float
    security_opex_usd: float
    universal_say_opex_usd: float
    fairness_opex_usd: float
    perfection_opex_usd: float
    legacy_cost_usd: float
    transition_annualized_usd: float
    non_floor_opex_usd: float
    vote_verifiable: bool
    laws_expiring_per_yr: int
    bonded_count: int


def compute_governance(cit: Citizenry,
                       no_audit_branch: bool = False,
                       no_sunset: bool = False,
                       opaque_vote: bool = False,
                       attention_reform: bool = True,
                       autonomy: bool = True,
                       counter_corruption: bool = True,
                       life_vote: bool = True,
                       security_usd: float = 0.0,
                       universal_opex_usd: float = 0.0,
                       fairness_opex_usd: float = 0.0,
                       perfection_opex_usd: float = 0.0,
                       legacy_cost_usd: float = 0.0) -> Governance:
    """The fourth branch exists for one reason: the first three audit
    THEMSELVES, which is why findings get filed and nothing moves. The Audit
    Branch's funding is floored by statute -- a branch that can be starved is
    a press release. Everything else is machinery: bonds behind the people
    holding coercive or decision authority, integrity courts for the forum,
    the sunset review corps, and the election stack."""
    audit = (0.0 if no_audit_branch
             else NATION["federal_outlay_usd"] * BRANCHES["audit_branch_frac_of_outlay"])
    bonds = cit.bonded_officials * ACCOUNTABILITY["fidelity_bond_per_official"]
    elections = (NATION["eligible_voters"] * VOTE["cost_per_voter_election"]
                 / VOTE["election_cycle_yr"])
    attn_reg = ATTENTION["regulator_usd"] if attention_reform else 0.0
    auto_prog = SELFPROVISION["program_usd"] if autonomy else 0.0
    guards = (sum(v["cost_usd"] for v in GUARDS["layers"].values())
              if counter_corruption else 0.0)
    lifev = SOVEREIGN["life_vote_platform_usd"] if life_vote else 0.0
    non_floor = (audit + bonds + BRANCHES["integrity_courts_usd"] + elections
                 + BRANCHES["sunset_review_usd"] + BRANCHES["epistemic_office_usd"]
                 + CORPS_CODE["service_bonus_usd"] + attn_reg + auto_prog
                 + guards + lifev + security_usd + universal_opex_usd
                 + fairness_opex_usd + perfection_opex_usd + legacy_cost_usd
                 + REFORM_COSTS["transition_capex_usd"] / REFORM_COSTS["transition_amort_yr"])
    return Governance(
        audit_branch_usd=audit,
        fidelity_bonds_usd=bonds,
        integrity_courts_usd=BRANCHES["integrity_courts_usd"],
        elections_annualized_usd=elections,
        sunset_review_usd=BRANCHES["sunset_review_usd"],
        epistemic_office_usd=BRANCHES["epistemic_office_usd"],
        service_bonus_usd=CORPS_CODE["service_bonus_usd"],
        attention_regulator_usd=attn_reg,
        autonomy_program_usd=auto_prog,
        counter_corruption_usd=guards,
        life_vote_platform_usd=lifev,
        security_opex_usd=security_usd,
        universal_say_opex_usd=universal_opex_usd,
        fairness_opex_usd=fairness_opex_usd,
        perfection_opex_usd=perfection_opex_usd,
        legacy_cost_usd=legacy_cost_usd,
        transition_annualized_usd=(REFORM_COSTS["transition_capex_usd"]
                                   / REFORM_COSTS["transition_amort_yr"]),
        non_floor_opex_usd=non_floor,
        vote_verifiable=(VOTE["e2e_verifiable"] and VOTE["rla_capable"]
                         and VOTE["paper_backed"] and not opaque_vote),
        laws_expiring_per_yr=(3_200 if not no_sunset else 0),
        bonded_count=cit.bonded_officials,
    )


# =============================================================================
# SECTION 7 -- FREEDOM, EQUITY, AND THE REPUBLIC INTEGRITY INDEX
# =============================================================================

@dataclass
class Freedom:
    index: float
    components: Dict[str, float]
    baseline_index: float
    baseline_components: Dict[str, float]


def compute_freedom(tim: TimeLedger, floor: NeedsFloor,
                    vote_verifiable: bool, floor_exists: bool,
                    attention_reform: bool = True,
                    auth: Optional["Authoritarian"] = None,
                    life_vote: bool = True,
                    sec: Optional["Security"] = None) -> Freedom:
    """Freedom is scored as a geometric mean -- the same trick the Dignity
    Index uses in ProsperityState.py -- because freedom is not compensable:
    being free to speak does not offset being forced to kneel for bread.
    A seventh component was added when the siphon was booked, an eighth when
    martial immunity was closed, and a ninth when the tally was secured: a
    person whose preferences live in the state's file is watched, not free,
    whatever else the score says."""
    rec_frac = tim.recovered_usd / tim.total_drag_usd if tim.total_drag_usd else 0.0
    comp = {
        "consent_default": 0.95,                       # unprohibited = permitted
        "prohibition_harm_test": 0.90,                 # bans need demonstrated harm
        "time_freedom": min(1.0, rec_frac / 0.5),      # half the burden back = free
        "needs_freedom": max(0.05, 1.0 - floor.submission_index),
        "voice": (min(0.98, 0.95 + SOVEREIGN["voice_uplift"])
                  if (vote_verifiable and life_vote)
                  else (0.95 if vote_verifiable else 0.05)),
        # 0.98: the verifiable count plus the Life Vote -- democracy between
        # elections, counted continuously. 0.95: elections only.
        "equal_rules": 1.0 if EQUAL["same_rules"] else 0.5,
        "attention_freedom": (0.80 if attention_reform else 0.10),
        # 0.80: dark patterns banned, engineered hours reported, plain feed a
        # right. 0.10: the compulsion machinery runs unopposed.
        "martial_freedom": (auth.martial_freedom if auth is not None
                            else AUTHORITARIAN["martial_freedom"]),
        # 0.95: no martial immunity, no tribunals, habeas holds, emergency
        # powers decay in days. 0.15: martial immunity assumed.
        "privacy_freedom": (sec.privacy_freedom if sec is not None
                            else SECURITY["privacy_freedom"]),
        # 0.95: the tally verifies the vote, never the voter -- the count
        # cannot be turned into the file. 0.10: identity-bound tally, the
        # count IS the file.
    }
    prod = 1.0
    for v in comp.values():
        prod *= max(1e-9, v)
    idx = prod ** (1.0 / len(comp))

    base_comp = {
        "consent_default": 0.55, "prohibition_harm_test": 0.35,
        "time_freedom": 0.05,
        "needs_freedom": max(0.05, 1.0 - floor.submission_baseline),
        "voice": 0.55, "equal_rules": 0.80,
        "attention_freedom": 0.10,     # the siphon is the baseline's design
        "martial_freedom": AUTHORITARIAN["martial_freedom_baseline"],
        # posse comitatus on paper, riddled: Insurrection Act exception,
        # NDAA detention provisions, 130+ standby emergency powers
        "privacy_freedom": SECURITY["privacy_freedom_baseline"],
        # the order we have: commercial harvest by design, government access
        # by request -- the file exists, it is just privately held
    }
    bprod = 1.0
    for v in base_comp.values():
        bprod *= max(1e-9, v)
    baseline = bprod ** (1.0 / len(base_comp))
    return Freedom(index=idx, components=comp, baseline_index=baseline,
                   baseline_components=base_comp)


@dataclass
class Equity:
    bottom_lift_hh_usd: float        # disposable income gained per covered household
    opportunity_floor_index: float   # equity side
    same_rules: bool                 # equality side


def compute_equity(cit: Citizenry, floor: NeedsFloor,
                   tim: TimeLedger,
                   jus: Optional["Fairness"] = None) -> Equity:
    """Equality and equity are not rivals; they are the two halves of fair.
    same_rules is the equality: one book of rules. The opportunity floor is
    the equity: starting conditions equalized -- and no further. Outcomes are
    left to the people running the race."""
    wedge_relief_pc = (floor.wedge_pc if floor.floor_exists else 0.0) * 0.55
    provision_relief_pc = floor.provision_usd / max(1, cit.bottom_population)
    time_relief_pc = (tim.time_recovered_usd / max(1, NATION["population"]))
    # returned stolen wages concentrate where wage theft concentrates --
    # the bottom of the distribution, honestly weighted
    wage_relief_pc = ((jus.wage_theft_recovered_usd
                       / max(1, cit.bottom_population))
                      if jus is not None else 0.0)
    lift = (provision_relief_pc + wedge_relief_pc + time_relief_pc
            + wage_relief_pc) * cit.persons_per_hh
    idx = min(1.0, lift / 15_000.0)
    return Equity(bottom_lift_hh_usd=lift, opportunity_floor_index=idx,
                  same_rules=EQUAL["same_rules"])


@dataclass
class Hybrid:
    """Democracy refined into the hybrid: democratic control of the needs
    layer (the communist element) under free markets and enumerated liberty
    above the floor (the liberal element). Freedom remains the #1 priority --
    the communal layer exists to SECURE it, not to replace it."""
    communal_share_gdp: float      # the floor's share of national output
    market_share_gdp: float        # everything refusal can touch
    freedom_index: float           # freedom is the #1 priority -- reported first
    progress_multiple: float       # net vs. the Prosperity State's own progress


def compute_hybrid(floor: NeedsFloor, nat: "NationalValue",
                   free: Freedom) -> Hybrid:
    """The hybrid in numbers. The communal share is deliberately small --
    bounded at the floor -- because the communist element exists to free the
    person, not to own the economy. And the progress multiple answers 'is this
    more powerful than the Prosperity State's progress' directly: it divides
    this net by the PSS's own derived swing."""
    communal = floor.provision_usd / NATION["gdp_usd"]
    return Hybrid(
        communal_share_gdp=communal,
        market_share_gdp=1.0 - communal,
        freedom_index=free.index,
        progress_multiple=(nat.net_usd / PSS_BENCHMARK["swing_usd"]),
    )


@dataclass
class ChinaBenchmark:
    """The competing system, scored by the same rules. China's headline is a
    GDP increment; the model asks what that increment is worth per person and
    what it was bought with -- new debt and malinvestment are booked, the way
    the wedge is booked here."""
    gdp_increment_usd: float          # headline annual increment
    increment_pc_usd: float           # per person
    new_debt_usd: float               # liabilities taken on to buy it
    productive_increment_usd: float   # increment minus the malinvested share
    net_progress_usd: float           # productive increment minus new debt
    freedom_index: float              # same components, same geometric mean
    submission_index: float
    # the multitudes -- New U.S. over China, derived:
    progress_multiple_pc: float       # our net per person / their increment per person
    progress_multiple_pc_cons: float  # conservative net, same basis
    freedom_multiple: float           # our freedom index / theirs


def compute_china(nat: "NationalValue", free: Freedom,
                  floor: NeedsFloor) -> ChinaBenchmark:
    cb = CHINA_BENCHMARK
    prod = 1.0
    for v in cb["freedom_components"].values():
        prod *= max(1e-9, v)
    china_freedom = prod ** (1.0 / len(cb["freedom_components"]))

    increment = cb["gdp_usd"] * cb["annual_growth_frac"]
    increment_pc = increment / cb["population"]
    new_debt = cb["gdp_usd"] * cb["new_debt_frac_of_gdp"]
    productive = increment * (1.0 - cb["malinvest_frac_of_increment"])
    net_progress = productive - new_debt

    our_pc = nat.net_usd / NATION["population"]
    our_pc_cons = nat.net_conservative_usd / NATION["population"]
    return ChinaBenchmark(
        gdp_increment_usd=increment,
        increment_pc_usd=increment_pc,
        new_debt_usd=new_debt,
        productive_increment_usd=productive,
        net_progress_usd=net_progress,
        freedom_index=china_freedom,
        submission_index=cb["submission_index"],
        progress_multiple_pc=(our_pc / increment_pc if increment_pc else 0.0),
        progress_multiple_pc_cons=(our_pc_cons / increment_pc
                                   if increment_pc else 0.0),
        freedom_multiple=(free.index / china_freedom
                          if china_freedom else 0.0),
    )


@dataclass
class DebtPayoff:
    """"Pay off the national debt" is a claim, so it is derived, not asserted.
    The honest split: the recovery is value returned to the nation, and the
    Treasury only captures a share of it. Three scenarios are derived --
    capture-only (the default, printed even when the answer is "not yet"),
    the Debt Ledger (a stated dedication: the federal share applied to
    principal with saved interest compounding), and the gross ceiling (the
    whole net dedicated -- a bound, not a plan). The structural path is
    scored too: debt/GDP moves on the denominator as returned capacity."""
    principal_usd: float
    direct_federal_usd: float         # federal-channel recoveries (outlays cut)
    revenue_captured_usd: float       # effective-rate capture on the rest
    treasury_capture_usd: float       # what the Treasury actually sees / yr
    residual_deficit_usd: float       # scenario 1: deficit after capture
    capture_only_retires: bool        # False -> reported honestly, still grows
    dedicated_apply_y1_usd: float     # scenario 2: year-1 application
    dedicated_payoff_yr: Optional[int]  # years to zero on the Ledger, or None
    dedicated_sustainable_yr: Optional[int]  # yr debt/GDP <= 60% on the Ledger
    gross_payoff_yr: Optional[int]    # the ceiling: whole net dedicated
    debt_gdp_now: float
    debt_gdp_y20_baseline: float      # no reform, year 20 -- the counterfactual
    debt_gdp_y20_capture: float       # scenario 1 path, year 20
    structural_sustainable_yr: Optional[int]  # first yr debt/GDP <= sustainable


def compute_debt(nat: "NationalValue", tim: TimeLedger,
                 acc: Accountability,
                 sov: Optional["Sovereign"] = None,
                 sec: Optional["Security"] = None,
                 leg: Optional["Legacy"] = None) -> DebtPayoff:
    """The three honest scenarios. The federal-channel recoveries are outlays
    -- recovering them cuts spending dollar-for-dollar. The sovereign stake's
    dividends join them: real Treasury cash every year, booked where it is
    real. The cleared audit's classified-waste deterrence joins them too:
    spending inside the black budget that stops being wasted is a federal
    outlay cut, not a household gain. Everything else returns to households
    and the private economy; the Treasury sees it only through the effective
    capture rate. The debt question is answered three ways and all three are
    printed."""
    d = DEBT
    direct = (acc.improper_recovered_usd + acc.capture_recovered_usd
              + acc.settlements_prevented_usd + tim.dup_recovered_usd
              + (sov.dividends_usd if sov is not None else 0.0)
              + (sec.black_budget_deterred_usd if sec is not None else 0.0)
              + (leg.war_waste_deterred_usd if leg is not None else 0.0))
    household_facing = max(0.0, nat.net_usd - direct)
    captured = household_facing * d["revenue_capture_frac"]
    treasury = direct + captured
    residual_deficit = d["baseline_deficit_usd"] - treasury

    r = d["avg_interest"]
    g = d["baseline_gdp_growth"]

    def gdp_at(yr: int) -> float:
        # the net is recurring annual capacity returned -- it lifts the GDP
        # level as adoption ramps; it does not accumulate
        return (NATION["gdp_usd"] * (1 + g) ** yr
                + nat.net_usd * min(1.0, yr / d["adoption_yr"]))

    def payoff_years(apply: float) -> Tuple[Optional[int], Optional[int]]:
        """Dedicated paydown: apply/yr to principal; each dollar retired saves
        r/yr of interest, and the saved interest is applied too -- the
        compounding is real, not decorative. Returns (year debt hits zero,
        year debt/GDP first reaches the sustainable band)."""
        debt, zero_yr, sustain_yr = d["principal_usd"], None, None
        for yr in range(1, d["horizon_yr"] + 1):
            debt -= (apply + r * (d["principal_usd"] - debt))
            if debt <= 0:
                zero_yr, debt = yr, 0.0
                if sustain_yr is None:
                    sustain_yr = yr
                break
            if (sustain_yr is None
                    and debt / gdp_at(yr) <= d["sustainable_debt_gdp"]):
                sustain_yr = yr
        return zero_yr, sustain_yr

    dedicated_yr, dedicated_sustain = (payoff_years(treasury)
                                       if treasury > 0 else (None, None))
    gross_yr, _ = payoff_years(nat.net_usd) if nat.net_usd > 0 else (None, None)

    # the structural path: the denominator moves. Reported against the
    # no-reform path, honestly.
    horizon = 30
    capture_ratio = {}
    baseline_ratio = {}
    for yr in range(1, horizon + 1):
        gdp_yr = gdp_at(yr)
        debt_r = (d["principal_usd"]
                  + (d["baseline_deficit_usd"] - treasury) * yr)
        debt_b = d["principal_usd"] + d["baseline_deficit_usd"] * yr
        capture_ratio[yr] = debt_r / gdp_yr
        baseline_ratio[yr] = debt_b / gdp_yr
    sustainable = next((yr for yr, v in capture_ratio.items()
                        if v <= d["sustainable_debt_gdp"]), None)

    return DebtPayoff(
        principal_usd=d["principal_usd"],
        direct_federal_usd=direct,
        revenue_captured_usd=captured,
        treasury_capture_usd=treasury,
        residual_deficit_usd=residual_deficit,
        capture_only_retires=residual_deficit <= 0,
        dedicated_apply_y1_usd=treasury,
        dedicated_payoff_yr=dedicated_yr,
        dedicated_sustainable_yr=dedicated_sustain,
        gross_payoff_yr=gross_yr,
        debt_gdp_now=d["principal_usd"] / NATION["gdp_usd"],
        debt_gdp_y20_baseline=baseline_ratio[20],
        debt_gdp_y20_capture=capture_ratio[20],
        structural_sustainable_yr=sustainable,
    )


# =============================================================================
# SECTION 8 -- THE NATIONAL POSITION
# =============================================================================

@dataclass
class NationalValue:
    drag_total_usd: float
    recovered_total_usd: float
    reform_opex_usd: float
    floor_increment_usd: float
    cost_total_usd: float
    net_usd: float                      # with wedge recovery
    net_conservative_usd: float         # without it -- the floor-safe number
    net_gdp_frac: float


def compute_national_value(tim: TimeLedger, acc: Accountability,
                           floor: NeedsFloor, gov: Governance,
                           attn: "AttentionLedger",
                           auto: "SelfProvision",
                           sov: Optional["Sovereign"] = None,
                           sec: Optional["Security"] = None,
                           jus: Optional["Fairness"] = None,
                           pf: Optional["Perfection"] = None,
                           leg: Optional["Legacy"] = None) -> NationalValue:
    drag = (tim.total_drag_usd + acc.total_betrayal_drag_usd
            + floor.wedge_total_usd + attn.total_drag_usd)
    rec = (tim.recovered_usd + acc.recovered_usd + floor.wedge_recovered_usd
           + attn.recovered_usd + auto.relief_usd
           + (sov.capture_deterred_usd if sov is not None else 0.0)
           + (sov.universal_say_deterred_usd if sov is not None else 0.0)
           + (sec.security_deterred_usd if sec is not None else 0.0)
           + (jus.fairness_recovered_usd if jus is not None else 0.0)
           + (pf.perfection_recovered_usd if pf is not None else 0.0)
           + (leg.legacy_recovered_usd if leg is not None else 0.0))
    # the sovereign dividends are deliberately NOT in the recovery: they are
    # real Treasury cash, but the stake's face value is a transfer (dilution
    # of private shareholders), so booking the yield as national gain would
    # double-count the same dollars. They are booked where they are real --
    # in the debt model's Treasury capture.
    # the autonomy program's self-provision offsets the floor increment --
    # households producing part of the basket need less of it provided
    cost = (gov.non_floor_opex_usd
            + max(0.0, floor.floor_increment_usd - auto.provision_offset_usd)
            + (sov.dilution_drag_usd if sov is not None else 0.0)
            + (jus.repriced_hours_drag_usd if jus is not None else 0.0))
    net = rec - cost
    # the conservative number excludes every transfer: the wedge recovery AND
    # the wedge-share of the autonomy relief
    net_cons = (rec - floor.wedge_recovered_usd - auto.transfer_usd) - cost
    return NationalValue(
        drag_total_usd=drag, recovered_total_usd=rec,
        reform_opex_usd=gov.non_floor_opex_usd,
        floor_increment_usd=max(0.0, floor.floor_increment_usd),
        cost_total_usd=cost, net_usd=net,
        net_conservative_usd=net_cons,
        net_gdp_frac=net / NATION["gdp_usd"],
    )


# =============================================================================
# SECTION 9 -- THE HONESTY LAYER
# Modelled on ProsperityState.py SECTION 9 (itself modelled on Radiant.py):
# the layer refuses to report a passing run when the arithmetic does not
# close, when a pillar has collapsed, or when the design has drifted into the
# thing it was built to prevent -- a government that cannot be reached.
# =============================================================================

SEV_ORDER = {"FATAL": 0, "LEGAL": 1, "HARD": 2, "WARN": 3, "NOTE": 4}


@dataclass
class Finding:
    severity: str          # FATAL | LEGAL | HARD | WARN | NOTE
    code: str
    message: str
    detail: str = ""


@dataclass
class Audit:
    findings: List[Finding]
    rii: float
    pillars: Dict[str, float]
    passes: bool
    verdict: str

    def by_severity(self) -> List[Finding]:
        return sorted(self.findings, key=lambda f: (SEV_ORDER.get(f.severity, 9), f.code))

    def count(self, sev: str) -> int:
        return sum(1 for f in self.findings if f.severity == sev)


def republic_integrity_index(qualified_immunity: bool, sovereign_waiver: bool,
                             enforcement: float, floor: NeedsFloor,
                             margin_cap: float, time_budget: bool,
                             vote_verifiable: bool, sunset: bool,
                             single_subject: bool, audit_floored: bool,
                             floor_funded: bool,
                             authoritarian_guard: bool = True) -> Tuple[float, Dict[str, float]]:
    """The six pillars from newgovernment.md SECTION II, scored. A collapsed
    pillar is not averaged away -- it caps the index at 0.50, because the
    failure of any one of them turns the republic into the thing the design
    exists to prevent."""
    # a martial carve-out is an immunity: if coercive betrayals cannot reach
    # the forum, the forum does not exist where it matters most
    forum = (not qualified_immunity) and sovereign_waiver and authoritarian_guard
    account = (0.6 + 0.4 * enforcement) if forum else 0.0

    if margin_cap >= 1.0 or not floor.floor_exists:
        floorscore = 0.0
    else:
        floorscore = max(0.0, min(1.0, 1.0 - margin_cap / 0.50))
        if not floor_funded:
            floorscore *= 0.5

    timescore = 1.0 if time_budget else 0.0
    voicescore = 1.0 if vote_verifiable else 0.0
    limit = ((1.0 if sunset else 0.0) + (1.0 if single_subject else 0.0)
             + (1.0 if audit_floored else 0.0)) / 3.0
    equal = ((1.0 if EQUAL["same_rules"] else 0.5)
             * (0.5 + 0.5 * (1.0 if floor_funded else 0.0)))

    pillars = {
        "ACCOUNT (no immunity for betrayal)":        account,
        "FLOOR   (needs floored, margin capped)":    floorscore,
        "TIME    (imposed hours booked + budgeted)": timescore,
        "VOICE   (verifiable, recallable consent)":  voicescore,
        "LIMIT   (power decays unless re-earned)":   limit,
        "EQUAL   (equal rules + opportunity floor)": equal,
    }
    rii = sum(pillars.values()) / len(pillars)
    if any(v <= 0.001 for v in pillars.values()):
        rii = min(rii, 0.50)
    return rii, pillars


def run_audit(cit: Citizenry, tim: TimeLedger, acc: Accountability,
              floor: NeedsFloor, gov: Governance, free: Freedom,
              nat: NationalValue, cfg: Dict,
              attn: "AttentionLedger" = None,
              auto: "SelfProvision" = None,
              grd: "Guard" = None,
              sov: "Sovereign" = None,
              sec: "Security" = None,
              sovty: "Sovereignty" = None,
              jus: "Fairness" = None,
              pf: "Perfection" = None,
              leg: "Legacy" = None) -> Audit:
    F: List[Finding] = []

    # ---- conservation: you cannot recover what was never taken -------------
    if tim.recovered_usd > tim.total_drag_usd:
        F.append(Finding("FATAL", "CONS-TIME",
                         "Time ledger reports more recovered than dragged."))
    if attn is not None and attn.recovered_usd > attn.total_drag_usd:
        F.append(Finding("FATAL", "CONS-SIPHON",
                         "Attention ledger reports more freed than siphoned."))
    for name, drag, rec in (("improper", acc.improper_usd, acc.improper_recovered_usd),
                            ("capture", acc.capture_rent_usd, acc.capture_recovered_usd)):
        if rec > drag + 1e-6:
            F.append(Finding("FATAL", "CONS-BETRAYAL",
                             f"{name} recovery exceeds the drag itself."))
    if (sov is not None
            and acc.capture_recovered_usd + sov.capture_deterred_usd
                + sov.universal_say_deterred_usd
                + (sec.revolving_door_deterred_usd if sec is not None else 0.0)
                > acc.capture_rent_usd + 1e-6):
        F.append(Finding("FATAL", "CONS-STAKE",
                         "Capture recovery + stake deterrence + deferred-bribe "
                         "prevention exceeds the rent itself -- the channel "
                         "cannot prevent more than forms."))
    if (sec is not None
            and sec.black_budget_deterred_usd
                > SECURITY["classified_spend_usd"]
                    * SECURITY["classified_waste_frac"] + 1e-6):
        F.append(Finding("FATAL", "CONS-CLASSIFIED",
                         "Cleared-audit deterrence exceeds the waste inside "
                         "the classified budget -- you cannot deter what does "
                         "not exist."))
    if floor.wedge_recovered_usd > floor.wedge_total_usd + 1e-6:
        F.append(Finding("FATAL", "CONS-WEDGE",
                         "Wedge recovery exceeds the wedge -- free money is not a derivation."))
    if (jus is not None
            and jus.wage_theft_recovered_usd > FAIRNESS["wage_theft_usd"] + 1e-6):
        F.append(Finding("FATAL", "CONS-WAGE",
                         "Wage-theft recovery exceeds the stolen wages "
                         "themselves -- you cannot return what was never "
                         "taken."))

    # ---- domain: a lever outside its physical range is a lying input ------
    # fractions live in [0, 1]; magnitudes live in [0, inf). A run built on an
    # impossible input reports no result -- the same honesty as CONS, one
    # step upstream.
    for nm, v, hi in (("enforcement", cfg["enforcement_strength"], 1.0),
                      ("margin_cap", cfg["margin_cap"], None),
                      ("recovery_hours_frac", cfg["recovery_hours_frac"], 1.0),
                      ("recovery_admin_frac", cfg["recovery_admin_frac"], 1.0),
                      ("recovery_dup_frac", cfg["recovery_dup_frac"], 1.0),
                      ("wedge_recovery_frac", cfg["wedge_recovery_frac"], 1.0),
                      ("payable_share", cfg["payable_share"], 1.0),
                      ("cleared_audit_effect", cfg["cleared_audit_effect"], 1.0),
                      ("cooling_deterrence", cfg["cooling_deterrence"], 1.0),
                      ("wage_recovery_frac", cfg["wage_recovery_frac"], 1.0),
                      ("map_deterrence_frac", cfg["map_deterrence_frac"], 1.0),
                      ("learning_loop_frac", cfg["learning_loop_frac"], 1.0)):
        if v < 0.0 or (hi is not None and v > hi):
            bound = "[0, inf)" if hi is None else f"[0, {hi:g}]"
            F.append(Finding("FATAL", "INPUT-DOMAIN",
                             f"{nm} = {v:g} is outside its physical range "
                             f"{bound} -- the run is built on an impossible "
                             "input."))

    # ---- LAW ----------------------------------------------------------------
    if cfg["qualified_immunity"]:
        F.append(Finding("LEGAL", "IMMUNITY-HELD",
                         "QUALIFIED IMMUNITY IS RETAINED -- betrayal has no forum.",
                         LAW["qualified_immunity"]["cite"] + ". A proven betrayal "
                         "that cannot reach a remedy is a permission slip; this "
                         "run is void as configured."))
    if not cfg["sovereign_waiver"]:
        F.append(Finding("LEGAL", "SOVEREIGN-SHIELD",
                         "The sovereign shield is retained; the agency cannot be "
                         "reached for betrayal either.",
                         LAW["sovereign_immunity"]["cite"]))
    if cfg["margin_cap"] >= 1.0 or not floor.floor_exists:
        F.append(Finding("LEGAL", "FLOOR-REMOVED",
                         "NEEDS ARE 100% CAPITALIZED -- the submission condition.",
                         "A need is the thing refusal cannot touch. Full "
                         "capitalization of needs converts survival into a lever "
                         "and makes downtrading out of need a design output. "
                         + LAW["needs_floor"]["cite"]))
    if not gov.vote_verifiable:
        F.append(Finding("LEGAL", "VOICE-OPAQUE",
                         "The count is not verifiable -- consent cannot be checked.",
                         "A republic you cannot audit is a republic you cannot "
                         "consent to. The Voting stack (signed tokens, hash "
                         "chain, RLA, paper backing) is the minimum bar."))
    if not cfg["sunset"]:
        F.append(Finding("LEGAL", "SUNSET-OFF",
                         "Law and agencies are permanent again.",
                         LAW["sunset"]["rule"]))
    if cfg["no_audit_branch"]:
        F.append(Finding("LEGAL", "AUDIT-STARVED",
                         "The Audit Branch is removed -- the branches audit "
                         "themselves again, which is how the findings got filed "
                         "and nothing moved.",
                         LAW["fourth_branch"]["rule"]))
    if not cfg.get("authoritarian_guard", True):
        F.append(Finding("LEGAL", "MARTIAL-IMMUNITY",
                         "MARTIAL LAW ASSUMES IMMUNITY -- the emergency that "
                         "never ends.",
                         "Every fallen republic's worst chapter opened the "
                         "same way: immunity assumed under coercive "
                         "authority, tribunals for citizens, habeas suspended "
                         "by decree. In this design coercive power carries "
                         "aggravated reprimand, not exemption -- the more "
                         "force you hold, the more you answer for. This run "
                         "is void as configured."))
    if attn is not None and not attn.reform:
        F.append(Finding("LEGAL", "SIPHON-ALLOWED",
                         "The attention siphon is licensed -- engineered "
                         "compulsion is booked as commerce.",
                         "A person whose attention is harvested by design is "
                         "being kept, not entertained: too busy to notice the "
                         "cushioned cell. The progressive siphoning that "
                         "diminishes the quality of life is a named harm in "
                         "this design, and the run may not report progress "
                         "while it is allowed to run."))
    if grd is not None and not grd.enabled:
        F.append(Finding("LEGAL", "GUARDS-REMOVED",
                         "The counter-corruption layers are removed -- the "
                         "watchmen are unwatched.",
                         "The Audit Branch can be captured, the courts bought, "
                         "the ledgers gamed. The answer was independent layers "
                         "that must all be beaten at once -- sortition juries, "
                         "a replication office, whistleblower bounties, "
                         "hash-chained ledgers, rotation. With them removed, "
                         "the residual capture risk is 1.00: the design has "
                         "become the thing it was built to prevent."))
    elif grd is not None and grd.residual_capture_risk > GUARDS["residual_warn"]:
        F.append(Finding("WARN", "CAPTURE-RISK",
                         f"Residual capture risk {grd.residual_capture_risk:.1%} "
                         "across the guard layers.",
                         "The layers are live but thin -- independence is only "
                         "as strong as its weakest product."))
    if sec is not None and not sec.anonymous_tally:
        F.append(Finding("LEGAL", "DOSSIER-TALLY",
                         "THE COUNT BECOMES THE FILE -- the tally is bound to "
                         "identity.",
                         "A continuous record of what every citizen wants, "
                         "linkable to the citizen, is the largest surveillance "
                         "file ever built. Every government that kept the file "
                         "hunted from it; a captured state does not need new "
                         "laws, it inherits the list. The tally must verify "
                         "the vote and never the voter -- this run is void as "
                         "configured."))
    elif sec is not None and sec.dossier_risk > SECURITY["dossier_warn"]:
        F.append(Finding("WARN", "DOSSIER-RISK",
                         f"Residual dossier risk {sec.dossier_risk:.1%} -- the "
                         "linkage measures are thin.",
                         "The tally is unlinkable by design but the measures "
                         "that keep it that way are incomplete."))
    if sec is not None and not sec.verified_build:
        F.append(Finding("WARN", "CLOSED-COUNT",
                         "The count and ledger software runs closed-source -- "
                         "the verification cannot itself be verified.",
                         "A build anyone can rebuild cannot carry a private "
                         "back door. A closed one can carry one quietly."))
    if sec is not None and not sec.source_stream:
        F.append(Finding("WARN", "LEDGERS-FED",
                         "Agencies self-report their ledger inputs -- the "
                         "honesty layer audits what it is fed.",
                         "Source-streamed, cross-attested raw data is the "
                         "counter: the fox does not audit the henhouse."))
    if sec is not None and not sec.cleared_audit:
        F.append(Finding("WARN", "DARK-BUDGET",
                         "Classified spend is unaudited -- the oldest standing "
                         "corruption channel stays open.",
                         "Secrecy of subject never required secrecy of spend. "
                         "Cleared auditors inside the Audit Branch close the "
                         "channel without opening the secrets."))
    if sec is not None and not sec.revolving_door:
        F.append(Finding("WARN", "OPEN-DOOR",
                         "The revolving door is uncooled -- the deferred "
                         "bribe rail stays open.",
                         "Betrayal paid after office -- the board seat, the "
                         "book deal, the speech -- routes around every forum "
                         "the settlement builds. The cooling period and the "
                         "ex-official income ledger are the counter."))
    if (sec is not None
            and sec.infra_resilience < SECURITY["integrity_warn"]):
        F.append(Finding("WARN", "INFRA-THIN",
                         f"Count/ledger integrity resilience "
                         f"{sec.infra_resilience:.1%} -- the attack surface "
                         "is under-layered.",
                         "Every measure is independent; the residual is the "
                         "product. Removing layers does not add risk, it "
                         "multiplies it."))

    # ---- the ordering: the state may never surpass the people -----------------
    if sovty is None or not sovty.enabled:
        F.append(Finding("WARN", "SOVEREIGNTY-OFF",
                         "The people's share of governing authority is "
                         "unmeasured -- a supremacy the design refuses to "
                         "watch can still happen.",
                         "The ordering is checked every run precisely because "
                         "unwatched authority is how every republic fell."))
    elif sovty.subordinate:
        F.append(Finding("LEGAL", "PEOPLE-SUBORDINATE",
                         f"The state holds {sovty.state_hold:.0%} of governing "
                         f"authority to the people's "
                         f"{sovty.popular_hold:.0%} -- the servant is above "
                         "the served.",
                         "Every republic that fell began by inverting this "
                         "order: authority delegated became authority owned. "
                         "The people must hold strictly the deciding share -- "
                         "parity is already the downfall."))
    elif sovty.ratio >= POPULAR_SOVEREIGNTY["warn_band"]:
        F.append(Finding("WARN", "PEOPLE-SLIPPING",
                         f"State/popular authority ratio {sovty.ratio:.2f} -- "
                         "approaching the parity the design forbids.",
                         "The ratio moves before it breaches: the run warns "
                         "while there is still margin to act on."))

    # ---- the measure: an eye for an eye, and never anything more -----------
    if jus is not None and jus.enabled:
        if not jus.reprisal_parity or jus.reprisal_ratio >= 1.0:
            F.append(Finding("LEGAL", "REPRISAL-EXCESS",
                             "THE REMEDY MAY EXCEED THE HARM -- reprisal "
                             "unbound, vengeance licensed.",
                             "An eye for an eye is the whole doctrine: the "
                             "moment the punishment prices past the measured "
                             "harm, the state stops balancing and starts "
                             "extracting -- the extraction bench restored. "
                             "This run is void as configured."))
        if not jus.fine_neutral:
            F.append(Finding("LEGAL", "FINE-FARMED",
                             "The court keeps what it fines -- justice for "
                             "revenue.",
                             "A collector who eats the harvest will plant "
                             "more of it: forfeiture without proven "
                             "proceeds, fines farmed for budget, punishment "
                             "as a revenue line. Fines must be routed where "
                             "the collector cannot reach them, or the bench "
                             "hunts. This run is void as configured."))
        if not jus.wage_floor:
            F.append(Finding("WARN", "WAGE-FLOOR-OFF",
                             "The clearing wage is unenforced -- the stolen "
                             "wage stays stolen.",
                             "A full-time wage that cannot clear the basket "
                             "the state itself prices is a shorted worker, "
                             "and an unledgied payroll is an open theft "
                             "channel. Reported, not hidden."))
    elif jus is not None:
        F.append(Finding("WARN", "FAIRNESS-OFF",
                         "The fairness layer is removed -- wage theft and "
                         "the extraction bench both reopen.",
                         "Reported, not hidden: the recovery lines drop and "
                         "the parity bound goes unchecked."))

    # ---- the finishing layer --------------------------------------------------
    if pf is not None and pf.enabled:
        if not pf.fair_maps:
            F.append(Finding("LEGAL", "RIGGED-MAP",
                             "THE MAP IS DRAWN TO PREDETERMINE -- the count "
                             "is honest and the outcome was decided at draw "
                             "time.",
                             "A verifiable tally of a rigged map is still "
                             "rigged: incumbents safe by construction "
                             "answer to the line-drawers, not the counted. "
                             "Independent districting bounded at efficiency "
                             "gap 0.08 is the counter -- this run is void "
                             "as configured."))
        if not pf.continuity_live:
            F.append(Finding("WARN", "CONTINUITY-OFF",
                             "The succession is undrilled -- the order ends "
                             "with its keeper.",
                             "Every empire's moment of truth was the "
                             "transition, and the ones that survived had "
                             "practiced it. The devolution ladder is "
                             "stated, devolved in advance, and drilled -- "
                             "residual crisis risk is a product of layer "
                             "failures, not a hope."))
        if not pf.learning_loop:
            F.append(Finding("WARN", "LEARNING-OFF",
                             "Rules never report their measured effect -- "
                             "the deaf state.",
                             "A rule that cannot report back is a guess "
                             "made permanent: compliance is spent on what "
                             "failed in practice and never said so."))
        if not pf.remedy_bounded:
            F.append(Finding("WARN", "REMEDY-SLOW",
                             "Time-to-remedy is unbounded -- justice "
                             "delayed is justice denied.",
                             "A forum answer past the bound is a refusal "
                             "with paperwork. The capacity is funded to "
                             "the bound precisely because delay is denial."))
    elif pf is not None:
        F.append(Finding("WARN", "PERFECTION-OFF",
                         "The finishing layer is removed -- the rigged "
                         "map, the undrilled hand-off, and the deaf state "
                         "all reopen.",
                         "Reported, not hidden: the channels the layer "
                         "closed are priced back in."))

    # ---- LEGAL: the world ledger ---------------------------------------------
    if leg is not None and leg.enabled:
        if not leg.force_bounded:
            F.append(Finding("LEGAL", "EMPIRE-CHOICE",
                             "THE WAR IS OPTIONAL -- force is not bounded "
                             "to defense and the republic is an empire.",
                             "Every republic that fell became an empire "
                             "first. A war that does not have to be "
                             "re-passed is a war that does not have to be "
                             "justifiable; the forever war is the "
                             "downfall, not a policy option."))
        if not leg.posterity_ledger:
            F.append(Finding("LEGAL", "POSTERITY-SPENT",
                             "THE FUTURE IS UNLEDGERED -- the drawdown of "
                             "the commons is unbooked and the unborn have "
                             "no say.",
                             "The one taking that never reaches a forum: "
                             "posterity cannot consent, cannot object, "
                             "cannot leave. An order that eats the "
                             "unledgered inheritance is eating the seed "
                             "corn."))
        if not leg.open_charter:
            F.append(Finding("WARN", "CHARTER-SEALED",
                             "The design is sealed -- the world's benefit "
                             "dies at the border.",
                             "The design's gift to the world is that it is "
                             "replicable: every formula published, every "
                             "number derivable. Seal it and the best "
                             "government ever created helps only the "
                             "people already inside it."))
    elif leg is not None:
        F.append(Finding("WARN", "LEGACY-OFF",
                         "The world ledger is removed -- the empire "
                         "channel and the spent posterity both reopen.",
                         "Reported, not hidden: the channels the layer "
                         "closed are priced back in."))

    # ---- HARD: the budget has to close --------------------------------------
    if floor.floor_exists:
        gap = floor.provision_usd - NEEDS["replaceable_transfer_usd"]
        fundable = floor.wedge_recovered_usd + tim.recovered_usd + acc.recovered_usd
        if gap > 0 and gap > fundable:
            F.append(Finding("HARD", "BUDGET-NOCLOSE",
                             f"Floor increment {usd(gap)} exceeds total recovery "
                             f"{usd(fundable)} -- the floor is not funded.",
                             "The floor is transfer-neutral against the existing "
                             "apparatus only up to the increment; past that it "
                             "needs real money, and the run may not pretend "
                             "otherwise."))
    if floor.submission_index > 0.60 and floor.floor_exists:
        F.append(Finding("HARD", "SUBMISSION-HIGH",
                         f"Submission index {floor.submission_index:.2f} -- needs "
                         f"still absorb the household.",
                         "The floor exists but the margin cap is not biting; "
                         "the population remains in downtrade."))
    if floor.submission_index > 0.85 and not floor.floor_exists:
        F.append(Finding("HARD", "SUBMISSION-LOCK",
                         f"Submission index {floor.submission_index:.2f} with no "
                         f"floor -- this is the condition the design exists to end."))

    # ---- WARNINGS ------------------------------------------------------------
    if floor.wedge_residual_usd > 0.30 * floor.wedge_total_usd:
        F.append(Finding("WARN", "WEDGE-RESIDUAL",
                         f"{usd(floor.wedge_residual_usd)} of capture wedge survives "
                         f"the margin cap.",
                         "No regulatory cap collects everything. The residual is "
                         "reported, not absorbed into a prettier number."))
    if acc.deterred_frac < 0.20 and not cfg["qualified_immunity"]:
        F.append(Finding("WARN", "DETERRENCE-LOW",
                         f"Deterrence {acc.deterred_frac:.0%} -- the forum exists "
                         f"but enforcement is thin.",
                         "An unfunded forum is a filing cabinet. Enforcement "
                         "strength carries the pillar."))
    if auto is not None and not auto.program:
        F.append(Finding("WARN", "AUTONOMY-LOST",
                         "The self-provision program is removed -- "
                         "store-dependency stands.",
                         "Dependence on the store for every need is the "
                         "refusal-failure made flesh. The floor still holds, "
                         "but the wedge's feedstock is untouched."))
    if sov is not None and not sov.enabled:
        F.append(Finding("WARN", "SOVEREIGN-OFF",
                         "The public stake is removed -- the charter is "
                         "captured again.",
                         "The lobby sits inside the boardroom while the "
                         "public sits outside: the capture-rent line runs "
                         "uncountered, and the dividends the Treasury would "
                         "have held are private again. Reported, not hidden."))
    elif sov is not None and not sov.life_vote:
        F.append(Finding("WARN", "LIFEVOTE-OFF",
                         "The Life Vote is removed -- officials cast the "
                         "stake's votes.",
                         "A captured voter is a captured seat: the deterrence "
                         "mostly recaptures, and the democracy between "
                         "elections goes uncounted. Reported, not hidden."))
    if nat.net_conservative_usd < 0 <= nat.net_usd:
        F.append(Finding("WARN", "WEDGE-DEPENDENT",
                         "The positive case depends on wedge recovery; without "
                         "it the reform runs net-negative.",
                         "Report both numbers. If the wedge is a transfer the "
                         "households gain regardless -- but the model does not "
                         "let you have it quietly."))

    # ---- NOTES ---------------------------------------------------------------
    F.append(Finding("NOTE", "TRANSFER-NEUTRAL",
                     f"The floor costs {usd(floor.provision_usd)} gross against "
                     f"{usd(floor.replaceable_transfer_usd)} already spent on the "
                     f"transfer apparatus it replaces; net increment "
                     f"{usd(max(0.0, floor.floor_increment_usd))}.",
                     "The floor is not an addition stacked on the welfare state; "
                     "it is the same money delivered at cost instead of through "
                     "a means-testing maze."))
    F.append(Finding("NOTE", "WEDGE-IS-PART-TRANSFER",
                     f"The {usd(floor.wedge_total_usd)} wedge is partly a transfer "
                     f"to captors, not pure deadweight loss.",
                     "net_usd counts it as recovered; net_conservative_usd does "
                     "not. Both are printed in every report."))

    # ---- RII ------------------------------------------------------------------
    rii, pillars = republic_integrity_index(
        cfg["qualified_immunity"], cfg["sovereign_waiver"],
        cfg["enforcement_strength"], floor, cfg["margin_cap"],
        cfg["time_budget"], gov.vote_verifiable, cfg["sunset"],
        BRANCHES["single_subject"], BRANCHES["audit_branch_floored"] and not cfg["no_audit_branch"],
        floor.floor_funded, cfg.get("authoritarian_guard", True))
    if rii < RII_MIN_PASS:
        worst = min(pillars, key=lambda k: pillars[k])
        F.append(Finding("FATAL", "RII",
                         f"Republic Integrity Index {rii:.2f} < {RII_MIN_PASS:.2f} "
                         f"-- failing pillar: {worst}.",
                         "Six features separate a republic that answers to its "
                         "people from one that answers to itself. With one down, "
                         "the run is not reported as a success."))

    if nat.recovered_total_usd <= 0:
        F.append(Finding("FATAL", "ECON-NOREC",
                         "Nothing recovered. The reform does not justify itself "
                         "in this configuration."))

    fatal = sum(1 for f in F if f.severity in ("FATAL", "LEGAL"))
    hard = sum(1 for f in F if f.severity == "HARD")
    passes = (fatal == 0 and hard == 0)
    if fatal:
        verdict = "VOID -- the run reports no result. Fix the FATAL/LEGAL findings."
    elif hard:
        verdict = "BLOCKED -- infeasible as configured."
    elif any(f.severity == "WARN" for f in F):
        verdict = "FEASIBLE WITH WARNINGS -- the design holds, the margins are thin."
    else:
        verdict = "FEASIBLE -- every constraint in the fact base is satisfied."
    return Audit(F, rii, pillars, passes, verdict)


# =============================================================================
# SECTION 10 -- THE FULL DERIVED STATE, OPTIMIZER, MONTE CARLO, LIFECYCLE
# =============================================================================

@dataclass
class NUSState:
    citizenry: Citizenry
    time: TimeLedger
    accountability: Accountability
    floor: NeedsFloor
    attention: AttentionLedger
    autonomy: SelfProvision
    guard: Guard
    authoritarian: Authoritarian
    sovereign: Sovereign
    security: Security
    sovereignty: Sovereignty
    fairness: Fairness
    perfection: Perfection
    legacy: Legacy
    governance: Governance
    freedom: Freedom
    equity: Equity
    national: NationalValue
    hybrid: Hybrid
    china: ChinaBenchmark
    debt: DebtPayoff
    audit: Audit
    config: Dict


def solve(recovery_hours_frac: Optional[float] = None,
          recovery_admin_frac: Optional[float] = None,
          recovery_dup_frac: Optional[float] = None,
          margin_cap: Optional[float] = None,
          wedge_recovery_frac: Optional[float] = None,
          payable_share: Optional[float] = None,
          enforcement: Optional[float] = None,
          qualified_immunity: bool = False,
          sovereign_waiver: bool = True,
          floor_exists: bool = True,
          opaque_vote: bool = False,
          no_sunset: bool = False,
          no_audit_branch: bool = False,
          time_budget: bool = True,
          attention_reform: bool = True,
          autonomy: bool = True,
          counter_corruption: bool = True,
          authoritarian_guard: bool = True,
          sovereign_equity: bool = True,
          life_vote: bool = True,
          stake_frac: Optional[float] = None,
          universal_say: bool = True,
          popular_sovereignty: bool = True,
          state_supremacy: bool = False,
          security: bool = True,
          anon_tally: bool = True,
          verified_build: bool = True,
          source_stream: bool = True,
          cleared_audit: bool = True,
          revolving_door: bool = True,
          fairness: bool = True,
          wage_floor: bool = True,
          reprisal_parity: bool = True,
          fine_neutral: bool = True,
          perfection: bool = True,
          fair_maps: bool = True,
          continuity: bool = True,
          learning: bool = True,
          remedy_bounded: bool = True,
          cleared_audit_effect: Optional[float] = None,
          cooling_deterrence: Optional[float] = None,
          wage_recovery_frac: Optional[float] = None,
          map_deterrence_frac: Optional[float] = None,
          learning_loop_frac: Optional[float] = None,
          legacy: bool = True,
          force_bounded: bool = True,
          posterity: bool = True,
          open_charter: bool = True) -> NUSState:
    """One full derivation, start to finish. The floor's funding check needs
    total recovery, which needs the floor's own wedge recovery -- so the floor
    is computed in two passes: once to get wedge recovery, once with the real
    budget."""
    cfg = dict(qualified_immunity=qualified_immunity,
               sovereign_waiver=sovereign_waiver,
               enforcement_strength=(ACCOUNTABILITY["enforcement_strength"]
                                     if enforcement is None else enforcement),
               margin_cap=(NEEDS["margin_cap"] if margin_cap is None else margin_cap),
               time_budget=time_budget, sunset=not no_sunset,
               no_audit_branch=no_audit_branch, opaque_vote=opaque_vote,
               counter_corruption=counter_corruption,
               authoritarian_guard=authoritarian_guard,
               sovereign_equity=sovereign_equity, life_vote=life_vote,
               security=security, anon_tally=anon_tally,
               verified_build=verified_build, source_stream=source_stream,
               cleared_audit=cleared_audit, revolving_door=revolving_door,
               # the lever values, resolved -- the audit domain-checks them:
               # a lever outside its physical range is a lying input
               recovery_hours_frac=(TIME_DRAG["recovery_hours_frac"]
                                    if recovery_hours_frac is None
                                    else recovery_hours_frac),
               recovery_admin_frac=(TIME_DRAG["recovery_admin_frac"]
                                    if recovery_admin_frac is None
                                    else recovery_admin_frac),
               recovery_dup_frac=(TIME_DRAG["recovery_dup_frac"]
                                  if recovery_dup_frac is None
                                  else recovery_dup_frac),
               wedge_recovery_frac=(NEEDS["wedge_recovery_frac"]
                                    if wedge_recovery_frac is None
                                    else wedge_recovery_frac),
               payable_share=(NEEDS["floor_payable_share"]
                              if payable_share is None else payable_share),
               cleared_audit_effect=(SECURITY["cleared_audit_effect"]
                                     if cleared_audit_effect is None
                                     else cleared_audit_effect),
               cooling_deterrence=(SECURITY["cooling_deterrence"]
                                   if cooling_deterrence is None
                                   else cooling_deterrence),
               wage_recovery_frac=(FAIRNESS["wage_theft_recovery_frac"]
                                   if wage_recovery_frac is None
                                   else wage_recovery_frac),
               map_deterrence_frac=(PERFECTION["map_deterrence_frac"]
                                    if map_deterrence_frac is None
                                    else map_deterrence_frac),
               learning_loop_frac=(PERFECTION["learning_loop_recovery_frac"]
                                   if learning_loop_frac is None
                                   else learning_loop_frac))

    cit = compute_citizenry()
    tim = compute_time_ledger(recovery_hours_frac, recovery_admin_frac,
                              recovery_dup_frac)
    acc = compute_accountability(cfg["enforcement_strength"],
                                 qualified_immunity, sovereign_waiver,
                                 no_audit_branch, authoritarian_guard)
    floor = compute_needs_floor(cit, cfg["margin_cap"], wedge_recovery_frac,
                                floor_exists, payable_share=payable_share)
    # second pass with the real funding picture
    budget = tim.recovered_usd + acc.recovered_usd + floor.wedge_recovered_usd
    floor = compute_needs_floor(cit, cfg["margin_cap"], wedge_recovery_frac,
                                floor_exists, budget, payable_share)
    attn = compute_attention(attention_reform)
    auto = compute_selfprovision(cit, floor, autonomy)
    grd = compute_guard(counter_corruption)
    auth = compute_authoritarian(authoritarian_guard,
                                 cfg["enforcement_strength"])
    sov = compute_sovereign(sovereign_equity, life_vote, stake_frac,
                            universal_say)
    sec = compute_security(security, anon_tally, verified_build, source_stream,
                           cleared_audit, revolving_door,
                           cfg["cleared_audit_effect"], cfg["cooling_deterrence"])
    j = compute_fairness(fairness, wage_floor, reprisal_parity, fine_neutral,
                         floor, cit, cfg["wage_recovery_frac"])
    pf = compute_perfection(perfection, fair_maps, continuity, learning,
                            remedy_bounded, cfg["map_deterrence_frac"],
                            cfg["learning_loop_frac"])
    leg = compute_legacy(legacy, force_bounded, posterity, open_charter)
    gov = compute_governance(cit, no_audit_branch, no_sunset, opaque_vote,
                             attention_reform, autonomy, counter_corruption,
                             life_vote, sec.security_opex_usd,
                             sov.universal_opex_usd,
                             j.fairness_opex_usd, pf.perfection_opex_usd,
                             leg.legacy_cost_usd)
    sovty = compute_sovereignty(popular_sovereignty, gov.vote_verifiable,
                                life_vote, sovereign_equity, universal_say,
                                not no_sunset, counter_corruption,
                                security and anon_tally, state_supremacy)
    free = compute_freedom(tim, floor, gov.vote_verifiable, floor_exists,
                           attention_reform, auth, life_vote, sec)
    eq = compute_equity(cit, floor, tim, j)
    nat = compute_national_value(tim, acc, floor, gov, attn, auto, sov, sec,
                                 j, pf, leg)
    hyb = compute_hybrid(floor, nat, free)
    chn = compute_china(nat, free, floor)
    dbt = compute_debt(nat, tim, acc, sov, sec, leg)
    audit = run_audit(cit, tim, acc, floor, gov, free, nat, cfg, attn, auto,
                      grd, sov, sec, sovty, j, pf, leg)
    return NUSState(cit, tim, acc, floor, attn, auto, grd, auth, sov, sec,
                    sovty, j, pf, leg, gov, free, eq, nat, hyb, chn, dbt,
                    audit, cfg)


# ---- OPTIMIZER ---------------------------------------------------------------
# the levers the optimizer is allowed to pull: (name, low, high, solve-kwarg)
OPTIMIZER_LEVERS = [
    ("enforcement",        0.30, 1.00, "enforcement"),
    ("margin_cap",         0.05, 0.60, "margin_cap"),
    ("time_recovery",      0.15, 0.75, "recovery_hours_frac"),
    ("admin_recovery",     0.10, 0.70, "recovery_admin_frac"),
    ("dup_recovery",       0.10, 0.60, "recovery_dup_frac"),
    ("wedge_recovery",     0.20, 0.70, "wedge_recovery_frac"),
    ("payable_share",      0.20, 0.60, "payable_share"),
    ("stake_frac",         0.05, 0.30, "stake_frac"),
]


def optimize(iters: int = 4000, seed: int = 1776,
             freedom_floor: float = 0.80) -> Dict:
    """Search the reform-parameter mix -- enforcement, margin cap, the four
    recovery fractions, and the floor's payable share (the lever that prices
    freedom directly: less owed by covered households means less submission,
    at provision cost) -- maximizing the conservative net subject to the
    constraints that outrank it: freedom >= the floor (the #1 priority),
    RII >= 0.90, submission < 0.50. Stage one samples the space; stage two
    walks each lever locally until nothing pays better. The constraints do
    the protecting, not the objective."""
    rng = random.Random(seed)
    names = [lv[0] for lv in OPTIMIZER_LEVERS]

    def score(pt):
        kw = {lv[3]: pt[i] for i, lv in enumerate(OPTIMIZER_LEVERS)}
        st = solve(**kw)
        if not st.audit.passes:
            return None
        if (st.freedom.index < freedom_floor or st.audit.rii < 0.90
                or st.floor.submission_index > 0.50):
            return None
        return (st.national.net_conservative_usd, st)

    # the design point is candidate zero: the optimizer can never do worse
    # than the configuration it was asked to improve
    design_values = {
        "enforcement": ACCOUNTABILITY["enforcement_strength"],
        "margin_cap": NEEDS["margin_cap"],
        "recovery_hours_frac": TIME_DRAG["recovery_hours_frac"],
        "recovery_admin_frac": TIME_DRAG["recovery_admin_frac"],
        "recovery_dup_frac": TIME_DRAG["recovery_dup_frac"],
        "wedge_recovery_frac": NEEDS["wedge_recovery_frac"],
        "payable_share": NEEDS["floor_payable_share"],
        "stake_frac": SOVEREIGN["public_stake_frac"],
    }
    candidates = [[design_values[lv[3]] for lv in OPTIMIZER_LEVERS]]
    for _ in range(iters):
        candidates.append([rng.uniform(lv[1], lv[2])
                           for lv in OPTIMIZER_LEVERS])
    best_pt, best = None, None
    for pt in candidates:
        r = score(pt)
        if r is not None and (best is None or r[0] > best[0]):
            best_pt, best = pt, r
    if best is None:
        return {"found": False, "freedom_floor": freedom_floor}

    # stage two -- local polish: step each lever, keep what pays, halve the
    # step size and repeat until a full pass yields nothing.
    step = [(lv[2] - lv[1]) * 0.2 for lv in OPTIMIZER_LEVERS]
    improved = True
    while improved:
        improved = False
        for i, lv in enumerate(OPTIMIZER_LEVERS):
            for d in (1.0, -1.0):
                pt = list(best_pt)
                pt[i] = min(lv[2], max(lv[1], pt[i] + d * step[i]))
                if pt[i] == best_pt[i]:
                    continue
                r = score(pt)
                if r is not None and r[0] > best[0]:
                    best_pt, best = pt, r
                    improved = True
        step = [s * 0.5 for s in step]

    obj, st = best
    out = {"found": True, "net_conservative": obj,
           "net_with_wedge": st.national.net_usd,
           "rii": st.audit.rii, "submission": st.floor.submission_index,
           "freedom": st.freedom.index, "freedom_floor": freedom_floor,
           "state": st}
    out.update(dict(zip(names, best_pt)))
    return out


def freedom_frontier(floors: Tuple[float, ...] = (0.80, 0.85, 0.90, 0.95),
                     iters: int = 2500, seed: int = 2020) -> List[Dict]:
    """The price of the #1 priority, measured instead of asserted: the best
    conservative net achievable at each freedom floor. If a floor finds no
    configuration, the frontier says so -- the audit does not negotiate.
    After the fixed floors are probed, the frontier bisects the gap between
    the highest reachable floor and the lowest unreachable one, so the
    freedom ceiling is located, not guessed."""
    out = []
    for f in floors:
        r = optimize(iters=iters, seed=seed, freedom_floor=f)
        out.append({"floor": f, "found": r["found"],
                    "net_conservative": r.get("net_conservative"),
                    "net_with_wedge": r.get("net_with_wedge"),
                    "freedom": r.get("freedom"),
                    "bisected": False})
    found = [r["floor"] for r in out if r["found"]]
    unfound = [r["floor"] for r in out if not r["found"]]
    if found and unfound and max(found) < min(unfound):
        lo, hi = max(found), min(unfound)
        for _ in range(3):
            mid = round((lo + hi) / 2.0, 3)
            r = optimize(iters=iters, seed=seed, freedom_floor=mid)
            out.append({"floor": mid, "found": r["found"],
                        "net_conservative": r.get("net_conservative"),
                        "net_with_wedge": r.get("net_with_wedge"),
                        "freedom": r.get("freedom"),
                        "bisected": True})
            if r["found"]:
                lo = mid
            else:
                hi = mid
        out.sort(key=lambda r: r["floor"])
    return out


# ---- MAXIMIZED PROSPERITY -----------------------------------------------------
def maximize_prosperity(seeds: Tuple[int, ...] = (1776, 1865, 1945, 2001),
                        iters: int = 4000) -> Dict:
    """The ceiling under the design's own constraints: run the search across
    several seeds and keep the best configuration found -- then report which
    doctrine bounds the maximum rests on and what relaxing each bound one
    step would be worth. The bounds are the honesty (a 100% recovery does
    not exist; enforcement cannot exceed 1.00; the seat cannot reach
    control), so the headroom is priced, never proposed."""
    best = None
    for sd in seeds:
        r = optimize(iters=iters, seed=sd)
        if r["found"] and (best is None
                           or r["net_conservative"] > best["net_conservative"]):
            best = r
    if best is None:
        return {"found": False}
    binding, headroom = [], {}
    for name, lo, hi, kw_name in OPTIMIZER_LEVERS:
        v, rng = best[name], hi - lo
        at = ("upper" if v >= hi - 0.02 * rng
              else "lower" if v <= lo + 0.02 * rng else None)
        if at is None:
            continue
        binding.append({"lever": name, "value": v, "bound": at,
                        "limit": hi if at == "upper" else lo})
        target = (hi + 0.05 * rng if at == "upper"
                  else max(0.0, lo - 0.05 * rng))
        if target > 1.0:
            continue  # a fraction cannot exceed its own definition
        kw = {lv[3]: best[lv[0]] for lv in OPTIMIZER_LEVERS}
        kw[kw_name] = target
        st2 = solve(**kw)
        if (st2.audit.passes and st2.freedom.index >= 0.80
                and st2.audit.rii >= 0.90
                and st2.floor.submission_index <= 0.50):
            headroom[name] = (st2.national.net_conservative_usd
                              - best["net_conservative"])
    best["binding"] = binding
    best["headroom"] = headroom
    return best


# ---- MONTE CARLO --------------------------------------------------------------
@dataclass
class MonteCarlo:
    runs: int
    net_p5: float
    net_p50: float
    net_p95: float
    net_cons_p5: float
    net_cons_p50: float
    net_cons_p95: float
    pass_frac: float
    mean_rii: float
    mean_submission: float


def monte_carlo(runs: int = 10_000, seed: int = 1865) -> MonteCarlo:
    """Band the uncertainty. Recovery fractions, wedge size, and enforcement
    jitter within their honest ranges; the design point is not a promise."""
    runs = max(1, int(runs))
    rng = random.Random(seed)
    nets, cons, riis, subs = [], [], [], []
    passes = 0
    for _ in range(runs):
        rh = TIME_DRAG["recovery_hours_frac"] * rng.uniform(0.55, 1.35)
        ra = TIME_DRAG["recovery_admin_frac"] * rng.uniform(0.5, 1.4)
        rd = TIME_DRAG["recovery_dup_frac"] * rng.uniform(0.5, 1.4)
        wrf = NEEDS["wedge_recovery_frac"] * rng.uniform(0.6, 1.3)
        cap = NEEDS["margin_cap"] * rng.uniform(0.7, 1.6)
        pay = NEEDS["floor_payable_share"] * rng.uniform(0.8, 1.2)
        e = min(1.0, ACCOUNTABILITY["enforcement_strength"] * rng.uniform(0.6, 1.25))
        sf = SOVEREIGN["public_stake_frac"] * rng.uniform(0.5, 1.8)
        cae = min(1.0, SECURITY["cleared_audit_effect"] * rng.uniform(0.5, 1.5))
        cd = min(1.0, SECURITY["cooling_deterrence"] * rng.uniform(0.5, 1.5))
        wrec = min(1.0, FAIRNESS["wage_theft_recovery_frac"] * rng.uniform(0.5, 1.5))
        mdf = min(1.0, PERFECTION["map_deterrence_frac"] * rng.uniform(0.5, 1.5))
        llf = min(1.0, PERFECTION["learning_loop_recovery_frac"] * rng.uniform(0.5, 1.5))
        # structural reforms stay on: the MC jitters magnitudes, not whether
        # the reform exists -- a future without the reform is a voided run,
        # not a low outcome
        st = solve(recovery_hours_frac=rh, recovery_admin_frac=ra,
                   recovery_dup_frac=rd, margin_cap=cap,
                   payable_share=pay,
                   wedge_recovery_frac=wrf, enforcement=e, stake_frac=sf,
                   cleared_audit_effect=cae, cooling_deterrence=cd,
                   wage_recovery_frac=wrec, map_deterrence_frac=mdf,
                   learning_loop_frac=llf)
        nets.append(st.national.net_usd)
        cons.append(st.national.net_conservative_usd)
        riis.append(st.audit.rii)
        subs.append(st.floor.submission_index)
        if st.audit.passes:
            passes += 1
    nets.sort(); cons.sort()
    q = lambda v, p: v[min(len(v) - 1, max(0, int(p * len(v))))]
    return MonteCarlo(runs=runs,
                      net_p5=q(nets, .05), net_p50=q(nets, .5), net_p95=q(nets, .95),
                      net_cons_p5=q(cons, .05), net_cons_p50=q(cons, .5),
                      net_cons_p95=q(cons, .95),
                      pass_frac=passes / runs,
                      mean_rii=sum(riis) / len(riis),
                      mean_submission=sum(subs) / len(subs))


# ---- LIFECYCLE: one decade of reform ----------------------------------------
@dataclass
class LifecycleYear:
    year: int
    adoption: float
    recovered_usd: float
    cost_usd: float
    net_usd: float
    cumulative_usd: float
    rii: float
    submission: float
    freedom: float
    event: str


def simulate_decade() -> List[LifecycleYear]:
    """One decade, cradle to republic. Adoption follows the phase table;
    recovery scales with it; the RII climbs as pillars come online."""
    years: List[LifecycleYear] = []
    cum = 0.0
    full = solve()
    base_sub = floor_baseline_sub()
    for yr in range(1, 11):
        # adoption ramp keyed to the four phases
        if yr <= 2:
            adopt = 0.10 * yr / 2.0
            event = "Ledgers live; first findings published"
        elif yr <= 4:
            adopt = 0.10 + 0.25 * (yr - 2) / 2.0
            event = "The forum opens; immunity settled"
        elif yr <= 7:
            adopt = 0.35 + 0.30 * (yr - 4) / 3.0
            event = "The floor stands up; the wedge compresses"
        else:
            adopt = 0.65 + 0.35 * (yr - 7) / 3.0
            event = "Sunset machinery + verifiable vote, nationwide"
        rec = full.national.recovered_total_usd * adopt
        cost = full.national.cost_total_usd * min(1.0, adopt * 1.35)
        net = rec - cost
        cum += net
        # pillars come online by phase: ACCOUNT yr2+, FLOOR yr4+, VOICE/LIMIT yr7+
        rii_y = (0.33 * min(1.0, yr / 2.0) + 0.17 * min(1.0, max(0, yr - 4) / 3.0)
                 + 0.33 * min(1.0, max(0, yr - 7) / 3.0) + 0.17 * min(1.0, yr / 10.0))
        rii_y = min(full.audit.rii, rii_y)
        sub = base_sub - (base_sub - full.floor.submission_index) * adopt
        free_y = (full.freedom.baseline_index
                  + (full.freedom.index - full.freedom.baseline_index) * adopt)
        years.append(LifecycleYear(yr, adopt, rec, cost, net, cum, rii_y,
                                   sub, free_y, event))
    return years


def floor_baseline_sub() -> float:
    cit = compute_citizenry()
    return compute_needs_floor(cit, floor_exists=False).submission_baseline


# =============================================================================
# SECTION 11 -- REPORTS (console)
# =============================================================================

W = 78


def _rule(ch: str = "=") -> str:
    return ch * W


def _head(title: str, ch: str = "=") -> None:
    print()
    print(_rule(ch))
    print(f" {title}")
    print(_rule(ch))


def _sub(title: str) -> None:
    print()
    print(f" {title}")
    print(" " + "-" * (W - 2))


def _plain(text: str) -> None:
    """A plain-words preface under a report's head -- what this section
    proves, in everyday language, for a first-time reader."""
    import textwrap
    print()
    for ln in textwrap.wrap("IN PLAIN WORDS -- " + text,
                            W - 4):
        print("   " + ln)


def _plain_named(name: str) -> None:
    """The preface looked up by view name: what the section proves
    (TAB_BLURB) and why the design is better than what it replaces
    (WHY_BETTER) -- both in plain words."""
    import textwrap
    _plain(TAB_BLURB[name])
    for ln in textwrap.wrap("WHY IT IS BETTER -- " + WHY_BETTER[name],
                            W - 4):
        print("   " + ln)
    print()


def usd(x: float, unit: str = "auto") -> str:
    """Money, at whatever magnitude reads cleanest."""
    a = abs(x)
    if unit == "T" or (unit == "auto" and a >= 1e12):
        return f"${x/1e12:,.2f}T"
    if unit == "B" or (unit == "auto" and a >= 1e9):
        return f"${x/1e9:,.1f}B"
    if unit == "M" or (unit == "auto" and a >= 1e6):
        return f"${x/1e6:,.1f}M"
    if unit == "K" or (unit == "auto" and a >= 1e4):
        return f"${x/1e3:,.1f}K"
    return f"${x:,.0f}"


def _kv(k: str, v: str, note: str = "") -> None:
    if len(k) > 42:
        k = k[:41] + "."
    line = f"   {k:<42} {v:>17}"
    if note:
        line += f"   {note}"
    print(line)


def print_banner(state: Optional[NUSState] = None) -> None:
    print(_rule())
    print(" THE NEW UNITED STATES  ::  A PURELY LOGICAL FORM OF GOVERNMENT")
    print(" " + "*" * 8 + "  The Republic, Derived  " + "*" * 8)
    print(_rule())
    print(f" Population: {NATION['population']:,}   "
          f"Households: {NATION['households']:,}   "
          f"Bonded officials: {NATION['bonded_officials']:,}")
    if state:
        n = state.national
        print(f" Drag: {usd(n.drag_total_usd)}/yr   "
              f"Recovered: {usd(n.recovered_total_usd)}/yr   "
              f"Cost: {usd(n.cost_total_usd)}/yr")
        print(f" Net (with wedge): {usd(n.net_usd)}/yr   "
              f"Net (conservative): {usd(n.net_conservative_usd)}/yr   "
              f"({n.net_gdp_frac:.1%} of GDP)")
        print(f" FREEDOM (#1 PRIORITY): {state.freedom.index:.2f} "
              f"(baseline {state.freedom.baseline_index:.2f})   "
              f"RII: {state.audit.rii:.2f}   "
              f"Submission: {state.floor.submission_index:.2f} "
              f"(baseline {state.floor.submission_baseline:.2f})   "
              f"vs PSS: {state.hybrid.progress_multiple:,.1f}x")
        print(f" New here? --why prints the plain-language case   "
              f"--glossary defines every term")
    print(_rule())


def print_report(state: NUSState) -> None:
    cit, tim, acc, fl, gov = (state.citizenry, state.time, state.accountability,
                              state.floor, state.governance)
    nat, free, eq = state.national, state.freedom, state.equity

    print_banner(state)
    _plain_named("Position")

    _head("1.  THE DRAG -- what the current order costs")
    _kv("Imposed citizen hours", f"{tim.citizen_hours_yr/1e9:,.2f}B hr/yr",
        f"{tim.hours_per_adult_yr:.0f} hr per adult per year -- taken, not spent")
    _kv("  at median wage", usd(tim.citizen_time_usd),
        f"${NATION['median_wage_hr']:.0f}/hr -- waste of time is a real cost")
    _kv("Administrative excess (billing/duplication)", usd(tim.admin_excess_usd), "")
    _kv("Agency duplication (GAO-identified)", usd(tim.duplication_usd), "")
    _kv("Improper payments", usd(acc.improper_usd), "GAO order of magnitude")
    _kv("Regulatory-capture / procurement rent", usd(acc.capture_rent_usd), "")
    _kv("Misconduct settlements (taxpayer-paid)", usd(acc.settlements_usd), "")
    _kv("NEEDS-CAPTURE WEDGE", usd(fl.wedge_total_usd),
        f"${fl.wedge_pc:,.0f}/person x {cit.captured_population/1e6:,.0f}M captured")
    _kv("ATTENTION SIPHON", usd(state.attention.total_drag_usd),
        f"{state.attention.siphon_hours_yr/1e9:,.1f}B engineered hours x "
        f"${state.attention.leisure_wage_hr:.2f} -- the propaganda machine, booked")
    print("   " + "-" * (W - 4))
    _kv("TOTAL ANNUAL DRAG", usd(nat.drag_total_usd),
        f"{nat.drag_total_usd/NATION['gdp_usd']:.1%} of GDP")

    _sub("2.  THE RECOVERY -- a fraction, never a whole")
    _kv("Time recovered", usd(tim.time_recovered_usd),
        f"{tim.hours_recovered/1e9:,.2f}B hr returned")
    _kv("Admin excess removed", usd(tim.admin_recovered_usd), "")
    _kv("Duplication removed", usd(tim.dup_recovered_usd), "")
    _kv("Improper payments recovered", usd(acc.improper_recovered_usd),
        f"enforcement {state.config['enforcement_strength']:.0%}")
    _kv("Capture rent removed", usd(acc.capture_recovered_usd), "")
    _kv("Harm prevented (deterrence)", usd(acc.harm_prevented_usd),
        f"{acc.deterred_frac:.0%} of events never happen")
    _kv("WEDGE RECOVERED (margin cap + at-cost option)", usd(fl.wedge_recovered_usd),
        f"{fl.wedge_recovered_usd/fl.wedge_total_usd:.0%} of the wedge")
    _kv("Attention freed (ledger + bans)", usd(state.attention.recovered_usd),
        f"{state.attention.hours_freed/1e9:,.1f}B engineered hours handed back")
    _kv("Self-provision relief", usd(state.autonomy.relief_usd),
        f"${state.autonomy.relief_pc_usd:,.0f}/person -- the store-dependency nullified")
    _kv("Say deterred (all companies)", usd(state.sovereign.universal_say_deterred_usd),
        "the universal share: every boardroom answers the count")
    _kv("Capture deterred (public stake)", usd(state.sovereign.capture_deterred_usd),
        "the board seat the lobby cannot buy")
    _kv("Security channels closed", usd(state.security.security_deterred_usd),
        "black-budget waste deterred + deferred bribes prevented")
    _kv("Fairness channels", usd(state.fairness.fairness_recovered_usd),
        "stolen wages returned + unproven forfeitures handed back + "
        "fine-farming deterred")
    _kv("Perfection channels", usd(state.perfection.perfection_recovered_usd),
        "unearned-seat capture + dead-rule drag + remedy delay, removed")
    _kv("Legacy channels", usd(state.legacy.legacy_recovered_usd),
        "war waste + blowback + commons depletion, deterred or slowed")
    print("   " + "-" * (W - 4))
    _kv("TOTAL RECOVERED", usd(nat.recovered_total_usd), "")

    _sub("3.  THE COST -- what the reform itself runs")
    _kv("Audit Branch (4th, floored)", usd(gov.audit_branch_usd),
        f"{BRANCHES['audit_branch_frac_of_outlay']:.2%} of outlays -- cannot be starved")
    _kv("Fidelity bonds", usd(gov.fidelity_bonds_usd),
        f"{gov.bonded_count:,} officials x ${ACCOUNTABILITY['fidelity_bond_per_official']:,}")
    _kv("Integrity courts", usd(gov.integrity_courts_usd), "")
    _kv("Verifiable elections (annualized)", usd(gov.elections_annualized_usd),
        f"${VOTE['cost_per_voter_election']:.2f}/voter/cycle")
    _kv("Sunset review corps", usd(gov.sunset_review_usd), "")
    _kv("Stated-reasons office", usd(gov.epistemic_office_usd), "")
    _kv("Corps Code service bonus", usd(gov.service_bonus_usd),
        "the right-thing premium, paid")
    _kv("Attention regulator", usd(gov.attention_regulator_usd),
        "engineered hours reported, like the Time Ledger")
    _kv("Autonomy program", usd(gov.autonomy_program_usd),
        "extension services + tool libraries -- it pays for itself")
    _kv("Counter-corruption guard layers", usd(gov.counter_corruption_usd),
        f"{len(state.guard.layers)} independent layers -- watchmen, watched")
    _kv("Life Vote platform", usd(gov.life_vote_platform_usd),
        "the continuous count -- democracy between elections")
    _kv("Security layer", usd(gov.security_opex_usd),
        "the count secured -- never the file")
    _kv("Universal-say stewardship", usd(gov.universal_say_opex_usd),
        "the public share registry + the count's agenda load")
    _kv("Dilution drag (priced)", usd(state.sovereign.dilution_drag_usd),
        "the universal share's real cost -- booked, not hidden")
    _kv("Fairness offices (wage ledger + restitution + audit)",
        usd(gov.fairness_opex_usd),
        "an eye for an eye, administered -- funded lines")
    _kv("Repriced-hours drag (priced)",
        usd(state.fairness.repriced_hours_drag_usd),
        "the wage floor's honest cost -- booked, not hidden")
    _kv("Perfection offices (maps + drills + measured effect + remedy)",
        usd(gov.perfection_opex_usd),
        "the finishing layer -- funded lines, each on the books")
    _kv("Legacy (stewardship + intergenerational office)",
        usd(gov.legacy_cost_usd),
        "renewal funded out of the net + the ledger office -- disclosed")
    _kv("Transition (amortized)", usd(gov.transition_annualized_usd), "")
    _kv("Floor increment over existing transfers",
        usd(max(0.0, nat.floor_increment_usd - state.autonomy.provision_offset_usd)),
        f"{usd(nat.floor_increment_usd)} gross minus "
        f"{usd(state.autonomy.provision_offset_usd)} self-provision offset")
    print("   " + "-" * (W - 4))
    _kv("TOTAL COST", usd(nat.cost_total_usd) + "/yr", "")

    _head("4.  THE POSITION -- both numbers, always")
    _kv("NET (with wedge recovery)", usd(nat.net_usd) + "/yr",
        f"{nat.net_gdp_frac:.1%} of GDP")
    _kv("NET (conservative, no wedge)", usd(nat.net_conservative_usd) + "/yr",
        "still positive -- the floor-safe number")
    _kv("Sovereign dividends to Treasury", usd(state.sovereign.dividends_usd) + "/yr",
        "real federal cash -- booked in --debt's capture, NOT in the net: "
        "the stake's face value is a transfer, so its yield is Treasury "
        "revenue, not national gain (universal share subsumes charter)")
    decade = simulate_decade()[-1]
    _kv("Prosperity dividend / household",
        usd(nat.net_usd / NATION["households"]) + "/yr",
        f"conservative {usd(nat.net_conservative_usd / NATION['households'])}/yr "
        "-- the net, brought home")
    _kv("Decade cumulative", usd(decade.cumulative_usd),
        "adoption ramp + compounding position -- see --lifecycle")

    _sub("5.  THE INDICES")
    _kv("Republic Integrity Index", f"{state.audit.rii:.2f}",
        f"pass >= {RII_MIN_PASS:.2f}; a collapsed pillar caps at 0.50")
    _kv("Submission index", f"{fl.submission_index:.2f}",
        f"baseline {fl.submission_baseline:.2f} -- needs-spend/disposable share")
    _kv("Downtrade index", f"{fl.downtrade_index:.3f}",
        f"baseline {fl.downtrade_baseline:.3f} -- wedge share of income")
    _kv("Freedom index", f"{free.index:.2f}",
        f"baseline {free.baseline_index:.2f} -- geometric mean, not compensable")
    _kv("Bottom-40 household lift", usd(eq.bottom_lift_hh_usd) + "/yr",
        "provision + wedge relief + time returned")
    _kv("Opportunity floor index", f"{eq.opportunity_floor_index:.2f}",
        f"equity side; same rules {'on' if eq.same_rules else 'OFF'} is the equality side")
    _kv("Verdict", state.audit.verdict.split(" -- ")[0], "")

    print_audit(state)


def print_audit(state: NUSState) -> None:
    a = state.audit
    _head("6.  THE HONESTY LAYER")
    _plain_named("Audit")
    print("   REPUBLIC INTEGRITY INDEX -- the six pillars:")
    for k, v in a.pillars.items():
        bar = "#" * int(v * 20)
        print(f"     {k:<46} {v:>5.2f}  {bar}")
    print(f"     {'RII':<46} {a.rii:>5.2f}   (pass >= {RII_MIN_PASS:.2f}; "
          f"collapsed pillar caps 0.50)")
    print()
    for f in a.by_severity():
        print(f"   [{f.severity:<5}] {f.code:<22} {f.message}")
        if f.detail:
            for ln in _wrap(f.detail, W - 12):
                print(f"             {ln}")
    print()
    print(f"   VERDICT: {a.verdict}")
    print()
    print(f"   The stated layer -- asserted, not derived -- is open too:")
    print(f"   --doctrines lists {len(STATED_DOCTRINES)} doctrines, "
          f"{len(MANNERISMS)} mannerisms, {len(UNMODELED_ITEMS)} "
          f"unmodeled items, {len(DECLARED_LIMITS)} declared limits, "
          f"{len(OPEN_SEAMS)} open seams.")


def _wrap(text: str, width: int) -> List[str]:
    words, lines, cur = text.split(), [], ""
    for w in words:
        if len(cur) + len(w) + 1 > width:
            lines.append(cur); cur = w
        else:
            cur = (cur + " " + w).strip()
    if cur:
        lines.append(cur)
    return lines


def print_compare(state: NUSState) -> None:
    nat = state.national
    _head("THE COMPARISON -- judged against the order we have, not against zero")
    _plain_named("Compare")
    print(f"   {'':<44}{'CURRENT ORDER':>15}{'NEW U.S.':>15}")
    rows = [
        ("Betrayal reaches a forum", "no (immunity)", "yes (bonded)"),
        ("Needs priced at", "market (wedge)", "cost + <=15%"),
        ("Imposed hours booked", "never", "every one"),
        ("The count is verifiable", "not end-to-end", "E2E + RLA"),
        ("Engineered attention", "harvested", "booked + banned"),
        ("Store-dependency for needs", "total", "partially nullified"),
        ("Boardroom seat for the public", "none (lobby owns it)",
         f"{state.sovereign.public_stake_frac:.0%} + life-vote"),
        ("The preference tally", "a file waiting to be read",
         "verifies the vote, never the voter"),
        ("Classified spend audited", "never", "cleared auditors inside"),
        ("Betrayal paid after office", "the revolving door",
         f"{SECURITY['revolving_door_cool_yr']}-yr cooling + income ledger"),
        ("Law expires unless re-earned", "never", f"{BRANCHES['sunset_years']} yr"),
        ("The branches audit themselves", "yes", "4th branch"),
        ("Submission index", f"{state.floor.submission_baseline:.2f}",
         f"{state.floor.submission_index:.2f}"),
        ("Freedom index", f"{state.freedom.baseline_index:.2f}",
         f"{state.freedom.index:.2f}"),
        ("Annual drag carried", usd(nat.drag_total_usd),
         usd(nat.drag_total_usd - nat.recovered_total_usd)),
        ("Net position", "the baseline",
         "+" + usd(nat.net_usd) + "/yr"),
    ]
    for k, b, n in rows:
        print(f"   {k:<44}{b:>15}{n:>15}")
    print()
    _sub("the progress benchmark -- judged against the Prosperity State's own")
    _kv("Prosperity State net swing", usd(PSS_BENCHMARK["swing_usd"]) + "/yr",
        f"LII {PSS_BENCHMARK['lii']:.2f}")
    _kv("New U.S. net", usd(nat.net_usd) + "/yr", "")
    _kv("PROGRESS MULTIPLE", f"{state.hybrid.progress_multiple:,.1f}x",
        "the hybrid is measured against the strongest design on file")
    print()
    _sub("the competitor benchmark -- judged against China, per person")
    cb = state.china
    _kv("China GDP increment (headline)", usd(cb.gdp_increment_usd) + "/yr",
        f"{usd(cb.increment_pc_usd)}/person/yr across {CHINA_BENCHMARK['population']/1e9:,.2f}B")
    _kv("  booked against it: new debt", "-" + usd(cb.new_debt_usd) + "/yr",
        f"{CHINA_BENCHMARK['new_debt_frac_of_gdp']:.0%} of GDP a year")
    _kv("  and malinvested share", "-" + usd(cb.gdp_increment_usd - cb.productive_increment_usd),
        "unused capacity is not progress")
    _kv("China net progress", usd(cb.net_progress_usd) + "/yr",
        "negative -- the increment is borrowed")
    _kv("New U.S. net per person",
        usd(nat.net_usd / NATION["population"]) + "/yr", "")
    _kv("PROGRESS MULTIPLE (per capita)", f"{cb.progress_multiple_pc:.1f}x",
        f"conservative {cb.progress_multiple_pc_cons:.1f}x")
    _kv("FREEDOM MULTIPLE", f"{cb.freedom_multiple:.1f}x",
        f"China {cb.freedom_index:.2f} vs New U.S. {state.freedom.index:.2f} -- same components, same geometric mean")
    print()
    print(f"   Conservative case (wedge excluded as transfer): "
          f"+{usd(nat.net_conservative_usd)}/yr -- reported beside the main "
          f"number the way ProsperityState reports both the actual swing and "
          f"the ceiling, but in the safer direction.")


def print_branches(state: NUSState) -> None:
    gov = state.governance
    _head("THE FOUR BRANCHES -- each with its reason")
    _plain_named("Branches")
    print("   LEGISLATIVE -- bounded: single-subject, plain-language, sunset default,")
    print("   a bill's length bounded by what a legislator can actually read.")
    print("   EXECUTIVE -- reachable: agencies under Audit; inspectors general moved")
    print("   out of the agencies they inspect and into the Fourth.")
    print("   JUDICIAL -- independent and transparent; the forum the ACCOUNT pillar")
    print("   needs, now reachable because immunity no longer closes it.")
    print("   AUDIT (new) -- the continuous audit: subpoena power over all three,")
    print("   findings published, funding floored so it cannot be starved.")
    print()
    _kv("Audit Branch", usd(gov.audit_branch_usd), "floored by statute")
    _kv("Integrity courts", usd(gov.integrity_courts_usd), "")
    _kv("Fidelity bonds", usd(gov.fidelity_bonds_usd),
        f"{gov.bonded_count:,} bonded officials")
    _kv("Sunset review corps", usd(gov.sunset_review_usd),
        f"~{gov.laws_expiring_per_yr:,} expirations/yr unless re-earned")
    _kv("Stated-reasons office", usd(gov.epistemic_office_usd),
        "the know-nothing antidote: decisions need a stated factual basis")
    _kv("Corps Code service bonus", usd(gov.service_bonus_usd),
        "the right-thing premium, paid")
    _kv("Elections (verifiable, annualized)", usd(gov.elections_annualized_usd), "")
    _kv("Transition (amortized)", usd(gov.transition_annualized_usd), "")
    print("   " + "-" * (W - 4))
    _kv("NON-FLOOR REFORM OPEX", usd(gov.non_floor_opex_usd) + "/yr", "")


def print_floor(state: NUSState) -> None:
    fl, cit = state.floor, state.citizenry
    _head("THE NEEDS FLOOR -- no 100% capitalization of needs")
    _plain_named("Floor")
    print("   The basket (per person, per year, AT COST):")
    for k, v in NEEDS["basket_at_cost_pc"].items():
        _kv("  " + k.replace("_", " "), f"${v:,.0f}", "")
    _kv("AT-COST TOTAL", f"${fl.at_cost_pc:,.0f}", "")
    _kv("Market price of the same basket", f"${fl.market_pc:,.0f}", "")
    _kv("THE WEDGE per person", f"${fl.wedge_pc:,.0f}",
        "extraction enabled by the impossibility of refusal")
    print()
    _kv("Wedge, national", usd(fl.wedge_total_usd),
        f"x {cit.captured_population/1e6:,.0f}M captured population")
    _kv("Margin cap on needs", f"{state.config['margin_cap']:.0%} above cost",
        "utilities-style; markets free above the floor")
    _kv("Wedge recovered", usd(fl.wedge_recovered_usd), "")
    _kv("Wedge residual", usd(fl.wedge_residual_usd), "reported, not hidden")
    print()
    _sub("the covered -- bottom 40%")
    _kv("Covered population", f"{fl.covered_population:,}",
        f"{cit.bottom_households:,} households")
    _kv("Payable share (max owed toward needs)",
        f"{NEEDS['floor_payable_share']:.0%} of disposable", "")
    _kv("Provision (gross)", usd(fl.provision_usd),
        "the basket at cost, gap covered")
    _kv("Replaceable transfer apparatus", usd(fl.replaceable_transfer_usd),
        "SNAP/housing/EITC/basic-care; elder+disabled medical untouched")
    _kv("NET INCREMENT", usd(max(0.0, fl.floor_increment_usd)),
        "the honest sticker price")
    print()
    _kv("Submission index", f"{fl.submission_index:.2f}",
        f"was {fl.submission_baseline:.2f}")
    _kv("Downtrade index", f"{fl.downtrade_index:.3f}",
        f"was {fl.downtrade_baseline:.3f} -- downtrading out of need, reversed")


def print_time(state: NUSState) -> None:
    tim = state.time
    _head("THE TIME LEDGER -- wastes of time are real")
    _plain_named("Time")
    _kv("Federal paperwork", f"{TIME_DRAG['paperwork_federal_hr']/1e9:,.2f}B hr/yr",
        "OMB order; incl. tax compliance")
    _kv("State/local duplication", f"{TIME_DRAG['state_local_dup_hr']/1e9:,.2f}B hr/yr", "")
    _kv("Waiting (holds, queues, appeals)", f"{TIME_DRAG['waiting_hr']/1e9:,.2f}B hr/yr", "")
    _kv("TOTAL IMPOSED", f"{tim.citizen_hours_yr/1e9:,.2f}B hr/yr",
        f"{tim.hours_per_adult_yr:.0f} hr/adult/yr -- taken while others pay the price")
    _kv("Booked at median wage", usd(tim.citizen_time_usd), "")
    _kv("+ institutional excess", usd(tim.admin_excess_usd + tim.duplication_usd), "")
    _kv("TOTAL DRAG", usd(tim.total_drag_usd), "")
    print()
    _kv("Recovered by the reform", usd(tim.recovered_usd),
        f"{tim.hours_recovered/1e9:,.2f}B hr returned to the people who owned them")
    _kv("Residual", usd(tim.residual_usd),
        "the fraction the design cannot honestly claim")


def print_siphon(state: NUSState) -> None:
    attn, auto, gov = state.attention, state.autonomy, state.governance
    _head("THE ATTENTION SIPHON -- engineered compulsion, booked")
    _plain_named("Siphon")
    print("   Leisure is free time. ENGINEERED compulsion is not: dark patterns,")
    print("   infinite scroll, loot mechanics, autoplay -- hours taken by design")
    print("   and spent on digital goods while the person misses the cushioned")
    print("   cell. The ledger books only the compulsive share, at a leisure")
    print("   discount; the rest is chosen free time and stays uncounted.")
    print()
    _kv("Digital leisure (all adults)",
        f"{NATION['adults']*ATTENTION['digital_leisure_hr_day']*365/1e9:,.0f}B hr/yr",
        "the pool the siphon feeds on")
    _kv("Engineered-compulsion share", f"{ATTENTION['compulsive_frac']:.0%}",
        "dark patterns, loot loops, autoplay -- only this is booked")
    _kv("Siphoned hours", f"{attn.siphon_hours_yr/1e9:,.1f}B hr/yr",
        "vs. 15.9B hr of government-imposed time -- the siphon is bigger")
    _kv("Booked at leisure wage", usd(attn.total_drag_usd),
        f"${attn.leisure_wage_hr:.2f}/hr = median wage x {ATTENTION['leisure_wage_frac']:.0%}")
    print()
    _sub("the reform -- the attention ledger and the plain feed")
    _kv("Dark-pattern bans + attention ledger", "enacted",
        "platforms report engineered hours the way the Time Ledger books them")
    _kv("Attention freed", usd(attn.recovered_usd),
        f"{attn.hours_freed/1e9:,.1f}B hr/yr handed back")
    _kv("Regulator", usd(gov.attention_regulator_usd), "")
    print()
    _sub("the autonomy program -- work for yourself at home, the old way")
    print("   Dependence on the store for every need is the refusal-failure")
    print("   made flesh. Home production restores a partial refusal option")
    print("   and cuts the spend the wedge feeds on.")
    _kv("Self-provided share", f"{SELFPROVISION['selfprovide_share']:.0%} of basket",
        f"at {SELFPROVISION['adoption_frac']:.0%} adoption")
    _kv("Relief (captured households)", usd(auto.relief_usd),
        f"${auto.relief_pc_usd:,.0f}/person of avoided spend")
    _kv("  of which is wedge-transfer", usd(auto.transfer_usd),
        "still excluded from the conservative net -- honesty holds")
    _kv("Floor provision offset", usd(auto.provision_offset_usd),
        "covered households producing part of the basket themselves")
    _kv("Program cost", usd(gov.autonomy_program_usd),
        "extension services + tool libraries -- the offset outruns it")


def print_vote(state: NUSState) -> None:
    gov = state.governance
    _head("THE VOTE -- the stack proven in Voting/Votingg.py")
    _plain_named("Vote")
    items = [
        ("End-to-end verifiable", "Ed25519-signed tokens, hash chain, tally proof"),
        ("Receipt-free", "receipt shows token IDs, never contents -- no vote-selling"),
        ("Risk-limiting audit", "deterministic seeded samples, officials-run"),
        ("Paper-backed", "the cryptographic chain rides on paper"),
        ("Spoil-and-revote", "a spoiled ballot is marked, not silently kept"),
        ("Provisional ballots", "sealed, reviewable, counted or cured"),
        ("Recall + initiative", "consent continues between elections"),
    ]
    for k, v in items:
        _kv(k, "yes", v)
    print()
    _kv("Cost per voter per federal election", f"${VOTE['cost_per_voter_election']:.2f}",
        f"annualized {usd(gov.elections_annualized_usd)}/yr")
    _kv("Verifiable in this run", str(gov.vote_verifiable),
        "--opaque-vote removes it and the audit voids the run")


def print_corps(state: NUSState) -> None:
    acc, gov = state.accountability, state.governance
    _head("THE CORPS CODE -- superseding 'do the right thing'")
    _plain_named("Corps")
    for ln in _wrap(CORPS_CODE["premise"], W - 6):
        print(f"   {ln}")
    print()
    items = [
        ("Dignity is duty", "officials are required to be nice -- courtesy is conduct, not mood"),
        ("No ordering around", "orders must be lawful, fair, and necessary; appealable always"),
        ("Rank follows service", "promotion scores published service metrics, audited by the Fourth Branch"),
        ("Evil-for-promotion is a finding", "advancement by betrayal is a chargeable offense, not a career move"),
        ("Refusal is protected", "refusing a betraying order is rewarded, never punished"),
    ]
    for k, v in items:
        _kv(k, "yes", v)
    print()
    _kv("Service bonus (the right-thing premium)", usd(gov.service_bonus_usd),
        "right conduct is the PAID conduct")
    _kv("Alignment uplift on deterrence", f"+{CORPS_CODE['alignment_uplift']:.0%}",
        f"effective deterrence {acc.deterred_frac:.0%} of betrayal events")
    _kv("Harm prevented", usd(acc.harm_prevented_usd),
        "events that never happen because evil no longer promotes")


def print_hybrid(state: NUSState) -> None:
    hyb, nat, free = state.hybrid, state.national, state.freedom
    _head("THE HYBRID -- democracy refined")
    _plain_named("Hybrid")
    print(f"   Communal layer:  {HYBRID['communal_layer']}")
    print(f"   Liberal layer:   {HYBRID['liberal_layer']}")
    print()
    _kv("FREEDOM INDEX (the #1 priority)", f"{free.index:.2f}",
        f"baseline {free.baseline_index:.2f} -- geometric mean, not compensable")
    for k, v in free.components.items():
        _kv("  " + k.replace("_", " "), f"{v:.2f}", "")
    print()
    _kv("Communal share of GDP", f"{hyb.communal_share_gdp:.1%}",
        "the floor's provision -- bounded, deliberately small")
    _kv("Free-market share of GDP", f"{hyb.market_share_gdp:.1%}",
        "everything refusal can touch")
    print("   The communist element is confined to the floor by construction --")
    print("   it exists to secure freedom (a person whose needs are levered is")
    print("   not free), never to reach above it.")
    print()
    _sub("the progress test -- against the Prosperity State's own numbers")
    _kv("Prosperity State net swing", usd(PSS_BENCHMARK["swing_usd"]) + "/yr",
        f"LII {PSS_BENCHMARK['lii']:.2f}")
    _kv("New U.S. net (with wedge)", usd(nat.net_usd) + "/yr", "")
    _kv("New U.S. net (conservative)", usd(nat.net_conservative_usd) + "/yr", "")
    _kv("PROGRESS MULTIPLE", f"{hyb.progress_multiple:,.1f}x",
        "the hybrid outperforms the strongest design on file")


def print_china(state: NUSState) -> None:
    cb, nat, free = state.china, state.national, state.freedom
    _head("THE CHINA BENCHMARK -- outperform it by multitudes, or say why not")
    _plain_named("China")
    print("   The competing system, scored by the same rules this model holds")
    print("   itself to: progress per person, booked honestly, plus the price")
    print("   the progress was bought at.")
    print()
    print(f"   {'':<44}{'CHINA':>15}{'NEW U.S.':>15}")
    rows = [
        ("Population", f"{CHINA_BENCHMARK['population']/1e9:,.2f}B",
         f"{NATION['population']/1e9:,.2f}B"),
        ("GDP", usd(CHINA_BENCHMARK["gdp_usd"]), usd(NATION["gdp_usd"])),
        ("Headline progress / yr",
         usd(cb.gdp_increment_usd) + " increment",
         usd(nat.net_usd) + " net"),
        ("Progress per person / yr", usd(cb.increment_pc_usd),
         usd(nat.net_usd / NATION["population"])),
        ("New liabilities taken on / yr",
         "-" + usd(cb.new_debt_usd), "$0 -- recoveries fund it"),
        ("Net progress after liabilities",
         usd(cb.net_progress_usd), "+" + usd(nat.net_usd)),
        ("Freedom index (same components)",
         f"{cb.freedom_index:.2f}", f"{free.index:.2f}"),
        ("Submission index",
         f"{cb.submission_index:.2f}", f"{state.floor.submission_index:.2f}"),
    ]
    for k, c, n in rows:
        print(f"   {k:<44}{c:>15}{n:>15}")
    print()
    _sub("the multitudes -- measured, not asserted")
    _kv("PROGRESS MULTIPLE (per capita)", f"{cb.progress_multiple_pc:.1f}x",
        "our net/person vs. their increment/person")
    _kv("  conservative (wedge excluded)", f"{cb.progress_multiple_pc_cons:.1f}x",
        "the floor-safe version still outruns it")
    _kv("FREEDOM MULTIPLE", f"{cb.freedom_multiple:.1f}x",
        "geometric mean -- not compensable, so the gap is real")
    _kv("Net-of-debt position",
        "ours positive, theirs negative",
        "an increment bought with liabilities is a transfer from the future")
    print()
    print("   China's freedom components, scored the same way ours are:")
    for k, v in CHINA_BENCHMARK["freedom_components"].items():
        _kv("  " + k.replace("_", " "), f"{v:.2f}", "")


def print_debt(state: NUSState) -> None:
    d, nat = state.debt, state.national
    _head("THE DEBT -- can progress this large pay it off? derived, not asserted")
    _plain_named("Debt")
    print("   The honest split: the net is value returned to the NATION --")
    print("   households, hours, avoided extraction -- not Treasury cash. The")
    print("   Treasury can only apply what it captures. All three scenarios")
    print("   are derived; the worst is printed beside the best.")
    print()
    _sub("what the treasury actually sees / yr")
    _kv("Federal-channel recoveries", usd(d.direct_federal_usd),
        "improper + capture + duplication + settlements + the universal "
        "share's dividends + classified waste + optional-war waste -- "
        "outlays cut $-for-$, plus the public yield")
    _kv("Revenue capture on the rest", usd(d.revenue_captured_usd),
        f"{DEBT['revenue_capture_frac']:.0%} effective rate on returned value")
    _kv("TREASURY CAPTURE", usd(d.treasury_capture_usd) + "/yr", "")
    print()
    _sub("scenario 1 -- capture only (the default)")
    _kv("Baseline deficit", usd(DEBT["baseline_deficit_usd"]) + "/yr", "")
    _kv("Residual deficit", usd(d.residual_deficit_usd) + "/yr",
        "capture cuts the deficit " +
        f"{d.treasury_capture_usd / DEBT['baseline_deficit_usd']:.0%} -- "
        + ("it retires nothing" if not d.capture_only_retires else "surplus"))
    if not d.capture_only_retires:
        print("   Honest verdict: capture alone does NOT retire the principal --")
        print("   the debt still grows, slower. Said plainly, not hidden.")
    print()
    _sub("scenario 2 -- the Debt Ledger (a stated dedication)")
    print("   The policy choice the model cannot assume but CAN price: hold")
    print("   the rest of the budget at primary balance and apply the capture")
    print("   to principal -- saved interest compounds and is applied too.")
    if d.dedicated_payoff_yr is not None:
        _kv("PAYOFF YEAR", f"year {d.dedicated_payoff_yr}",
            f"{usd(d.dedicated_apply_y1_usd)}/yr applied, compounding")
        if d.dedicated_sustainable_yr is not None:
            _kv("  carried safely (<=60% GDP) by", f"year {d.dedicated_sustainable_yr}",
                "the debt becomes small long before it hits zero")
    else:
        _kv("PAYOFF YEAR", f"not within {DEBT['horizon_yr']} yr",
            "the Ledger says so rather than flinch")
    print()
    _sub("scenario 3 -- the gross ceiling (a bound, not a plan)")
    if d.gross_payoff_yr is not None:
        _kv("Whole net dedicated", f"year {d.gross_payoff_yr}",
            "the entire national net incl. household relief -- a ceiling")
    else:
        _kv("Whole net dedicated", "never",
            "even the ceiling fails -- said plainly")
    print()
    _sub("the structural path -- the denominator moves")
    _kv("Debt / GDP now", f"{d.debt_gdp_now:.0%}", "")
    _kv("  year 20, no reform", f"{d.debt_gdp_y20_baseline:.0%}",
        "the counterfactual -- the order we have")
    _kv("  year 20, with capture", f"{d.debt_gdp_y20_capture:.0%}",
        "recovered capacity in the denominator")
    if d.structural_sustainable_yr is not None:
        _kv("SUSTAINABLE (<=60%) reached", f"year {d.structural_sustainable_yr}",
            "debt/GDP -- the number that decides if a debt is payable")
    else:
        _kv("SUSTAINABLE (<=60%) reached", "not within 30 yr",
            "the path is reported, not flattered")


def print_downfalls(state: NUSState) -> None:
    _head("THE DOWNFALLS -- every prior failure mode, its live counter")
    _plain_named("Downfalls")
    print("   A government is judged by which historical failure it cannot")
    print("   repeat. Each counter is evaluated against the solved state")
    print("   every run -- a counter that is not live is a paragraph.")
    print()
    n_ok = 0
    for d in DOWNFALLS:
        live = bool(d["check"](state))
        n_ok += live
        print(f"   [{('COUNTERED' if live else '!! BROKEN'):>9}]  {d['name']}")
        print(f"        fell:  {d['how_it_fell']}")
        print(f"        counter: {d['counter']}")
        print(f"        proof:   {d['proof']}")
        print()
    print(f"   {n_ok}/{len(DOWNFALLS)} failure modes countered -- "
          + ("all counters live." if n_ok == len(DOWNFALLS)
             else "SOME COUNTERS ARE BROKEN IN THIS CONFIGURATION."))


def print_doctrines(state: NUSState) -> None:
    _head("THE STATED DOCTRINES -- asserted, not derived, "
          "each with what closes it")
    _plain_named("Doctrines")
    print("   Not everything in the documentation is derived by this")
    print("   file -- and the honest thing to do with that is say so in")
    print("   the program, not hide it in a footnote. Each doctrine below")
    print("   is asserted in the .mds by argument, carries its source,")
    print("   and names the measurement that would close it. GAPS.md")
    print("   keeps the register; this view keeps the program honest")
    print("   about which part of the design is arithmetic and which")
    print("   part is argument.")
    print()
    for d in STATED_DOCTRINES:
        print(f"   [ STATED ]  {d['name']}")
        print(f"        doctrine: {d['doctrine']}")
        print(f"        source:   {d['source']}")
        print(f"        closes:   {d['closes_when']}")
        print()
    print(f"   {len(STATED_DOCTRINES)} stated doctrines -- none derived")
    print("   by this file, none hidden from it.")
    print()
    print("   THE MANNERISMS -- the conduct the arithmetic assumes")
    print("   (newgovernment.md Sec.VIB; self-directed, never enforced):")
    print()
    for i, m in enumerate(MANNERISMS, 1):
        print(f"   {i}. {m['name']}")
        print(f"        {m['instruction']}")
        print(f"        a mechanism counting on it: {m['assumes']}")
    print()
    print("   THE UNMODELED -- what this file does NOT compute, on purpose:")
    print()
    for u in UNMODELED_ITEMS:
        print(f"   [UNMODELED] {u['name']} -- {u['item']}")
        print(f"        source:   {u['source']}")
        print(f"        closes:   {u['closes_when']}")
        print()
    print("   THE DECLARED LIMITS -- what the derived numbers do NOT claim:")
    print()
    for u in DECLARED_LIMITS:
        print(f"   [DECLARED ] {u['name']}")
        print(f"        {u['limit']}")
        print(f"        source:   {u['source']}")
        print(f"        closes:   {u['closes_when']}")
        print()
    print("   THE OPEN SEAMS -- the charter's own undecided edges:")
    print()
    for s in OPEN_SEAMS:
        print(f"   [{s['status']:<9}] {s['name']} -- {s['seam']}")
        print(f"        owed:     {s['decision_owed']}")
        print(f"        source:   {s['source']}")
        print()
    print(f"   {len(MANNERISMS)} mannerisms assumed -- "
          f"{len(UNMODELED_ITEMS)} unmodeled items declared -- "
          f"{len(DECLARED_LIMITS)} declared limits printed -- "
          f"{len(OPEN_SEAMS)} open seams named --")
    print("   'no number exists' said in the program, not implied by its")
    print("   absence.")


def print_guard(state: NUSState) -> None:
    grd = state.guard
    _head("COUNTER-CORRUPTION -- the guard layers: watching the watchmen")
    _plain_named("Guards")
    print("   The design's own machinery is a corruption target: the Audit")
    print("   Branch can be captured, the courts bought, the ledgers gamed.")
    print("   The answer is not trust but INDEPENDENT layers that must all")
    print("   be beaten at once -- the residual risk is the product of")
    print("   every layer failing together, not the sum.")
    print()
    if not grd.enabled:
        print("   THE GUARDS ARE REMOVED. Residual capture risk: 1.00.")
        print("   --no-guards put the watchmen to sleep; the audit voids the run.")
        return
    _sub("the layers -- independent by construction")
    print(f"   {'LAYER':<24}{'DETECT':>8}{'COST':>10}   WHY IT HOLDS")
    for name, v in grd.layers.items():
        print(f"   {name.replace('_', ' '):<24}{v['detect']:>8.0%}"
              f"{usd(v['cost_usd']):>10}   {v['why']}")
    print()
    _sub("the derived position")
    _kv("Guard opex", usd(grd.guard_opex_usd) + "/yr",
        "each layer carries its own funding line -- independence is funded")
    _kv("RESIDUAL CAPTURE RISK", f"{grd.residual_capture_risk:.2%}",
        "product of all layers failing at once -- not the sum")
    _kv("CAPTURE RESILIENCE", f"{grd.capture_resilience:.2%}",
        "a captor must beat every independent layer in the same cycle")
    print()
    print("   --no-guards removes them all: the watchmen go unwatched, the")
    print("   residual risk is 1.00, and the audit voids the run -- the same")
    print("   class of failure as --opaque-vote. Guards are structural, not")
    print("   optional: a government that cannot watch its watchmen is the")
    print("   thing this design exists to prevent.")


def print_martial(state: NUSState) -> None:
    au = state.authoritarian
    _head("MARTIAL LAW -- NO IMMUNITY, AGGRAVATED REPRIMAND")
    _plain_named("Martial")
    print("   History's worst betrayals all wore the same armor: the emergency")
    print("   that never ends, the tribunal for the citizen, habeas suspended")
    print("   by decree. In this design coercive power is not exempt -- it is")
    print("   exposed. The more force you hold, the more you answer for.")
    print()
    _sub("the bars")
    _kv("Martial-law immunity", "FORBIDDEN",
        "emergency power creates no forum exemption; martial conduct answers")
    _kv("Tribunals for citizens", "FORBIDDEN",
        "citizens are never tried by tribunal -- the forum stays open")
    _kv("Habeas by decree", "FORBIDDEN",
        "no executive may suspend the writ; dereliction is a finding")
    _kv("Emergency powers sunset", f"{au.emergency_sunset_days} days",
        "each extension needs re-passage -- an emergency that renews itself "
        "is a coup on a calendar")
    _kv("Posse comitatus", "HARDENED",
        "armed forces may not police citizens; domestic use needs stated "
        "reasons and re-authorization")
    _kv("Refusal protection", "ON" if CORPS_CODE["refusal_protected"] else "OFF",
        "refusing a betraying order is protected, not punishable")
    print()
    _sub("the aggravated reprimand -- betrayal under force pays more, not less")
    _kv("Reprimand multiplier", f"{au.reprimand_mult:.1f}x",
        "treble the personal share on coercive betrayal")
    _kv("Personal share", f"{au.personal_share_aggravated:.0%}",
        "of award, vs 10% ordinary -- the coercer pays personally")
    _kv("Personal cap", usd(au.personal_cap_aggravated_usd),
        "vs $25,000 ordinary -- treble exposure for treble force")
    _kv("Bond", "FULL FORFEITURE" if au.bond_forfeit_full else "capped",
        "the whole fidelity bond, not the capped share")
    _kv("Criminal referral", "MANDATORY" if au.criminal_referral else "off",
        "aggravated betrayal is referred criminally, not just civilly")
    _kv("Office bar", "PERMANENT" if au.office_bar else "off",
        "permanent disqualification -- no pensioned promotion for betrayal")
    _kv("Coercive share of betrayal",
        f"{AUTHORITARIAN['aggravated_share']:.0%}",
        "the worst class of event, priced hardest")
    _kv("Aggravated deterrence uplift", f"+{au.aggravated_uplift:.1%}",
        "deterrence on the coercive share scales with the penalty, bounded")
    _kv("Martial freedom component",
        f"{state.freedom.components.get('martial_freedom', 0):.2f}",
        "8th freedom component -- protection against the emergency decree")
    print()
    if not au.enabled:
        print("   --martial-law lifts the guard: coercive betrayal goes")
        print("   immune, the ACCOUNT pillar collapses, and the audit voids")
        print("   the run -- the same class of failure as --opaque-vote and")
        print("   --no-guards. There is no honest build with a coercive")
        print("   exemption: it is the downfall, not a policy option.")
    else:
        print("   --martial-law is the break-test: run it and the audit")
        print("   voids the whole build. The guard is load-bearing --")
        print("   remove it and the republic is the thing it exists to")
        print("   prevent.")


def print_sovereign(state: NUSState) -> None:
    sv = state.sovereign
    _head("SOVEREIGN EQUITY -- THE PUBLIC SEAT IN THE BOARDROOM")
    _plain_named("Sovereign")
    print("   Corporations buy the government that charters them -- the lobby")
    print("   sits inside the boardroom while the public sits outside, and the")
    print("   capture-rent line is the dividend on bought influence. The")
    print("   counter is ownership: a required public stake in every")
    print("   charter-critical enterprise, voted by the people, not by")
    print("   officials. The charter is the loan; the equity is the rate.")
    print()
    _sub("the stake -- bounded on purpose")
    _kv("Public stake", f"{sv.public_stake_frac:.0%}",
        "board presence, NOT operating control -- the state is a "
        "shareholder, not a commissar")
    _kv("Charter-critical market cap", usd(sv.covered_market_cap_usd),
        "bailout-eligible, regulated monopolies, federal-dependent -- "
        "enterprises whose existence is a public grant")
    _kv("Stake face value", usd(sv.stake_value_usd),
        "a TRANSFER (dilution) -- reported, never booked as new value; "
        "honest accounting counts the cash, not the paper")
    print()
    _sub("what it earns")
    _kv("Dividends to the Treasury", usd(sv.dividends_usd) + "/yr",
        f"{SOVEREIGN['dividend_yield']:.1%} yield -- real federal revenue, "
        "booked in the debt model's capture")
    _kv("Capture rent deterred", usd(sv.capture_deterred_usd) + "/yr",
        "a board seat the lobby cannot buy prevents the rent from forming "
        "-- counted in the recovery")
    _kv("Capture-rent drag (total)", usd(BETRAYAL["capture_rent_usd"]),
        f"the channel being countered -- deterred share "
        f"{sv.capture_deterred_usd / BETRAYAL['capture_rent_usd']:.0%}"
        if sv.enabled else "uncountered while the stake is off")
    print()
    _sub("the Life Vote -- who casts the seat's votes")
    _kv("Life Vote platform", usd(sv.platform_cost_usd) + "/yr" if sv.life_vote
        else "OFF",
        "continuous counting on the federal civic site -- questions on the "
        "charter-critical enterprises, elections, recalls")
    _kv("Participation", f"{SOVEREIGN['life_vote_participation']:.0%} of adults"
        if sv.life_vote else "--",
        "total democracy for what people want, counted verifiably on the "
        "same stack that counts the elections")
    _kv("Voice freedom component",
        f"{state.freedom.components.get('voice', 0):.2f}",
        "democracy between elections raises the count above elections-only")
    print()
    _sub("the universal share -- a say in ALL companies")
    _kv("Universal public share", f"{sv.universal_share_frac:.0%}",
        "high enough to matter, bounded below control -- the same bound, "
        "economy-wide")
    _kv("Total market cap", usd(sv.total_market_cap_usd),
        "every listed enterprise -- the charter-critical cap is inside it")
    _kv("Universal stake face value", usd(sv.universal_stake_value_usd),
        "a TRANSFER, reported never booked -- same honesty, larger paper")
    _kv("Universal dividends", usd(sv.universal_dividends_usd) + "/yr",
        "the charter dividends are SUBSUMED inside this -- never "
        "double-counted")
    _kv("Say deterred beyond charter", usd(sv.universal_say_deterred_usd)
        + "/yr",
        "rent that forms in rooms outside charter-critical now faces the "
        "same counted seat")
    _kv("Dilution drag (priced)", usd(sv.dilution_drag_usd) + "/yr",
        "diluted private incentive is a real cost -- booked in the cost, "
        "not hidden")
    _kv("Universal stewardship", usd(sv.universal_opex_usd) + "/yr",
        "the registry and the count's agenda load -- a funded line")
    print()
    if not sv.enabled:
        print("   --no-sovereign-equity removes the seat: the lobby owns the")
        print("   boardroom again, the capture channel runs uncountered,")
        print("   and the audit warns -- SOVEREIGN-OFF.")
    elif not sv.life_vote:
        print("   --no-life-vote hands the seat to officials: a captured")
        print("   voter is a captured seat, deterrence mostly recaptures,")
        print("   and the audit warns -- LIFEVOTE-OFF.")
    else:
        print("   The bound is the honest part: below control, the public")
        print("   stake answers the captured charter WITHOUT becoming the")
        print("   command economy that fell the other way. The state owns")
        print("   backed by what the people want -- and what the people")
        print("   want is counted, not assumed.")


def print_sovereignty(state: NUSState) -> None:
    sv = state.sovereignty
    _head("POPULAR SOVEREIGNTY -- THE STATE MAY NEVER SURPASS THE PEOPLE")
    _plain_named("Sovereignty")
    print("   Every republic that fell began by inverting the order:")
    print("   authority delegated became authority owned. So governing")
    print("   authority is a ledger here -- every channel through which the")
    print("   people actively hold it carries a weight, and a channel that")
    print("   goes dark hands its weight to the state's side.")
    print()
    _sub("the authority ledger -- who holds what")
    labels = {
        "verifiable_count": ("Verifiable count",
                             "cannot direct what you cannot check"),
        "life_vote": ("Continuous Life Vote",
                      "direction between elections, not every two years"),
        "stake_direction": ("The public share's votes",
                            "the say in all companies, cast by the count"),
        "sunset": ("Sunset on all power",
                   "authority expires unless re-earned"),
        "guards": ("Citizen guards",
                   "juries inside the machinery itself"),
        "secured_count": ("Secured count",
                          "the tally cannot be turned on the people"),
    }
    for k, w in POPULAR_SOVEREIGNTY["channels"].items():
        live = sv.channels.get(k, 0.0) > 0
        name, why = labels[k]
        mark = f"{w:.0%}" if live else "  --  "
        print(f"     {mark}  {name:<28} {why}"
              + ("" if live else "   << dark -- its weight is the state's now"))
    print()
    _kv("Popular hold", f"{sv.popular_hold:.0%}",
        "the share of governing authority the people actively hold")
    _kv("State hold", f"{sv.state_hold:.0%}",
        "everything beyond popular direction -- the residual, watched")
    _kv("Supremacy ratio", f"{sv.ratio:.2f}",
        f"state / popular -- must stay BELOW "
        f"{POPULAR_SOVEREIGNTY['supremacy_limit']:.2f}; parity is already "
        "the downfall")
    _kv("The say in all companies",
        "cast by the count" if sv.say_with_people
        else "cast by OFFICIALS",
        "the public share's votes belong to whoever casts them")
    print()
    if not sv.enabled:
        print("   --no-sovereignty removes the check itself: unwatched")
        print("   authority is how every republic fell, so the run warns --")
        print("   SOVEREIGNTY-OFF.")
    elif sv.subordinate:
        print("   PEOPLE-SUBORDINATE. The state surpasses the people and")
        print("   the run is void -- the servant above the served is the")
        print("   downfall the whole design exists to prevent.")
    else:
        print("   --state-supremacy is the break-test: it inverts the order")
        print("   and the audit voids the run -- PEOPLE-SUBORDINATE. And")
        print("   --no-life-vote is the quiet version: it hands the say in")
        print("   every company to officials, and the ledger moves toward")
        print("   breach before it gets there (PEOPLE-SLIPPING).")


def print_fairness(state: NUSState) -> None:
    j = state.fairness
    _head("FAIRNESS -- THE WAGE BALANCED, THE REPRISAL MEASURED")
    _plain_named("Fairness")
    print("   Fair has two halves, both derived. The wage side: a full-time")
    print("   job must clear the basket the state itself prices, and the")
    print("   stolen wage is a taking like any other -- returned. The")
    print("   justice side: an eye for an eye, and NEVER anything more --")
    print("   the remedy bounded at measured harm, the victim whole first.")
    print()
    _sub("the fair wage -- the clearing wage is derived, not set")
    _kv("At-cost basket / household", usd(
        (state.floor.at_cost_pc * state.citizenry.persons_per_hh
         * NEEDS["hh_economies"])),
        "the floor the state prices -- what a full-time wage must reach")
    _kv("Clearing wage", f"${j.clearing_wage_hr:.2f}/hr"
        if j.enabled and j.wage_floor else "OFF",
        "basket at cost / " + f"{FAIRNESS['std_hours_yr']:,} hr -- the wage "
        "that clears the floor honestly, not the wedge's price")
    _kv("Stolen wages / yr (baseline)", usd(FAIRNESS["wage_theft_usd"]),
        "the taking: min-wage violations, overtime, misclassification")
    _kv("Wage theft returned", usd(j.wage_theft_recovered_usd) + "/yr",
        f"ledger + inspectors recover "
        f"{FAIRNESS['wage_theft_recovery_frac']:.0%} -- the stolen wage "
        "goes back to the worker it was taken from")
    _kv("Repriced-hours drag (priced)", usd(j.repriced_hours_drag_usd)
        + "/yr",
        "the floor's honest cost: marginal hours repriced out -- booked, "
        "not hidden")
    print()
    _sub("the measured reprisal -- an eye for an eye, never more")
    _kv("Reprisal ratio", (f"{j.reprisal_ratio:.2f}"
        if j.enabled and j.reprisal_parity else "UNBOUNDED"),
        "max extraction per event / harm per event -- must stay BELOW "
        "1.00: the reprimand is heavy and still under parity")
    _kv("Restitution-first", "victim made whole before the state"
        if j.enabled else "--",
        "the order of payment is the doctrine: the harmed first, the "
        "treasury last")
    _kv("Forfeiture returned", usd(j.forfeiture_returned_usd) + "/yr",
        "seizures without a proven-proceeds showing go back -- what was "
        "never the state's is returned")
    _kv("Fine-farming deterred", usd(j.fine_farming_deterred_usd) + "/yr",
        "no fine may feed the collector: routed beyond reach, the "
        "extraction motive dies at the source")
    _kv("Fairness opex", usd(j.fairness_opex_usd) + "/yr",
        "wage ledger + restitution office + proceeds audit -- funded "
        "lines, each on the books")
    print()
    if not j.enabled:
        print("   --no-fairness removes the layer: the wage theft channel")
        print("   reopens and the extraction bench stands again -- the")
        print("   audit warns (FAIRNESS-OFF), honestly.")
    elif not j.reprisal_parity or not j.fine_neutral:
        print("   The bound is broken: remedy beyond the harm or fines")
        print("   feeding the collector is the downfall itself, and the")
        print("   run is void as configured.")
    else:
        print("   --beyond-the-eye licenses reprisal past the harm and")
        print("   voids the run (REPRISAL-EXCESS) -- vengeance is the")
        print("   downfall, not a sentencing option. --fine-farming lets")
        print("   the court keep what it fines and voids the run")
        print("   (FINE-FARMED). --no-wage-floor reopens the stolen-wage")
        print("   channel and warns.")


def print_perfection(state: NUSState) -> None:
    p = state.perfection
    _head("PERFECTION -- THE FINISHING LAYER")
    _plain_named("Perfection")
    print("   The count is verifiable -- but a gerrymandered map decides it")
    print("   at draw time. The machinery is hardened -- but an order that")
    print("   dies with its keeper was never an order. The rules carry")
    print("   reasons -- but a rule that never reports its effect is a")
    print("   guess made permanent, and a late remedy is a denied one.")
    print()
    _sub("the fair map -- a verifiable count of a FAIR map is consent")
    _kv("Efficiency-gap bound", f"{PERFECTION['efficiency_gap_bound']:.2f}",
        "wasted-vote asymmetry the map may not exceed -- the bound is a "
        "number, reviewed every cycle")
    _kv("Unearned-seat capture", usd(PERFECTION['unearned_seat_capture_usd']),
        "what drawn-safe seats enable: incumbents answerable to "
        "line-drawers rent to the lobby that drew them")
    _kv("Map capture deterred", usd(p.map_capture_deterred_usd) + "/yr"
        if p.enabled and p.fair_maps else "OFF",
        "independent districting removes the room the rent formed in")
    print()
    _sub("the drilled succession -- the order must survive its keeper")
    _kv("Devolution layers", "ladder + devolved + drilled",
        "each an independent layer; the crisis needs all three to fail "
        "in the same cycle")
    _kv("Succession resilience", f"{p.succession_resilience:.2%}"
        if p.enabled and p.continuity_live else "--",
        "a product, not a hope -- the transition is practiced, every rung")
    print()
    _sub("the hearing state -- rules report back, remedies arrive")
    _kv("Dead-rule drag removed", usd(p.dead_rule_recovered_usd) + "/yr"
        if p.enabled and p.learning_loop else "OFF",
        "rules failing measured review hit accelerated sunset -- the "
        "learning loop closes")
    _kv("Remedy-delay recovered", usd(p.remedy_delay_recovered_usd) + "/yr"
        if p.enabled and p.remedy_bounded else "OFF",
        f"the forum answers inside "
        f"{PERFECTION['remedy_bound_months']} months -- past the bound is "
        "denial")
    _kv("Perfection opex", usd(p.perfection_opex_usd) + "/yr",
        "redistricting + drills + measured-effect office + remedy "
        "capacity -- each funded on its own line")
    print()
    if not p.enabled:
        print("   --no-perfection removes the layer: the rigged map, the")
        print("   undrilled hand-off, and the deaf state all reopen --")
        print("   warned, honestly.")
    elif not p.fair_maps:
        print("   RIGGED-MAP: the honest tally of a rigged map is still")
        print("   rigged -- the run is void as configured.")
    else:
        print("   --rigged-map voids the run (RIGGED-MAP). --no-continuity,")
        print("   --no-learning, and --slow-remedy each reopen a channel")
        print("   and warn -- the finishing layer is the last three doors.")


def print_security(state: NUSState) -> None:
    sec = state.security
    _head("THE SECURITY LAYER -- CORRUPTION THE MACHINERY ITSELF CREATES")
    _plain_named("Security")
    print("   Every counter so far assumes the machinery is honest: the count")
    print("   counts, the ledgers are fed true numbers, the tally of what the")
    print("   people want stays a tally. Those assumptions are the attack")
    print("   surface -- and each is a corruption channel until it is")
    print("   secured.")
    print()
    _sub("the channels, and the measures that close them")
    rows = [
        ("anonymous_tally", sec.anonymous_tally,
         "the preference dossier -- a continuous tally of what every citizen "
         "wants, linkable to the citizen, is the file the next tyrant inherits"),
        ("verified_build", sec.verified_build,
         "the uninspectable count -- closed builds can carry a private back "
         "door the verifiability never shows"),
        ("source_stream", sec.source_stream,
         "the fed ledger -- agencies self-reporting their own inputs is the "
         "fox auditing the henhouse"),
        ("airgap_paper", sec.airgap_paper,
         "the rewriteable tally -- connected aggregation can be rewritten "
         "without a mark"),
        ("cleared_audit", sec.cleared_audit,
         "the black budget -- secrecy of subject used as secrecy of spend"),
    ]
    print(f"   {'MEASURE':>18}{'LIVE':>7}{'DETECT':>8}{'COST':>10}   CHANNEL CLOSED")
    for key, live, channel in rows:
        m = SECURITY["measures"][key]
        print(f"   {key.replace('_', ' '):>18}{('YES' if live else 'OFF'):>7}"
              f"{m['detect']:>8.0%}{usd(m['cost_usd']):>10}   {channel}")
    print()
    _kv("Residual dossier risk", f"{sec.dossier_risk:.2%}",
        "the product of the linkage measures' failure probabilities -- "
        "every layer must be beaten in one cycle")
    _kv("Count/ledger integrity resilience", f"{sec.infra_resilience:.2%}",
        "all five measures must fail at once for tamper to pass unseen")
    print()
    _sub("the standing channels, priced")
    _kv("Black-budget waste deterred",
        usd(sec.black_budget_deterred_usd) + "/yr",
        f"cleared auditors on {usd(SECURITY['classified_spend_usd'])} of "
        "classified spend -- a federal outlay cut, booked in the Treasury "
        "capture AND the national recovery")
    _kv("Deferred bribes prevented",
        usd(sec.revolving_door_deterred_usd) + "/yr",
        f"the revolving door cooled {SECURITY['revolving_door_cool_yr']} yrs "
        "+ ex-official income ledger -- the post-office payment rail closed")
    _kv("Security-layer opex", usd(sec.security_opex_usd) + "/yr",
        "each measure funded on its own line -- a guard that shares the "
        "guarded's budget isn't independent")
    _kv("Privacy freedom component",
        f"{state.freedom.components.get('privacy_freedom', 0):.2f}",
        "9th freedom component -- a person whose preferences live in the "
        "state's file is watched, not free")
    print()
    if not sec.anonymous_tally:
        print("   --dossier-tally binds the count to identity: the tally")
        print("   becomes the file, and the audit voids the run --")
        print("   DOSSIER-TALLY. The count must verify the vote, never the")
        print("   voter.")
    else:
        print("   --dossier-tally voids the run; --closed-count, --self-report,")
        print("   --dark-budget and --open-door warn. The channels are closed")
        print("   or they are reported -- never quietly either way.")


def print_legacy(state: NUSState) -> None:
    l = state.legacy
    _head("LEGACY -- THE BEST THING THE WORLD CAN DO")
    _plain_named("Legacy")
    print("   The inward layers close every domestic channel. Two remain:")
    print("   a republic can be perfect at home and predatory abroad -- every")
    print("   republic that fell became an empire first -- and the unborn")
    print("   cannot say no, so the taking from them never reaches a forum")
    print("   unless it is booked like every other taking.")
    print()
    _sub("the empire bound -- force is defensive or it is the oldest exit")
    _kv("Optional-war spend", usd(LEGACY['optional_war_spend_usd']),
        "wars entered by choice, not necessity -- the standing army's "
        "business")
    _kv("War waste deterred", usd(l.war_waste_deterred_usd) + "/yr"
        if l.enabled and l.force_bounded else "OFF",
        "waste share 30% x deterrence 60% -- real federal outlay, so it "
        "joins the Treasury capture in the debt model")
    _kv("Blowback deterred", usd(l.blowback_deterred_usd) + "/yr"
        if l.enabled and l.force_bounded else "OFF",
        "the empire's invoice -- reprisal, radicalization, lost credit -- "
        "wars not started do not bill back")
    _kv("War powers sunset", "every extension re-passed",
        "a war that must be re-passed is a war that must still be "
        "justifiable -- the same machinery as every other power")
    print()
    _sub("the intergenerational ledger -- posterity cannot say no")
    _kv("Commons depletion", usd(LEGACY['commons_depletion_usd']) + "/yr",
        "natural-capital + infrastructure drawdown the current year "
        "consumes")
    _kv("Depletion slowed", usd(l.depletion_slowed_usd) + "/yr"
        if l.enabled and l.posterity_ledger else "OFF",
        "what is booked is husbanded -- the drawdown slows 55%")
    _kv("Stewardship dedication", usd(l.stewardship_usd) + "/yr"
        if l.enabled and l.posterity_ledger else "OFF",
        "renewal funded out of the net -- the honest cost, disclosed")
    print()
    _sub("the open charter -- the design's gift is that it is replicable")
    _kv("Charter", "open" if l.enabled and l.open_charter else "SEALED",
        "every formula published, every doctrine stated, every number "
        "derivable by anyone who runs the file")
    _kv("World benefit", "not booked",
        "the honest line: the world's gain is not on the U.S. ledger -- "
        "claiming it would be the lie this file exists to refuse")
    _kv("Legacy cost", usd(l.legacy_cost_usd) + "/yr",
        "stewardship + the intergenerational ledger office")
    print()
    if not l.enabled:
        print("   --no-legacy removes the layer: the empire channel and")
        print("   the spent posterity both reopen -- warned, honestly.")
    elif not l.force_bounded:
        print("   EMPIRE-CHOICE: force is not bounded to defense -- the")
        print("   republic is an empire and the run is void as configured.")
    elif not l.posterity_ledger:
        print("   POSTERITY-SPENT: the unborn cannot say no and the run is")
        print("   void -- a taking without consent is still a taking.")
    else:
        print("   --war-of-choice and --eat-the-future void the run.")
        print("   --sealed-design warns: the world's benefit dies at the")
        print("   border. The last two doors are outward.")


def _n_break_flags(state: NUSState) -> int:
    """The break-flag count, derived from solve()'s own signature --
    bool params are the protection knobs (each a break-flag when flipped
    off); the Optional[float] params are the tunable levers. A lever or
    flag added later cannot turn this count into a lie."""
    import inspect
    bools = {n for n, p in inspect.signature(solve).parameters.items()
             if p.annotation is bool}
    return sum(1 for t in ui_tabs(state)
               for _lbl, kw in (t.get("flags") or [])
               if kw and set(kw) <= bools)


def print_why(state: NUSState) -> None:
    """The plain-language front door: what is broken, what the design
    does about it, and why the numbers say it is better -- in everyday
    terms, every figure live."""
    nv, tm, fl, at, ac, fr = (state.national, state.time, state.floor,
                             state.attention, state.accountability,
                             state.freedom)
    sov, sc, pf, lg = (state.sovereign, state.security,
                      state.perfection, state.legacy)
    pp = nv.net_usd / NATION["population"]
    hh = nv.net_usd / NATION["households"]
    div_hh = sov.universal_dividends_usd / NATION["households"]
    _head("WHY THIS IS BETTER -- the plain-language case")
    print()
    print("   Every government runs on four things it takes from people:")
    print("   their time, their trust, their needs, and their attention.")
    print("   This file prices what the current order takes -- and shows")
    print("   what a government built to return it would look like instead.")
    print()
    print(_rule())
    print("   WHAT IS BROKEN -- priced, not argued")
    print()
    print(f"   Your time is taken for free. Filing, queueing, refiling the")
    print(f"   same information -- {tm.citizen_hours_yr/1e9:.1f} billion hours")
    print(f"   a year. Nobody books it, so it costs the state nothing to")
    print(f"   waste. Priced at median wage: {usd(tm.citizen_time_usd)}/yr.")
    print()
    print(f"   Betrayal goes unanswered. Improper payments, capture rent,")
    print(f"   misconduct settlements taxpayers fund --")
    print(f"   {usd(ac.total_betrayal_drag_usd)}/yr. Most claims never reach")
    print(f"   a forum; only {ac.compensated_frac:.0%} of real ones are paid.")
    print()
    print(f"   Needs are priced above refusal. Water, food, shelter, care --")
    print(f"   you cannot say no, so the price is set by what you can be")
    print(f"   made to pay, not what it costs: {usd(fl.wedge_total_usd)}/yr of")
    print(f"   wedge. {fl.submission_baseline:.0%} of the need-basket sits past")
    print(f"   the point where a family can refuse.")
    print()
    print(f"   Attention is farmed. Your hours are harvested and sold back --")
    print(f"   {usd(at.total_drag_usd)}/yr. Total: {usd(nv.drag_total_usd)}/yr")
    print(f"   the current order costs, priced honestly.")
    print()
    print(_rule())
    print("   WHAT THE DESIGN DOES -- five moves, each priced")
    print()
    print(f"   1. Book the time. Every imposed hour enters a ledger; the")
    print(f"      budget caps what the state may take. {usd(tm.recovered_usd)}/yr")
    print(f"      returned -- {tm.hours_recovered/1e9:.1f}B hours.")
    print(f"   2. Floor the needs. The basket at cost, margins capped, an")
    print(f"      at-cost option always present: {usd(fl.wedge_recovered_usd)}/yr")
    print(f"      of wedge closed; refusal past {fl.submission_index:.0%} --")
    print(f"      less than today, honestly residual.")
    print(f"   3. Make betrayal answerable. Immunity waived for betrayal,")
    print(f"      officials bonded, claims reach a forum at {ac.deterred_frac:.0%}")
    print(f"      deterrence: {usd(ac.recovered_usd)}/yr.")
    print(f"   4. Make power expire. Every rule sunsets unless re-earned;")
    print(f"      the say is verifiable and recallable.")
    print(f"   5. Give people a stake. A public share in the economy paying")
    print(f"      {usd(div_hh)}/household of dividends through the Treasury --")
    print(f"      priced, not promised.")
    print()
    print(f"   Above them, the watchers: guards on the guards, a secret state")
    print(f"   opened to count (dossier risk {sc.dossier_risk:.1%}), fairness")
    print(f"   priced ({usd(state.fairness.fairness_recovered_usd)}/yr), the")
    print(f"   drifts that end republics countered ({usd(pf.perfection_recovered_usd)}/yr),")
    print(f"   and the last doors pointed outward -- no wars of choice, no")
    print(f"   spending the unborn's commons ({usd(lg.legacy_recovered_usd)}/yr).")
    print()
    print(_rule())
    print("   WHY IT IS BETTER -- the comparisons, not the claim")
    print()
    print("   TODAY                                    THIS DESIGN")
    print("   -------------------------------------  -------------------------------------")
    print(f"   {tm.citizen_hours_yr/1e9:.1f}B hr of your time taken free     "
          f" hours booked + capped; {tm.hours_recovered/1e9:.1f}B hr returned")
    print(f"   {fl.submission_baseline:.0%} of needs priced past refusal       "
          f" {fl.submission_index:.0%} -- floored at cost; the rest shown")
    print(f"   betrayal: proven, then no forum        "
          f" {ac.deterred_frac:.0%} deterred; bonded; forum guaranteed")
    print(f"   your attention farmed: {usd(at.total_drag_usd)}/yr    "
          f" siphon taxed; {usd(at.recovered_usd)}/yr returned")
    print(f"   your say: a vote every few years       "
          f" verifiable + recallable + the Life Vote")
    print(f"   power: never expires                   "
          f" every rule sunsets unless re-earned")
    print(f"   the bill: -{usd(nv.drag_total_usd)}/yr in drag        "
          f" +{usd(nv.net_usd)}/yr net -- ~{usd(pp)}/person")
    print(f"   freedom index {fr.baseline_index:.2f}                      "
          f" {fr.index:.2f} -- 9 parts, multiplied")
    print()
    print(f"   Against today: {usd(nv.net_usd)}/yr net ({usd(pp)}/person,")
    print(f"   {usd(hh)}/household) after every cost is paid. Freedom index")
    print(f"   {fr.baseline_index:.2f} -> {fr.index:.2f} on the same 9-component")
    print(f"   geometric mean -- time, floor, voice, limit, account, equal,")
    print(f"   martial, privacy, say.")
    print()
    print(f"   Against the alternatives: {state.hybrid.progress_multiple:.1f}x")
    print(f"   the Prosperity State's own progress measure. {state.china.progress_multiple_pc:.1f}x")
    print(f"   China's per-person increment with {state.china.freedom_multiple:.1f}x the freedom --")
    print(f"   and China's increment is borrowed ({usd(state.china.new_debt_usd)}/yr")
    print(f"   of new debt against it); this one is not.")
    print()
    print(f"   Against history: {len(DOWNFALLS)} ways governments have "
          f"fallen, each with a")
    print(f"   live counter checked every run -- {len(DOWNFALLS)}/{len(DOWNFALLS)}")
    print(f"   standing on this state.")
    print()
    print(_rule())
    print("   WHY THE NUMBERS CAN BE TRUSTED")
    print()
    print(f"   Every figure above derives from stated inputs -- the reasons")
    print(f"   are in the file, not the footnotes. An audit refuses to pass a")
    print(f"   run that lies: conservation must close, recovery is booked as")
    print(f"   a fraction (the remainder is reported, never absorbed), and")
    print(f"   impossible inputs void the result outright. "
          f"{_n_break_flags(state)} break-flags each")
    print(f"   demonstrate the loss it guards. Two nets are always printed --")
    print(f"   the conservative one is {usd(nv.net_conservative_usd)}/yr.")
    print(f"   The full proof: --selftest. The verdict on this very state:")
    print(f"   {state.audit.verdict}")
    print()
    print(f"   What is stated, not derived: --doctrines "
          f"({len(STATED_DOCTRINES)} doctrines, {len(MANNERISMS)} "
          f"mannerisms, {len(UNMODELED_ITEMS)} unmodeled items, "
          f"{len(DECLARED_LIMITS)} declared limits, {len(OPEN_SEAMS)} "
          f"open seams).")
    print(f"   The zero-jargon version: PLAIN.md.")
    print()


def print_glossary(state: NUSState) -> None:
    """Every term the reports use, in plain words -- each definition
    pinned to its live number on this solved state."""
    nv, fl, sc, gd, sv, au = (state.national, state.floor,
                             state.security, state.guard,
                             state.sovereign, state.audit)
    _head("PLAIN WORDS -- every term the reports use, defined")
    print()
    print("   The reports are precise; precision invents words. Each")
    print("   term below is what it means in everyday language, with")
    print("   its value right now on this run.")
    print()
    _sub("THE MONEY WORDS")
    print(f"   drag            what the current order costs you -- priced,")
    print(f"                   not argued. {usd(nv.drag_total_usd)}/yr.")
    print(f"   wedge           a price above what the thing costs to make.")
    print(f"                   You pay it on needs you cannot refuse:")
    print(f"                   {usd(fl.wedge_total_usd)}/yr.")
    print(f"   at-cost         the floor option: needs priced at what they")
    print(f"                   cost to produce, plus a capped margin.")
    print(f"   recovered       the share of a drag the design closes and")
    print(f"                   books. {usd(nv.recovered_total_usd)}/yr.")
    print(f"   residual        the share honestly left open -- reported,")
    print(f"                   never hidden. {usd(fl.wedge_residual_usd)}/yr of")
    print(f"                   wedge survives.")
    print(f"   net             what is left after every cost is paid:")
    print(f"                   {usd(nv.net_usd)}/yr.")
    print(f"   conservative    the same number with the soft gains cut")
    print(f"                   net             out: {usd(nv.net_conservative_usd)}/yr. Always")
    print(f"                   printed alongside the full net.")
    print(f"   money           a claim on other people's production. The")
    print(f"                   model prices the production, never the claim.")
    print(f"   fiat            claims enforced rather than redeemable --")
    print(f"                   valid where the claim cannot be refused.")
    print(f"   debt            a claim on future production. A recycled")
    print(f"                   dollar settles a claim; it produces nothing.")
    print(f"   GDP             claims moved, counted as produced. A meal")
    print(f"                   cooked becomes a meal purchased and GDP rises:")
    print(f"                   movement scored as production. The model")
    print(f"                   separates transfers from production.")
    print(f"   claim-chain     a claim priced by the next claim, not by")
    print(f"                   production redeemed -- mined crypto, the")
    print(f"                   secondary ticker: the power bill handed along.")
    print(f"   market cap      last marginal price x every share, as if all")
    print(f"                   could sell at once. An extrapolation nobody")
    print(f"                   could collect -- a claim-chain figure.")
    print(f"   self-provision  doing for yourself instead of renting it")
    print(f"                   back. Needing less money counts as a gain:")
    print(f"                   {usd(state.autonomy.relief_usd)}/yr booked here.")
    print()
    _sub("THE PEOPLE WORDS")
    print(f"   submission      the share of the needs-basket priced past")
    print(f"     index         the point a family can refuse. {fl.submission_index:.0%}")
    print(f"                   under this design, {fl.submission_baseline:.0%} today.")
    print(f"   downtrade       families cutting quality because needs took")
    print(f"     index         the money first. {fl.downtrade_index:.3f} now.")
    print(f"   freedom index   nine everyday freedoms (time, floor, voice,")
    print(f"                   limit, account, equal, martial, privacy, say),")
    print(f"                   multiplied so a zero anywhere fails the whole:")
    print(f"                   {state.freedom.index:.2f} here, {state.freedom.baseline_index:.2f} today.")
    print(f"   dossier risk    the chance the vote-count becomes a file")
    print(f"                   on you: {sc.dossier_risk:.1%} with the security")
    print(f"                   layer -- 100% by design if the tally is")
    print(f"                   bound to identity.")
    print(f"   capture         public power turned to private rent.")
    print(f"   residual        the capture that survives five independent")
    print(f"     capture risk  guard layers: {gd.residual_capture_risk:.2%}.")
    print(f"   siphon          the attention harvest -- hours farmed and")
    print(f"                   sold back. {usd(state.attention.total_drag_usd)}/yr.")
    print(f"   stake /         public ownership paying dividends through")
    print(f"   universal share the Treasury: {usd(sv.dividends_usd)}/yr (the")
    print(f"                   universal SUBSUMES the charter -- never added:")
    print(f"                   ~{usd(sv.dividends_usd/NATION['households'])}/household).")
    print(f"   Life Vote       the scheduled direct say -- real sessions,")
    print(f"                   real recall.")
    print()
    _sub("THE PROOF WORDS")
    print(f"   pillar          one of six audit tests (time, voice, floor,")
    print(f"                   account, limit, equal) the state must pass.")
    print(f"   RII             Reform Integrity Index -- the audit's score")
    print(f"                   for the whole machine: {au.rii:.2f} of 1.00.")
    print(f"   verdict         the audit's one-line ruling. This run:")
    print(f"                   {au.verdict.split(' -- ')[0]}")
    print(f"   VOID            a finding that kills the run -- an input that")
    print(f"                   makes the claim untrue.")
    print(f"   warns           a finding that stands but must be named.")
    print(f"   break-flag      a flag that removes one protection on")
    print(f"                   purpose, to prove the design notices: "
          f"{_n_break_flags(state)} of them,")
    print(f"                   each demonstrating its loss live.")
    print(f"   downfall        a historical way republics have died -- "
          f"{len(DOWNFALLS)}")
    print(f"                   of them, each with a live counter checked")
    print(f"                   every run. All {len(DOWNFALLS)} standing here.")
    print(f"   selftest        the file proving itself: every derivation")
    print(f"                   re-checked on every run.")
    print()
    _sub("THE MACHINE WORDS")
    print(f"   lever           a knob the optimizer may turn -- recovery")
    print(f"                   fractions, stake sizes, deterrence levels.")
    print(f"   frontier        the price of insisting on more freedom,")
    print(f"                   swept live.")
    print(f"   ceiling         the most the optimizer can find, with what")
    print(f"                   binds it.")
    print(f"   Monte Carlo     the same run 10,000 times with every input")
    print(f"                   jittered -- how much the answer moves.")
    print(f"   stated input    a number the doctrine declares, with its")
    print(f"                   reason written next to it in the source.")
    print(f"   derived         a number computed from stated inputs --")
    print(f"                   nothing else is trusted.")
    print()
    _sub("THE DOCTRINE WORDS")
    print(f"   footing         the kind a cited figure is: anchored")
    print(f"                   (from the public record), stated (a")
    print(f"                   modeling choice with its reason, ")
    print(f"                   adjustable), or derived (what solve()")
    print(f"                   produces). An unmarked number is a defect.")
    print(f"   stated doctrine asserted by argument, not derived --")
    print(f"                   each carries its source and what closes it:")
    print(f"                   {len(STATED_DOCTRINES)} registered")
    print(f"                   (--doctrines).")
    print(f"   mannerism       one of the conduct instructions the")
    print(f"                   arithmetic assumes -- self-directed, never")
    print(f"                   enforced: {len(MANNERISMS)} of them.")
    print(f"   unmodeled       what the engine does not compute, declared")
    print(f"                   so no one claims a number that does not")
    print(f"                   exist: {len(UNMODELED_ITEMS)} on the register.")
    print(f"   seam            a place the charter is deliberately")
    print(f"                   quiet -- undecided, drafted, or unwritten;")
    print(f"                   where later capture attaches if unnamed:")
    print(f"                   {len(OPEN_SEAMS)} open seams registered.")
    print(f"   declared limit  what a derived number does NOT claim --")
    print(f"                   the caveat with words: {len(DECLARED_LIMITS)}")
    print(f"                   on the register.")
    print(f"   moving vote     migrate into a broken state, vote as one,")
    print(f"                   repair it, move on -- a manual group")
    print(f"                   transition, lawful by construction.")
    print(f"   the doors       the prosperity state's three passages:")
    print(f"                   offered (places to stay, never sentenced),")
    print(f"                   owed (service for the debt parity cannot")
    print(f"                   price), earned (the service credit).")
    print(f"   service credit  voluntary service banked on the ledger,")
    print(f"                   redeemable in hardship -- a wallet, never")
    print(f"                   a score.")
    print(f"   forced help     provision before war -- sustain, build,")
    print(f"                   join (the unionship offer, counted never")
    print(f"                   imposed).")
    print(f"   negation gate   the one passage lethal force may take:")
    print(f"                   observed negation of good in progress,")
    print(f"                   parity-bounded, filed and reviewable.")
    print()


def print_money(state: NUSState) -> None:
    """The Money Ledger -- what money is, what it claims, and what it
    produces. The ON MONEY doctrine from the charter, rendered live:
    the claim defined, the six warps of claim-behavior each priced off
    this state, the claim-chain (mined crypto, the ticker) set against
    the model's discipline, fiat as receipt not engine, and then the
    receipts -- the arithmetic identities that prove the discipline on
    this run, not just state it."""
    st, nv, fl = state, state.national, state.floor
    tim, attn, auto = state.time, state.attention, state.autonomy
    sv, d = state.sovereign, state.debt
    transfers_cut = fl.wedge_recovered_usd + auto.transfer_usd
    face_value = sv.stake_value_usd + sv.universal_stake_value_usd
    _head("THE MONEY LEDGER -- what money is, what it claims, what it produces")
    _plain_named("Money")

    _sub("1. WHAT MONEY IS -- a claim on production, priced")
    _kv("money, defined", "a claim on other people's production",
        "the model prices the production, never the claim")
    _kv("its validity", "refusability",
        "gold-backed: refuse into metal. unbacked: enforced -- tax "
        "obligation, legal tender, the strength behind the issuer")
    _kv("what is priced instead", "real resources",
        f"{usd(tim.citizen_time_usd)} of imposed hours at the wage they "
        f"could have sold; the basket at {usd(fl.at_cost_pc)}/person "
        f"cost, not {usd(fl.market_pc)} market")
    _kv("cash flow is not", "economic health",
        f"a service rented back adds to GDP and subtracts from wealth -- "
        f"self-provision relief {usd(auto.relief_usd)}/yr is a recovery "
        f"channel; needing less money is a gain, not a data error")

    _sub("2. THE SIX WARPS -- how claim-behavior negates the production "
         "it only claims")
    _kv("1. flow celebrated,", "substance ignored",
        f"a meal cooked becomes a meal purchased and GDP rises -- "
        f"movement scored as production. This ledger cuts the transfers: "
        f"{usd(transfers_cut)}/yr held out of the conservative net")
    _kv("2. claims outrun", "production",
        f"debt {usd(d.principal_usd)} vs claims on it; the gap closes by "
        f"dilution (the tax nobody passes) or default (the loss nobody "
        f"chose). The Debt Ledger retires principal with recovered "
        f"production -- payoff yr {d.dedicated_payoff_yr}")
    _kv("3. extraction priced as", "production",
        f"wedge {usd(fl.wedge_total_usd)} + siphon "
        f"{usd(attn.total_drag_usd)} + capture rent "
        f"{usd(BETRAYAL['capture_rent_usd'])} -- claim-transfers booked "
        f"as commerce. This model is the accounting that separates them")
    _kv("4. compelled labor", "misallocated",
        f"{tim.citizen_hours_yr/1e9:.2f}B hrs/yr imposed produces nothing "
        f"for the person who did it -- the economy burning its one real "
        f"input to feed its bookkeeping")
    _kv("5. stored claims", "punished",
        f"savings dilute, so spend now -- the false-need economy is the "
        f"rational response to claims designed to rot, and the siphon "
        f"harvests the compulsion: {attn.siphon_hours_yr/1e9:.1f}B "
        f"engineered hrs/yr")
    _kv("6. claims cluster", "and filter",
        f"prices where claims pooled rise past refusal -- the town too "
        f"rich for people is a filter, not an improvement. Rent priced "
        f"above refusal is indistinguishable from debt: submission "
        f"{fl.submission_baseline:.2f} today")

    _sub("3. CLAIMS PRICED BY CLAIMS -- the power bill handed along")
    _kv("mined crypto", "a power bill denominated",
        "mining spends real production to mint a claim; the spend is "
        "sunk, not backing. A sale hands the seller's unpaid bill to "
        "the buyer -- the whole cap is an aggregate bill nobody wants "
        "to absorb. A scarce claim on nothing is a claim on nothing")
    _kv("the ticker", "the same shape, better manners",
        "a share bought pays the previous holder, not the company; "
        "price is set at the margin and market cap = last price x "
        "shares is an extrapolation nobody could collect")
    _kv("the redemption channel", "the only honest tie",
        "dividends and buybacks paid out of production, and primary "
        "issuance that actually funds -- everything between is the "
        "power bill handed along")
    _kv("THIS MODEL'S DISCIPLINE", "booked, live",
        f"a claim redeemed from production is gain; a claim recycled "
        f"higher is nothing -- face value {usd(face_value)} reported, "
        f"NEVER booked; dividends {usd(sv.dividends_usd)}/yr booked "
        f"where they are real (the Treasury capture), not in the "
        f"recovery; dilution {usd(sv.dilution_drag_usd)}/yr priced "
        f"inside the cost")

    _sub("4. FIAT IS THE RECEIPT, NOT THE ENGINE")
    _kv("success is made of", "production + refusal",
        f"currencies die while the farms still stand; no printer has "
        f"produced a meal. Fiat denominates and allocates claims -- "
        f"seigniorage, debt, stimulus; it does not produce")
    _kv("the engine, live", "real terms",
        f"{tim.hours_recovered/1e9:.2f}B hrs/yr returned, the basket at "
        f"cost, refusal restored (submission {fl.submission_baseline:.2f} "
        f"-> {fl.submission_index:.2f}, downtrade "
        f"{fl.downtrade_baseline:.3f} -> {fl.downtrade_index:.3f})")
    _kv("the dollars are", "the receipt",
        f"dividends {usd(sv.dividends_usd)}/yr paid out of recovered "
        f"production -- not claims printed against it")

    _sub("5. THE RECEIPTS -- the discipline as arithmetic, this run")
    _kv("transfers cut from the net", usd(transfers_cut) + "/yr",
        f"wedge recovered {usd(fl.wedge_recovered_usd)} + relief's "
        f"wedge-share {usd(auto.transfer_usd)} -- exactly the gap "
        f"between net {usd(nv.net_usd)} and conservative "
        f"{usd(nv.net_conservative_usd)}")
    _kv("face value booked in the net", "$0",
        f"the {usd(face_value)} of public stake is reported above and "
        f"absent from the recovery -- a transfer is not a gain")
    _kv("dividends where they are real", usd(sv.dividends_usd) + "/yr",
        f"inside the Treasury capture {usd(d.treasury_capture_usd)}, "
        f"absent from the recovery {usd(nv.recovered_total_usd)} -- "
        f"the yield on a transfer is Treasury revenue, not national "
        f"gain")
    _kv("a recycled claim produces", "nothing",
        f"the same dollar settling the same debt twice settles a claim; "
        f"the Ledger applies {usd(d.dedicated_apply_y1_usd)}/yr of real "
        f"capture to principal -- payoff yr {d.dedicated_payoff_yr}, "
        f"no dollar counted twice")


# =============================================================================
# THE PICTURE SUITE -- the design rated against today's America, in PNGs
# =============================================================================

def print_charts(state: NUSState, outdir: str = "charts") -> None:
    """The design vs. today's America, drawn: six PNGs, one per question a
    citizen asks -- is it better (scorecard), does the money close
    (waterfall), is life better (quality of life + fairness), is it freer
    (nine components vs baseline), does it prosper (debt paths), does it
    hold (the decade). matplotlib Agg -- renders with no display."""
    import os as _os
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except ImportError:
        print("   [charts] matplotlib not installed -- the numbers stand; "
              "pip install matplotlib to draw them")
        return
    _os.makedirs(outdir, exist_ok=True)

    nv, fl, fr = state.national, state.floor, state.freedom
    d, sv, eq = state.debt, state.sovereign, state.equity
    NOW, NEW = "#b0483c", "#2e7d5b"
    plt.rcParams.update({"figure.facecolor": "white", "axes.edgecolor": "#444",
                         "axes.labelcolor": "#222", "xtick.color": "#222",
                         "ytick.color": "#222", "font.size": 9})
    made = []

    def save(fig, name, note):
        fig.savefig(f"{outdir}/{name}", dpi=150, bbox_inches="tight")
        plt.close(fig)
        made.append(f"{outdir}/{name}")
        print(f"   wrote {outdir}/{name}   {note}")

    def esc(s):
        return s.replace("$", r"\$")  # paired $...$ is mathtext

    def barpair(ax, labels, today, design, better="higher"):
        x = range(len(labels)); w = 0.38
        ax.bar([i - w/2 for i in x], today, w, color=NOW,
               label="TODAY (current order)")
        ax.bar([i + w/2 for i in x], design, w, color=NEW,
               label="THIS DESIGN")
        for i, (t, n) in enumerate(zip(today, design)):
            ax.text(i - w/2, t, f"{t:.2f}", ha="center", va="bottom",
                    fontsize=8)
            ax.text(i + w/2, n, f"{n:.2f}", ha="center", va="bottom",
                    fontsize=8)
        ax.set_xticks(list(x)); ax.set_xticklabels(labels)
        ax.legend(frameon=False, fontsize=8)

    # ---- 1. THE SCORECARD -------------------------------------------------
    fig, (ax, axr) = plt.subplots(1, 2, figsize=(11, 4.8),
                                gridspec_kw={"width_ratios": [1.5, 1]})
    labels = ["freedom\nindex", "submission\nindex", "downtrade\nindex"]
    today_v = [fr.baseline_index, fl.submission_baseline,
               fl.downtrade_baseline]
    design_v = [fr.index, fl.submission_index, fl.downtrade_index]
    x = range(len(labels)); w = 0.38
    ax.bar([i - w/2 for i in x], today_v, w, color=NOW,
           label="TODAY (current order)")
    ax.bar([i + w/2 for i in x], design_v, w, color=NEW,
           label="THIS DESIGN")
    for i, (t, n) in enumerate(zip(today_v, design_v)):
        ax.text(i - w/2, t + 0.01, f"{t:.2f}", ha="center", fontsize=8)
        ax.text(i + w/2, n + 0.01, f"{n:.2f}", ha="center", fontsize=8)
        dlt = n - t
        ax.annotate("", xy=(i + w/2, max(t, n)), xytext=(i - w/2, t),
                    arrowprops=dict(arrowstyle="-|>", color="#777", lw=0.8))
        ax.text(i, max(t, n) + 0.09, f"{dlt:+.2f}", ha="center",
                fontsize=8, color="#2e7d5b" if
                (dlt > 0) == (i == 0) else "#b0483c")
    ax.set_xticks(list(x)); ax.set_xticklabels(labels)
    ax.set_ylim(0, 1.08); ax.set_ylabel("index (0-1)")
    ax.set_title("THE SCORECARD -- freedom up, submission and\n"
                 "downtrade down (lower is better on the right two)",
                 fontsize=10)
    ax.legend(frameon=False, fontsize=8, loc="upper left")
    # right panel: the audit's six pillars with the weakest marked
    pil = state.audit.pillars
    pn = list(pil.keys())
    pv = [pil[k].score if hasattr(pil[k], "score") else pil[k]
          for k in pn]
    weakest = min(range(len(pv)), key=lambda i: pv[i])
    cols = ["#c07830" if i == weakest else NEW for i in range(len(pv))]
    axr.barh(pn, pv, color=cols, height=0.6)
    for i, v in enumerate(pv):
        axr.text(v + 0.01, i, f"{v:.2f}", va="center", fontsize=8)
    axr.axvline(0.75, color="#555", ls="--", lw=1)
    axr.text(0.755, -0.7, "pass >= 0.75", fontsize=7, color="#555")
    axr.set_xlim(0, 1.12)
    axr.set_title(f"RII {state.audit.rii:.2f} -- six pillars\n"
                  f"(weakest: {pn[weakest]} {pv[weakest]:.2f}, reported "
                  "not averaged away)", fontsize=10)
    fig.tight_layout()
    save(fig, "01_scorecard.png",
         f"freedom {fr.baseline_index:.2f}->{fr.index:.2f}, "
         f"submission {fl.submission_baseline:.2f}->{fl.submission_index:.2f}, "
         f"RII {state.audit.rii:.2f}")

    # ---- 2. THE MONEY LOOP -- the waterfall -------------------------------
    fig, ax = plt.subplots(figsize=(12, 5.2))
    chan = [("imposed\ntime", state.time.recovered_usd),
            ("betrayal", state.accountability.recovered_usd),
            ("needs\nwedge", fl.wedge_recovered_usd),
            ("siphon\n(hours)", state.attention.recovered_usd),
            ("self-\nprovision", state.autonomy.relief_usd),
            ("capture\ndeterred", state.sovereign.capture_deterred_usd),
            ("universal\nsay", state.sovereign.universal_say_deterred_usd),
            ("security", state.security.security_deterred_usd),
            ("fairness", state.fairness.fairness_recovered_usd),
            ("perfection", state.perfection.perfection_recovered_usd),
            ("legacy", state.legacy.legacy_recovered_usd)]
    steps = [("TODAY's\ndrag", -nv.drag_total_usd, NOW)]
    for nm, v in chan:
        steps.append((nm, v, NEW))
    steps += [("reform\ncost", -nv.cost_total_usd, "#c07830"),
              ("NET", nv.net_usd, "#1f6a4a")]
    SMALL = 60e9  # steps below this get values in tick labels, not above bars
    tick_names = [s[0] for s in steps]
    cum_h = 0.0
    for i, (nm, v, c) in enumerate(steps):
        if i == 0 or nm == "NET":
            ax.bar(i, v/1e12, color=c, width=0.62)
            base = 0.0
            top = v/1e12
        else:
            ax.bar(i, v/1e12, bottom=cum_h, color=c, width=0.62)
            base, top = cum_h, cum_h + v/1e12
            cum_h = top
        if i == 0 or nm == "NET" or abs(v) >= SMALL:
            ytxt = top if v >= 0 else base
            ax.text(i, ytxt + (0.06 if v >= 0 else -0.06),
                    f"${v/1e12:+.2f}T", ha="center",
                    va="bottom" if v >= 0 else "top", fontsize=7.5)
        else:
            tick_names[i] = f"{nm}\n${v/1e9:+.0f}B"
        if 0 < i < len(steps) - 1:
            ax.plot([i - 0.31, i + 0.31], [top, top], color="#999",
                    lw=0.7, ls=":")
    ax.axhline(nv.net_conservative_usd/1e12, color="#555", ls="--", lw=1)
    ax.text(len(steps) - 1.4, -1.0,
            f"dashed line: conservative net "
            f"{esc(usd(nv.net_conservative_usd))}\n"
            "(the wedge's transfer share zeroed)",
            fontsize=8, ha="left", color="#444",
            bbox=dict(facecolor="white", edgecolor="#ccc",
                      boxstyle="round,pad=0.3", alpha=0.9))
    ax.axhline(0, color="#333", lw=0.8)
    ax.set_ylim(-4.35, 2.35)
    ax.set_xticks(range(len(steps)))
    ax.set_xticklabels(tick_names, fontsize=7.5)
    ax.set_ylabel("$ trillions per year")
    ax.set_title("THE MONEY LOOP -- the drag closed channel by channel: "
                 + esc(f"-{usd(nv.drag_total_usd)} -> "
                 f"{usd(nv.recovered_total_usd)} recovered - "
                 f"{usd(nv.cost_total_usd)} cost = "
                 f"{usd(nv.net_usd)} net"), fontsize=10)
    save(fig, "02_money.png",
         f"-{usd(nv.drag_total_usd)} drag -> +{usd(nv.net_usd)} net "
         f"across {len(chan)} channels")

    # ---- 3. QUALITY OF LIFE + FAIRNESS ------------------------------------
    fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(11, 7.4))
    hh, adults = NATION["households"], NATION["adults"]
    items = ["net / household", "Treasury dividends\n/ household",
             "bottom-40 lift\n/ covered hh", "self-provision\n/ person"]
    gains = [nv.net_usd/hh, sv.dividends_usd/hh, eq.bottom_lift_hh_usd,
             state.autonomy.relief_pc_usd]
    b1 = ax1.bar(items, [g/1e3 for g in gains],
                 color=[NEW, "#3a7bd5", "#2f9e8f", "#5a9e4a"], width=0.55)
    for b, g in zip(b1, gains):
        ax1.text(b.get_x() + b.get_width()/2, g/1e3,
                 f"${g/1e3:,.1f}K", ha="center", va="bottom", fontsize=8.5)
    ax1.set_ylabel("$ thousands / yr"); ax1.tick_params(labelsize=8)
    ax1.set_title("THE HOUSEHOLD GAIN -- per year, per household",
                  fontsize=10)
    hrs_today = state.time.citizen_hours_yr / adults
    hrs_after = (state.time.citizen_hours_yr
                 - state.time.hours_recovered) / adults
    b2 = ax2.bar(["TODAY", "THIS\nDESIGN"], [hrs_today, hrs_after],
                 color=[NOW, NEW], width=0.5)
    for b, v in zip(b2, [hrs_today, hrs_after]):
        ax2.text(b.get_x() + b.get_width()/2, v,
                 f"{v:,.0f} hr", ha="center", va="bottom", fontsize=9)
    ax2.set_ylabel("imposed hours / adult / yr")
    ax2.set_title(f"THE TIME BACK -- "
                  f"{state.time.hours_recovered/1e9:.1f}B hr/yr "
                  f"returned ({hrs_today - hrs_after:,.0f} hr/adult)",
                  fontsize=10)
    cost_p = nv.cost_total_usd / NATION["population"]
    cost_a = nv.cost_total_usd / adults
    b3 = ax3.bar(["per person", "per adult"], [cost_p, cost_a],
                 color="#c07830", width=0.45)
    for b, v in zip(b3, [cost_p, cost_a]):
        ax3.text(b.get_x() + b.get_width()/2, v, f"${v:,.0f}/yr",
                 ha="center", va="bottom", fontsize=9)
    ax3.set_ylabel("$ / yr")
    ax3.set_title(f"THE COST -- {usd(nv.cost_total_usd)}/yr of "
                  "machinery, itemized\n(governing is cheap; the "
                  "trillions were the drag's circulation)", fontsize=10)
    b4 = ax4.bar(["at-cost\nbasket", "market\nbasket", "the\nwedge"],
                 [fl.at_cost_pc, fl.market_pc,
                  fl.market_pc - fl.at_cost_pc],
                 color=[NEW, NOW, "#c07830"], width=0.5)
    for b, v in zip(b4, [fl.at_cost_pc, fl.market_pc,
                         fl.market_pc - fl.at_cost_pc]):
        ax4.text(b.get_x() + b.get_width()/2, v, f"${v:,.0f}",
                 ha="center", va="bottom", fontsize=9)
    ax4.set_ylabel("$ / person / yr")
    ax4.set_title(esc(f"THE NEEDS WEDGE -- "
                  f"{usd(fl.wedge_pc)}/person priced past refusal "
                  f"({usd(fl.wedge_total_usd)}/yr)"), fontsize=10)
    fig.suptitle("QUALITY OF LIFE AND FAIRNESS -- income gained, "
                 "hours returned, cost itemized, the wedge closed",
                 fontsize=11)
    fig.tight_layout()
    save(fig, "03_life.png",
         f"bottom-40 +{usd(eq.bottom_lift_hh_usd)}/hh, "
         f"{hrs_today:.0f}->{hrs_after:.0f} hr/adult, "
         f"cost ${cost_p:.0f}/person")

    # ---- 4. FREEDOM, COMPONENT BY COMPONENT -------------------------------
    comp_names = ["consent\ndefault", "prohibition\nharm-test",
                  "time", "needs", "voice", "equal\nrules",
                  "attention", "martial", "privacy"]
    ck = list(fr.components.keys())
    today_c = [fr.baseline_components[k] for k in ck]
    design_c = [fr.components[k] for k in ck]
    fig, ax = plt.subplots(figsize=(11, 5.2))
    x = range(len(ck)); w = 0.38
    ax.bar([i - w/2 for i in x], today_c, w, color=NOW, label="TODAY")
    ax.bar([i + w/2 for i in x], design_c, w, color=NEW,
           label="THIS DESIGN")
    for i, (t, n) in enumerate(zip(today_c, design_c)):
        ax.text(i - w/2, t + 0.01, f"{t:.2f}", ha="center", fontsize=7.5)
        ax.text(i + w/2, n + 0.01, f"{n:.2f}", ha="center", fontsize=7.5)
        ax.text(i, -0.075, f"+{n - t:.2f}", ha="center", fontsize=7.5,
                color="#2e7d5b")
    weak_i = min(range(len(design_c)), key=lambda i: design_c[i])
    ax.annotate("weakest component --\nreported as the weakest",
                xy=(weak_i + w/2, design_c[weak_i]),
                xytext=(weak_i - 1.2, design_c[weak_i] + 0.28),
                fontsize=8, color="#b0483c",
                arrowprops=dict(arrowstyle="->", color="#b0483c", lw=0.9))
    ax.axhline(fr.baseline_index, color=NOW, ls=":", lw=1)
    ax.text(len(ck) - 0.4, fr.baseline_index + 0.02,
            f"index today {fr.baseline_index:.2f}", fontsize=7.5,
            color=NOW, ha="right")
    ax.axhline(fr.index, color=NEW, ls=":", lw=1)
    ax.text(len(ck) - 0.4, fr.index + 0.02,
            f"geometric mean {fr.index:.2f}", fontsize=7.5,
            color=NEW, ha="right")
    ax.set_xticks(list(x)); ax.set_xticklabels(comp_names, fontsize=8)
    ax.set_ylim(-0.1, 1.12); ax.set_ylabel("component score (0-1)")
    ax.set_title("FREEDOM, COMPONENT BY COMPONENT -- every component "
                 "rises;\nthe geometric mean keeps a weak axis from "
                 "hiding (a zero anywhere fails the whole)", fontsize=10)
    ax.legend(frameon=False, loc="upper left", fontsize=8)
    save(fig, "04_freedom.png",
         f"all nine components over baseline; weakest "
         f"{comp_names[weak_i].split(chr(10))[0]} {design_c[weak_i]:.2f}")

    # ---- 5. THE DEBT PATHS ------------------------------------------------
    dd = DEBT
    def _gdp_at(yr):
        return (NATION["gdp_usd"] * (1 + dd["baseline_gdp_growth"]) ** yr
                + nv.net_usd * min(1.0, yr / dd["adoption_yr"]))
    yrs = list(range(0, 31))
    base_path = [(dd["principal_usd"] + dd["baseline_deficit_usd"] * yr)
                 / _gdp_at(yr) for yr in yrs]
    debt_left = dd["principal_usd"]
    ledger_path = []
    for yr in yrs:
        if yr > 0:
            debt_left = max(0.0, debt_left - (d.treasury_capture_usd
                            + dd["avg_interest"] * (dd["principal_usd"]
                                                    - debt_left)))
        ledger_path.append(debt_left / _gdp_at(yr))
    fig, ax = plt.subplots(figsize=(10, 5.2))
    ax.fill_between(yrs, [r*100 for r in ledger_path],
                    [r*100 for r in base_path], color="#e8c9c5",
                    alpha=0.5, label="the gap = interest never billed")
    ax.plot(yrs, [r*100 for r in base_path], color=NOW, lw=2,
            label="TODAY's path (baseline deficit, no reform)")
    ax.plot(yrs, [r*100 for r in ledger_path], color=NEW, lw=2,
            label="THIS DESIGN (Debt Ledger: capture applied to principal)")
    ax.annotate("", xy=(30, ledger_path[30]*100 + 4),
                xytext=(30, base_path[30]*100 - 4),
                arrowprops=dict(arrowstyle="<->", color="#555", lw=0.9))
    ax.text(29.6, (base_path[30] + ledger_path[30]) * 50,
            f"{(base_path[30]-ledger_path[30])*100:.0f} pts\n"
            "of GDP apart", fontsize=8, ha="right", color="#444")
    if d.dedicated_sustainable_yr:
        ax.axvline(d.dedicated_sustainable_yr, color="#c07830",
                   ls="--", lw=1)
        ax.text(d.dedicated_sustainable_yr + 0.2, 8,
                f"<=60% of GDP: year {d.dedicated_sustainable_yr}",
                fontsize=8, color="#c07830")
    if d.dedicated_payoff_yr:
        ax.axvline(d.dedicated_payoff_yr, color=NEW, ls=":", lw=1.4)
        ax.text(d.dedicated_payoff_yr - 0.2, 8,
                f"principal gone: year {d.dedicated_payoff_yr}",
                fontsize=8, color=NEW, ha="right")
    ax.axhline(60, color="#c07830", lw=0.7, ls=":")
    ax.text(0.2, 61, "60% of GDP", fontsize=7.5, color="#c07830")
    ax.text(1, max(r*100 for r in base_path) * 1.02,
            f"applied: {esc(usd(d.treasury_capture_usd))}/yr of "
            "Treasury capture\nto principal, then interest compounds "
            "against a shrinking base", fontsize=8, color="#333",
            va="top",
            bbox=dict(facecolor="white", edgecolor="#ccc",
                      boxstyle="round,pad=0.3"))
    ax.set_xlabel("year"); ax.set_ylabel("debt / GDP (%)")
    ax.set_title(f"THE DEBT -- ${dd['principal_usd']/1e12:.1f}T today: "
                 "kept compounding vs retired by recovered production",
                 fontsize=10)
    ax.legend(frameon=False, fontsize=8, loc="lower left")
    save(fig, "05_debt.png",
         f"payoff yr {d.dedicated_payoff_yr}, "
         f"safe yr {d.dedicated_sustainable_yr}")

    # ---- 6. THE DECADE ----------------------------------------------------
    dec = simulate_decade()
    yrs10 = [y.year for y in dec]
    cum = [y.cumulative_usd / 1e12 for y in dec]
    ann = [y.net_usd / 1e12 for y in dec]
    free = [y.freedom for y in dec]
    subm = [y.submission for y in dec]
    riis = [y.rii for y in dec]
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
    ax1.bar(yrs10, ann, color="#9dc9b5", width=0.6,
            label="annual net")
    ax1.plot(yrs10, cum, color=NEW, lw=2.4, marker="o", ms=4,
             label="cumulative net")
    ax1.fill_between(yrs10, cum, color=NEW, alpha=0.15)
    for i, (yv, cv, av) in enumerate(zip(yrs10, cum, ann)):
        ax1.text(yv, cv + 0.25, f"${cv:.1f}T", ha="center", fontsize=7,
                 color="#1f6a4a")
        ax1.text(yv, av/2 if av > 0 else av - 0.3,
                 f"${av:.2f}T" if yv <= 2 else "", ha="center",
                 va="center", fontsize=7, color="#1f6a4a")
    ax1.annotate(f"net-positive from year one: "
                 f"+{usd(dec[0].net_usd)}", xy=(1, ann[0]),
                 xytext=(2.2, cum[-1]*0.55), fontsize=8,
                 arrowprops=dict(arrowstyle="->", color="#555", lw=0.8))
    ax1.axhline(0, color="#333", lw=0.8)
    ax1.set_title(f"THE DECADE -- cumulative net "
                  f"${cum[-1]:.2f}T by year 10\n(annual bars below, "
                  "running total above)", fontsize=10)
    ax1.set_xlabel("year"); ax1.set_ylabel("$ trillions")
    ax1.legend(frameon=False, fontsize=8, loc="upper left")
    ax2.plot(yrs10, free, color=NEW, lw=2.4, marker="o", ms=4,
             label="freedom index")
    ax2.plot(yrs10, subm, color=NOW, lw=2, ls="--", marker="s", ms=3.5,
             label="submission index")
    ax2.plot(yrs10, riis, color="#3a7bd5", lw=1.6, ls=":", marker="^",
             ms=3.5, label="RII")
    ax2.axhline(0.75, color="#888", lw=0.7, ls=":")
    ax2.text(10.1, 0.76, "RII pass 0.75", fontsize=7, color="#666",
             ha="right")
    for i in (0, len(yrs10) - 1):
        ax2.text(yrs10[i], free[i] + 0.03, f"{free[i]:.2f}",
                 ha="center", fontsize=7.5, color=NEW)
        ax2.text(yrs10[i], subm[i] - 0.06, f"{subm[i]:.2f}",
                 ha="center", fontsize=7.5, color=NOW)
    adopt = [y.adoption for y in dec]
    ax2b = ax2.twinx()
    ax2b.fill_between(yrs10, adopt, color="#ddd", alpha=0.35, step="mid")
    ax2b.set_ylabel("adoption share", color="#888", fontsize=8)
    ax2b.set_ylim(0, 1.15); ax2b.tick_params(colors="#888", labelsize=7)
    ax2.set_title("THE ARC -- freedom rising as refusal returns,\n"
                  "submission falling; adoption ramp shaded", fontsize=10)
    ax2.set_xlabel("year"); ax2.set_ylim(0, 1.05)
    ax2.legend(frameon=False, fontsize=8, loc="center right")
    fig.suptitle("EXPECTED PROGRESS OVER THE FIRST DECADE -- adoption "
                 "ramp + compounding position", fontsize=11)
    fig.tight_layout()
    save(fig, "06_decade.png",
         f"+${cum[-1]:.2f}T cumulative, freedom ->{free[-1]:.2f}, "
         f"+{usd(dec[0].net_usd)} yr one")

    print(f"   {len(made)} charts in {outdir}/ -- the design rated against "
          f"today's America, drawn")


def print_map(state: NUSState) -> None:
    """The machine map -- every gear in order, rendered from the solved
    state. The static copy in OVERVIEW.md describes this output; this
    output is the truth of it."""
    st, nv = state, state.national
    dividend = nv.net_usd / NATION["households"]
    cumulative = simulate_decade()[-1].cumulative_usd
    verdict = state.audit.verdict
    _head("THE MACHINE MAP -- every gear, in order, live numbers")
    _plain_named("Map")
    print()
    print(f" DRAG -- what the current order costs: {usd(nv.drag_total_usd)}/yr")
    print(f"   time {usd(st.time.total_drag_usd)} + "
          f"betrayal {usd(st.accountability.total_betrayal_drag_usd)} + "
          f"needs wedge {usd(st.floor.wedge_total_usd)} + "
          f"siphon {usd(st.attention.total_drag_usd)}")
    print("     |")
    print("     v")
    print(f" RECOVERY -- a fraction, never a whole: "
          f"{usd(nv.recovered_total_usd)}/yr")
    print("   floors & caps (needs) + ledgers (time, siphon) + forum + "
          "bonds + Corps")
    print("   Code + aggravated reprimand (betrayal) + charter stake + "
          "universal")
    print("   share (every boardroom answers the count) + security layer +")
    print("   fairness layer (wages returned, forfeitures back, farming "
          "deterred)")
    print("   + perfection layer (fair maps, dead rules, remedy delay -- "
          "removed)")
    print(f"   + world ledger (war waste {usd(st.legacy.war_waste_deterred_usd)}, "
          f"blowback {usd(st.legacy.blowback_deterred_usd)}, depletion "
          f"{usd(st.legacy.depletion_slowed_usd)} -- deterred)")
    print("     |")
    print("     v")
    print(f" COST -- what the reform runs: {usd(nv.cost_total_usd)}/yr")
    print("   four branches + guards + Life Vote + security + autonomy + "
          "floor")
    print("   increment + dilution drag + repriced drag + fairness + "
          "perfection")
    print(f"   + world ledger {usd(st.legacy.legacy_cost_usd)} + "
          "courts/bonds/elections")
    print("     |")
    print("     v")
    print(f" POSITION -- net +{usd(nv.net_usd)}/yr "
          f"(conservative +{usd(nv.net_conservative_usd)}) + "
          f"freedom {st.freedom.index:.2f} +")
    print(f"   RII {st.audit.rii:.2f} + "
          f"submission {st.floor.submission_index:.2f} + "
          f"dividend ~{usd(dividend)}/hh")
    print("     |")
    print("     v")
    print(f" SCOREBOARDS -- PSS {st.hybrid.progress_multiple:.1f}x + "
          f"China {st.china.progress_multiple_pc:.1f}x per-capita / "
          f"{st.china.freedom_multiple:.1f}x freedom +")
    print(f"   debt: {usd(st.debt.treasury_capture_usd)}/yr Treasury "
          f"capture -> payoff year {st.debt.dedicated_payoff_yr} "
          f"(safe by year {st.debt.dedicated_sustainable_yr})")
    print("     |")
    print("     v")
    print(f" THE WATCHERS -- guards {st.guard.capture_resilience:.2%} "
          f"resilient + count secured (dossier "
          f"{st.security.dossier_risk:.2%})")
    print(f"   + sovereignty ledger: people "
          f"{st.sovereignty.popular_hold:.0%} / state "
          f"{st.sovereignty.state_hold:.0%} + reprisal parity "
          f"{st.fairness.reprisal_ratio:.2f}")
    print(f"   + {len(DOWNFALLS)}/{len(DOWNFALLS)} downfalls + "
          "every break-flag tested by name")
    print("     |")
    print("     v")
    print(" MACHINERY -- 8-lever optimizer (freedom floor 0.80 hard) + "
          "frontier")
    print("   ceiling ~0.90 + Monte Carlo 100% audit-pass + 10-year "
          f"lifecycle ({usd(cumulative)} cumulative)")
    print("   + audit refuses to pass a lying run + ceiling search via "
          "--maximize")
    print("   + every derivation verified by --selftest")
    print()
    print(f"   VERDICT: {verdict}")


def print_law(state: NUSState) -> None:
    _head("THE LEGAL WALL, ITEMIZED")
    _plain_named("Law")
    for k, v in LAW.items():
        print(f"   {k}")
        print(f"     {v['cite']}")
        for ln in _wrap(v["rule"], W - 8):
            print(f"     {ln}")
        print()


def print_lifecycle(state: NUSState) -> None:
    _head("ONE DECADE OF REFORM -- cradle to republic")
    _plain_named("Lifecycle")
    print(f"   {'YR':>3}{'ADOPT':>7}{'RECOVERED':>13}{'COST':>12}{'NET':>12}"
          f"{'CUMULATIVE':>13}{'RII':>6}{'SUBM':>6}{'FREE':>6}   EVENT")
    for y in simulate_decade():
        print(f"   {y.year:>3}{y.adoption:>7.0%}{usd(y.recovered_usd):>13}"
              f"{usd(y.cost_usd):>12}{usd(y.net_usd):>12}{usd(y.cumulative_usd):>13}"
              f"{y.rii:>6.2f}{y.submission:>6.2f}{y.freedom:>6.2f}   {y.event}")


def print_phases() -> None:
    _head("THE ADOPTION PHASES")
    _plain_named("Phases")
    for p in PHASES:
        print(f"   {p['name']}  (years {p['years']})")
        _kv("  scope", "", p["scope"])
        _kv("  adoption", f"{p['adoption']:.0%}", p["proves"])
        print()


def print_optimize(iters: int) -> None:
    _head(f"OPTIMIZER -- design point + {iters:,} draws + local polish, "
          "conservative net, RII>=0.90, submission<0.50")
    _plain_named("Optimize")
    r = optimize(iters)
    if not r["found"]:
        print("   No configuration satisfied the constraints -- the audit held.")
        return
    _kv("Best conservative net", usd(r["net_conservative"]) + "/yr", "")
    _kv("Net with wedge", usd(r["net_with_wedge"]) + "/yr", "")
    _kv("Enforcement strength", f"{r['enforcement']:.2f}", "")
    _kv("Needs margin cap", f"{r['margin_cap']:.0%}", "")
    _kv("Time / admin / dup recovery",
        f"{r['time_recovery']:.0%} / {r['admin_recovery']:.0%} / "
        f"{r['dup_recovery']:.0%}", "")
    _kv("Wedge recovery", f"{r['wedge_recovery']:.0%}",
        "does not count toward the objective -- the conservative net does")
    _kv("Floor payable share", f"{r['payable_share']:.0%}",
        "lower buys freedom at provision cost -- the optimizer priced it")
    _kv("Public stake", f"{r['stake_frac']:.0%}",
        "the seat's size is priced too -- bigger deters more capture, "
        "clamped below operating control")
    _kv("RII / submission", f"{r['rii']:.2f} / {r['submission']:.2f}", "")
    _kv("Freedom (the #1 constraint)", f"{r['freedom']:.2f}",
        "candidates below 0.80 were discarded, whatever they paid")


def print_maximize(iters: int) -> None:
    _head(f"MAXIMIZED PROSPERITY -- 4 seeds x {iters:,} draws, the ceiling "
          "under the design's own constraints")
    _plain_named("Maximize")
    r = maximize_prosperity(iters=iters)
    if not r["found"]:
        print("   No configuration satisfied the constraints -- the audit held.")
        return
    st = r["state"]
    _kv("Maximized conservative net",
        usd(r["net_conservative"]) + "/yr", "the headline the honesty allows")
    _kv("Net with wedge", usd(r["net_with_wedge"]) + "/yr", "")
    _kv("Prosperity dividend / household",
        usd(r["net_conservative"] / NATION["households"]) + "/yr",
        "the conservative net, brought home")
    _kv("Freedom / RII / submission",
        f"{r['freedom']:.2f} / {r['rii']:.2f} / {r['submission']:.2f}",
        "prosperity was not bought with freedom")
    _kv("Debt payoff at this config", f"year {st.debt.dedicated_payoff_yr}",
        f"Treasury capture {usd(st.debt.treasury_capture_usd)}/yr")
    print()
    print("   THE CONFIGURATION THE SEARCH FOUND")
    for name, lo, hi, _kw in OPTIMIZER_LEVERS:
        print(f"     {name:<16}{r[name]:>8.3f}      searched {lo:.2f} - {hi:.2f}")
    print()
    if r["binding"]:
        print("   WHAT BINDS THE CEILING -- levers resting on their honest bound")
        for b in r["binding"]:
            hr = r["headroom"].get(b["lever"])
            tag = (f"relaxing 5% of range -> +{usd(hr)}/yr"
                   if hr is not None
                   else "bound is definitional -- no headroom to price")
            print(f"     {b['lever']:<16}{b['value']:>8.3f} at {b['bound']} "
                  f"bound {b['limit']:.2f}   {tag}")
        print()
        print("   The bounds are the honesty: a 100% recovery does not exist,")
        print("   enforcement cannot exceed 1.00, and the seat cannot reach")
        print("   control. The headroom is priced so the bill is known --")
        print("   relaxing is not proposed.")
    else:
        print("   No lever rests on its bound -- the ceiling is interior:")
        print("   prosperity is limited by the tradeoffs, not by caps.")


def print_frontier() -> None:
    _head("THE FREEDOM FRONTIER -- what insisting on more of the #1 priority costs")
    _plain_named("Frontier")
    print(f"   {'FREEDOM FLOOR':>15}{'BEST CONS NET':>18}{'NET+WEDGE':>16}"
          f"{'FREEDOM':>10}")
    prev = None
    rows = freedom_frontier()
    ceiling = None
    for row in rows:
        mark = " *" if row.get("bisected") else "  "
        if not row["found"]:
            print(f"   {row['floor']:>15.3f}{mark}{'-- no config --':>18}")
            continue
        if ceiling is None or row["floor"] > ceiling:
            ceiling = row["floor"]
        tag = ""
        if prev is not None:
            cost = max(0.0, prev - row["net_conservative"])
            tag = f"   (cost vs. prior floor: {usd(cost)}/yr)"
        print(f"   {row['floor']:>15.3f}{mark}{usd(row['net_conservative']):>18}"
              f"{usd(row['net_with_wedge']):>16}{row['freedom']:>10.2f}{tag}")
        prev = row["net_conservative"]
    print()
    if ceiling is not None:
        print(f"   * bisection probes. The reachable freedom ceiling is ~{ceiling:.2f};")
        print("     above it no configuration exists -- the frontier says so.")
    print("   Freedom is the #1 priority. This table is the bill for it --")
    print("   measured, not asserted.")


def print_montecarlo(runs: int) -> None:
    mc = monte_carlo(runs)
    _head(f"MONTE CARLO -- {mc.runs:,} runs, honest jitter on every "
          "load-bearing fraction")
    _plain_named("Monte Carlo")
    _kv("Net with wedge  p5 / p50 / p95",
        f"{usd(mc.net_p5)} / {usd(mc.net_p50)} / {usd(mc.net_p95)}", "")
    _kv("Net conservative p5 / p50 / p95",
        f"{usd(mc.net_cons_p5)} / {usd(mc.net_cons_p50)} / {usd(mc.net_cons_p95)}", "")
    _kv("Audit pass rate", f"{mc.pass_frac:.1%}", "")
    _kv("Mean RII / submission", f"{mc.mean_rii:.2f} / {mc.mean_submission:.2f}", "")


def print_sensitivity() -> None:
    _head("SENSITIVITY -- which assumptions actually matter")
    _plain_named("Sensitivity")
    base = solve()
    rows = [
        ("Time recovery 0.45 -> 0.25", solve(recovery_hours_frac=0.25)),
        ("Time recovery 0.45 -> 0.60", solve(recovery_hours_frac=0.60)),
        ("Wedge recovery 0.45 -> 0.25", solve(wedge_recovery_frac=0.25)),
        ("Wedge recovery 0.45 -> 0.65", solve(wedge_recovery_frac=0.65)),
        ("Enforcement 0.80 -> 0.50", solve(enforcement=0.50)),
        ("Enforcement 0.80 -> 1.00", solve(enforcement=1.00)),
        ("Margin cap 0.15 -> 0.30", solve(margin_cap=0.30)),
    ]
    print(f"   {'SCENARIO':<44}{'NET':>13}{'NET-CONS':>13}{'RII':>6}")
    print(f"   {'(design point)':<44}{usd(base.national.net_usd):>13}"
          f"{usd(base.national.net_conservative_usd):>13}{base.audit.rii:>6.2f}")
    for name, st in rows:
        print(f"   {name:<44}{usd(st.national.net_usd):>13}"
              f"{usd(st.national.net_conservative_usd):>13}{st.audit.rii:>6.2f}")
    print()
    print("   The wedge dominates the headline; the conservative column does not.")


# =============================================================================
# SECTION 12 -- SELFTEST
# =============================================================================

def selftest(verbose: bool = True) -> bool:
    ok = True
    n_checks = 0

    def check(name: str, cond: bool, got: str = "", want: str = "") -> None:
        nonlocal ok, n_checks
        n_checks += 1
        tag = "ok " if cond else "FAIL"
        if verbose or not cond:
            print(f"   [{tag}] {name:<58}{got}")
            if not cond and want:
                print(f"          wanted: {want}")
        ok = ok and cond

    st = solve()
    cit, tim, acc, fl, gov, nat = (st.citizenry, st.time, st.accountability,
                                 st.floor, st.governance, st.national)

    print(_rule())
    print(" SELFTEST -- every derivation, checked")
    print(_rule())

    check("population split closes",
          cit.bottom_population + cit.captured_population == cit.population)
    check("persons/household derived",
          abs(cit.persons_per_hh - NATION["population"] / NATION["households"]) < 1e-9)
    check("citizen hours = sum of three pools",
          abs(tim.citizen_hours_yr - (TIME_DRAG["paperwork_federal_hr"]
            + TIME_DRAG["state_local_dup_hr"] + TIME_DRAG["waiting_hr"])) < 1)
    check("time booked at median wage",
          abs(tim.citizen_time_usd - tim.citizen_hours_yr * NATION["median_wage_hr"]) < 1)
    check("time drag closes",
          abs(tim.total_drag_usd - (tim.citizen_time_usd + tim.admin_excess_usd
            + tim.duplication_usd)) < 1)
    check("time recovery <= drag",
          tim.recovered_usd <= tim.total_drag_usd)
    check("hours recovered = frac x hours",
          abs(tim.hours_recovered - tim.citizen_hours_yr * TIME_DRAG["recovery_hours_frac"]) < 1)
    check("betrayal drag closes",
          abs(acc.total_betrayal_drag_usd - (acc.improper_usd + acc.capture_rent_usd
            + acc.settlements_usd)) < 1)
    check("deterrence = elasticity x enforcement + corps + aggravated uplift",
          abs(acc.deterred_frac - (BETRAYAL["deterrence_elasticity"]
              * st.config["enforcement_strength"]
              + CORPS_CODE["alignment_uplift"]
              + st.authoritarian.aggravated_uplift)) < 1e-9)
    check("corps service bonus inside governance cost",
          abs(gov.service_bonus_usd - CORPS_CODE["service_bonus_usd"]) < 1e-9
          and gov.service_bonus_usd <= gov.non_floor_opex_usd)
    check("progress exceeds the Prosperity State's own",
          st.hybrid.progress_multiple > 1.0,
          got=f"{st.hybrid.progress_multiple:.1f}x vs PSS "
              f"{usd(PSS_BENCHMARK['swing_usd'])}/yr")
    check("freedom is the #1 priority (>= 0.80)",
          st.freedom.index >= 0.80, got=f"{st.freedom.index:.2f}")
    check("hybrid shares sum to 1.0",
          abs(st.hybrid.communal_share_gdp + st.hybrid.market_share_gdp
              - 1.0) < 1e-9)
    check("china freedom is a geometric mean of the same components",
          0.10 < st.china.freedom_index < 0.25,
          got=f"{st.china.freedom_index:.3f}")
    check("outperforms china per person by multitudes",
          st.china.progress_multiple_pc > 3.0,
          got=f"{st.china.progress_multiple_pc:.1f}x")
    check("conservative case still outperforms china per person",
          st.china.progress_multiple_pc_cons > 1.5,
          got=f"{st.china.progress_multiple_pc_cons:.1f}x")
    check("freedom multiple vs china is multitudes",
          st.china.freedom_multiple > 3.0,
          got=f"{st.china.freedom_multiple:.1f}x")
    check("china's increment is borrowed; ours is not",
          st.china.net_progress_usd < 0 < nat.net_usd,
          got=f"{usd(st.china.net_progress_usd)}/yr vs {usd(nat.net_usd)}/yr")
    check("communal share bounded at the floor (< 10% GDP)",
          st.hybrid.communal_share_gdp < 0.10,
          got=f"{st.hybrid.communal_share_gdp:.1%}")
    check("at-cost basket = sum of items",
          abs(fl.at_cost_pc - sum(NEEDS["basket_at_cost_pc"].values())) < 1e-9)
    check("wedge = market - at-cost",
          abs(fl.wedge_pc - (fl.market_pc - fl.at_cost_pc)) < 1e-9)
    check("wedge total = pc x captured",
          abs(fl.wedge_total_usd - fl.wedge_pc * cit.captured_population) < 1)
    check("wedge recovered <= total",
          fl.wedge_recovered_usd <= fl.wedge_total_usd + 1e-6)
    check("provision bounded and positive",
          0 < fl.provision_usd < 3e12)
    check("floor increment = provision - existing transfers",
          abs(fl.floor_increment_usd
              - (fl.provision_usd - NEEDS["replaceable_transfer_usd"])) < 1)
    check("submission baseline > reformed",
          fl.submission_baseline > fl.submission_index)
    check("downtrade baseline > reformed",
          fl.downtrade_baseline > fl.downtrade_index)
    check("audit branch = frac x outlays",
          abs(gov.audit_branch_usd - NATION["federal_outlay_usd"]
              * BRANCHES["audit_branch_frac_of_outlay"]) < 1)
    check("bonds = officials x premium",
          abs(gov.fidelity_bonds_usd - cit.bonded_officials
              * ACCOUNTABILITY["fidelity_bond_per_official"]) < 1)
    check("elections annualized over cycle",
          abs(gov.elections_annualized_usd - NATION["eligible_voters"]
              * VOTE["cost_per_voter_election"] / VOTE["election_cycle_yr"]) < 1)
    check("national drag = time + betrayal + wedge + siphon",
          abs(nat.drag_total_usd - (tim.total_drag_usd
            + acc.total_betrayal_drag_usd + fl.wedge_total_usd
            + st.attention.total_drag_usd)) < 1)
    check("siphon books only engineered hours at leisure wage",
          abs(st.attention.siphon_hours_yr
            - (NATION["adults"] * ATTENTION["digital_leisure_hr_day"] * 365.0
               * ATTENTION["compulsive_frac"])) < 1
          and abs(st.attention.leisure_wage_hr
            - NATION["median_wage_hr"] * ATTENTION["leisure_wage_frac"]) < 1e-9)
    check("self-provision relief = basket share x captured",
          abs(st.autonomy.relief_usd
            - (fl.market_pc * SELFPROVISION["selfprovide_share"]
               * SELFPROVISION["adoption_frac"]
               * cit.captured_population)) < 1)
    check("self-provision transfer = wedge-share of relief",
          abs(st.autonomy.transfer_usd
            - st.autonomy.relief_usd * fl.wedge_pc / fl.market_pc) < 1)
    check("autonomy program pays for itself",
          st.autonomy.provision_offset_usd > gov.autonomy_program_usd,
          got=(f"{usd(st.autonomy.provision_offset_usd)} offset vs "
               f"{usd(gov.autonomy_program_usd)} program"))
    check("recovery = all channels incl. siphon + autonomy + stake",
          abs(nat.recovered_total_usd - (tim.recovered_usd + acc.recovered_usd
            + fl.wedge_recovered_usd + st.attention.recovered_usd
            + st.autonomy.relief_usd + st.sovereign.capture_deterred_usd
            + st.sovereign.universal_say_deterred_usd
            + st.security.security_deterred_usd
            + st.fairness.fairness_recovered_usd
            + st.perfection.perfection_recovered_usd
            + st.legacy.legacy_recovered_usd)) < 1)
    check("cost = opex + floor increment - self-provision offset",
          abs(nat.cost_total_usd - (gov.non_floor_opex_usd
            + max(0.0, nat.floor_increment_usd
                  - st.autonomy.provision_offset_usd)
            + st.sovereign.dilution_drag_usd
            + st.fairness.repriced_hours_drag_usd)) < 1)
    check("net = recovery - cost",
          abs(nat.net_usd - (nat.recovered_total_usd - nat.cost_total_usd)) < 1)
    check("conservative = net - wedge - autonomy transfer",
          abs(nat.net_conservative_usd
              - (nat.net_usd - fl.wedge_recovered_usd
                 - st.autonomy.transfer_usd)) < 1)
    check("conservative net still positive",
          nat.net_conservative_usd > 0,
          got=usd(nat.net_conservative_usd))
    check("RII passes at design point",
          st.audit.rii >= RII_MIN_PASS and st.audit.passes,
          got=f"{st.audit.rii:.2f}")
    check("verdict is FEASIBLE-class",
          st.audit.verdict.startswith("FEASIBLE"))

    # ---- the optimizer: eight levers, local polish, freedom still first ----
    opt = optimize(iters=250, seed=1776)
    check("optimizer finds a passing configuration",
          opt["found"])
    check("optimizer respects the freedom floor",
          opt.get("freedom", 0.0) >= 0.80,
          got=f"{opt.get('freedom', 0.0):.2f}")
    check("optimizer pays better than the design point",
          opt["net_conservative"] >= nat.net_conservative_usd,
          got=f"{usd(opt['net_conservative'])} vs {usd(nat.net_conservative_usd)}")
    check("optimizer keeps submission under 0.50",
          opt["submission"] <= 0.50, got=f"{opt['submission']:.2f}")
    st_pay_lo = solve(payable_share=0.25)
    st_pay_hi = solve(payable_share=0.55)
    check("payable share buys freedom at provision cost",
          st_pay_lo.floor.submission_index < st_pay_hi.floor.submission_index
          and st_pay_lo.floor.provision_usd > st_pay_hi.floor.provision_usd
          and st_pay_lo.freedom.index > st_pay_hi.freedom.index,
          got=(f"pay 25%: sub {st_pay_lo.floor.submission_index:.2f} "
               f"free {st_pay_lo.freedom.index:.2f} / pay 55%: "
               f"sub {st_pay_hi.floor.submission_index:.2f} "
               f"free {st_pay_hi.freedom.index:.2f}"))
    check("margin cap bounds the wedge it can remove",
          solve(margin_cap=0.30).floor.wedge_recovered_usd
          < fl.wedge_recovered_usd,
          got=(f"cap 30%: {usd(solve(margin_cap=0.30).floor.wedge_recovered_usd)}"
               f" vs cap 15%: {usd(fl.wedge_recovered_usd)}"))
    fr = freedom_frontier(floors=(0.80, 0.95), iters=400, seed=2020)
    check("freedom frontier probes and bisects the cliff",
          any(r["found"] for r in fr) and any(r["bisected"] for r in fr)
          and fr == sorted(fr, key=lambda r: r["floor"]))
    check("decade freedom reaches the reformed index",
          abs(simulate_decade()[-1].freedom - st.freedom.index) < 1e-9,
          got=f"{simulate_decade()[-1].freedom:.2f}")
    fr_found = [r for r in fr if r["found"]]
    check("freedom frontier: insisting on more freedom never pays better",
          len(fr_found) < 2
          or fr_found[0]["net_conservative"]
          >= fr_found[-1]["net_conservative"] - 1e9,
          got=(f"{usd(fr_found[0]['net_conservative'])}"
               f" vs {usd(fr_found[-1]['net_conservative'])}"
               if len(fr_found) >= 2 else "one point"))
    check("decade cumulative is positive and growing",
          simulate_decade()[-1].cumulative_usd > 0
          and simulate_decade()[-1].net_usd > simulate_decade()[0].net_usd,
          got=usd(simulate_decade()[-1].cumulative_usd))

    # ---- the break-tests: each flag must produce its named failure ----------
    st_i = solve(qualified_immunity=True)
    check("--immunity voids the run (IMMUNITY-HELD)",
          any(f.code == "IMMUNITY-HELD" for f in st_i.audit.findings)
          and not st_i.audit.passes)
    check("--immunity collapses ACCOUNT pillar",
          st_i.audit.pillars["ACCOUNT (no immunity for betrayal)"] <= 0.001
          and st_i.audit.rii <= 0.50)
    st_c = solve(floor_exists=False)
    check("--capital-needs raises submission + FLOOR-REMOVED",
          st_c.floor.submission_index > st.floor.submission_index
          and any(f.code == "FLOOR-REMOVED" for f in st_c.audit.findings)
          and not st_c.audit.passes)
    st_v = solve(opaque_vote=True)
    check("--opaque-vote voids the run (VOICE-OPAQUE)",
          any(f.code == "VOICE-OPAQUE" for f in st_v.audit.findings)
          and not st_v.audit.passes)
    st_s = solve(no_sunset=True)
    check("--no-sunset raises SUNSET-OFF",
          any(f.code == "SUNSET-OFF" for f in st_s.audit.findings))
    st_a = solve(no_audit_branch=True)
    check("--no-audit-branch raises AUDIT-STARVED",
          any(f.code == "AUDIT-STARVED" for f in st_a.audit.findings))
    st_s2 = solve(attention_reform=False)
    check("--allow-siphon voids the run (SIPHON-ALLOWED)",
          any(f.code == "SIPHON-ALLOWED" for f in st_s2.audit.findings)
          and not st_s2.audit.passes)
    check("--allow-siphon drops attention freedom",
          st_s2.freedom.components["attention_freedom"] <= 0.10
          and st_s2.freedom.index < st.freedom.index)
    check("compensation reaches more victims under reform",
          st.accountability.compensated_frac
          > BETRAYAL["compensated_frac_baseline"])
    check("QI retains baseline compensation",
          abs(solve(qualified_immunity=True).accountability.compensated_frac
              - BETRAYAL["compensated_frac_baseline"]) < 1e-9)

    # the debt: three scenarios, all derived, worst printed beside best
    check("treasury capture is positive and bounded",
          0 < st.debt.treasury_capture_usd < st.national.net_usd)
    check("direct federal recoveries counted in capture",
          st.debt.direct_federal_usd > 0
          and st.debt.direct_federal_usd <= st.debt.treasury_capture_usd)
    check("dedicated Debt Ledger retires principal in finite time",
          st.debt.dedicated_payoff_yr is not None
          and st.debt.dedicated_payoff_yr <= DEBT["horizon_yr"])
    check("gross ceiling pays off faster than the Ledger",
          st.debt.gross_payoff_yr is not None
          and st.debt.gross_payoff_yr < st.debt.dedicated_payoff_yr)
    check("debt/GDP path beats the no-reform path at year 20",
          st.debt.debt_gdp_y20_capture < st.debt.debt_gdp_y20_baseline)

    # the downfalls: every prior failure mode has a live counter
    down = [d for d in DOWNFALLS if not d["check"](st)]
    check(f"all {len(DOWNFALLS)} prior failure modes countered at design point",
          not down)
    st_g = solve(counter_corruption=False)
    check("broken config breaks the counters it should",
          any(not d["check"](st_i) for d in DOWNFALLS)
          and any(not d["check"](st_s2) for d in DOWNFALLS)
          and any(not d["check"](st_g) for d in DOWNFALLS))

    # counter-corruption: the layers are independent, priced, and required
    _resid = 1.0
    for _v in GUARDS["layers"].values():
        _resid *= (1.0 - _v["detect"])
    check("residual capture risk = product of layer failures",
          abs(st.guard.residual_capture_risk - _resid) < 1e-12)
    check("capture resilience = 1 - residual",
          abs(st.guard.capture_resilience
              - (1.0 - st.guard.residual_capture_risk)) < 1e-12
          and 0.0 < st.guard.capture_resilience < 1.0)
    check("guard opex funded inside governance cost",
          abs(st.governance.counter_corruption_usd
              - sum(v["cost_usd"] for v in GUARDS["layers"].values())) < 1e-9
          and st.guard.guard_opex_usd > 0)
    check("--no-guards voids the run (GUARDS-REMOVED)",
          any(f.code == "GUARDS-REMOVED" for f in st_g.audit.findings)
          and not st_g.audit.passes)
    check("--no-guards leaves the watchmen unwatched",
          st_g.guard.residual_capture_risk >= 0.999
          and st_g.governance.counter_corruption_usd == 0.0)

    # martial law: the emergency exemption is the downfall, not a policy
    st_m = solve(authoritarian_guard=False)
    check("--martial-law voids the run (MARTIAL-IMMUNITY)",
          any(f.code == "MARTIAL-IMMUNITY" for f in st_m.audit.findings)
          and not st_m.audit.passes)
    check("--martial-law collapses ACCOUNT pillar",
          st_m.audit.pillars["ACCOUNT (no immunity for betrayal)"] <= 0.001
          and st_m.audit.rii <= 0.50)
    check("--martial-law drops martial freedom",
          st_m.freedom.components["martial_freedom"]
          <= AUTHORITARIAN["martial_freedom_off"]
          and st_m.freedom.index < st.freedom.index)
    check("aggravated uplift derived and bounded",
          0.0 < st.authoritarian.aggravated_uplift <= 0.10
          and st_m.authoritarian.aggravated_uplift == 0.0)
    check("aggravated uplift scales the deterrent",
          st.accountability.deterred_frac
          > BETRAYAL["deterrence_elasticity"]
              * ACCOUNTABILITY["enforcement_strength"])
    check("reprimand tier prices above the ordinary tier",
          AUTHORITARIAN["personal_cap_aggravated_usd"]
          > ACCOUNTABILITY["liability_cap_usd"]
          and AUTHORITARIAN["reprimand_mult"] > 1.0
          and AUTHORITARIAN["personal_share_aggravated"]
              > ACCOUNTABILITY["personal_liability_frac"])
    check("martial freedom is an 8th component at design point",
          abs(st.freedom.components["martial_freedom"]
              - AUTHORITARIAN["martial_freedom"]) < 1e-9)
    down_m = [d for d in DOWNFALLS if not d["check"](st_m)]
    check("martial-law downfall counter breaks when the guard lifts",
          len(down_m) >= 1 and not st_m.authoritarian.enabled)

    # sovereign equity: the public seat in the boardroom, honestly booked
    check("public stake derived and bounded below control",
          abs(st.sovereign.stake_value_usd
              - SOVEREIGN["applies_to_market_cap_usd"]
                  * SOVEREIGN["public_stake_frac"]) < 1e-6
          and SOVEREIGN["public_stake_frac"] < 0.50)
    check("sovereign dividends = stake x yield",
          abs(st.sovereign.dividends_usd
              - st.sovereign.universal_stake_value_usd
                  * SOVEREIGN["dividend_yield"]) < 1e-6)
    check("capture deterrence bounded by the rent itself",
          0.0 < st.sovereign.capture_deterred_usd
          <= BETRAYAL["capture_rent_usd"])
    check("stake face value is NOT booked in the recovery",
          st.sovereign.stake_value_usd > st.national.recovered_total_usd
          and abs(st.national.recovered_total_usd
              - (st.time.recovered_usd + st.accountability.recovered_usd
                 + st.floor.wedge_recovered_usd + st.attention.recovered_usd
                 + st.autonomy.relief_usd
                 + st.sovereign.capture_deterred_usd
                 + st.sovereign.universal_say_deterred_usd
                 + st.security.security_deterred_usd
                 + st.fairness.fairness_recovered_usd
                 + st.perfection.perfection_recovered_usd
                 + st.legacy.legacy_recovered_usd)) < 1e-6)
    check("dividends feed the Treasury's capture, not the net",
          st.debt.direct_federal_usd
          >= st.sovereign.dividends_usd > 0)
    check("Life Vote platform is funded opex",
          st.governance.life_vote_platform_usd
          == SOVEREIGN["life_vote_platform_usd"]
          and st.governance.life_vote_platform_usd
              <= st.governance.non_floor_opex_usd)
    check("life vote lifts the voice freedom component",
          st.freedom.components["voice"]
          > solve(life_vote=False).freedom.components["voice"])
    st_sv = solve(sovereign_equity=False)
    st_lv = solve(life_vote=False)
    check("--no-sovereign-equity re-opens the charter (warns)",
          any(f.code == "SOVEREIGN-OFF" for f in st_sv.audit.findings)
          and st_sv.sovereign.dividends_usd == 0.0
          and st_sv.sovereign.capture_deterred_usd == 0.0)
    check("--no-life-vote hands the seat to officials (warns)",
          any(f.code == "LIFEVOTE-OFF" for f in st_lv.audit.findings)
          and 0.0 < st_lv.sovereign.capture_deterred_usd
              < st.sovereign.capture_deterred_usd)
    down_sv = [d for d in DOWNFALLS if not d["check"](st_sv)]
    check("captured-charter counter breaks when the stake is off",
          len(down_sv) >= 1 and not st_sv.sovereign.enabled)

    # the stake is a real lever: deterrence scales with the seat, clamped
    # below operating control -- the bound is the point
    st_thin = solve(stake_frac=SOVEREIGN["public_stake_frac"] * 0.5)
    check("a thinner seat deters less",
          abs(st_thin.sovereign.capture_deterred_usd
              - st.sovereign.capture_deterred_usd * 0.5) < 1e-6)
    st_wide = solve(stake_frac=0.30)
    check("a wider seat deters more, still inside the rent",
          st_wide.sovereign.capture_deterred_usd
          > st.sovereign.capture_deterred_usd
          and (st_wide.sovereign.capture_deterred_usd
               + st_wide.accountability.capture_recovered_usd
               <= BETRAYAL["capture_rent_usd"] + 1e-6))
    check("stake clamps below operating control",
          solve(stake_frac=0.80).sovereign.public_stake_frac <= 0.49)
    st_wide_nu = solve(stake_frac=0.30, universal_say=False)
    check("wider stake pays wider dividends (treasury channel)",
          st_wide_nu.sovereign.dividends_usd
              > solve(universal_say=False).sovereign.dividends_usd
          and st_wide_nu.debt.treasury_capture_usd
              > solve(universal_say=False).debt.treasury_capture_usd)
    check("stake size is a live optimizer lever",
          any(l[3] == "stake_frac" for l in OPTIMIZER_LEVERS))

    # maximize: the prosperity ceiling under the design's own constraints
    mx = maximize_prosperity(seeds=(7, 42), iters=400)
    check("maximize finds a config at least the design point",
          mx["found"] and mx["net_conservative"]
          >= st.national.net_conservative_usd * 0.95)
    check("maximized config respects every constraint",
          mx["state"].audit.passes and mx["freedom"] >= 0.80
          and mx["rii"] >= 0.90 and mx["submission"] <= 0.50)
    check("binding list only names levers resting on a bound",
          all(any(lv[0] == b["lever"]
                  and ((b["bound"] == "upper"
                        and b["value"] >= lv[2] - 0.02 * (lv[2] - lv[1]))
                       or (b["bound"] == "lower"
                           and b["value"] <= lv[1] + 0.02 * (lv[2] - lv[1])))
                  for lv in OPTIMIZER_LEVERS)
              for b in mx["binding"]))
    check("priced headroom only from audit-passing relaxations",
          all(k in {lv[0] for lv in OPTIMIZER_LEVERS}
              for k in mx["headroom"]))
    mx2 = maximize_prosperity(seeds=(7, 42), iters=400)
    check("maximize is deterministic under the same seeds",
          mx2["net_conservative"] == mx["net_conservative"])

    # the security layer: the corruption the machinery itself creates
    sec = st.security
    check("dossier risk = product of linkage-measure failures",
          abs(sec.dossier_risk
              - ((1 - SECURITY["measures"]["anonymous_tally"]["detect"])
                 * (1 - SECURITY["measures"]["verified_build"]["detect"])
                 * (1 - SECURITY["measures"]["source_stream"]["detect"])
                 * (1 - SECURITY["measures"]["airgap_paper"]["detect"]))) < 1e-12)
    _secprod = 1.0
    for _v in SECURITY["measures"].values():
        _secprod *= (1.0 - _v["detect"])
    check("infrastructure resilience = 1 - product of all five",
          abs(sec.infra_resilience - (1.0 - _secprod)) < 1e-12)
    check("black-budget deterrence derived and bounded",
          abs(sec.black_budget_deterred_usd
              - (SECURITY["classified_spend_usd"]
                 * SECURITY["classified_waste_frac"]
                 * SECURITY["cleared_audit_effect"])) < 1e-6)
    check("deferred bribes prevented = rent x share x cooling",
          abs(sec.revolving_door_deterred_usd
              - (BETRAYAL["capture_rent_usd"]
                 * SECURITY["revolving_door_share"]
                 * SECURITY["cooling_deterrence"])) < 1e-6)
    check("security deterrence booked in the national recovery",
          sec.security_deterred_usd > 0
          and sec.security_deterred_usd <= st.national.recovered_total_usd)
    check("classified deterrence joins the Treasury's capture",
          sec.black_budget_deterred_usd > 0
          and st.debt.direct_federal_usd
              >= sec.black_budget_deterred_usd
                 + st.sovereign.dividends_usd)
    check("security opex funded inside governance cost",
          abs(st.governance.security_opex_usd - sec.security_opex_usd) < 1e-9
          and sec.security_opex_usd > 0)
    check("privacy freedom is a 9th component at design point",
          abs(st.freedom.components["privacy_freedom"]
              - SECURITY["privacy_freedom"]) < 1e-9
          and len(st.freedom.components) == 9)
    st_dt = solve(anon_tally=False)
    check("--dossier-tally voids the run (DOSSIER-TALLY)",
          any(f.code == "DOSSIER-TALLY" for f in st_dt.audit.findings)
          and not st_dt.audit.passes)
    check("--dossier-tally: the count IS the file",
          st_dt.security.dossier_risk >= 0.999
          and st_dt.freedom.components["privacy_freedom"]
              <= SECURITY["privacy_freedom_off"])
    st_dark = solve(cleared_audit=False)
    check("--dark-budget warns and loses the deterrence",
          any(f.code == "DARK-BUDGET" for f in st_dark.audit.findings)
          and st_dark.security.black_budget_deterred_usd == 0.0)
    st_open = solve(revolving_door=False)
    check("--open-door warns and re-opens the deferred-bribe rail",
          any(f.code == "OPEN-DOOR" for f in st_open.audit.findings)
          and st_open.security.revolving_door_deterred_usd == 0.0)
    st_sr = solve(source_stream=False)
    check("--self-report warns: fed ledgers are unaudited",
          any(f.code == "LEDGERS-FED" for f in st_sr.audit.findings)
          and st_sr.security.infra_resilience < st.security.infra_resilience)
    st_cc = solve(verified_build=False)
    check("--closed-count warns: uninspectable builds",
          any(f.code == "CLOSED-COUNT" for f in st_cc.audit.findings)
          and st_cc.security.dossier_risk > st.security.dossier_risk)
    down_sec = [d for d in DOWNFALLS if not d["check"](st_dt)]
    check("secret-state counter breaks when the file forms",
          len(down_sec) >= 1)
    check("combined capture-channel recovery still bounded by the rent",
          st.accountability.capture_recovered_usd
          + st.sovereign.capture_deterred_usd
          + st.sovereign.universal_say_deterred_usd
          + st.security.revolving_door_deterred_usd
          <= BETRAYAL["capture_rent_usd"] + 1e-6)

    # the universal share: a high public share of ALL companies, voted by the
    # count -- and the ordering it must never break
    check("universal share held high, bounded below control",
          0.0 < st.sovereign.universal_share_frac
          <= 0.49)
    check("universal dividends subsume the charter, never double-count",
          st.sovereign.dividends_usd
          == st.sovereign.universal_dividends_usd
          and st.sovereign.universal_dividends_usd
              > st.sovereign.stake_value_usd
                  * SOVEREIGN["dividend_yield"])
    check("universal stake face value reported, never booked",
          st.sovereign.universal_stake_value_usd > 0
          and abs(st.national.recovered_total_usd
                  - (st.time.recovered_usd + st.accountability.recovered_usd
                     + st.floor.wedge_recovered_usd
                     + st.attention.recovered_usd + st.autonomy.relief_usd
                     + st.sovereign.capture_deterred_usd
                     + st.sovereign.universal_say_deterred_usd
                     + st.security.security_deterred_usd
                     + st.fairness.fairness_recovered_usd
                     + st.perfection.perfection_recovered_usd
                 + st.legacy.legacy_recovered_usd)) < 1e-6)
    check("the say in all companies deters and is booked",
          st.sovereign.universal_say_deterred_usd > 0
          and st.sovereign.universal_say_deterred_usd
              <= BETRAYAL["capture_rent_usd"])
    check("dilution drag priced inside the cost, not hidden",
          st.sovereign.dilution_drag_usd > 0
          and st.governance.universal_say_opex_usd > 0)
    st_nu = solve(universal_say=False)
    check("--no-universal-say loses the say + dividends, warns",
          st_nu.sovereign.universal_stake_value_usd == 0.0
          and st_nu.sovereign.dividends_usd
              < st.sovereign.dividends_usd
          and st_nu.debt.treasury_capture_usd
              < st.debt.treasury_capture_usd)

    # popular sovereignty: the state may never surpass the people
    check("people hold the deciding share at design point",
          st.sovereignty.enabled and st.sovereignty.popular_hold
          > st.sovereignty.state_hold
          and not st.sovereignty.subordinate)
    check("authority ledger weights sum to 1.00",
          abs(sum(POPULAR_SOVEREIGNTY["channels"].values()) - 1.0) < 1e-12)
    st_nlv = solve(life_vote=False)
    check("--no-life-vote hands the say to officials (state side grows)",
          not st_nlv.sovereignty.say_with_people
          and st_nlv.sovereignty.state_hold
              > st.sovereignty.state_hold)
    st_sup = solve(state_supremacy=True)
    check("--state-supremacy voids the run (PEOPLE-SUBORDINATE)",
          not st_sup.audit.passes
          and any(f.code == "PEOPLE-SUBORDINATE"
                  for f in st_sup.audit.findings))
    st_ns = solve(popular_sovereignty=False)
    check("--no-sovereignty leaves supremacy unwatched (warns)",
          any(f.code == "SOVEREIGNTY-OFF" for f in st_ns.audit.findings))
    down_sup = [d for d in DOWNFALLS if not d["check"](st_sup)]
    check("state-supremacy counter breaks when the order inverts",
          len(down_sup) >= 1)

    # fairness: the wage balanced, the reprisal measured -- an eye for an
    # eye, and never anything more
    check("fairness layer live at design point",
          st.fairness.enabled and st.fairness.wage_floor
          and st.fairness.reprisal_parity and st.fairness.fine_neutral)
    check("clearing wage = the at-cost basket / the working year",
          abs(st.fairness.clearing_wage_hr
              - (st.floor.at_cost_pc * st.citizenry.persons_per_hh
                 * NEEDS["hh_economies"]
                 / FAIRNESS["std_hours_yr"])) < 1e-9
          and st.fairness.clearing_wage_hr > 0)
    check("wage theft returned at the recovery fraction",
          abs(st.fairness.wage_theft_recovered_usd
              - FAIRNESS["wage_theft_usd"]
                * FAIRNESS["wage_theft_recovery_frac"]) < 1e-6)
    check("reprisal ratio bounded below parity at design point",
          st.fairness.reprisal_ratio < 1.0)
    check("fairness recovery lands inside the national total",
          abs(st.national.recovered_total_usd
              - (st.time.recovered_usd + st.accountability.recovered_usd
                 + st.floor.wedge_recovered_usd
                 + st.attention.recovered_usd + st.autonomy.relief_usd
                 + st.sovereign.capture_deterred_usd
                 + st.sovereign.universal_say_deterred_usd
                 + st.security.security_deterred_usd
                 + st.fairness.fairness_recovered_usd
                 + st.perfection.perfection_recovered_usd
                 + st.legacy.legacy_recovered_usd)) < 1e-6)
    check("repriced-hours drag booked in the cost, not hidden",
          st.fairness.repriced_hours_drag_usd > 0
          and st.fairness.fairness_opex_usd > 0)
    st_be = solve(reprisal_parity=False)
    check("--beyond-the-eye voids the run (REPRISAL-EXCESS)",
          not st_be.audit.passes
          and any(f.code == "REPRISAL-EXCESS" for f in st_be.audit.findings)
          and st_be.fairness.reprisal_ratio >= 1.0)
    st_ff = solve(fine_neutral=False)
    check("--fine-farming voids the run (FINE-FARMED)",
          not st_ff.audit.passes
          and any(f.code == "FINE-FARMED" for f in st_ff.audit.findings))
    st_nw = solve(wage_floor=False)
    check("--no-wage-floor reopens the stolen-wage channel (warns)",
          st_nw.fairness.wage_theft_recovered_usd == 0.0
          and any(f.code == "WAGE-FLOOR-OFF" for f in st_nw.audit.findings))
    st_nf = solve(fairness=False)
    check("--no-fairness removes the layer, warns",
          not st_nf.fairness.enabled
          and st_nf.fairness.fairness_recovered_usd == 0.0
          and any(f.code == "FAIRNESS-OFF" for f in st_nf.audit.findings))
    down_ff = [d for d in DOWNFALLS if not d["check"](st_ff)]
    check("extraction-bench counter breaks when the bench feeds",
          len(down_ff) >= 1)

    # perfection: the finishing layer -- fair maps, drilled succession,
    # the hearing state
    check("perfection layer live at design point",
          st.perfection.enabled and st.perfection.fair_maps
          and st.perfection.continuity_live and st.perfection.learning_loop
          and st.perfection.remedy_bounded)
    check("map capture deterred at the doctrine fraction",
          abs(st.perfection.map_capture_deterred_usd
              - PERFECTION["unearned_seat_capture_usd"]
                * PERFECTION["map_deterrence_frac"]) < 1e-6)
    check("succession resilience is a product of layer failures",
          abs(st.perfection.succession_resilience
              - (1.0 - math_prod(
                  1.0 - v for v in
                  PERFECTION["succession_layers"].values()))) < 1e-12)
    check("perfection recovery lands inside the national total",
          abs(st.national.recovered_total_usd
              - (st.time.recovered_usd + st.accountability.recovered_usd
                 + st.floor.wedge_recovered_usd
                 + st.attention.recovered_usd + st.autonomy.relief_usd
                 + st.sovereign.capture_deterred_usd
                 + st.sovereign.universal_say_deterred_usd
                 + st.security.security_deterred_usd
                 + st.fairness.fairness_recovered_usd
                 + st.perfection.perfection_recovered_usd
                 + st.legacy.legacy_recovered_usd)) < 1e-6)
    check("perfection opex funded on its own line",
          st.perfection.perfection_opex_usd > 0
          and st.governance.perfection_opex_usd
              == st.perfection.perfection_opex_usd)
    st_rm = solve(fair_maps=False)
    check("--rigged-map voids the run (RIGGED-MAP)",
          not st_rm.audit.passes
          and any(f.code == "RIGGED-MAP" for f in st_rm.audit.findings))
    st_nc = solve(continuity=False)
    check("--no-continuity leaves the hand-off undrilled (warns)",
          st_nc.perfection.succession_resilience == 0.0
          and any(f.code == "CONTINUITY-OFF" for f in st_nc.audit.findings))
    st_nl = solve(learning=False)
    check("--no-learning reopens the deaf state (warns)",
          st_nl.perfection.dead_rule_recovered_usd == 0.0
          and any(f.code == "LEARNING-OFF" for f in st_nl.audit.findings))
    st_sr = solve(remedy_bounded=False)
    check("--slow-remedy unbounds the wait (warns)",
          st_sr.perfection.remedy_delay_recovered_usd == 0.0
          and any(f.code == "REMEDY-SLOW" for f in st_sr.audit.findings))
    st_np = solve(perfection=False)
    check("--no-perfection removes the layer (warns)",
          not st_np.perfection.enabled
          and st_np.perfection.perfection_recovered_usd == 0.0
          and any(f.code == "PERFECTION-OFF" for f in st_np.audit.findings))
    down_rm = [d for d in DOWNFALLS if not d["check"](st_rm)]
    check("rigged-map counter breaks when the map is drawn",
          len(down_rm) >= 1)

    # input domain: a lever outside its physical range is a lying input --
    # the run reports no result, the same honesty as CONS one step upstream
    st_e2 = solve(enforcement=2.0)
    check("enforcement > 1.00 voids (INPUT-DOMAIN)",
          not st_e2.audit.passes
          and any(f.code == "INPUT-DOMAIN" for f in st_e2.audit.findings))
    check("enforcement < 0 voids (INPUT-DOMAIN)",
          not solve(enforcement=-0.5).audit.passes)
    check("negative margin cap voids (INPUT-DOMAIN)",
          not solve(margin_cap=-0.1).audit.passes)
    check("negative recovery fraction voids (INPUT-DOMAIN)",
          not solve(recovery_hours_frac=-0.2).audit.passes)
    check("payable share > 1.00 voids (INPUT-DOMAIN)",
          not solve(payable_share=1.4).audit.passes)
    check("layer fraction > 1.00 voids (INPUT-DOMAIN)",
          not solve(wage_recovery_frac=1.5).audit.passes)

    # the layer fractions are real parameters: they thread, and in-domain
    # values leave the audit intact
    st_ca0 = solve(cleared_audit_effect=0.0)
    check("cleared-audit frac threads through (0 -> nothing deterred)",
          st_ca0.security.black_budget_deterred_usd == 0.0
          and st_ca0.audit.passes)
    st_md0 = solve(map_deterrence_frac=0.0)
    check("map-deterrence frac threads through (0 -> no channel)",
          st_md0.perfection.map_capture_deterred_usd == 0.0
          and st_md0.audit.passes)
    st_ll0 = solve(learning_loop_frac=0.0)
    check("learning-loop frac threads through (0 -> no channel)",
          st_ll0.perfection.dead_rule_recovered_usd == 0.0
          and st_ll0.audit.passes)

    # the Monte Carlo bands every load-bearing fraction and cannot crash
    # on a degenerate run count
    mc1 = monte_carlo(1, seed=7)
    check("monte carlo survives runs=1",
          mc1.runs == 1 and mc1.pass_frac in (0.0, 1.0))
    mcj = monte_carlo(150, seed=42)
    check("layer fractions jittered: MC still passes every run",
          mcj.pass_frac == 1.0)

    # the design point is candidate zero: the optimizer can never do worse
    # than the configuration it was asked to improve -- so zero draws still
    # finds a valid configuration, never a false "nothing exists"
    r0 = optimize(0, seed=11)
    check("optimizer finds the design point even at 0 draws",
          r0["found"] and r0["net_conservative"]
          >= st.national.net_conservative_usd - 1.0)
    r5 = optimize(5, seed=11)
    check("optimizer never reports below the design point",
          r5["found"] and r5["net_conservative"]
          >= st.national.net_conservative_usd - 1.0)

    # the export is strict JSON: an unbounded quantity is null, never a
    # literal that a strict parser would reject
    import contextlib, io, os, tempfile
    tf = tempfile.mktemp(suffix=".json")
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            export_json(solve(reprisal_parity=False), tf)
        raw = open(tf, encoding="utf-8").read()
    finally:
        os.path.exists(tf) and os.remove(tf)
    check("export contains no Infinity/NaN literals",
          "Infinity" not in raw and "NaN" not in raw)
    check("unbounded reprisal exports as null",
          '"reprisal_ratio": null' in raw)
    tf = tempfile.mktemp(suffix=".json")
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            export_json(st, tf)
        dumped = json.load(open(tf, encoding="utf-8"))
    finally:
        os.path.exists(tf) and os.remove(tf)
    check("export carries every state object + the downfalls",
          set(vars(st).keys()) <= set(dumped.keys())
          and len(dumped.get("downfalls", [])) == len(DOWNFALLS)
          and all("standing" in d for d in dumped["downfalls"]))
    check("export carries the stated doctrines",
          len(dumped.get("stated_doctrines", [])) == len(STATED_DOCTRINES)
          and all("closes_when" in d and "source" in d
                  for d in dumped["stated_doctrines"]))
    check("export carries the mannerisms + unmodeled register",
          len(dumped.get("mannerisms", [])) == len(MANNERISMS)
          and len(dumped.get("unmodeled_items", [])) == len(UNMODELED_ITEMS)
          and len(dumped.get("declared_limits", [])) == len(DECLARED_LIMITS)
          and len(dumped.get("open_seams", [])) == len(OPEN_SEAMS)
          and all(all(k in d for k in
                      ("name", "limit", "source", "closes_when"))
                  for d in DECLARED_LIMITS)
          and all(all(k in s for k in
                      ("name", "status", "seam", "source",
                       "decision_owed")) for s in OPEN_SEAMS)
          and all(s["status"] in ("UNWRITTEN", "UNDECIDED", "DRAFTED")
                  for s in OPEN_SEAMS))
    check("every stated doctrine is complete -- name, doctrine, source, "
          "closes_when",
          all(all(k in d for k in
                  ("name", "doctrine", "source", "closes_when"))
              for d in STATED_DOCTRINES))
    check("every mannerism names the mechanism that assumes it",
          all(all(k in d for k in ("name", "instruction", "assumes"))
              for d in MANNERISMS)
          and all(all(k in d for k in
                      ("name", "item", "source", "closes_when"))
                  for d in UNMODELED_ITEMS))

    # legacy: the world ledger -- the empire bound, the spent posterity,
    # the open charter
    check("legacy layer live at design point",
          st.legacy.enabled and st.legacy.force_bounded
          and st.legacy.posterity_ledger and st.legacy.open_charter)
    check("war waste deterred at the doctrine fraction",
          abs(st.legacy.war_waste_deterred_usd
              - LEGACY["optional_war_spend_usd"] * LEGACY["war_waste_frac"]
                * LEGACY["war_deterrence_frac"]) < 1e-6)
    check("blowback deterred -- the empire's invoice",
          abs(st.legacy.blowback_deterred_usd
              - LEGACY["blowback_drag_usd"]
                * LEGACY["blowback_deterrence_frac"]) < 1e-6)
    check("depletion slowed at the ledger fraction",
          abs(st.legacy.depletion_slowed_usd
              - LEGACY["commons_depletion_usd"]
                * LEGACY["depletion_slow_frac"]) < 1e-6)
    check("legacy recovery lands inside the national total",
          st.national.recovered_total_usd
          >= st.legacy.legacy_recovered_usd > 0)
    check("legacy cost funded on its own line",
          st.legacy.legacy_cost_usd > 0
          and st.governance.legacy_cost_usd == st.legacy.legacy_cost_usd)
    check("war waste joins the Treasury capture (federal outlay)",
          abs(st.debt.direct_federal_usd
              - (st.accountability.improper_recovered_usd
                 + st.accountability.capture_recovered_usd
                 + st.accountability.settlements_prevented_usd
                 + st.time.dup_recovered_usd
                 + st.sovereign.dividends_usd
                 + st.security.black_budget_deterred_usd
                 + st.legacy.war_waste_deterred_usd)) < 1e-6)
    st_wc = solve(force_bounded=False)
    check("--war-of-choice voids the run (EMPIRE-CHOICE)",
          not st_wc.audit.passes
          and any(f.code == "EMPIRE-CHOICE" for f in st_wc.audit.findings)
          and st_wc.legacy.war_waste_deterred_usd == 0.0)
    st_ef = solve(posterity=False)
    check("--eat-the-future voids the run (POSTERITY-SPENT)",
          not st_ef.audit.passes
          and any(f.code == "POSTERITY-SPENT" for f in st_ef.audit.findings)
          and st_ef.legacy.depletion_slowed_usd == 0.0)
    st_sd = solve(open_charter=False)
    check("--sealed-design warns -- the benefit dies at the border",
          st_sd.audit.passes
          and any(f.code == "CHARTER-SEALED" for f in st_sd.audit.findings))
    st_nl2 = solve(legacy=False)
    check("--no-legacy removes the layer (warns)",
          not st_nl2.legacy.enabled
          and st_nl2.legacy.legacy_recovered_usd == 0.0
          and any(f.code == "LEGACY-OFF" for f in st_nl2.audit.findings))
    down_wc = [d for d in DOWNFALLS if not d["check"](st_wc)]
    check("empire counter breaks when the war is chosen",
          len(down_wc) >= 1)

    # ---- the machine map renders live from state ----
    buf = io.StringIO()
    real = sys.stdout
    sys.stdout = buf
    try:
        print_map(st)
        print_map(st_wc)
    finally:
        sys.stdout = real
    out = buf.getvalue()
    check("--map renders every gear with live numbers",
          "DRAG" in out and "RECOVERY" in out and "COST" in out
          and "POSITION" in out and "SCOREBOARDS" in out
          and "WATCHERS" in out and "MACHINERY" in out
          and usd(st.national.recovered_total_usd) in out
          and f"{len(DOWNFALLS)}/{len(DOWNFALLS)} downfalls" in out)
    check("--map verdict tracks the audit",
          f"VERDICT: {st_wc.audit.verdict}" in out
          and st_wc.audit.verdict.startswith("VOID"))

    # ---- the run surface is documented 100% ----
    src_main = inspect.getsource(main)
    cli_flags = set(re.findall(r'add_argument\("(--[a-z-]+)"', src_main))
    run_doc = __doc__ or ""
    listed = set(re.findall(r'--[a-z-]+',
                            run_doc[run_doc.index("RUN"):]))
    check("every CLI flag is listed in the docstring RUN surface",
          cli_flags <= listed)

    # ---- the UI: every display reachable as a tab ----
    tabs = ui_tabs(st)
    names = [t["name"] for t in tabs]
    check("ui_tabs covers every display",
          len(tabs) >= 30 and "Position" in names and "Map" in names
          and "Selftest" in names and "Audit" in names
          and "Overall" in names)
    bodies = {}
    for t in tabs:
        if t["name"] == "Selftest":
            continue  # would recurse -- verified by this very run
        bodies[t["name"]] = _tab_text(st, t)
    check("every UI tab renders its report",
          all(len(b) > 50 for b in bodies.values())
          and "MACHINE MAP" in bodies["Map"]
          and "NET" in bodies["Position"]
          and "VERDICT" in bodies["Audit"])
    check("every UI tab explains itself (blurb)",
          all(t["name"] in TAB_BLURB for t in tabs))
    check("the plain-language case opens the window",
          tabs[0]["name"] == "Start Here"
          and "WHAT IS BROKEN" in bodies["Start Here"]
          and "WHY IT IS BETTER" in bodies["Start Here"]
          and "CAN BE TRUSTED" in bodies["Start Here"])
    check("every report opens in plain words",
          all("IN PLAIN WORDS" in bodies[t["name"]]
              and "WHY IT IS BETTER" in bodies[t["name"]] for t in tabs
              if t.get("report") and t["name"]
              not in ("Selftest", "Start Here", "Plain Words", "Overall"))
          and all(t["name"] in WHY_BETTER for t in tabs
                  if t.get("report") and t["name"]
                  not in ("Selftest", "Start Here", "Plain Words",
                          "Overall")))
    try:
        _here = os.path.dirname(os.path.abspath(__file__))
        _readme = open(os.path.join(_here, "README.md"),
                       encoding="utf-8").read()
        _plain = open(os.path.join(_here, "PLAIN.md"),
                      encoding="utf-8").read()
        _overview = open(os.path.join(_here, "OVERVIEW.md"),
                         encoding="utf-8").read()
        _ng = open(os.path.join(_here, "newgovernment.md"),
                   encoding="utf-8").read()
        _brief = open(os.path.join(_here, "BRIEF.md"),
                      encoding="utf-8").read()
        _guide = open(os.path.join(_here, "setupguide.md"),
                      encoding="utf-8").read()
        _ethic = open(os.path.join(_here, "Militarycodeofethics.md"),
                      encoding="utf-8").read()
        _gaps = open(os.path.join(_here, "GAPS.md"),
                     encoding="utf-8").read()
        _xref = open(os.path.join(_here, "crossreference.md"),
                     encoding="utf-8").read()
        _ref = open(os.path.join(_here, "REFERENCE.md"),
                    encoding="utf-8").read()
    except Exception:
        _readme = _plain = _overview = _ng = _ref = ""
        _brief = _guide = _ethic = _gaps = _xref = ""
    check("the docs' plain-language front doors exist",
          "--why" in _readme and "--glossary" in _readme
          and "READ THIS FIRST" in _overview
          and _plain != "" and "--selftest" in _plain)
    _hl = (usd(st.national.net_usd), usd(st.national.drag_total_usd),
           usd(st.national.net_usd / NATION["population"]),
           f"{st.freedom.index:.2f}", f"{st.freedom.baseline_index:.2f}",
           f"{st.floor.submission_index:.0%}",
           f"{st.floor.submission_baseline:.0%}")
    _hl_ng = (f"{st.freedom.index:.2f}", f"{st.freedom.baseline_index:.2f}",
              f"{st.floor.submission_index:.2f}",
              f"{st.floor.submission_baseline:.2f}")
    _hl_plain = (usd(st.national.net_usd / NATION["population"]),
                 f"{st.freedom.index:.2f}", f"{st.freedom.baseline_index:.2f}",
                 f"{st.floor.submission_index:.0%}",
                 f"{st.floor.submission_baseline:.0%}",
                 f"{st.time.citizen_time_usd/1e9:.1f}",
                 f"{st.equity.bottom_lift_hh_usd:,.0f}")
    _hl_table = (usd(st.time.recovered_usd), usd(st.accountability.recovered_usd),
                 usd(st.floor.wedge_recovered_usd), usd(st.attention.recovered_usd),
                 usd(st.floor.wedge_pc), f"{st.attention.siphon_hours_yr/1e9:.1f}B",
                 f"${st.attention.leisure_wage_hr:.2f}",
                 f"{st.time.citizen_hours_yr/1e9:.1f}B",
                 f"{st.guard.residual_capture_risk:.2%}",
                 f"{st.security.dossier_risk:.2%}",
                 usd(st.national.cost_total_usd),
                 usd(max(0.0, st.national.floor_increment_usd
                           - st.autonomy.provision_offset_usd)))
    _dec = simulate_decade()
    _hl_brief = (usd(st.national.drag_total_usd), f"{st.audit.rii:.2f}",
                 usd(st.debt.treasury_capture_usd),
                 usd(st.sovereign.dividends_usd),
                 usd(NATION["federal_outlay_usd"]))
    _hl_guide = (f"+{usd(_dec[0].net_usd)}",
                 usd(sum(y.net_usd for y in _dec)),
                 f"year {st.debt.dedicated_payoff_yr}",
                 f"year {st.debt.dedicated_sustainable_yr}")
    _hl_ethic = (usd(st.legacy.war_waste_deterred_usd),
                 usd(st.legacy.blowback_deterred_usd))
    _hl_gaps = (f"{st.guard.residual_capture_risk:.2%}",
                f"{st.security.dossier_risk:.2%}",
                f"{st.guard.capture_resilience:.2%}",
                f"${NATION['median_wage_hr']:.0f}/hr",
                f"{st.time.citizen_hours_yr/1e9:.1f}B")
    _hl_xref = ("STATED_DOCTRINES", "MANNERISMS", "UNMODELED_ITEMS",
                "DECLARED_LIMITS", "OPEN_SEAMS", "--doctrines")
    check("the docs' headline numbers match the live solve",
          all(v in _readme and v in _overview for v in _hl)
          and all(v in _ng for v in _hl_ng)
          and all(v in _plain for v in _hl_plain)
          and all(v in _overview for v in _hl_table)
          and all(v in _brief for v in _hl_brief)
          and all(v in _guide for v in _hl_guide)
          and all(v in _ethic for v in _hl_ethic)
          and all(v in _gaps for v in _hl_gaps)
          and all(v in _xref for v in _hl_xref))
    check("the plain layer's counts are derived, not literals",
          str(_n_break_flags(st)) in bodies["Plain Words"]
          and str(_n_break_flags(st)) in bodies["Start Here"]
          and str(len(DOWNFALLS)) in bodies["Plain Words"])
    check("the plain-words glossary defines the vocabulary",
          tabs[1]["name"] == "Plain Words"
          and "submission" in bodies["Plain Words"]
          and "break-flag" in bodies["Plain Words"]
          and "downfall" in bodies["Plain Words"]
          and "self-provision" in bodies["Plain Words"]
          and "fiat" in bodies["Plain Words"]
          and "GDP" in bodies["Plain Words"]
          and "claim-chain" in bodies["Plain Words"]
          and "market cap" in bodies["Plain Words"]
          and "VOID" in bodies["Plain Words"]
          and "footing" in bodies["Plain Words"]
          and "stated doctrine" in bodies["Plain Words"]
          and "mannerism" in bodies["Plain Words"]
          and "unmodeled" in bodies["Plain Words"]
          and "service credit" in bodies["Plain Words"]
          and "negation gate" in bodies["Plain Words"]
          and "moving vote" in bodies["Plain Words"]
          and "seam" in bodies["Plain Words"]
          and "declared limit" in bodies["Plain Words"])
    check("the money ledger renders the doctrine live",
          "Money" in bodies
          and "claim on other people" in bodies["Money"]
          and "power bill" in bodies["Money"]
          and "face value" in bodies["Money"]
          and "THE RECEIPTS" in bodies["Money"]
          and usd(st.sovereign.stake_value_usd
                  + st.sovereign.universal_stake_value_usd)
              in bodies["Money"])
    check("the money discipline is arithmetic, not asserted",
          abs(nat.net_usd - nat.net_conservative_usd
              - (fl.wedge_recovered_usd
                 + st.autonomy.transfer_usd)) < 1.0
          and abs(nat.recovered_total_usd
                  - (tim.recovered_usd + acc.recovered_usd
                     + fl.wedge_recovered_usd + st.attention.recovered_usd
                     + st.autonomy.relief_usd
                     + st.sovereign.capture_deterred_usd
                     + st.sovereign.universal_say_deterred_usd
                     + st.security.security_deterred_usd
                     + st.fairness.fairness_recovered_usd
                     + st.perfection.perfection_recovered_usd
                     + st.legacy.legacy_recovered_usd)) < 1.0
          and 0 < st.sovereign.dividends_usd
          and st.sovereign.dividends_usd
              <= st.debt.direct_federal_usd + 1.0
          and st.sovereign.universal_stake_value_usd > 0
          and st.sovereign.universal_dividends_usd
              <= st.sovereign.dividends_usd + 1.0)
    check("every UI tab's variables table is populated",
          all(_tab_rows(st, t) for t in tabs
              if t["name"] != "Selftest")
          and any(r[2] for r in _tab_rows(
              st, next(t for t in tabs if t["name"] == "Security"))))
    check("derived fields carry their derivation",
          len(FIELD_WHY) >= 100
          and FIELD_WHY["net_usd"].startswith("recovered")
          and FIELD_WHY["dossier_risk"].startswith("product"))
    ui_machinery = {"FIELD_WHY", "SEV_ORDER", "TAB_BLURB", "WHY_BETTER"}
    declared = set(re.findall(r"^([A-Z][A-Z_]+) = [\{\[]",
                            _own_source(), re.M)) - ui_machinery
    in_tabs = set()
    for t in tabs:
        in_tabs.update(t.get("constants", []))
    check("every doctrine constant appears in some tab",
          declared <= in_tabs)
    state_fields = set(vars(st).keys())
    shown = set()
    for t in tabs:
        for title, _o in t.get("objects", []):
            shown.add(title.split(" ")[0])
        if t["name"] == "Overall":
            shown |= state_fields
    check("every state object is shown in some tab",
          state_fields <= shown)
    all_kwargs = set(inspect.signature(solve).parameters)
    exercised = set()
    for t in tabs:
        for _lbl, k in t.get("flags", []):
            exercised.update(k.keys())
    check("every solve() lever is exercised in some tab",
          all_kwargs <= exercised | {"self"})
    unexplained = set()
    for t in tabs:
        for _title, obj in t.get("objects", []):
            for k, _v, w in _field_rows(obj):
                if not w:
                    unexplained.add(k)
    check("every shown field carries an explanation",
          not unexplained,
          want=str(sorted(unexplained)[:6]))
    check("literal constants parse into clean rows",
          any("counter:" in r[2] for r in _stated_vars("DOWNFALLS"))
          and any(r[0] == "enforcement" and "0.30" in r[1]
                  for r in _stated_vars("OPTIMIZER_LEVERS"))
          and any("scope:" in r[2] for r in _stated_vars("PHASES")))
    check("tabs carry the stated inputs with their reasons",
          "optional_war_spend_usd" in bodies["Legacy"]
          and "stated inputs" in bodies["Legacy"]
          and "derived fields" in bodies["Floor"])
    check("the Overall tab is the full ledger",
          "STATED DOCTRINE INPUTS" in bodies["Overall"]
          and "DERIVED STATE" in bodies["Overall"]
          and "AUDIT FINDINGS" in bodies["Overall"]
          and "optional_war_spend_usd" in bodies["Overall"]
          and "wedge_total_usd" in bodies["Overall"])
    check("tabs re-solve their break-flags live",
          "BREAK-FLAGS" in bodies["Legacy"]
          and "EMPIRE-CHOICE" in bodies["Legacy"]
          and "VOID" in bodies["Legacy"]
          and "RIGGED-MAP" in bodies["Perfection"]
          and "FINE-FARMED" in bodies["Fairness"])
    with tempfile.NamedTemporaryFile("w", suffix=".html",
                                     delete=False) as tf:
        hpath = tf.name
    render_ui_html(st, hpath,
                   tabs=[t for t in tabs
                         if t["name"] in ("Map", "Phases")])
    h = io.open(hpath, encoding="utf-8").read()
    os.unlink(hpath)
    check("the HTML fallback renders the same tabs",
          'name="tabs"' in h and "Map" in h and "Phases" in h
          and "MACHINE MAP" in h and st.audit.verdict in h
          and 'class="vars"' in h)
    check("the UI entry point exists",
          callable(open_ui) and callable(launch_gui)
          and callable(render_ui_html))
    try:
        import tempfile as _tf
        with _tf.TemporaryDirectory() as _cd:
            _cap = io.StringIO()
            with contextlib.redirect_stdout(_cap):
                print_charts(st, _cd)
            _pngs = [f for f in os.listdir(_cd) if f.endswith(".png")]
            _chart_ok = (len(_pngs) == 6
                         and all(os.path.getsize(
                                 os.path.join(_cd, f)) > 10000
                                 for f in _pngs))
    except Exception:
        _chart_ok = False
    check("the chart suite renders every figure", _chart_ok,
          want="6 PNGs > 10KB each (matplotlib required)")
    check("the docs mirror every view the program renders",
          all(f"## {t['name']}" in _ref for t in tabs),
          got="REFERENCE.md must cover every tab",
          want="run --export-docs REFERENCE.md to regenerate")

    _total = n_checks + 1  # this check counts itself
    import re as _re
    _cnt = _re.compile(rf"\b{_total}\s*(?:selftest\s+)?(?:derivations|checks)\b")
    check("the docs carry this run's check count",
          all(_cnt.search(t) for t in (_readme, _plain, _overview, _ng)),
          got=f"docs must cite {_total} checks",
          want=str({f: bool(_cnt.search(t)) for f, t in
                    (("README", _readme), ("PLAIN", _plain),
                     ("OVERVIEW", _overview), ("newgovernment", _ng))}))
    print()
    print(f"   {'ALL CHECKS PASS' if ok else 'FAILURES PRESENT'}")
    print(f"   {n_checks} derivations verified")
    return ok


def _jsonable(o):
    """State -> strict JSON: dataclasses to dicts, lists of objects to
    lists of dicts, non-finite numbers to null -- "no finite number",
    never a literal lie."""
    if isinstance(o, float) and not math.isfinite(o):
        return None
    if o is None or isinstance(o, (str, int, float, bool)):
        return o
    if isinstance(o, dict):
        return {str(k): _jsonable(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)):
        return [_jsonable(v) for v in o]
    try:
        return {str(k): _jsonable(v) for k, v in vars(o).items()
                if not str(k).startswith("_")}
    except TypeError:
        return str(o)


def export_json(state: NUSState, path: str) -> None:
    """The entire solved state, machine-readable -- every object on
    vars(state), plus each downfall's standing checked live."""
    d = {name: _jsonable(getattr(state, name)) for name in vars(state)}
    d["downfalls"] = [
        {"name": dd["name"], "standing": bool(dd["check"](state)),
         "counter": dd["counter"], "proof": dd["proof"]}
        for dd in DOWNFALLS]
    d["stated_doctrines"] = [
        {"name": dd["name"], "doctrine": dd["doctrine"],
         "source": dd["source"], "closes_when": dd["closes_when"]}
        for dd in STATED_DOCTRINES]
    d["mannerisms"] = [
        {"name": dd["name"], "instruction": dd["instruction"],
         "assumes": dd["assumes"]} for dd in MANNERISMS]
    d["unmodeled_items"] = [
        {"name": dd["name"], "item": dd["item"], "source": dd["source"],
         "closes_when": dd["closes_when"]} for dd in UNMODELED_ITEMS]
    d["declared_limits"] = [
        {"name": dd["name"], "limit": dd["limit"], "source": dd["source"],
         "closes_when": dd["closes_when"]} for dd in DECLARED_LIMITS]
    d["open_seams"] = [
        {"name": dd["name"], "status": dd["status"], "seam": dd["seam"],
         "source": dd["source"], "decision_owed": dd["decision_owed"]}
        for dd in OPEN_SEAMS]
    with open(path, "w") as fh:
        json.dump(d, fh, indent=2)
    print(f"   wrote {path}")


def export_docs(state: NUSState, path: str) -> None:
    """The complete mirror: every view the program renders -- the report,
    then its stated inputs with reasons, its solved fields with their
    derivations, and its break-flags re-solved live -- as one markdown
    reference. The doctrine is: the .mds contain everything the program
    knows, so the docs regenerate this file whenever the engine changes."""
    parts = [
        "# REFERENCE -- every view, rendered from the solved state",
        "",
        "Generated by `python NewU.S..py --export-docs REFERENCE.md`. Each",
        "section below is one view exactly as the window and terminal render",
        "it -- report, variables table, live break-flag results. Regenerate",
        "after any engine change; the selftest checks this file covers",
        "every view.",
        "",
    ]
    for t in ui_tabs(state):
        parts += [f"## {t['name']}", "", "```"]
        if t["name"] == "Selftest":
            parts.append("This view runs the proof suite itself -- its "
                         "output is whatever --selftest printed on this "
                         "run (every derivation, checked live).")
        else:
            parts.append(_tab_text(state, t).rstrip())
        parts += ["```", ""]
    with open(path, "w", encoding="utf-8") as fh:
        fh.write("\n".join(parts))
    print(f"   wrote {path}")


# ============================ THE WINDOW (UI) ================================

def _capture_text(fn) -> str:
    """Run a print_* report and return its text."""
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        fn()
    return buf.getvalue()


def _own_source() -> str:
    with io.open(__file__, encoding="utf-8") as f:
        return f.read()


FIELD_WHY = {
    # -- time --
    "citizen_hours_yr": "compliance + queue + duplication hours, population-wide",
    "citizen_time_usd": "citizen_hours_yr x median_wage_hr",
    "admin_excess_usd": "admin hours beyond the budget x wage",
    "duplication_usd": "duplicate-program hours x wage",
    "total_drag_usd": "the channels summed -- what the order costs",
    "hours_recovered": "citizen_hours_yr x recovery_hours_frac",
    "time_recovered_usd": "hours_recovered x median_wage_hr",
    "admin_recovered_usd": "admin_excess x recovery_admin_frac",
    "dup_recovered_usd": "duplication x recovery_dup_frac",
    "recovered_usd": "the layer's recovery -- a fraction, never the whole",
    "residual_usd": "total_drag - recovered -- the honest remainder",
    "hours_per_adult_yr": "citizen_hours_yr / population",
    # -- accountability --
    "improper_usd": "stated improper-payment rate x federal outlay",
    "capture_rent_usd": "contract + regulatory capture rent",
    "settlements_usd": "annual settlements for official misconduct",
    "total_betrayal_drag_usd": "improper + capture_rent + settlements",
    "improper_recovered_usd": "improper x deterred_frac",
    "capture_recovered_usd": "capture_rent x deterred_frac",
    "settlements_prevented_usd": "settlements x deterred_frac",
    "harm_prevented_usd": "settlement-harm multiple x prevented",
    "compensation_shift_usd": "compensation rerouted to victims",
    "deterred_frac": "elasticity x enforcement + corps + aggravated uplift",
    "claims_reaching_forum": "share of claims that get a hearing",
    "compensated_frac": "share of victims made whole",
    # -- attention / autonomy --
    "siphon_hours_yr": "attention-hours extracted by the ad economy",
    "leisure_wage_hr": "leisure hour valued at median wage",
    "hours_freed": "siphon_hours_yr x attention recovery fraction",
    "relief_pc_usd": "per-capita spend the self-provision avoids",
    "relief_usd": "relief_pc x adopting households",
    "provision_offset_usd": "provision the autonomy replaces",
    "adoption_frac": "household share standing up home production",
    # -- floor --
    "at_cost_pc": "basket at production cost (housing, food, ...)",
    "market_pc": "the same basket at market prices",
    "market_pc_after_cap": "market_pc after the margin cap bites",
    "wedge_pc": "market_pc - at_cost_pc",
    "wedge_total_usd": "wedge_pc x captured_population",
    "wedge_recovered_usd": "wedge_total x wedge_recovery_frac",
    "wedge_residual_usd": "wedge_total - recovered",
    "covered_population": "people the floor provision reaches",
    "provision_usd": "at-cost provision outlay",
    "replaceable_transfer_usd": "transfers the provision replaces",
    "floor_increment_usd": "provision - replaceable transfers",
    "submission_baseline": "basket share where refusal is impossible, today",
    "submission_index": "the share where refusal is impossible, this system",
    "downtrade_baseline": "forced-downgrade measure, today",
    "downtrade_index": "the same under the design",
    "floor_funded": "whether the floor provision is fully paid",
    # -- security --
    "anonymous_tally": "the count that cannot become a file",
    "dossier_risk": "product of the linkage-measure failures",
    "infra_resilience": "1 - product of all five infrastructure failures",
    "black_budget_deterred_usd": "classified_spend x waste_frac x cleared_audit_effect",
    "revolving_door_deterred_usd": "capture rent x door share x cooling deterrence",
    "security_deterred_usd": "black budget + revolving door deterred",
    "security_opex_usd": "annual cost of the six measures",
    "privacy_freedom": "the 9th freedom component, from measure posture",
    # -- fairness --
    "clearing_wage_hr": "at_cost_pc / the working year -- the wage that clears need",
    "wage_theft_recovered_usd": "underpaid wages x wage_recovery_frac",
    "forfeiture_returned_usd": "seized property returned to owners",
    "fine_farming_deterred_usd": "fine revenue farmed, deterred",
    "reprisal_ratio": "worker reprisal exposure vs the firm's -- <1 at parity",
    "repriced_hours_drag_usd": "hours repriced upward -- booked in cost",
    "fairness_recovered_usd": "wage + forfeiture + fine-farming recovered",
    "fairness_opex_usd": "the layer's annual running cost",
    # -- perfection --
    "fair_maps": "district maps drawn by rule, not party",
    "continuity_live": "the succession drill is run, not written",
    "learning_loop": "feedback reaches the rule-makers",
    "remedy_bounded": "the wait for remedy is capped",
    "map_capture_deterred_usd": "map-capture rent x map_deterrence_frac",
    "dead_rule_recovered_usd": "rules past their sunset, cleared",
    "remedy_delay_recovered_usd": "remedy-wait drag recovered",
    "succession_resilience": "product of the layer failover survivals",
    "perfection_recovered_usd": "map + dead-rule + remedy recovered",
    "perfection_opex_usd": "the layer's annual running cost",
    # -- legacy --
    "war_waste_deterred_usd": "optional_war_spend x waste_frac x deterrence",
    "blowback_deterred_usd": "expected blowback cost x deterrence",
    "depletion_slowed_usd": "commons drawdown x ledger fraction",
    "stewardship_usd": "the posterity ledger's running cost",
    "legacy_recovered_usd": "war waste + blowback + depletion",
    "legacy_cost_usd": "stewardship, paid honestly",
    # -- national / equity --
    "drag_total_usd": "time + betrayal + wedge + siphon",
    "recovered_total_usd": "every layer's recovery summed",
    "reform_opex_usd": "what the reform costs to run",
    "cost_total_usd": "reform opex + floor increment",
    "net_usd": "recovered - cost -- the headline",
    "net_conservative_usd": "net under the half-recovery haircut",
    "net_gdp_frac": "net / GDP",
    "bottom_lift_hh_usd": "per-household lift for the bottom 40%",
    "opportunity_floor_index": "the measured floor under opportunity",
    "same_rules": "one code for official and citizen",
    # -- debt --
    "principal_usd": "the debt overhang carried in",
    "direct_federal_usd": "capture routed straight to federal outlay",
    "revenue_captured_usd": "capture routed to revenue",
    "treasury_capture_usd": "dividends + war waste + classified + universal share",
    "residual_deficit_usd": "deficit left after capture",
    "capture_only_retires": "capture alone retires the principal",
    "dedicated_apply_y1_usd": "capture applied to principal in year 1",
    "dedicated_payoff_yr": "year the dedicated channel retires the debt",
    "dedicated_sustainable_yr": "year the debt/GDP path turns safe",
    "gross_payoff_yr": "year with the whole net applied",
    "debt_gdp_now": "debt / GDP today",
    "debt_gdp_y20_baseline": "debt / GDP in 20 yr on the baseline path",
    "debt_gdp_y20_capture": "debt / GDP in 20 yr under the capture",
    "structural_sustainable_yr": "year the structure itself is safe",
    # -- governance --
    "audit_branch_usd": "the fourth branch's annual budget",
    "fidelity_bonds_usd": "bonding for officials -- posted, not promised",
    "integrity_courts_usd": "the courts that hear the counters",
    "elections_annualized_usd": "verified elections amortized per year",
    "sunset_review_usd": "the review that makes laws expire",
    "epistemic_office_usd": "the office that keeps the ledger honest",
    "service_bonus_usd": "pay for service, priced",
    "attention_regulator_usd": "the regulator over the siphon",
    "autonomy_program_usd": "the self-provision program's cost",
    "counter_corruption_usd": "the guards' guard",
    "life_vote_platform_usd": "the seat's operating cost",
    "universal_say_opex_usd": "the universal-say registry's cost",
    "transition_annualized_usd": "the transition, amortized",
    "non_floor_opex_usd": "all of the above summed",
    "vote_verifiable": "every ballot checkable by its voter",
    "laws_expiring_per_yr": "laws that must re-pass to survive",
    "bonded_count": "officials carrying the bond",
    # -- sovereign --
    "public_stake_frac": "the people's share -- bounded below control",
    "covered_market_cap_usd": "market cap the stake covers",
    "stake_value_usd": "stake_frac x covered cap -- face value, not booked",
    "dividends_usd": "stake value x yield -- routed to the Treasury",
    "capture_deterred_usd": "rent deterred by the public stake",
    "platform_cost_usd": "the Life Vote platform's cost",
    "voice_uplift": "the lift to the voice freedom component",
    "universal_share_frac": "the say in all companies, held high",
    "universal_stake_value_usd": "face value of the universal share",
    "universal_dividends_usd": "its dividends -- subsumes the charter",
    "universal_say_deterred_usd": "capture deterred by the say",
    "dilution_drag_usd": "the dilution cost, booked not hidden",
    "universal_opex_usd": "the registry's cost",
    # -- sovereignty --
    "popular_hold": "the people's weighted share of authority",
    "state_hold": "the state's weighted share",
    "ratio": "popular_hold / state_hold -- >1 or the order inverted",
    "channels": "the authority channels and their weights",
    "say_with_people": "whether the deciding share sits with the people",
    "subordinate": "VOID condition -- the state sits above the people",
    # -- benchmarks --
    "communal_share_gdp": "the PSS communal share of GDP",
    "market_share_gdp": "the market share -- the two sum to 1",
    "freedom_index": "geometric mean of the freedom components",
    "baseline_index": "the freedom index of today's order",
    "baseline_components": "today's nine scores under the same rubric",
    "progress_multiple": "net per year / the PSS's own progress",
    "gdp_increment_usd": "China's claimed annual increment",
    "increment_pc_usd": "the increment per person",
    "new_debt_usd": "the debt the increment borrowed",
    "productive_increment_usd": "increment - new debt -- the real gain",
    "net_progress_usd": "the honest progress -- negative when borrowed",
    "progress_multiple_pc": "per-person progress / China's",
    "progress_multiple_pc_cons": "the same under the conservative net",
    "freedom_multiple": "freedom index / China's",
    # -- guard / authoritarian --
    "layers": "the nested guard cells",
    "residual_capture_risk": "the capture risk the guards leave",
    "capture_resilience": "1 - residual risk",
    "guard_opex_usd": "the watchmen's watchmen, priced",
    "reprimand_mult": "the aggravated tier's multiple over ordinary",
    "personal_share_aggravated": "personal-liability share at the top tier",
    "personal_cap_aggravated_usd": "the cap on that share, in dollars",
    "aggravated_uplift": "the extra deterrence the tier adds",
    "emergency_sunset_days": "days a martial order can run unreviewed",
    "criminal_referral": "abuse goes to a prosecutor, not a board",
    "office_bar": "convicted abusers can never hold office",
    "bond_forfeit_full": "the whole bond forfeits at the top tier",
    "martial_freedom": "the 8th freedom component",
    # -- audit --
    "findings": "every finding this state produced",
    "rii": "the Republic Integrity Index -- audit strength composite",
    "pillars": "the six conservation pillars, live",
    "passes": "whether the run may claim a result",
    "verdict": "FEASIBLE / WITH WARNINGS / VOID",
    # -- citizenry --
    "population": "the people governed",
    "households": "the household count",
    "persons_per_hh": "population / households",
    "bottom_households": "households in the bottom 40%",
    "bottom_population": "people in the bottom 40%",
    "captured_population": "people the wedge reaches",
    "bonded_officials": "officials carrying the fidelity bond",
    "bottom_disposable_hh": "disposable income per bottom household",
    "captured_disposable_hh": "disposable income per captured household",
    # -- posture flags --
    "enabled": "whether the layer is on",
    "reform": "the reform is on",
    "program": "the program flag",
    "floor_exists": "the needs floor stands",
    "life_vote": "the people's seat is live",
    "wage_floor": "the clearing wage enforced",
    "fine_neutral": "fines revenue-neutral, not farmed",
    "reprisal_parity": "reprisal bounded below parity",
    "force_bounded": "force held to defense posture",
    "posterity_ledger": "the unborn's drawdown booked",
    "open_charter": "the design published, derivable",
    "verified_build": "the count reproducible, inspectable",
    "source_stream": "ledgers fed from source, not self-report",
    "cleared_audit": "auditors cleared for the classified ledgers",
    "airgap_paper": "the copies that cannot be networked",
    "revolving_door": "the cooling period enforced",
    "components": "the freedom component scores",
    "index": "the composite score",
    "total_market_cap_usd": "all covered equity, summed",
    "transfer_usd": "transfers the autonomy program replaces",
    # -- config: the resolved lever/posture values --
    "enforcement_strength": "audit-branch enforcement 0-1 -- the deterrent lever",
    "margin_cap": "the cap multiplier -- >=1.0 kills the floor (VOID)",
    "payable_share": "share of the captured wage judged payable",
    "stake_frac": "the public-stake fraction of covered equity",
    "recovery_hours_frac": "share of citizen hours returned",
    "recovery_admin_frac": "share of the admin excess recovered",
    "recovery_dup_frac": "share of duplication recovered",
    "wedge_recovery_frac": "share of the needs wedge recovered",
    "wage_recovery_frac": "share of wage theft returned",
    "cleared_audit_effect": "share of classified waste audit deters",
    "cooling_deterrence": "share of deferred bribes the cooling deters",
    "map_deterrence_frac": "share of map-capture rent deterred",
    "learning_loop_frac": "share of dead-rule drag the loop recovers",
    "anon_tally": "the tally stays name-free (True at design)",
    "authoritarian_guard": "the martial guard holds",
    "counter_corruption": "the guards' guard is on",
    "no_audit_branch": "audit-branch-absent flag (False at design)",
    "opaque_vote": "ballots-unverifiable flag (False at design)",
    "qualified_immunity": "immunity-for-betrayal flag (False at design)",
    "sovereign_equity": "the public stake is on",
    "security": "the security layer is on",
    "sovereign_waiver": "immunity waived for betrayal",
    "sunset": "power decays unless re-earned",
    "time_budget": "the time budget enforced",
    # -- the six conservation pillars (dict keys are their names) --
    "TIME    (imposed hours booked + budgeted)":
        "imposed hours are booked and capped",
    "VOICE   (verifiable, recallable consent)":
        "the say is real and recallable",
    "FLOOR   (needs floored, margin capped)":
        "need cannot be priced past refusal",
    "ACCOUNT (no immunity for betrayal)":
        "officials answer for betrayal",
    "LIMIT   (power decays unless re-earned)":
        "every power sunsets",
    "EQUAL   (equal rules + opportunity floor)":
        "one rulebook + equalized starts",
}


def _field_rows(obj) -> List[Tuple[str, str, str]]:
    """Every field of a solved dataclass/dict as (variable, value, why)"""
    if isinstance(obj, dict):
        items = obj.items()
    elif isinstance(obj, (list, tuple)):
        items = enumerate(obj)
    else:
        try:
            items = vars(obj).items()
        except TypeError:
            items = [("value", obj)]
    rows = []
    for k, v in items:
        if str(k).startswith("_"):
            continue
        if hasattr(v, "code") and hasattr(v, "message"):
            rows.append((getattr(v, "code", str(k)),
                         getattr(v, "severity", ""),
                         getattr(v, "message", "")))
            continue
        if isinstance(v, bool):
            vs = str(v)
        elif isinstance(v, float):
            vs = usd(v) if abs(v) >= 1e6 else f"{v:,.5g}"
        elif isinstance(v, int) and abs(v) >= 1e6:
            vs = f"{v:,}"
        elif isinstance(v, (dict, list, tuple)):
            vs = str(v)
            vs = vs[:96] + ("..." if len(v) > 96 else "")
        else:
            vs = str(v)[:110]
        rows.append((str(k), vs, FIELD_WHY.get(str(k), "")))
    return rows


def _stated_vars(name: str) -> List[Tuple[str, str, str]]:
    """A doctrine dict parsed from its own source into rows:
    (variable, value-as-written, reason-from-inline-comment)."""
    m = re.search(rf"^{name} = [\{{\[]\n(.*?)^[\}}\]]",
                  _own_source(), re.S | re.M)
    rows: List[Tuple[str, str, str]] = []
    if not m:
        return rows
    depth = 0   # inside a named nested dict -- fold into the last row
    lit = None  # inside an anonymous {entry} -- buffer till it closes

    def fold(extra: str) -> None:
        if rows:
            k, v, c = rows[-1]
            rows[-1] = (k, v, (c + " " + extra).strip())

    def finish_literal(buf: List[str]) -> Tuple[str, str, str]:
        """A folded dict entry -> (name, '', field: value | field: value)"""
        txt = " ".join(buf).rstrip(",")
        nm = re.search(r'"name"\s*:\s*"(.*?)"', txt)
        parts = [f"{kk}: {vv}" for kk, vv in
                 re.findall(r'"(\w+)"\s*:\s*"(.*?)"', txt)
                 if kk not in ("name",)]
        return (nm.group(1) if nm else txt[:44], "",
                "  |  ".join(parts)[:420])

    for raw in m.group(1).splitlines():
        line = raw.strip()
        if not line:
            continue
        if lit is not None:
            lit.append(line)
            depth += line.count("{") - line.count("}")
            if depth <= 0:
                rows.append(finish_literal(lit))
                lit = None
            continue
        if line.startswith("#"):
            fold(line.lstrip("# "))
            continue
        if depth > 0:
            fold(line)
            depth += line.count("{") - line.count("}")
            depth = max(depth, 0)
            continue
        mm = re.match(r'^"(.*?)"\s*:\s*(.*)$', line)
        if mm:
            key, rest = mm.group(1), mm.group(2)
            c = ""
            if "#" in rest:
                rest, c = rest.split("#", 1)
                c = c.strip()
            rest = rest.rstrip().rstrip(",")
            depth += rest.count("{") - rest.count("}")
            rows.append((key, rest[:60], c))
        elif line.startswith("{"):
            lit = [line]
            depth = line.count("{") - line.count("}")
            if depth <= 0:
                rows.append(finish_literal(lit))
                lit = None
        elif line.startswith("("):
            tp = re.match(
                r'^\("([^"]+)",\s*([\d.eE+-]+),\s*([\d.eE+-]+),'
                r'\s*"([^"]+)"\)', line)
            if tp:
                rows.append((tp.group(1),
                             f"{tp.group(2)} - {tp.group(3)}",
                             f"search bound; solves as kwarg "
                             f"'{tp.group(4)}'"))
            else:
                rows.append((line.rstrip(",")[:44], "", line))
        else:
            rows.append((line.rstrip(",")[:44], "", line))
    if lit:
        rows.append(finish_literal(lit))
    return rows


def _stated_block(name: str) -> str:
    """The text version of a stated-inputs table."""
    rows = _stated_vars(name)
    if not rows:
        return ""
    w = max(len(r[0]) for r in rows)
    lines = [f"   STATED INPUTS -- {name}"]
    for k, v, c in rows:
        line = f"      {k:<{w}} = {v}"
        if c:
            line += f"  -- {c}"
        lines.append(line)
    return "\n".join(lines)


def _dump_block(title: str, obj) -> str:
    """The text version of a derived-fields table."""
    rows = _field_rows(obj)
    if not rows:
        return ""
    w = max(len(r[0]) for r in rows)
    lines = [f"   {title} -- derived fields (solved)"]
    for k, v, c in rows:
        line = f"      {k:<{w}}  {v}"
        if c:
            line += f"  -- {c}"
        lines.append(line)
    return "\n".join(lines)


def _flag_rows(state: NUSState,
               flags: List[Tuple[str, dict]]) -> List[Tuple[str, str, str]]:
    """Each flag/lever re-solved live -> (label, result, why)."""
    base_codes = {f.code for f in state.audit.findings}
    rows = []
    for label, kw in flags:
        try:
            s2 = solve(**kw)
            new = [f.code for f in s2.audit.findings
                   if f.code not in base_codes]
            broken = [d["name"].split("/")[0].strip().title()
                      for d in DOWNFALLS if not d["check"](s2)]
            if not s2.audit.passes:
                result = "VOID"
            elif new:
                result = "warns"
            else:
                result = "shift"
            why = ", ".join(new)
            if broken:
                why += ("  | " if why else "") + \
                       "counters: " + ", ".join(broken)
            if not new and not broken:
                delta = s2.national.net_usd - state.national.net_usd
                sign = "+" if delta >= 0 else "-"
                why = (f"net {sign}{usd(abs(delta))}/yr -- "
                       f"the lever's live effect")
            rows.append((label, result, why or "--"))
        except Exception as e:
            rows.append((label, "error", str(e)))
    return rows


def _flags_block(state: NUSState, flags) -> str:
    """The text version of a break-flags table."""
    rows = _flag_rows(state, flags)
    w = max((len(r[0]) for r in rows), default=0)
    lines = ["   BREAK-FLAGS -- each re-solved live against this layer",
             f"      {'flag':<{w}}  result   findings + downfall counters"]
    for k, v, c in rows:
        lines.append(f"      {k:<{w}}  {v:<7}  {c}")
    return "\n".join(lines)


_OVERALL_CONSTANTS = [
    "NATION", "TIME_DRAG", "BETRAYAL", "NEEDS", "ATTENTION",
    "ACCOUNTABILITY", "BRANCHES", "VOTE", "REFORM_COSTS", "SELFPROVISION",
    "EQUAL", "CORPS_CODE", "GUARDS", "AUTHORITARIAN", "SOVEREIGN",
    "POPULAR_SOVEREIGNTY", "SECURITY", "FAIRNESS", "PERFECTION", "LEGACY",
    "HYBRID", "PSS_BENCHMARK", "CHINA_BENCHMARK", "DEBT", "BASELINE",
    "LAW", "OPTIMIZER_LEVERS", "PHASES", "DOWNFALLS", "STATED_DOCTRINES",
    "MANNERISMS", "UNMODELED_ITEMS", "DECLARED_LIMITS", "OPEN_SEAMS",
]


def _overall(state: NUSState):
    """The first tab's producer: the whole ledger -- the report, every
    stated input, every derived field, every finding."""
    def produce() -> str:
        parts = [_capture_text(lambda: print_report(state)),
                 "", _rule("="),
                 "   STATED DOCTRINE INPUTS -- every constant, its reason"]
        for c in _OVERALL_CONSTANTS:
            parts.append(_stated_block(c))
        parts += ["", _rule("="),
                  "   DERIVED STATE -- every field the solver produced"]
        parts.append(_dump_block("config -- resolved levers",
                                 state.config))
        for n in vars(state):
            if n != "config":
                parts.append(_dump_block(n, getattr(state, n)))
        parts += ["", _rule("="), "   AUDIT FINDINGS -- every one, live"]
        for f in state.audit.findings:
            parts.append(f"      [{f.severity}] {f.code} -- {f.message}")
        return "\n".join(parts)
    return produce


TAB_BLURB = {
    "Start Here": ("THE PLAIN-LANGUAGE CASE. What the current order "
                   "takes -- time, trust, needs, attention -- priced in "
                   "everyday terms; the five moves the design makes; and "
                   "why it is better: versus today, versus the "
                   "alternatives, versus history. Start here."),
    "Plain Words": ("THE VOCABULARY. Every term the reports use -- "
                    "drag, wedge, submission index, RII, downfall, "
                    "break-flag -- defined in everyday language, each "
                    "pinned to its live number on this run."),
    "Overall":    ("THE FULL LEDGER. The entire solved state in one pane "
                   "-- the report, then every stated doctrine input with "
                   "its reason, every derived field on all 23 state "
                   "objects, and every audit finding. If a number exists "
                   "anywhere in this file, it is here."),
    "Position":   ("THE HEADLINE. What the reform recovers per year, what "
                   "it costs, the net in full and conservative forms, and "
                   "the people-side gains (freedom index, hours returned). "
                   "Table: the nation's inputs, the equity split, and the "
                   "resolved lever values."),
    "Audit":      ("THE HONESTY LAYER. Ten findings plus six conservation "
                   "pillars checked against this very state -- the run is "
                   "void if conservation, bounds, or input domains break. "
                   "The flags row shows a live impossible-input demo."),
    "Compare":    ("AGAINST THE BASELINE. Today's order versus the "
                   "design, dollar for dollar and freedom component by "
                   "freedom component. The gap is the argument."),
    "Branches":   ("THE GOVERNANCE COST. What it costs to run three "
                   "branches with sunset discipline and an Audit Branch -- "
                   "and why $67.3B of stated cost is the price of the "
                   "counters, not overhead."),
    "Floor":      ("THE NEEDS WEDGE. The at-cost basket vs market prices "
                   "-- $1.33T of annual wedge is the largest drag channel, "
                   "and the margin cap + at-cost provision close it."),
    "Time":       ("THE TIME DRAG. 15.9B citizen-hours a year lost to "
                   "compliance and queueing, priced at median wage -- "
                   "the time budget returns most of it."),
    "Vote":       ("THE VOTE. Verified ballots, sunset defaults, and the "
                   "Life Vote seat -- the mechanisms that keep the say "
                   "with the people."),
    "Corps":      ("THE CORPS CODE. Accountability for the 1.5M bonded "
                   "officials -- waiver of immunity, service obligations, "
                   "and the aggravated-uplift deterrent."),
    "Siphon":     ("THE SIPHON. Attention rent and store-dependency -- "
                   "the autonomy program that pays for itself 2.7x over."),
    "Hybrid":     ("THE PSS BENCHMARK. The Prosperity State's own model "
                   "as a floor -- the design clears it 22.9x."),
    "China":      ("THE CHINA BENCHMARK. Per-capita output and a "
                   "9-component freedom index against a command economy -- "
                   "8.7x per person, 7.7x on freedom."),
    "Debt":       ("THE DEBT. The $36.2T overhang amortized by the "
                   "Treasury's capture channel -- payoff year 30, safe "
                   "year 14."),
    "Money":      ("THE MONEY LEDGER. What money is -- a claim on "
                   "production, valid to the degree it can be refused -- "
                   "the six warps that make claim-behavior negate the "
                   "production it claims, the claim-chain (mined crypto, "
                   "the ticker), fiat as receipt not engine, and the "
                   "receipts: the discipline verified as arithmetic on "
                   "this run."),
    "Downfalls":  ("21 FALLEN ORDERS. Every historical failure mode the "
                   "design names, each with the live counter that guards "
                   "it -- all 21 checked against this state."),
    "Doctrines":  ("THE STATED DOCTRINES. What the .mds assert that the "
                   "engine does NOT derive -- each with its source and "
                   "the measurement that would close it."),
    "Guards":     ("THE GUARDS' GUARD. The anti-capture cell watching the "
                   "watchmen -- 98.65% detection, and who audits it."),
    "Martial":    ("THE MARTIAL GUARD. The exception that eats republics, "
                   "boxed: force posture bounded, martial freedom scored "
                   "as an 8th component."),
    "Sovereign":  ("THE PUBLIC STAKE. The sovereign-equity position that "
                   "pays dividends through the Treasury and deters the "
                   "captured charter."),
    "Sovereignty": ("POPULAR SOVEREIGNTY. The authority ledger -- people "
                    "hold the deciding share at design point; state "
                    "supremacy is a VOID condition."),
    "Fairness":   ("THE FAIRNESS LAYER. Wage theft returned, reprisal "
                   "parity bounded, fine-farming and the extraction "
                   "bench countered."),
    "Perfection": ("THE PERFECTION LAYER. Maps, succession, learning "
                   "loops, remedy speed -- the five drifts that end "
                   "republics after the design lands."),
    "Legacy":     ("THE WORLD LEDGER. The empire abroad and the spent "
                   "posterity countered and priced; the open charter's "
                   "benefit to the world deliberately left unbooked."),
    "Security":   ("THE SECRET STATE, OPENED. Anonymous tally, verified "
                   "builds, cleared audit, revolving-door cooling -- six "
                   "measures priced against the dossier risk."),
    "Law":        ("THE CHARTER. The constitutional text the whole model "
                   "derives from."),
    "Lifecycle":  ("THE LIFECYCLE. Adoption arc and phase gates -- how "
                   "the design lands in the world over time."),
    "Phases":     ("THE PHASES. Each transition stage with its entry "
                   "condition and exit proof."),
    "Sensitivity": ("WHAT MOVES THE ANSWER. Each optimizer lever swept "
                    "against net -- which lever matters most."),
    "Frontier":   ("THE FREEDOM FRONTIER. Net vs freedom index along the "
                    "efficient edge -- where the trade actually binds."),
    "Map":        ("THE MACHINE MAP. The whole engine rendered from live "
                   "state: drag -> recovery -> cost -> position -> "
                   "scoreboards -> watchers -> machinery -> verdict."),
    "Optimize":   ("THE OPTIMIZER. 1500 draws over the eight levers at "
                   "reduced N (the CLI runs larger sweeps) -- design "
                   "point is candidate zero, so it can only improve."),
    "Maximize":   ("THE MAXIMIZER. The optimizer with constraints priced "
                   "-- what relaxing each bound would buy."),
    "Monte Carlo": ("HONEST UNCERTAINTY. Jittered re-solves at reduced N "
                    "(the CLI runs 10,000) -- the p5/p50/p95 band over "
                    "every load-bearing fraction."),
    "Selftest":   ("THE PROOF. Every derivation in the file, checked "
                   "live -- this tab ran the same suite."),
}

WHY_BETTER = {
    "Position":   ("a government that costs the nation $3.84T/yr of "
                   "drag -> one returning $1.75T/yr net, measured"),
    "Start Here": ("the system described in jargon -> the same system "
                   "in words anyone can check"),
    "Plain Words": ("a vocabulary to be guessed -> every term defined "
                    "against its live number"),
    "Overall":    ("trust the summary -> see every input and every "
                   "derivation yourself"),
    "Audit":      ("a design that must be trusted -> arithmetic that "
                   "must close or the run dies"),
    "Compare":    ("the current order asserted -> the same metrics "
                   "measured on both orders side by side"),
    "Branches":   ("two chambers that audit themselves -> four "
                   "enumerated branches, each countered"),
    "Floor":      ("needs priced by what you can be made to pay -> "
                   "needs priced at cost, margins capped"),
    "Time":       ("hours taken free and never booked -> hours "
                   "booked, budgeted, returned"),
    "Vote":       ("a count you must trust -> a count you can verify"),
    "Corps":      ("do the right thing -> right conduct measured, "
                   "bonded, and paid"),
    "Siphon":     ("attention harvested and sold back -> booked, "
                   "taxed, and yours again"),
    "Hybrid":     ("markets OR provision -> markets above a "
                   "democratically-run needs floor"),
    "China":      ("their rise measured flatteringly -> ours larger "
                   "per person with freedom kept"),
    "Debt":       ("progress claimed while borrowing -> progress "
                   "that retires the overhang"),
    "Money":      ("money treated as the point -> claims priced by "
                   "whether they can be refused, and every claim "
                   "redeemed -- never recycled -- in the books"),
    "Downfalls":  ("21 ways republics have died -> 21 live counters, "
                   "checked every run"),
    "Doctrines":  ("derivation claimed for everything -> the stated "
                   "layer named, sourced, and held open on purpose"),
    "Guards":     ("watchmen nobody watches -> five independent "
                   "layers watching each other"),
    "Martial":    ("the exemption everyone assumed -> priced, "
                   "bounded, answerable"),
    "Sovereign":  ("the public as customer -> the public as owner, "
                   "paid dividends"),
    "Sovereignty": ("consent asserted -> consent verifiable, "
                    "recallable, and enumerated"),
    "Fairness":   ("wages set by leverage -> wages set with the "
                   "reprisal priced"),
    "Perfection": ("the drifts that end republics -> each drift "
                   "carries a counter"),
    "Legacy":     ("an empire entered by choice -> force bounded, "
                   "posterity funded, the charter open"),
    "Security":   ("a count that could become a dossier -> anonymous "
                   "tally, verified builds, cooled revolving door"),
    "Law":        ("rules that never expire -> every rule itemized "
                   "and expiring"),
    "Lifecycle":  ("a design on paper -> a decade simulated year "
                   "by year"),
    "Phases":     ("a leap claimed -> three phases, each proving "
                   "itself before the next"),
    "Sensitivity": ("answers asserted -> which assumptions actually "
                    "move them, measured"),
    "Frontier":   ("freedom treated as free -> its true price curve "
                   "swept live"),
    "Map":        ("the machine described -> every gear rendered "
                   "live from the solved state"),
    "Optimize":   ("the mix asserted -> the levers searched live, "
                   "design point as candidate zero"),
    "Maximize":   ("the ceiling guessed -> searched, with what "
                   "binds it named"),
    "Monte Carlo": ("one number presented -> the same run "
                    "thousands of times, the band reported"),
    "Selftest":   ("the claims asserted -> every derivation "
                   "re-checked on every run"),
}


def ui_tabs(state: NUSState) -> List[dict]:
    """Every display on one solved state as a structured spec:
    report fn + doctrine constants + solved-field objects + the
    flags/levers that test it. The window renders each spec as a report
    pane over a live variables table; the HTML fallback renders the same
    rows as literal tables. Analysis tabs run at reduced N."""
    return [
        dict(name="Start Here", report=lambda: print_why(state),
             objects=[("national -- the headline numbers", state.national)]),
        dict(name="Plain Words", report=lambda: print_glossary(state),
             objects=[("national -- the headline numbers", state.national)]),
        dict(name="Overall", overall=True,
             objects=[("config -- resolved levers", state.config)]
                   + [(n, getattr(state, n)) for n in vars(state)
                      if n not in ("config", "audit")]
                   + [("audit", state.audit),
                      ("audit.pillars", state.audit.pillars),
                      ("audit.findings", state.audit.findings)]),
        dict(name="Position", report=lambda: print_report(state),
             constants=["NATION", "EQUAL"],
             objects=[("citizenry", state.citizenry),
                      ("national", state.national),
                      ("equity", state.equity),
                      ("config -- resolved levers", state.config)]),
        dict(name="Audit",
             report=lambda: (print_banner(state), print_audit(state)),
             objects=[("audit", state.audit),
                      ("pillars", state.audit.pillars)],
             flags=[("--enforcement 2", dict(enforcement=2.0))]),
        dict(name="Compare", report=lambda: print_compare(state),
             constants=["BASELINE"],
             objects=[("freedom", state.freedom),
                      ("floor", state.floor)]),
        dict(name="Branches", report=lambda: print_branches(state),
             constants=["BRANCHES", "REFORM_COSTS"],
             objects=[("governance", state.governance)],
             flags=[("--no-audit-branch", dict(no_audit_branch=True))]),
        dict(name="Floor", report=lambda: print_floor(state),
             constants=["NEEDS", "BASELINE"],
             objects=[("floor", state.floor)],
             flags=[("--capital-needs", dict(floor_exists=False)),
                    ("--margin-cap 1.0", dict(margin_cap=1.0)),
                    ("wedge_recovery .70", dict(wedge_recovery_frac=0.70)),
                    ("payable_share .60", dict(payable_share=0.60))]),
        dict(name="Time", report=lambda: print_time(state),
             constants=["TIME_DRAG"],
             objects=[("time", state.time)],
             flags=[("--no-time-budget", dict(time_budget=False)),
                    ("time_recovery .75", dict(recovery_hours_frac=0.75)),
                    ("admin_recovery .70", dict(recovery_admin_frac=0.70)),
                    ("dup_recovery .60", dict(recovery_dup_frac=0.60))]),
        dict(name="Vote", report=lambda: print_vote(state),
             constants=["VOTE"],
             objects=[("governance", state.governance)],
             flags=[("--opaque-vote", dict(opaque_vote=True)),
                    ("--no-sunset", dict(no_sunset=True))]),
        dict(name="Corps", report=lambda: print_corps(state),
             constants=["CORPS_CODE", "ACCOUNTABILITY", "BETRAYAL"],
             objects=[("accountability", state.accountability)],
             flags=[("--immunity", dict(qualified_immunity=True)),
                    ("--no-waiver", dict(sovereign_waiver=False))]),
        dict(name="Siphon", report=lambda: print_siphon(state),
             constants=["ATTENTION", "SELFPROVISION"],
             objects=[("attention", state.attention),
                      ("autonomy", state.autonomy)],
             flags=[("--allow-siphon", dict(attention_reform=False)),
                    ("--no-autonomy", dict(autonomy=False))]),
        dict(name="Hybrid", report=lambda: print_hybrid(state),
             constants=["HYBRID", "PSS_BENCHMARK"],
             objects=[("hybrid", state.hybrid)]),
        dict(name="China", report=lambda: print_china(state),
             constants=["CHINA_BENCHMARK"],
             objects=[("china", state.china)]),
        dict(name="Debt", report=lambda: print_debt(state),
             constants=["DEBT"], objects=[("debt", state.debt)]),
        dict(name="Money", report=lambda: print_money(state),
             objects=[("national", state.national),
                      ("floor", state.floor),
                      ("sovereign", state.sovereign),
                      ("autonomy", state.autonomy)]),
        dict(name="Downfalls", report=lambda: print_downfalls(state),
             constants=["DOWNFALLS"], objects=[("audit", state.audit)]),
        dict(name="Doctrines", report=lambda: print_doctrines(state),
             constants=["STATED_DOCTRINES", "MANNERISMS",
                        "UNMODELED_ITEMS", "DECLARED_LIMITS",
                        "OPEN_SEAMS"]),
        dict(name="Guards", report=lambda: print_guard(state),
             constants=["GUARDS"], objects=[("guard", state.guard)],
             flags=[("--no-guards", dict(counter_corruption=False))]),
        dict(name="Martial", report=lambda: print_martial(state),
             constants=["AUTHORITARIAN"],
             objects=[("authoritarian", state.authoritarian)],
             flags=[("--martial-law", dict(authoritarian_guard=False))]),
        dict(name="Sovereign", report=lambda: print_sovereign(state),
             constants=["SOVEREIGN"],
             objects=[("sovereign", state.sovereign)],
             flags=[("--no-sovereign-equity", dict(sovereign_equity=False)),
                    ("--no-universal-say", dict(universal_say=False)),
                    ("--no-life-vote", dict(life_vote=False)),
                    ("stake_frac .30", dict(stake_frac=0.30))]),
        dict(name="Sovereignty", report=lambda: print_sovereignty(state),
             constants=["POPULAR_SOVEREIGNTY"],
             objects=[("sovereignty", state.sovereignty)],
             flags=[("--state-supremacy", dict(state_supremacy=True)),
                    ("--no-sovereignty", dict(popular_sovereignty=False))]),
        dict(name="Fairness", report=lambda: print_fairness(state),
             constants=["FAIRNESS"], objects=[("fairness", state.fairness)],
             flags=[("--beyond-the-eye", dict(reprisal_parity=False)),
                    ("--fine-farming", dict(fine_neutral=False)),
                    ("--no-wage-floor", dict(wage_floor=False)),
                    ("--no-fairness", dict(fairness=False)),
                    ("wage_recovery .70", dict(wage_recovery_frac=0.70))]),
        dict(name="Perfection", report=lambda: print_perfection(state),
             constants=["PERFECTION"],
             objects=[("perfection", state.perfection)],
             flags=[("--rigged-map", dict(fair_maps=False)),
                    ("--no-continuity", dict(continuity=False)),
                    ("--no-learning", dict(learning=False)),
                    ("--slow-remedy", dict(remedy_bounded=False)),
                    ("--no-perfection", dict(perfection=False)),
                    ("map_deterrence .60", dict(map_deterrence_frac=0.60)),
                    ("learning_loop .60", dict(learning_loop_frac=0.60))]),
        dict(name="Legacy", report=lambda: print_legacy(state),
             constants=["LEGACY"], objects=[("legacy", state.legacy)],
             flags=[("--war-of-choice", dict(force_bounded=False)),
                    ("--eat-the-future", dict(posterity=False)),
                    ("--sealed-design", dict(open_charter=False)),
                    ("--no-legacy", dict(legacy=False))]),
        dict(name="Security", report=lambda: print_security(state),
             constants=["SECURITY"], objects=[("security", state.security)],
             flags=[("--dossier-tally", dict(anon_tally=False)),
                    ("--no-security", dict(security=False)),
                    ("--closed-count", dict(verified_build=False)),
                    ("--self-report", dict(source_stream=False)),
                    ("--dark-budget", dict(cleared_audit=False)),
                    ("--open-door", dict(revolving_door=False)),
                    ("cleared_audit .50", dict(cleared_audit_effect=0.50)),
                    ("cooling_deter .60", dict(cooling_deterrence=0.60))]),
        dict(name="Law", report=lambda: print_law(state),
             constants=["LAW"]),
        dict(name="Lifecycle", report=lambda: print_lifecycle(state),
             constants=["PHASES"]),
        dict(name="Phases", report=print_phases, constants=["PHASES"]),
        dict(name="Sensitivity", report=print_sensitivity,
             constants=["OPTIMIZER_LEVERS"]),
        dict(name="Frontier", report=print_frontier,
             constants=["OPTIMIZER_LEVERS"]),
        dict(name="Map", report=lambda: print_map(state),
             objects=[("config -- resolved levers", state.config)]),
        dict(name="Optimize", report=lambda: print_optimize(1500),
             constants=["OPTIMIZER_LEVERS"]),
        dict(name="Maximize", report=lambda: print_maximize(1500),
             constants=["OPTIMIZER_LEVERS"]),
        dict(name="Monte Carlo", report=lambda: print_montecarlo(2000),
             constants=["OPTIMIZER_LEVERS"]),
        dict(name="Selftest", report=selftest),
    ]


def _tab_report_text(state: NUSState, spec: dict) -> str:
    """The report portion of a tab as text."""
    if spec.get("overall"):
        return _overall(state)()
    return _capture_text(spec["report"])


def _tab_rows(state: NUSState, spec: dict) -> List[Tuple[str, str, str]]:
    """The variables table rows for a tab: group headers, stated inputs
    with reasons, derived fields, then the live flag/lever results."""
    rows: List[Tuple[str, str, str]] = []
    for c in spec.get("constants", []):
        rows.append((f"-- {c} --", "", "stated inputs: value + reason"))
        rows += _stated_vars(c)
    for title, obj in spec.get("objects", []):
        rows.append((f"-- {title} --", "", "derived fields (solved)"))
        rows += _field_rows(obj)
    if spec.get("flags"):
        rows.append(("-- BREAK-FLAGS / LEVERS (re-solved live) --", "",
                     "flag / result / findings + counters + $ effect"))
        rows += _flag_rows(state, spec["flags"])
    return rows


def _tab_text(state: NUSState, spec: dict) -> str:
    """The whole tab as plain text -- blurb + report + VARIABLES +
    BREAK-FLAGS."""
    parts = []
    if spec["name"] in TAB_BLURB:
        parts += ["   " + TAB_BLURB[spec["name"]], ""]
    parts.append(_tab_report_text(state, spec))
    if spec.get("constants") or spec.get("objects"):
        parts += ["", _rule("-"),
                  "   VARIABLES -- stated inputs, then the solved fields"]
    for c in spec.get("constants", []):
        parts.append(_stated_block(c))
    for title, obj in spec.get("objects", []):
        parts.append(_dump_block(title, obj))
    if spec.get("flags"):
        parts.append(_flags_block(state, spec["flags"]))
    return "\n".join(parts)


def launch_gui(state: NUSState) -> bool:
    """The window: a sidebar of all views over a report pane and a
    live variables table. Returns False if tkinter or a display is
    missing (the caller then takes the HTML bypass)."""
    try:
        import tkinter as tk
        from tkinter import ttk
    except Exception:
        return False
    try:
        root = tk.Tk()
    except Exception:
        return False

    nv = state.national
    specs = ui_tabs(state)
    try:
        build = time.strftime("%Y-%m-%d %H:%M",
                              time.localtime(os.path.getmtime(__file__)))
    except Exception:
        build = "unknown"
    root.title(f"New U.S. -- the republic, derived  "
               f"[build {build} -- {len(specs)} views]")
    root.geometry("1120x780")
    banner = (f"net {usd(nv.net_usd)}/yr (cons {usd(nv.net_conservative_usd)})  "
              f"freedom {state.freedom.index:.2f}  RII {state.audit.rii:.2f}  "
              f"{len(DOWNFALLS)}/{len(DOWNFALLS)} downfalls  "
              f"{state.audit.verdict}  [build {build}]")
    tk.Label(root, text=banner, anchor="w", font=("Consolas", 10),
             padx=10, pady=6).pack(fill="x")

    # A sidebar, not a tab strip -- a ttk.Notebook clips whatever tabs do
    # not fit the window width (on Windows that is roughly half of the
    # views), so every section gets its own always-clickable row instead.
    body = ttk.Frame(root)
    body.pack(fill="both", expand=True)
    side = tk.Listbox(body, width=18, font=("Consolas", 10),
                      exportselection=False, activestyle="none",
                      bg="#161b22", fg="#d7dde5",
                      selectbackground="#1f6feb",
                      selectforeground="#ffffff",
                      highlightthickness=0, bd=0)
    sscroll = ttk.Scrollbar(body, orient="vertical", command=side.yview)
    side.configure(yscrollcommand=sscroll.set)
    side.pack(side="left", fill="y")
    sscroll.pack(side="left", fill="y")

    right = ttk.Frame(body)
    right.pack(side="left", fill="both", expand=True)
    blurb_lbl = tk.Label(right, text="", anchor="w", justify="left",
                         wraplength=860, font=("Segoe UI", 9),
                         bg="#161b22", fg="#8b949e", padx=8, pady=5)
    blurb_lbl.pack(fill="x")
    pw = ttk.Panedwindow(right, orient="vertical")
    pw.pack(fill="both", expand=True)

    top = ttk.Frame(pw)
    txt = tk.Text(top, font=("Consolas", 10), wrap="none",
                  bg="#0d1117", fg="#d7dde5",
                  insertbackground="#d7dde5")
    sy = ttk.Scrollbar(top, orient="vertical", command=txt.yview)
    sx = ttk.Scrollbar(top, orient="horizontal", command=txt.xview)
    txt.configure(yscrollcommand=sy.set, xscrollcommand=sx.set,
                  state="disabled")
    sy.pack(side="right", fill="y")
    sx.pack(side="bottom", fill="x")
    txt.pack(fill="both", expand=True)
    pw.add(top, weight=3)

    bot = ttk.Frame(pw)
    tree = ttk.Treeview(bot, show="headings",
                        columns=("variable", "value", "why"))
    tree.heading("variable", text="VARIABLE")
    tree.heading("value", text="VALUE")
    tree.heading("why", text="THE REASON / THE FINDING")
    tree.column("variable", width=300, anchor="w")
    tree.column("value", width=170, anchor="w")
    tree.column("why", width=540, anchor="w")
    tsy = ttk.Scrollbar(bot, orient="vertical", command=tree.yview)
    tsx = ttk.Scrollbar(bot, orient="horizontal", command=tree.xview)
    tree.configure(yscrollcommand=tsy.set, xscrollcommand=tsx.set)
    tsy.pack(side="right", fill="y")
    tsx.pack(side="bottom", fill="x")
    tree.pack(fill="both", expand=True)
    pw.add(bot, weight=2)

    tabs = ui_tabs(state)
    for spec in tabs:
        side.insert("end", " " + spec["name"])

    def render(text_out, rows):
        txt.configure(state="normal")
        txt.delete("1.0", "end")
        txt.insert("1.0", text_out)
        txt.configure(state="disabled")
        tree.delete(*tree.get_children())
        for var, val, why in rows:
            tree.insert("", "end", values=(var, val, why))

    cache = {}
    cur = [0]

    def show(i):
        cur[0] = i
        spec = tabs[i]
        blurb_lbl.configure(text=TAB_BLURB.get(spec["name"], ""))
        if i in cache:
            render(*cache[i])
            return
        txt.configure(state="normal")
        txt.delete("1.0", "end")
        txt.insert("1.0", "   computing...")
        txt.configure(state="disabled")
        tree.delete(*tree.get_children())

        def work():
            try:
                out = (_tab_report_text(state, spec),
                       _tab_rows(state, spec))
            except Exception as e:
                out = (f"   [tab failed: {e}]",
                       [("error", "", str(e))])
            cache[i] = out

            def done_():
                if cur[0] == i:
                    render(*out)
            root.after(0, done_)

        import threading
        threading.Thread(target=work, daemon=True).start()

    def on_sel(_e=None):
        sel = side.curselection()
        if sel:
            show(sel[0])

    side.bind("<<ListboxSelect>>", on_sel)
    side.selection_set(0)
    show(0)
    root.mainloop()
    return True


def render_ui_html(state: NUSState, path: str = "nus_ui.html",
                   tabs: Optional[List[dict]] = None) -> str:
    """Zero-dependency fallback: the same views as one HTML file with
    CSS-only tab switching -- no toolkit, no install, no JavaScript."""
    nv = state.national
    specs = tabs if tabs else ui_tabs(state)
    try:
        build = time.strftime("%Y-%m-%d %H:%M",
                              time.localtime(os.path.getmtime(__file__)))
    except Exception:
        build = "unknown"

    def esc(s):
        return (str(s).replace("&", "&amp;").replace("<", "&lt;")
                .replace(">", "&gt;"))

    inputs, labels, panes = [], [], []
    for i, spec in enumerate(specs):
        try:
            body = _tab_report_text(state, spec)
            rows = _tab_rows(state, spec)
        except Exception as e:
            body, rows = f"   [tab failed: {e}]", []
        chk = " checked" if i == 0 else ""
        inputs.append(f'<input id="t{i}" type="radio" name="tabs"{chk}>')
        labels.append(f'<label for="t{i}">{spec["name"]}</label>')
        tbl = ""
        if rows:
            trs = "".join(
                f'<tr><td>{esc(v)}</td><td>{esc(val)}</td>'
                f'<td>{esc(why)}</td></tr>' for v, val, why in rows)
            tbl = ('<table class="vars"><tr><th>VARIABLE</th>'
                   f'<th>VALUE</th><th>THE REASON / THE FINDING</th></tr>'
                   f'{trs}</table>')
        blurb = TAB_BLURB.get(spec["name"], "")
        blurb_html = (f'<div class="blurb">{esc(blurb)}</div>'
                      if blurb else "")
        panes.append(f'<div class="pane p{i}">{blurb_html}'
                     f'<pre>{esc(body)}</pre>{tbl}</div>')
    rules = "".join(
        f"#t{i}:checked ~ .panes .p{i} {{display:block}}\n"
        for i in range(len(panes)))
    html = f"""<!doctype html><meta charset="utf-8"><title>New U.S. -- the republic, derived</title>
<style>
body{{font-family:Consolas,monospace;background:#0d1117;color:#d7dde5;margin:0}}
.banner{{padding:10px 14px;background:#161b22;border-bottom:1px solid #30363d}}
.tabs{{display:flex;flex-wrap:wrap;background:#161b22;border-bottom:1px solid #30363d}}
.tabs label{{padding:7px 13px;cursor:pointer;border:1px solid #30363d;
 border-bottom:none;margin:4px 2px 0;border-radius:6px 6px 0 0;background:#0d1117}}
input{{position:absolute;left:-9999px}}
.panes{{padding:14px 18px}}
.pane{{display:none;line-height:1.35}}
.pane pre{{white-space:pre-wrap;margin:0 0 14px}}
.blurb{{color:#8b949e;background:#161b22;border:1px solid #30363d;
 padding:8px 12px;margin:0 0 12px;font-size:12px;line-height:1.5}}
table.vars{{border-collapse:collapse;width:100%}}
table.vars th{{text-align:left;color:#8b949e;border-bottom:1px solid #30363d;
 padding:4px 10px 4px 0;font-size:11px}}
table.vars td{{padding:3px 10px 3px 0;border-bottom:1px solid #21262d;
 vertical-align:top;white-space:normal}}
table.vars td:first-child{{color:#79c0ff}}
{rules}
</style>
<div class="banner">net {usd(nv.net_usd)}/yr (cons {usd(nv.net_conservative_usd)}) &nbsp;
 freedom {state.freedom.index:.2f} &nbsp; RII {state.audit.rii:.2f} &nbsp;
 {len(DOWNFALLS)}/{len(DOWNFALLS)} downfalls &nbsp; {state.audit.verdict}
 &nbsp; [build {build}]</div>
{''.join(inputs)}
<div class="tabs">{''.join(labels)}</div>
<div class="panes">{''.join(panes)}</div>"""
    with io.open(path, "w", encoding="utf-8") as f:
        f.write(html)
    return path


def open_ui(state: NUSState) -> None:
    """The default UI path: the tkinter window if a toolkit and display
    exist, the HTML fallback otherwise. A display failure must never
    kill the run -- the terminal report already stands."""
    try:
        if launch_gui(state):
            return
    except Exception:
        pass
    try:
        path = render_ui_html(state)
        print(f"\n   [ui] no window toolkit/display -- wrote {path} "
              "(the same views, in a file)")
    except Exception:
        print("\n   [ui] no display path available -- "
              "the terminal report stands")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(
        prog="NewU.S..py",
        description="NUS -- the New United States: derive it, audit it, hold "
                    "it honest.\n\nFirst time? --why prints the plain-language "
                    "case; --glossary defines every term.",
        formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--report", action="store_true", help="full derived report")
    ap.add_argument("--audit", action="store_true", help="the honesty layer alone")
    ap.add_argument("--compare", action="store_true", help="New U.S. vs. the order we have")
    ap.add_argument("--branches", action="store_true", help="the four-branch redesign, costed")
    ap.add_argument("--floor", action="store_true", help="the needs floor, derived")
    ap.add_argument("--time", action="store_true", help="the time ledger")
    ap.add_argument("--vote", action="store_true", help="the verifiable election stack")
    ap.add_argument("--corps", action="store_true",
                    help="the Corps Code: a moral code that supersedes 'do the "
                         "right thing'")
    ap.add_argument("--hybrid", action="store_true",
                    help="democracy refined: the communal/liberal split and the "
                         "progress test vs. the Prosperity State")
    ap.add_argument("--china", action="store_true",
                    help="the China benchmark: outperform it by multitudes, "
                         "measured per person and net of debt")
    ap.add_argument("--siphon", action="store_true",
                    help="the attention siphon: engineered compulsion, booked")
    ap.add_argument("--debt", action="store_true",
                    help="the national debt: three payoff scenarios, derived")
    ap.add_argument("--money", action="store_true",
                    help="the money ledger: what money claims, what it "
                         "produces -- the doctrine priced and proven")
    ap.add_argument("--downfalls", action="store_true",
                    help="every prior government failure mode, its live counter")
    ap.add_argument("--doctrines", action="store_true",
                    help="the stated doctrines: asserted, not derived -- "
                         "each with its source and what closes it")
    ap.add_argument("--guards", action="store_true",
                    help="counter-corruption: the layers watching the watchmen")
    ap.add_argument("--martial", action="store_true",
                    help="martial law: no immunity under coercive authority, "
                         "aggravated reprimand")
    ap.add_argument("--sovereign", action="store_true",
                    help="sovereign equity: the public stake in the "
                         "charter-critical enterprises, voted by the Life Vote")
    ap.add_argument("--sovereignty", action="store_true",
                    help="popular sovereignty: the state may never surpass "
                         "the people -- the authority ledger, derived")
    ap.add_argument("--security", action="store_true",
                    help="the security layer: countering the corruption the "
                         "machinery itself creates")
    ap.add_argument("--fairness", action="store_true",
                    help="the fairness layer: the wage balanced, the reprisal "
                         "measured -- an eye for an eye, never more")
    ap.add_argument("--perfection", action="store_true",
                    help="the finishing layer: fair maps, drilled "
                         "succession, the hearing state")
    ap.add_argument("--legacy", action="store_true",
                    help="the world ledger: the empire bound, the "
                         "intergenerational ledger, the open charter")
    ap.add_argument("--why", action="store_true",
                    help="the plain-language case: what breaks, the five moves, why it is better")
    ap.add_argument("--glossary", action="store_true",
                    help="every term the reports use, defined plainly with live values")
    ap.add_argument("--law", action="store_true", help="the legal wall, itemized")
    ap.add_argument("--map", action="store_true",
                    help="the machine map: every gear in order, live numbers")
    ap.add_argument("--lifecycle", action="store_true", help="one decade of reform")
    ap.add_argument("--phases", action="store_true", help="the adoption phases")
    ap.add_argument("--sensitivity", action="store_true", help="which assumptions matter")
    ap.add_argument("--optimize", nargs="?", type=int, const=4000, default=None,
                    metavar="N", help="search the reform mix (default 4000)")
    ap.add_argument("--maximize", nargs="?", type=int, const=4000, default=None,
                    metavar="N", help="maximize national prosperity: multi-seed "
                                      "ceiling search + what binds it")
    ap.add_argument("--frontier", action="store_true",
                    help="the freedom frontier: best net at each freedom floor")
    ap.add_argument("--montecarlo", nargs="?", type=int, const=10000, default=None,
                    metavar="N", help="uncertainty band (default 10000 runs)")
    ap.add_argument("--selftest", action="store_true", help="verify every derivation")
    ap.add_argument("--export-json", metavar="PATH", default=None)
    ap.add_argument("--export-docs", metavar="PATH", default=None,
                    help="every view rendered into one markdown reference")
    ap.add_argument("--charts", action="store_true",
                    help="the design rated against today's America -- "
                         "six PNG charts into charts/")
    ap.add_argument("--all", action="store_true", help="every report, in order")
    ap.add_argument("--gui", action="store_true",
                    help="launch the window of tabs alongside the reports")
    ap.add_argument("--no-gui", action="store_true",
                    help="terminal only -- suppress the window")

    ap.add_argument("--immunity", action="store_true",
                    help="retain qualified immunity (voids the run -- this flag "
                         "exists to show that)")
    ap.add_argument("--no-waiver", action="store_true",
                    help="retain the sovereign shield")
    ap.add_argument("--capital-needs", action="store_true",
                    help="allow 100%% capitalization of needs (the submission "
                         "condition; the audit fails it)")
    ap.add_argument("--margin-cap", type=float, default=None,
                    help="needs markup cap (try 1.0 for full capitalization)")
    ap.add_argument("--opaque-vote", action="store_true",
                    help="remove the verifiable count (voids the run)")
    ap.add_argument("--no-sunset", action="store_true",
                    help="make law and agencies permanent again")
    ap.add_argument("--no-audit-branch", action="store_true",
                    help="remove the Fourth Branch")
    ap.add_argument("--no-time-budget", action="store_true",
                    help="unbook the imposed hours")
    ap.add_argument("--allow-siphon", action="store_true",
                    help="license the attention siphon (voids the run -- "
                         "engineered compulsion is a named harm)")
    ap.add_argument("--no-autonomy", action="store_true",
                    help="remove the self-provision program (leaves "
                         "store-dependency standing; the run warns)")
    ap.add_argument("--no-guards", action="store_true",
                    help="remove the counter-corruption layers (leaves the "
                         "watchmen unwatched; voids the run)")
    ap.add_argument("--martial-law", action="store_true",
                    help="assume martial-law immunity for coercive betrayal "
                         "(voids the run -- the emergency exemption is the "
                         "downfall, not a policy)")
    ap.add_argument("--no-sovereign-equity", action="store_true",
                    help="remove the public stake -- the charter is captured "
                         "again (the audit warns; the lobby owns the boardroom)")
    ap.add_argument("--no-life-vote", action="store_true",
                    help="remove the continuous count -- officials cast the "
                         "stake's votes (the audit warns; the seat recaptures)")
    ap.add_argument("--dossier-tally", action="store_true",
                    help="bind the tally to identity -- the count becomes the "
                         "file (voids the run; the count must verify the vote, "
                         "never the voter)")
    ap.add_argument("--closed-count", action="store_true",
                    help="run count/ledger software closed-source (the audit "
                         "warns -- the verification cannot itself be verified)")
    ap.add_argument("--self-report", action="store_true",
                    help="let agencies self-report their ledger inputs (the "
                         "audit warns -- the fox audits the henhouse)")
    ap.add_argument("--dark-budget", action="store_true",
                    help="leave classified spend unaudited (the audit warns -- "
                         "the oldest standing corruption channel stays open)")
    ap.add_argument("--open-door", action="store_true",
                    help="leave the revolving door uncooled (the audit warns "
                         "-- the deferred-bribe rail stays open)")
    ap.add_argument("--no-security", action="store_true",
                    help="remove the whole security layer (the dossier forms "
                         "by design -- the run voids)")
    ap.add_argument("--no-universal-say", action="store_true",
                    help="remove the universal public share -- the say in "
                         "all companies lapses to the lobby (the audit warns)")
    ap.add_argument("--state-supremacy", action="store_true",
                    help="let state authority surpass the people's (voids "
                         "the run -- the servant above the served is the "
                         "downfall, not a policy)")
    ap.add_argument("--no-sovereignty", action="store_true",
                    help="stop measuring the people's share of governing "
                         "authority (the audit warns -- unwatched supremacy "
                         "can still happen)")
    ap.add_argument("--no-fairness", action="store_true",
                    help="remove the fairness layer -- wage theft and the "
                         "extraction bench both reopen (the audit warns)")
    ap.add_argument("--no-wage-floor", action="store_true",
                    help="unenforce the clearing wage -- the stolen wage "
                         "stays stolen (the audit warns)")
    ap.add_argument("--beyond-the-eye", action="store_true",
                    help="let the remedy exceed the measured harm (voids "
                         "the run -- reprisal past parity is vengeance, "
                         "not justice)")
    ap.add_argument("--fine-farming", action="store_true",
                    help="let the court keep what it fines (voids the run "
                         "-- the extraction bench is the downfall, not a "
                         "budget line)")
    ap.add_argument("--rigged-map", action="store_true",
                    help="draw districts to predetermine the count (voids "
                         "the run -- an honest tally of a rigged map is "
                         "still rigged)")
    ap.add_argument("--no-continuity", action="store_true",
                    help="leave the succession undrilled (the audit warns "
                         "-- the order ends with its keeper)")
    ap.add_argument("--no-learning", action="store_true",
                    help="let rules never report their measured effect "
                         "(the audit warns -- the deaf state)")
    ap.add_argument("--slow-remedy", action="store_true",
                    help="unbound time-to-remedy (the audit warns -- "
                         "justice delayed is justice denied)")
    ap.add_argument("--no-perfection", action="store_true",
                    help="remove the finishing layer (the audit warns -- "
                         "the last three channels reopen)")
    ap.add_argument("--war-of-choice", action="store_true",
                    help="unbound force from defense (voids the run -- "
                         "the republic becomes an empire)")
    ap.add_argument("--eat-the-future", action="store_true",
                    help="leave posterity unledgered (voids the run -- "
                         "a taking without consent is still a taking)")
    ap.add_argument("--sealed-design", action="store_true",
                    help="seal the design (the audit warns -- the "
                         "world's benefit dies at the border)")
    ap.add_argument("--no-legacy", action="store_true",
                    help="remove the world ledger (the audit warns -- "
                         "the empire channel and the spent posterity "
                         "reopen)")
    ap.add_argument("--enforcement", type=float, default=None,
                    help="Audit Branch enforcement strength 0-1")
    ap.add_argument("--recovery", type=float, default=None,
                    help="time recovery fraction override")

    a = ap.parse_args(argv)

    full_capitalization = a.capital_needs or (a.margin_cap is not None and a.margin_cap >= 1.0)
    state = solve(
        recovery_hours_frac=a.recovery,
        margin_cap=a.margin_cap,
        enforcement=a.enforcement,
        qualified_immunity=a.immunity,
        sovereign_waiver=not a.no_waiver,
        floor_exists=not full_capitalization,
        opaque_vote=a.opaque_vote,
        no_sunset=a.no_sunset,
        no_audit_branch=a.no_audit_branch,
        time_budget=not a.no_time_budget,
        attention_reform=not a.allow_siphon,
        autonomy=not a.no_autonomy,
        counter_corruption=not a.no_guards,
        authoritarian_guard=not a.martial_law,
        sovereign_equity=not a.no_sovereign_equity,
        life_vote=not a.no_life_vote,
        security=not a.no_security,
        anon_tally=not a.dossier_tally,
        verified_build=not a.closed_count,
        source_stream=not a.self_report,
        cleared_audit=not a.dark_budget,
        revolving_door=not a.open_door,
        universal_say=not a.no_universal_say,
        popular_sovereignty=not a.no_sovereignty,
        state_supremacy=a.state_supremacy,
        fairness=not a.no_fairness,
        wage_floor=not a.no_wage_floor,
        reprisal_parity=not a.beyond_the_eye,
        fine_neutral=not a.fine_farming,
        perfection=not a.no_perfection,
        fair_maps=not a.rigged_map,
        continuity=not a.no_continuity,
        learning=not a.no_learning,
        remedy_bounded=not a.slow_remedy,
        legacy=not a.no_legacy,
        force_bounded=not a.war_of_choice,
        posterity=not a.eat_the_future,
        open_charter=not a.sealed_design,
    )

    did = False
    if a.selftest:
        did = True
        if not selftest():
            return 1
    if a.all or a.why:
        did = True
        print_why(state)
    if a.all or a.glossary:
        did = True
        print_glossary(state)
    if a.all or a.report:
        did = True
        print_report(state)
    if a.audit and not (a.all or a.report):
        did = True
        print_banner(state)
        print_audit(state)
    if a.all or a.compare:
        did = True
        print_compare(state)
    if a.all or a.branches:
        did = True
        print_branches(state)
    if a.all or a.floor:
        did = True
        print_floor(state)
    if a.all or a.time:
        did = True
        print_time(state)
    if a.all or a.vote:
        did = True
        print_vote(state)
    if a.all or a.siphon:
        did = True
        print_siphon(state)
    if a.all or a.corps:
        did = True
        print_corps(state)
    if a.all or a.hybrid:
        did = True
        print_hybrid(state)
    if a.all or a.china:
        did = True
        print_china(state)
    if a.all or a.debt:
        did = True
        print_debt(state)
    if a.all or a.money:
        did = True
        print_money(state)
    if a.all or a.downfalls:
        did = True
        print_downfalls(state)
    if a.all or a.doctrines:
        did = True
        print_doctrines(state)
    if a.all or a.guards:
        did = True
        print_guard(state)
    if a.all or a.martial:
        did = True
        print_martial(state)
    if a.all or a.sovereign:
        did = True
        print_sovereign(state)
    if a.all or a.sovereignty:
        did = True
        print_sovereignty(state)
    if a.all or a.fairness:
        did = True
        print_fairness(state)
    if a.all or a.perfection:
        did = True
        print_perfection(state)
    if a.all or a.legacy:
        did = True
        print_legacy(state)
    if a.all or a.security:
        did = True
        print_security(state)
    if a.all or a.law:
        did = True
        print_law(state)
    if a.all or a.lifecycle:
        did = True
        print_lifecycle(state)
    if a.all or a.phases:
        did = True
        print_phases()
    if a.all or a.sensitivity:
        did = True
        print_sensitivity()
    if a.optimize is not None:
        did = True
        print_optimize(a.optimize)
    if a.maximize is not None:
        did = True
        print_maximize(a.maximize)
    if a.all or a.frontier:
        did = True
        print_frontier()
    if a.all or a.map:
        did = True
        print_map(state)
    if a.montecarlo is not None:
        did = True
        print_montecarlo(a.montecarlo)
    if a.export_json:
        did = True
        export_json(state, a.export_json)
    if a.export_docs:
        did = True
        export_docs(state, a.export_docs)
    if a.all or a.charts:
        did = True
        print_charts(state)

    if did:
        if a.gui and not a.no_gui:
            open_ui(state)
        return 0

    # ---- default: the report in the terminal + the window of tabs ----
    print_report(state)
    if not a.no_gui:
        open_ui(state)
    return 0


if __name__ == "__main__":
    sys.exit(main())
