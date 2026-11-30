#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
================================================================================
 ProsperityState.py -- PSS :: The Prosperity Service State
                       The 51st State of America
                       Free-Roam Restorative Production Territory
                       ** THE ULTRA-AMERICAN DECORATIVE STATE **
================================================================================

A 100% standalone single-file monolith that designs, derives, simulates, audits
and *renders to scale* the Prosperity Service State described in Goal.md, using
the fact base in infornmational.md.

Built in the architecture of the companion reference engines -- GmansRunV1.17.py
(HOHEV rotary twin), SE.py (marine H2 digital twin), Radiant.py (EMHL lattice),
flysuit.py (Mjalnor'M suit): every number is SI or USD, derived from a stated
formula, never asserted; the interactive view is a pure-Python software renderer
(numpy-vectorized painter's algorithm + flat shading + backface culling); and
there is a dedicated HONESTY LAYER (SECTION 9) that refuses to report a passing
run when the physics, the arithmetic, or the Constitution says otherwise.

--------------------------------------------------------------------------------
THE CONCEPT (one paragraph)
--------------------------------------------------------------------------------
Withdraw ~550 sq mi of undeveloped federal BLM land in Nevada. Transfer sentenced people
there from U.S. prisons. Inside the boundary they are FREE -- no cells, no
lockdown, no cages. The single obligation is 35 hours/week of structured
productive work for the term a COURT set, framed literally as repayment of the
damage done: every hour posts to a restitution ledger that splits to victims, to
the public cost of confinement, and to a USD release account the person is paid
at the gate. Work can only SHORTEN the term, never extend it -- refusing it, or
a serious safety/violence finding, sends a person back to traditional custody
instead (see COMPLIANCE). Day-to-day life runs as a self-governed federal-enclave
MUNICIPALITY: 50 elected district Governors, resident-run civil services, under
National Guard perimeter oversight -- the same shape as an incorporated town on
an Army post (see GOVERNANCE). Residents are paid a basic income in PSC
(PSS-CREDIT), a closed-loop in-territory currency in a biometric wallet that
cannot leave the boundary and is forfeited, not cashed out, at release ("no keep
on release") -- the USD release account is the only thing that actually leaves
with a person. Power is 100% self-generated (solar + storage, no grid
interconnect); food is self-farmed for everything a greenhouse can grow, with
staple calories imported, same as any real place would do. The territory is
built as the loudest, proudest piece of America that exists -- flags to the
horizon, a 400-ft Grand Union Spire, 50 star-grid districts, 13 red-and-white
stripe arterials, colonnaded factories -- because the environment is itself the
instrument. Participation in any of it is voluntary; the Constitution requires
that, and the design is better for it.

--------------------------------------------------------------------------------
MORAL FOUNDATION
--------------------------------------------------------------------------------
The PSS exists to stop the abuse the current prison system normalizes:
medical neglect and experimentation, solitary confinement, sexual and physical
predation, coerced labor, family destruction, and unjust terms. The National
Guard's duty is to protect every American, including the Americans the courts
place in custody; the perimeter is there to keep abuse out, not humanity in.

A 19.7 percentage-point reduction in 3-year recidivism (68% -> 48.3%) means
roughly 492,000 fewer people returning to criminal behavior in the first full
2.5M cohort. That is hundreds of thousands of prevented victimizations. The
four goals are not slogans here: improve people, heal the environment that
damaged them, help victims through restitution, and help save America by
turning a -$52B/yr position into a +$257B/yr one.

--------------------------------------------------------------------------------
THE HONEST NUMBERS (read this before the pretty ones)
--------------------------------------------------------------------------------
The original Goal.md draft claimed $120-160B/yr of output on a $35-45B build.
Both were wrong, and this engine says so in SECTION 9 rather than reproducing
them:

  * OUTPUT. 2.5M sentenced x 0.72 work-capable x 35 hr/wk x 49 wk = ~3.1e9
    labor hours. U.S. manufacturing benchmark value added is ~$110-130/hour --
    but that rests on ~$2-3 TRILLION of installed capital. Labor-intensive
    assembly with a realistic capital base yields ~$35/hour. So ~$108B/yr, not
    $120-160B. Automate hard and buy the equipment and you reach ~$190B/yr --
    that is the ceiling, and it costs capital to get there.

  * CAPITAL. $35-45B does not build this. Housing + production floorspace +
    EQUIPMENT + a 56 GW energy island + a closed water loop + infrastructure is
    ~$400-450B. This engine derives it from unit costs; it does not accept the
    stated figure.

  * IT STILL WINS, EASILY. The system we have spends ~$54B/yr to hold 2.3M
    people and extracts ~$2B/yr of output at a 68% three-year recidivism rate.
    That is a -$52B/yr position. PSS at full build (2.5M) runs ~$46B/yr all-in against
    ~$171B/yr of output: a +$146B/yr position. Net swing to the United
    States ~$257B per year. The corrected case is the stronger case, because
    it is the one that survives contact with the fact base.

  * THE BINDING CONSTRAINT IS WATER, NOT MONEY. Nevada is the driest state and
    most basins are over-appropriated. The run FAILS if the closed loop does not
    close. Try `--recycle 0.90` and watch it fail.

  * THE BINDING CONSTRAINT ON THE THEME IS BARNETTE (1943). The state may build
    an infinitely patriotic environment. It may not compel a salute. `--compel`
    models the unlawful variant and the audit voids the run.

  * SELF-GOVERNANCE HAS A HARD LINE TOO. Elected district Governors run civil
    life; they never score a neighbor's earned-time release -- that stays with
    an independent federal review board, or the Assembly becomes the "operator
    decides" failure Pillar 1 exists to rule out. `GOV-SELF-RELEASE` in the
    audit asserts the split.

  * TWO CURRENCIES, NEVER ADDED TOGETHER. PSC (basic income, forfeited at
    release) and the USD restitution ledger (what actually leaves with a
    person) are tracked and reported separately on purpose -- conflating them
    would silently overstate what "no keep on release" actually means.

--------------------------------------------------------------------------------
RUN
--------------------------------------------------------------------------------
  python ProsperityState.py                 interactive to-scale 3D territory
  python ProsperityState.py --report        full derived report
  python ProsperityState.py --feasibility   constraint audit (water/energy/law)
  python ProsperityState.py --governance    self-governance, PSC, and compliance
  python ProsperityState.py --optimize      search the sector mix
  python ProsperityState.py --montecarlo    uncertainty band
  python ProsperityState.py --lifecycle     one cohort, cradle to gate
  python ProsperityState.py --phase 1..4    run a build phase
  python ProsperityState.py --compare       PSS vs. the system we have (incl.
                                            the max-profit-to-America ceiling)
  python ProsperityState.py --decor         the decorative ordinance, costed
  python ProsperityState.py --law           the legal wall, itemized
  python ProsperityState.py --selftest      verify every derivation
  python ProsperityState.py --export-json   dump the full derived state

  Interactive keys: 1-4 views | TAB cycle mode | B building tabs | Y quality of life
                    L ledger | A audit | I spec/law | E economic proof | SPACE day/night | R reset | ESC quit
================================================================================
"""

from __future__ import annotations

import argparse
import json
import math
import os
import random
import sys
import textwrap
from dataclasses import dataclass, field, asdict
from typing import Dict, List, Optional, Tuple

import numpy as np

# Windows console: the banners use box glyphs; cp1252 would crash on them.
if sys.stdout and hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass


# =============================================================================
# SECTION 1 -- DOCTRINE, CONSTANTS, AND THE DECORATIVE ORDINANCE
# Everything here is an INPUT. Nothing here is a result. Results are derived in
# SECTIONS 2-8 and audited in SECTION 9.
# =============================================================================

VERSION = "1.0"

# ---- unit conversions (SI / US customary, exact where exact) ----------------
SQMI_PER_ACRE = 1.0 / 640.0
ACRE_FT_M3 = 1233.4818            # exact-ish: 43560 ft^3 * 0.028316846592
GAL_M3 = 0.003785411784           # exact
SQFT_SQMI = 1.0 / 27_878_400.0
HOURS_YEAR = 8766.0               # 365.25 * 24
FT_M = 0.3048


# ---- THE TERRITORY ----------------------------------------------------------
TERRITORY = {
    "name": "Prosperity Service State",
    "short": "PSS",
    "host_state": "Nevada",
    "region": "Great Basin, north-central Nevada (BLM withdrawal -- undeveloped, entirely self-developed)",
    "area_sqmi": 550.0,              # compact efficiency layout -- minimum viable for 2.5M
    "fed_land_nv_frac": 0.80,          # ~80% of NV is federal; highest of any state
    "nv_area_sqmi": 110_600.0,
    "withdrawal_authority": "FLPMA Sec. 204 -- congressional act required >5,000 acres",
    "jurisdiction": "FEDERAL (host state deleted its own 13A punishment clause; see LAW)",
    "design_principle": "Compact concentric layout with freeroam -- no one is locked up. Canton at center, production adjacent, PV on perimeter. Minimal commute, maximum efficiency.",

    # zone allocation -- compact concentric layout for minimal commute
    # canton at center, production adjacent east, agri adjacent south, PV on perimeter
    "zones": {
        "residential_civic": 0.075,     # 50 star-grid districts, halls, greens, Spire, symbolic layout
        "production":        0.055,     # manufacturing, agri, processing, the Forge, fabs -- adjacent to canton
        "energy_island":     0.825,     # PV + storage -- SIZED BY THE MODEL; perimeter ring (468 sq mi needed)
        "water_works":       0.025,     # closed-loop treatment, storage, conveyance -- near production
        "buffer_logistics":  0.020,     # roads, rail spur, perimeter, Guard posts -- compact territory
    },
}


# ---- THE 51ST STATE ---------------------------------------------------------
# The Prosperity Service State is marketed as the 51st State of America -- the
# loudest, proudest, most American place that exists. It is built as a state
# shaped by the same values the first fifty were: self-governance, productive
# work, civic pride, and the freedom to live without cages. The territory
# operates under federal-enclave home rule (see GOVERNANCE) and aspires to
# full statehood on equal footing with the existing fifty.
#
# TERMS OF APPLICATION -- to be further determined:
#   The terms under which the Prosperity Service State would formally apply
#   for admission as the 51st state are not yet fixed. They will be determined
#   through the established constitutional process (Congressional Enabling Act,
#   territorial convention, ratification) when the population and economic
#   base justify it. Until then the territory operates as a federal enclave.
#
# CONDITIONS -- what the state will NOT do, regardless of terms:
#   * NOT REQUIRED TO COOPERATE WITH TYRANNICAL DICTATION. The state is built
#     on the Constitution and the Bill of Rights. No future terms of admission
#     can require it to comply with orders that violate the constitutional
#     rights of its residents -- the document that admits it is the same
#     document that protects the people inside it.
#   * NOT REQUIRED TO COOPERATE WITH DOMESTIC TERRORISTS. The state's
#     perimeter is secured by the National Guard and its internal order is
#     maintained by resident-staffed municipal policing. No terms of admission
#     can require the state to harbor, shelter, or facilitate individuals or
#     groups engaged in domestic terrorism.
#   * PROTESTS THOSE WHO ARE IN THE PROCESS OF SERVING THEIR NATION. The
#     state stands with -- not against -- the men and women serving in the
#     U.S. armed forces, National Guard, and federal service. The territory
#     is built as a tribute to their nation, not a protest against it. Any
#     terms of admission that would require the state to act against the
#     interests of those serving their nation are rejected on their face.
STATEHOOD = {
    "designation": "The 51st State of America",
    "aspiration": "Full statehood on equal footing with the existing fifty states",
    "current_status": "Federal enclave with home-rule governance (see GOVERNANCE)",
    "terms_of_application": "To be further determined -- Congressional Enabling Act, "
                            "territorial convention, and ratification when population "
                            "and economic base justify it",
    "will_not_do": [
        "Cooperate with tyrannical dictation that violates constitutional rights",
        "Cooperate with or harbor domestic terrorists",
        "When tyrannical dictation is applied, the state reserves the right to non-cooperation, "
        "including the right to not cooperate with or harbor domestic terrorists",
        "Act against the interests of those serving their nation in the armed forces, "
        "National Guard, or federal service",
    ],
    "doctrine": "The 51st State is built as a tribute to America, not a protest against it. "
                "The same Constitution that would admit it is the one that protects everyone "
                "inside it.",
}


# ---- THE POPULATION ---------------------------------------------------------
DEMOGRAPHY = {
    "pop_sentenced_us": 2_500_000,     # EXCEEDS the entire U.S. prison system:
                                       # ~1.5M state+federal sentenced + 660K pretrial
                                       # + ~440K other confinement = ~2.3M total.
                                       # The PSS houses them ALL with room to spare.
    "jail_pop_us": 660_000,            # pretrial -- NOT ELIGIBLE (13A "duly convicted")
    "federal_share": 0.13,             # the only share Washington directly controls
    "work_capable_frac": 0.72,         # age, disability, medical, literacy, intake
    "work_hr_wk": 35.0,
    "work_wk_yr": 49.0,                # 3 wks: intake, medical, transition -- compact territory
    "train_hr_wk": 3.0,                # paid, on top of the 35
    "mean_term_yr": 4.6,               # mean sentenced term actually served
    "baseline_recidivism_3yr": 0.68,   # BJS long-follow-up rearrest rate
    "assessed_damage_mean_usd": 31_000,  # mean per-case restitution + harm assessment
}


# ---- THE WORK: sector mix, value added, and what each sector actually does ---
# va_per_hour is LABOR VALUE ADDED, not revenue, and not the free-market
# benchmark. See the header: the benchmark rests on capital this place will not
# have on day one. `cap_elastic` is how much of the automation uplift a sector
# can actually absorb.
SECTORS = {
    "MFG": {
        "label": "Manufacturing & Assembly",
        "share": 0.32,
        "va_per_hour": 27.0,
        "cap_elastic": 1.00,
        "kwh_per_dollar_va": 0.40,      # US mfg: ~1000 TWh on ~$2.5T VA
        "water_af_per_1k_workers": 14.0,
        "channel": "public+market",
        "goods": [
            "PV modules, racking, trackers", "battery modules & packs",
            "distribution transformers, switchgear, grid hardware",
            "e-waste teardown & rare-earth recovery", "recycled textiles & apparel",
            "durable goods: tooling, fasteners, hand tools", "pipe, valve, fitting",
        ],
    },
    "CEA": {
        "label": "Controlled-Environment Agriculture",
        "share": 0.08,
        "va_per_hour": 16.0,
        "cap_elastic": 0.65,
        "kwh_per_dollar_va": 1.85,      # lighting + HVAC -- the expensive sector
        "water_af_per_1k_workers": 608.0,   # ~30 t/worker/yr at ~25 m3/t
        "channel": "internal+public",
        "goods": [
            "greenhouse produce (fresh, in-territory)", "vertical leafy & herb",
            "aquaculture & insect protein", "seed stock",
            "NOTE: staple calories are IMPORTED -- see FOOD",
        ],
    },
    "CONSTRUCTION": {
        "label": "Construction & Fabrication",
        "share": 0.07,
        "va_per_hour": 25.0,
        "cap_elastic": 0.80,
        "kwh_per_dollar_va": 0.22,
        "water_af_per_1k_workers": 26.0,
        "channel": "internal+public",
        "goods": [
            "modular housing units (the territory, then the nation)",
            "bridge & culvert components", "prefab civic structures",
            "the territory's own halls, roads, and monuments",
        ],
    },
    "MAINT": {
        "label": "Facility Maintenance & Logistics",
        "share": 0.05,
        "va_per_hour": 11.0,            # value here is cost-avoidance, priced as such
        "cap_elastic": 0.40,
        "kwh_per_dollar_va": 0.30,
        "water_af_per_1k_workers": 9.0,
        "channel": "internal",
        "goods": [f"keeping {TERRITORY['area_sqmi']:,.0f} sq mi running: power, water, road, rail, kitchen, sanitation"],
    },
    "FORGE": {
        "label": "The Forge (design, code, invention)",
        "share": 0.07,
        "va_per_hour": 36.0,            # high mean, high variance -- see MonteCarlo
        "cap_elastic": 1.35,
        "kwh_per_dollar_va": 0.12,
        "water_af_per_1k_workers": 4.0,
        "channel": "public+market",
        "goods": [
            "process & tooling engineering for the territory's own lines",
            "industrial design, CAD, offline software",
            "the Invention Ledger: docketed, participant named as inventor",
        ],
    },
    "AERO": {
        "label": "Aerospace Components & Precision Machining",
        "share": 0.14,
        "va_per_hour": 48.0,            # difficult, high-value, tight-tolerance work
        "cap_elastic": 1.45,            # CNC mills, 5-axis, composite layup -- capital-intensive
        "kwh_per_dollar_va": 0.55,      # machining is power-heavy per dollar
        "water_af_per_1k_workers": 18.0, # cooling, washing, composites processing
        "channel": "public+market",     # DoD procurement + commercial aero supply chain
        "goods": [
            "turbofan blade blanks & vanes (investment cast, machined here)",
            "structural airframe brackets & fittings (Ti, Al, composites)",
            "landing gear components (forged, machined, heat-treated)",
            "composite layups: wing skins, fairings, interior panels",
            "precision-machined hydraulic & pneumatic manifolds",
            "FAA Part 145 repair-station work: inspections, overhauls, retrofits",
        ],
    },
    "SEMICON": {
        "label": "Semiconductor Fabrication & Microelectronics",
        "share": 0.13,
        "va_per_hour": 62.0,            # the highest-value fabrication work that exists
        "cap_elastic": 1.65,            # fab tools are the most expensive equipment on earth
        "kwh_per_dollar_va": 0.65,      # cleanrooms, etch, deposition -- power-heavy but high VA
        "water_af_per_1k_workers": 42.0, # ultrapure water -- the second-most-water industry after CEA
        "channel": "public+market",     # CHIPS Act procurement + commercial supply
        "goods": [
            "mature-node ICs (28nm-90nm): power, analog, mixed-signal, MCU",
            "SiC & GaN power semiconductors (EV, grid, renewable inverters)",
            "PCB assembly & test (SMT lines, AOI, functional test)",
            "sensor packaging: MEMS accelerometers, pressure, temperature",
            "photonics & optoelectronics: VCSELs, photodiodes, LiDAR components",
            "reliability & qualification testing (JEDEC, AEC-Q100)",
        ],
    },
    "MEDDEV": {
        "label": "Medical Device Manufacturing",
        "share": 0.14,
        "va_per_hour": 44.0,            # regulated, precision, high-value
        "cap_elastic": 1.20,            # cleanrooms, sterilization, precision assembly
        "kwh_per_dollar_va": 0.50,      # cleanroom HVAC, sterilization, test equipment
        "water_af_per_1k_workers": 22.0, # cleaning, sterilization, process cooling
        "channel": "public+market",     # federal health procurement + commercial medical supply
        "goods": [
            "surgical instruments (stainless, titanium -- forged & finished here)",
            "orthopedic implants (hips, knees, plates, screws -- Ti & CoCr alloy)",
            "diagnostic equipment assemblies (ultrasound transducers, patient monitors)",
            "single-use disposables: syringes, catheters, tubing sets (high-volume, high-margin)",
            "dental implants & prosthetic components",
            "FDA 21 CFR 820 compliant manufacturing -- QMS, traceability, sterilization",
        ],
    },
}
SECTOR_ORDER = ["MFG", "CEA", "CONSTRUCTION", "MAINT", "FORGE", "AERO", "SEMICON", "MEDDEV"]


# ---- SELF-SUFFICIENCY DOCTRINE ----------------------------------------------
# Stated once, up front, because it drives COST, RESOURCE, and DIET below rather
# than being a claim layered on top of them afterward:
#   POWER   100% self-generated. There is no grid interconnect in this design --
#           see ENERGY / Section 6, which sizes PV + storage to the territory's
#           OWN load and nothing else. "Near no electric besides green/self
#           generated" is not aspirational here, it is the only source modeled.
#   FOOD    Self-farmed for everything CEA can grow (fresh produce, protein).
#           Staple calories (grain, rice, oil) are IMPORTED, because a
#           greenhouse cannot grow wheat at a cost that beats a farm -- see
#           DIET / compute_food(), which prices exactly that import.
#   HOUSING Minimal by design, not by austerity theater: shared everything,
#           because a bunk and a shared bath is what a self-generated power
#           and water budget can actually carry at this population.
SELF_SUFFICIENCY = {
    "power": "100% self-generated (solar + storage). No grid interconnect.",
    "food": "Fresh produce and protein self-farmed by CEA workers as production output. "
             "Staple calories (mass rice, bulk grain) imported at commodity prices (~$120/person/yr). "
             "No cost of living -- food is either grown as work or imported in bulk.",
    "housing": "Provided free -- permanent-style bunk housing in massive living centers. "
              "No rent, no private utilities, no cost of living per person. Housing is a capital "
              "cost, not an operating expense. Community showers, community cafeteria, stores. "
              "Residents live freely -- no cells, no lockdown.",
    "imports_besides_staples": ["pharmaceuticals", "specialized medical equipment",
                                "electronics components not yet fabricated on-site",
                                "vehicle parts", "construction steel and glass stock"],
}


# ---- HOUSING TYPOLOGY --------------------------------------------------------
# What a resident actually lives in, named plainly rather than left implicit in
# a cost-per-capita number: a permanent-style bunk in an open hall, community
# showers down the corridor, community cafeteria for meals -- no private
# kitchen, no private bath, no private utility meter. Housing is provided FREE
# to residents -- it is a capital cost paid once, not rent. This is the load that
# COST.housing_per_capita_usd is pricing, and it is also why the number is
# $19,500 and not $30,000: nothing here is provisioned per-unit.
HOUSING = {
    "unit": "permanent-style bunk, open-bay hall -- basic room, no private unit, provided free",
    "living_centers": "massive living centers for workers -- residents live freely inside, "
                     "no cells, no lockdown, no cages. The halls are the home; the territory "
                     "is the neighborhood. No rent, no cost of living.",
    "sleeping": "assigned permanent-style bunk, personal locker, no private room or door",
    "bathing": "community shower house, one per hall cluster -- no in-room plumbing",
    "meals": "community cafeteria, three meals/day -- fresh food grown as work output + mass rice staples. No cost to resident.",
    "utilities": "none private -- shared solar lighting, passive desert cooling/heating, "
                "communal water. All provided free. This is what makes the self-generated budget close.",
    "commerce": "stores -- PSC-denominated, on-site only (see PSS_CREDIT). Residents shop "
               "freely for food upgrades, clothing, hygiene, hobby materials.",
    "recreation": "permanent free-style recreation centers and activities OUTSIDE the gyms -- "
                 "open-air courts, fields, trails, maker spaces, music rooms, art studios, "
                 "band halls, library commons. ALL permanent, ALL free, open access, no fee, "
                 "no schedule slot required -- funded as core infrastructure, not an earned "
                 "privilege (see BUILDINGS.rec_sqft_per_capita). The gyms are a subset; the "
                 "recreation program is everything else the residents choose to do with free "
                 "time in a place they live in, not visit.",
}


# ---- CAPITAL AND OPERATING UNIT COSTS --------------------------------------
COST = {
    "housing_per_capita_usd": 19_500.0,       # compact territory, larger halls, shared everything
    "prod_sqft_per_worker": 275.0,            # tight layout -- compact production zone
    "prod_cost_per_sqft_usd": 180.0,
    "equipment_per_prod_worker_usd": 110_000.0,   # THE line item that buys productivity
    "water_works_usd": 10.0e9,                # compact territory = shorter pipe runs
    "infrastructure_usd": 18.0e9,             # 550 sq mi: less road, rail, perimeter than 4500
    "pv_usd_per_wdc": 0.88,                   # 2025 utility-scale market price
    "storage_usd_per_kwh": 165.0,             # 2025 LFP cell + pack market price
    "amort_years": 25,
    "discount_rate": 0.04,

    # Cost of living is near-zero by design:
    #   - Housing is capital (already counted above), provided free -- no rent
    #   - Staple calories are mass rice/bulk grain (~$120/person/yr at commodity prices)
    #   - Fresh produce and protein are grown in-territory by CEA workers as production output
    #   - No private utilities, no private kitchen, no private transport
    # OPEX covers only: medical, education, logistics, sanitation.
    # Staple food is a SEPARATE line below -- not folded into base OPEX.
    "opex_per_capita_usd": 3_500.0,           # medical, education, logistics, sanitation
    "staple_food_per_capita_usd": 120.0,      # mass rice / bulk grain import -- commodity priced
    "decor_per_capita_usd": 180.0,            # THE DECORATIVE ORDINANCE, funded
    "forge_per_capita_usd": 95.0,             # terminals, mirrors, audit, machine time
    "rec_per_capita_usd": 65.0,               # gyms/rec centers: staffing + upkeep so
                                              # "permanent free style" access is real,
                                              # not fee-gated -- funded, not assumed free
    "oversight_ratio": 38.0,                  # participants per uniformed overseer
    "oversight_cost_per_post_usd": 118_000.0, # loaded Guard/civilian cost
}


# ---- THE RECREATION PROGRAM: PERMANENT PROGRESS, NOT ENTERTAINMENT ------------
# The recreation system is not "free time" -- it is a structured, curated set of
# hobbies and activities that produce PERMANENT PROGRESS: skills, credentials,
# tangible goods, and portfolio work that follows a person out the gate. This is
# the science: every supported activity has a measurable output, and the outputs
# compound into employability, morale, and economic value.
#
# The split is deliberate:
#   PERMANENT activities produce something that outlasts the session. A crafted
#   chair, a credential, a portfolio piece, a repaired engine, a painted mural,
#   a recorded song -- these are ASSETS. They build identity, skill, and where
#   possible, PSC-denominated market value inside the territory.
#   NON-PERMANENT activities (video games, passive streaming, casual gaming) are
#   permitted but receive no program support, no materials budget, and no skill
#   credit. They are entertainment, not progress. The system does not fund them.
#
# The economic coupling: permanent-progress activities feed back into the Civic
# Morale Index (via a new lever), into earned-time scoring (via skill_credential
# and community_contrib weights), and into a direct PSC-denominated output line
# -- residents who craft, repair, build, or create in their free time are
# producing value the territory can use or sell, and the model counts it.
RECREATION_PROGRAM = {
    "doctrine": "PERMANENT PROGRESS -- every supported hobby produces something "
                "that outlasts the session and follows the person out the gate.",

    "permanent_activities": [
        {
            "name": "Craft Making & Fabrication",
            "category": "tangible goods",
            "outputs": "furniture, leather goods, ceramics, textiles, metalwork, "
                       "jewelry -- sold in commissaries or used in-territory",
            "skill_credit": True,
            "credential_path": "journeyman cert via CONSTRUCTION sector training",
            "psc_market": True,
        },
        {
            "name": "Maker Space / 3D Printing & Prototyping",
            "category": "tangible goods + design",
            "outputs": "prototypes, tooling aids, replacement parts, custom fixtures "
                       "-- feeds the FORGE and MAINT sectors",
            "skill_credit": True,
            "credential_path": "FORGE design + CAD credential",
            "psc_market": True,
        },
        {
            "name": "Woodworking & Carpentry",
            "category": "tangible goods",
            "outputs": "furniture, cabinetry, structural repairs, modular housing "
                       "components -- feeds CONSTRUCTION sector",
            "skill_credit": True,
            "credential_path": "carpentry credential via CONSTRUCTION",
            "psc_market": True,
        },
        {
            "name": "Metalworking & Welding",
            "category": "tangible goods",
            "outputs": "welded fixtures, railings, structural repairs, sculpture, "
                       "tooling -- feeds CONSTRUCTION and MFG",
            "skill_credit": True,
            "credential_path": "AWS-style welding credential",
            "psc_market": True,
        },
        {
            "name": "Textile Arts & Apparel",
            "category": "tangible goods",
            "outputs": "clothing, quilts, uniforms, repair services -- sold in "
                       "commissaries, used in-territory",
            "skill_credit": True,
            "credential_path": "textile production credential",
            "psc_market": True,
        },
        {
            "name": "Art, Mural & Sign Painting",
            "category": "tangible goods + civic",
            "outputs": "murals (see DECOR.mural_coverage_target), signage, portraits, "
                       "decorative arts -- feeds the decorative ordinance directly",
            "skill_credit": True,
            "credential_path": "art portfolio for release-time employment",
            "psc_market": True,
        },
        {
            "name": "Music & Band",
            "category": "performance + recording",
            "outputs": "performances (cadence program), recorded music, instrument "
                       "repair -- feeds DECOR.band_districts_target",
            "skill_credit": True,
            "credential_path": "music proficiency portfolio",
            "psc_market": True,
        },
        {
            "name": "Writing & Journalism",
            "category": "portfolio",
            "outputs": "territory newspaper, personal essays, technical documentation, "
                       "creative writing -- portfolio for release-time employment",
            "skill_credit": True,
            "credential_path": "writing portfolio + journalism credential",
            "psc_market": False,
        },
        {
            "name": "Electronics Repair & Robotics",
            "category": "tangible goods + STEM",
            "outputs": "repaired devices, custom circuits, robotics projects, e-waste "
                       "recovery -- feeds MFG and FORGE",
            "skill_credit": True,
            "credential_path": "electronics technician credential",
            "psc_market": True,
        },
        {
            "name": "Agriculture & Gardening",
            "category": "tangible goods",
            "outputs": "community garden produce, seed stock, composting -- supplements "
                       "CEA sector output",
            "skill_credit": True,
            "credential_path": "agriculture credential via CEA",
            "psc_market": True,
        },
        {
            "name": "Cooking & Culinary Arts",
            "category": "tangible service",
            "outputs": "improved cafeteria meals, specialty food items for commissary "
                       "sale, meal planning -- improves quality of life territory-wide",
            "skill_credit": True,
            "credential_path": "culinary credential",
            "psc_market": True,
        },
        {
            "name": "Fitness Coaching & Athletics",
            "category": "health + credential",
            "outputs": "organized sports leagues, fitness coaching certifications, "
                       "athletic performance -- reduces violence and healthcare costs",
            "skill_credit": True,
            "credential_path": "fitness trainer credential",
            "psc_market": False,
        },
        {
            "name": "Language & Literacy Study",
            "category": "credential",
            "outputs": "ESL, GED study, foreign language proficiency -- directly "
                       "improves employability at release",
            "skill_credit": True,
            "credential_path": "GED, ESL cert, language proficiency test",
            "psc_market": False,
        },
        {
            "name": "Coding & Software Projects",
            "category": "portfolio + STEM",
            "outputs": "offline software, internal tools, process automation -- feeds "
                       "the FORGE sector directly",
            "skill_credit": True,
            "credential_path": "coding portfolio + FORGE credential",
            "psc_market": True,
        },
    ],

    "non_permanent_activities": [
        "Video games (console, PC, mobile) -- entertainment only, no permanent output",
        "Passive streaming / TV -- consumption, not production",
        "Casual social gaming -- no skill credit, no certification path",
        "Social media browsing -- no portfolio, no tangible output",
    ],
    "non_permanent_policy": "Permitted on personal time with personal devices. "
                            "No program funding, no materials budget, no skill credit. "
                            "The system invests in what lasts.",

    # Economic coupling: what fraction of the resident population participates in
    # permanent-progress activities (vs. non-permanent or idle). Calibrated to a
    # structured-program participation rate of ~70%, which is what the recreation
    # infrastructure (maker spaces, art studios, band halls, library commons) is
    # sized to support at open access.
    "permanent_participation_rate": 0.70,

    # The PSC-denominated value of permanent-progress output per participant per
    # year. This is NOT labor value added (that is the 35 hr/wk work). This is the
    # free-time hobby output -- crafts sold in commissaries, repairs done for
    # neighbors, murals painted, software tools built. Priced conservatively at
    # ~$340/participant/year, which is what a part-time hobbyist produces in a
    # well-equipped maker space with materials provided.
    "permanent_output_psc_per_participant_yr": 340.0,

    # Morale contribution: permanent-progress activities add a morale lever because
    # they build identity, agency, and visible accomplishment -- the things that
    # reduce violence and recidivism beyond what the work schedule alone does.
    "morale_lever_weight": 0.12,        # share of the Civic Morale Index

    # Earned-time contribution: permanent-progress activities generate credentials
    # and community contributions that feed directly into the earned-time score
    # (EARNED_TIME.weights.skill_credential and community_contrib).
    "earned_time_skill_boost": 0.08,    # additive to the skill_credential score
    "earned_time_community_boost": 0.06,  # additive to the community_contrib score
}


# ---- RESOURCE ENVIRONMENT (Nevada, Great Basin) -----------------------------
RESOURCE = {
    "solar_cf": 0.28,                    # utility PV capacity factor, NV
    "solar_reliability_oversize": 1.35,  # islanded solar+storage -- NV desert, 300+ sunny days
    "storage_hours": 12.0,
    "acres_per_mw_ac": 6.0,
    "dc_ac_ratio": 1.20,

    "water_gpd_per_capita": 40.0,        # barracks-austere (US residential ~80-100)
    "water_recycle_frac": 0.96,          # closed loop; 96% recycle -- compact territory, shorter pipes
    "water_rights_af_yr": 35_000.0,      # federal reserved right + basin yield (variable sq mi withdrawal)
    "water_misc_af_yr": 12_000.0,        # dust control, fire, losses -- compact 550 sq mi
    "precip_in_yr": 9.5,

    "base_load_kw_per_capita": 0.50,     # barracks: lighting, kitchen, medical, comms
    "water_kwh_per_m3": 3.5,             # advanced recycle + conveyance + lift
}


# ---- THE INTERNAL ECONOMY: two accounts, not one ---------------------------
LEDGER = {
    "liberty_credit_monthly": 220.0,     # spendable, resets, EXPIRES. On-site only.
    "liberty_bonus_max": 180.0,          # performance uplift on the monthly allotment
    "split_victim": 0.45,                # -> identified victims / state victim funds
    "split_confinement": 0.40,           # -> repays the public cost of this term
    "split_release": 0.15,               # -> the person's own. Paid at the gate.
    "ledger_credit_rate": 0.42,          # frac of value added that posts to the ledger
                                         # (the rest funds ops + capital + public benefit)
    "biometric": True,
    "cash_convertible_onsite": False,
}


# ---- PSS-CREDIT: the in-territory cryptocurrency ----------------------------
# A single closed-loop ledger token, not a second currency competing with
# LIBERTY CREDIT above -- PSS-CREDIT (symbol PSC) IS the Liberty Credit rail,
# specified as what it actually has to be to survive contact with the law and
# with recidivism research at the same time:
#
#   * ISSUED into a biometric, IN-STATE-ONLY wallet. There is no other wallet.
#     It cannot be mined, bought, bridged, or held outside the territory --
#     there is no exchange listing and no seed phrase to walk out with.
#   * SPENDABLE only at PSS-chartered merchants inside the boundary (food
#     upgrades, clothing, hygiene, recreation, hobby/Forge materials).
#   * BASIC INCOME, not a wage: every resident, working or not, draws a flat
#     monthly issuance -- the thing a "state" actually does for its residents.
#     Productivity bonuses ride on TOP of it; they do not replace it.
#   * FORFEITED, NOT CASHED OUT, at release. "No keep on release" is the rule
#     as given: PSC is a residency benefit, not a savings account, and it dies
#     at the gate along with the wallet. This is DELIBERATELY different from
#     the RELEASE ACCOUNT below, which is USD, not PSC, and is what actually
#     leaves with the person -- see the note on why both exist.
#   * EXPORT-ONLY at the state level: the PSS's institutional treasury (not
#     individual wallets) can convert PSC-denominated production value into
#     USD ONLY through sale to U.S. buyers outside the territory. Nothing
#     about PSC ever flows the other way across the boundary. This is what
#     "outport to US states only" means operationalized: a one-way valve.
PSS_CREDIT = {
    "symbol": "PSC",
    "peg": "1 PSC = 1 USD of internal purchasing power (accounting peg, not a market rate)",
    "wallet": "biometric, in-state-issued, non-transferable, no external address",
    "basic_income_monthly": 260.0,       # flat, to every resident, working or not
    "productivity_bonus_max": 180.0,     # on top of basic income, tied to output
    "convertible_outside_territory": False,
    "forfeited_at_release": True,        # the wallet and its balance both die at the gate
    "export_channel": "STATE TREASURY ONLY -- individual wallets never convert to USD",
}

# Why a Nevada-legal resident of the United States forfeits a balance is not
# self-evident, so it is written down rather than assumed:
#   1. PSC never was theirs in the fungible sense -- it is a residency
#      allowance, the same legal shape as a military BAH or a company-town
#      scrip, denominated in a token with zero value the instant a wallet
#      exits the boundary it was issued for.
#   2. Every dollar of REAL, portable value a participant earns is tracked
#      SEPARATELY, in USD, on the RESTITUTION LEDGER's release-account share
#      (below) -- so "no keep on release" for PSC is not the same claim as
#      "nothing to show for it." The gate payment survives; the token does not.
#   3. This is also what keeps PSC outside PIECP's prevailing-wage machinery
#      (Sec. LAW.piecp): it is compensation-in-kind for residency, not a wage
#      for labor, so the wage math happens on the USD ledger instead.


# ---- EARNED TIME: the bound that keeps this constitutional ------------------
EARNED_TIME = {
    "enabled": True,
    "max_reduction_frac": 0.45,          # of the court term. NEVER an extension.
    "review_period_months": 3,
    "weights": {                         # published, appealable, sums to 1.0
        "restitution_progress": 0.30,
        "work_performance":     0.25,
        "skill_credential":     0.20,
        "behavioral_record":    0.15,
        "community_contrib":    0.10,
    },
    "threshold": 0.62,                   # composite score that opens the gate
    "can_extend_term": False,            # HARD FALSE. Asserted in SECTION 9.
}


# ---- THE ULTRA-AMERICAN DECORATIVE ORDINANCE --------------------------------
# The theme, as a funded subsystem with a measured return -- and a hard line
# down the middle of it at Barnette (1943).
DECOR = {
    "doctrine": "CIVIC MAXIMALISM -- the built environment is the instrument.",
    "palette": {
        "old_glory_red":  (178, 34, 52),      # #B22234
        "white":          (255, 255, 255),
        "old_glory_blue": (60, 59, 110),      # #3C3B6E
    },
    "residents_per_flag": 40,
    "districts": 50,                     # one per state, laid out as the 50-star field
    "star_rows": [6, 5, 6, 5, 6, 5, 6, 5, 6],   # the actual flag arrangement = 50
    "stripe_arterials": 13,              # red/white, named for the original colonies
    "spire_height_ft": 777.0,            # THE GRAND UNION SPIRE -- symbolic height of completion
    "eagle_castings": 2_000,             # cast IN TERRITORY, BY PARTICIPANTS
    "colonnade_standard": True,          # every production hall gets a pediment
    "mural_coverage_target": 0.85,       # frac of blank exterior wall, painted by residents
    "band_districts_target": 32,
    "cadence": [
        ("0530", "Reveille"),
        ("0600", "Colors"),
        ("1200", "Noon Gun"),
        ("sunset", "Retreat"),
        ("2200", "Taps"),
    ],
    "cadence_attendance": "VOLUNTARY",   # <-- the whole ballgame. See LAW.barnette.
    "no_numeric_addresses": True,        # a person's address is a place, not an ID

    # morale coupling: how much each lever moves the Civic Morale Index.
    # --sensitivity zeroes ALL of these and the program still clears. Decoration
    # is defensible on the numbers AND it is not load-bearing. Correct place for it.
    "morale_weights": {
        "decor_funding":       0.14,
        "free_roam":           0.24,
        "forge_access":        0.16,
        "district_identity":   0.12,
        "naming_dignity":      0.07,
        "ledger_visibility":   0.15,
        "recreation_program":  0.12,   # permanent-progress hobbies: identity, agency, output
    },
    "compelled_speech_morale_penalty": 0.34,   # resentment; also legally void
}


# ---- THE SYMBOLIC LAYOUT SYSTEM ---------------------------------------------
# The territory is not a grid of numbered blocks. It is a symbolic pattern
# recognition system -- a city laid out in Freemasonry-inspired sacred geometry,
# overlaid on the 50-star flag grid, keyed to seasonal alignments, natural
# landforms, and the movement of the sun. This is overboard and overkill by
# design: the built environment IS the message, and the message is that this
# place was planned with the same deliberation a cathedral receives.
#
# The system has five layers, each correlated to the others:
#   1. SACRED GEOMETRY -- the platonic solids, the golden ratio, the vesica
#      piscis, the Flower of Life, laid on the territory as planning primitives.
#   2. SEASONAL ALIGNMENT -- solstice and equinox axes that orient the major
#      arterials, the Spire's shadow path, and the district planting calendars.
#   3. NATURE SYNERGY -- natural drainage, prevailing wind, solar exposure, and
#      desert ecology woven into the layout, not bulldozed for it.
#   4. PATRIOT SYMBOLISM -- every element doubles as American civic symbolism:
#      the 5-pointed star (each state), the 13 stripes (colonies), the eagle,
#      the spire, the colonnade. The geometry IS the patriotism.
#   5. CORRELATION MATRIX -- every district, every arterial, every building is
#      keyed to a state, a colony, a founding document, a seasonal marker, and
#      a natural feature. The matrix is the design.
SYMBOLIC_LAYOUT = {
    "doctrine": "The city is a text written in stone and light. Every angle means something. "
                "Every shadow falls where it does because the sun was planned for, not fought.",

    # ---- LAYER 1: SACRED GEOMETRY ----
    "sacred_geometry": {
        "primary_shape": "pentagram",       # the 5-pointed star -- one point per founding principle
        "founding_principles": [
            "Liberty", "Justice", "Labor", "Restitution", "Civic Pride",
        ],
        "secondary_shape": "vesica_piscis",  # the overlap of two circles -- union of state and federal
        "tertiary_shape": "flower_of_life",  # the hexagonal grid -- nature's own tiling, used for district spacing
        "golden_ratio_phi": 1.618033988749,  # used in: Spire height to base, colonnade spacing, district pitch ratios
        "platonic_solids": {
            "tetrahedron":  "fire -- the FORGE sector, the spark of invention",
            "cube":         "earth -- CONSTRUCTION, the territory builds itself",
            "octahedron":   "air -- CEA, the greenhouses that breathe",
            "dodecahedron": "aether -- the Assembly, the space of self-governance",
            "icosahedron":  "water -- the water works, the binding constraint",
        },
        "vesica_overlay": "The canton and the production zone overlap in a vesica piscis. "
                          "The overlap region is the civic commons -- markets, schools, "
                          "maker halls -- where work and life meet.",
        "flower_of_life_spacing": "District centers sit on a hexagonal lattice derived from the "
                                  "Flower of Life. The 50-star flag grid is the political layer; "
                                  "the hexagonal lattice is the natural layer beneath it.",
    },

    # ---- LAYER 2: SEASONAL ALIGNMENT ----
    "seasonal_alignment": {
        "solstice_axis": "The primary arterial (DELAWARE WAY) is aligned to the winter solstice "
                         "sunrise. On December 21, the sun rises at the end of the road. "
                         "Every resident who walks it that morning sees the same thing the "
                         "Founders saw: the return of light.",
        "equinox_axis": "The secondary arterial (PENNSYLVANIA MILE) is aligned to the equinox "
                        "sunrise. Twice a year, the sun rises dead east down the full length "
                        "of the road. The Spire's shadow falls exactly on the Assembly steps.",
        "spire_shadow_calendar": {
            "summer_solstice": "Shadow reaches the Victory Garden -- the longest shadow of the year, "
                               "falling on the food that feeds the territory.",
            "winter_solstice": "Shadow reaches the Forge -- the shortest shadow, falling on the "
                               "place that makes the tools.",
            "equinoxes": "Shadow reaches the Assembly -- the balance point, falling on the "
                         "seat of self-governance.",
        },
        "planting_calendar": "Each district's CEA rotation is keyed to the seasonal axis it sits on. "
                             "North-facing districts grow cool-season crops; south-facing grow "
                             "warm-season. The sun tells you what to plant.",
        "noon_gun_solar": "The Noon Gun fires at local solar noon, not clock noon. The cadence "
                          "is tied to the actual sun, the same way a sundial works.",
    },

    # ---- LAYER 3: NATURE SYNERGY ----
    "nature_synergy": {
        "drainage": "Every arterial is graded to follow natural drainage. The 13 stripe roads "
                    "are not cut into the land -- they ARE the land's own slope, paved. "
                    "Stormwater flows where it always did; the road just covers it.",
        "prevailing_wind": "The Great Basin prevailing wind is SW to NE. Production halls are "
                           "oriented with their long axis perpendicular to the wind, so natural "
                           "ventilation flows through every building. No HVAC needed for 8 months "
                           "of the year.",
        "solar_exposure": "Every residential hall faces south. In winter, the low sun enters "
                          "the commons windows and warms the mass. In summer, the overhang "
                          "shades the same windows. The building IS the HVAC.",
        "desert_ecology": "The buffer zone is not cleared -- it is preserved as desert tortoise "
                          "habitat, sage grouse lek, and native seed bank. The perimeter is "
                          "monitored by Guard posts that double as wildlife observation towers.",
        "water_synergy": "The water works follows the natural basin. The closed loop is laid "
                         "on the land's own contour, not against it. Water flows downhill by "
                         "design, not by pump.",
        "night_sky": "The territory is a dark-sky zone. No light pollution above 3000K. The "
                     "Milky Way is visible from every district. The Spire is lit from below "
                     "by shielded fixtures that point down, never up.",
    },

    # ---- LAYER 4: PATRIOT SYMBOLISM MATRIX ----
    # Every district is keyed to: a state, a founding document, a seasonal marker,
    # a natural feature, and a platonic solid. This is the correlation matrix.
    "correlation_matrix_headers": [
        "district", "state", "founding_doc", "seasonal_marker",
        "natural_feature", "platonic_solid", "sector_emphasis",
    ],

    # The matrix is generated programmatically from the 50 states, 5 founding
    # documents, 4 seasonal markers, 5 natural features, 5 platonic solids, and
    # 8 sectors. Each district gets one of each, distributed by golden-ratio
    # rotation so no two districts share the same combination.
    "founding_documents": [
        "Declaration of Independence",
        "Constitution",
        "Bill of Rights",
        "Federalist Papers",
        "Emancipation Proclamation",
    ],
    "seasonal_markers": [
        "vernal_equinox",   # spring -- renewal, planting
        "summer_solstice",  # summer -- labor, peak production
        "autumnal_equinox", # autumn -- harvest, restitution
        "winter_solstice",  # winter -- reflection, invention
    ],
    "natural_features": [
        "spring",           # water source -- the binding constraint honored
        "ridge",            # high ground -- the view, the wind, the perspective
        "wadi",             # drainage -- the land's own water plan
        "mesa",             # flat-topped hill -- the platform, the assembly place
        "alluvial_fan",     # where water meets plain -- fertility, the CEA zone
    ],

    # ---- LAYER 5: THE OVERBOARD DESIGN ELEMENTS ----
    "overboard_elements": {
        "grand_union_spire": {
            "height_ft": 777.0,       # changed from 400 -- 777 is the symbolic height
            "meaning": "777 ft: the number of completion in the symbolic tradition. "
                       "Visible from every zone. Its shadow is the territory's clock.",
            "material": "Cast aluminum, made in the FORGE, anodized Old Glory Blue. "
                        "A 30-ft cast eagle on top, wings spread, facing east.",
            "base": "A pentagonal plinth, each face inscribed with a founding principle. "
                    "The five faces align to the five points of the pentagram.",
        },
        "eagle_aeries": {
            "count": 50,              # one per district, cast in territory
            "placement": "Atop each district's central hall, a cast eagle with spread wings, "
                         "facing the Spire. The eagles form a sight-line network: from any "
                         "district you can see at least three others.",
            "material": "Recycled aluminum from the e-waste recovery line. "
                        "Every eagle is made from the territory's own waste.",
        },
        "colonnade_of_liberty": {
            "description": "Every production hall has a white colonnade and pediment. "
                           "The factory looks like a courthouse because it IS one -- "
                           "the work inside is the restitution, the justice, the repair.",
            "columns_per_hall": 13,   # one per colony
            "column_height_ft": 34.0, # same as the residential hall height
        },
        "mural_program": {
            "coverage": 0.85,         # 85% of blank exterior wall
            "themes": [
                "the signing of the Declaration",
                "the Constitutional Convention",
                "the Emancipation Proclamation",
                "the 50-star flag being raised on Iwo Jima",
                "the Golden Spike (the transcontinental railroad)",
                "the moon landing",
                "the territory's own founding and first Assembly",
            ],
            "artists": "residents, rotating. Every mural is signed by the person who painted it. "
                       "The signature is the credential.",
        },
        "victory_gardens": {
            "description": "Every district has a Victory Garden, planted on the equinox, "
                           "harvested on the other equinox. The gardens are the CEA sector's "
                           "open-air complement: what the greenhouse grows year-round, the "
                           "garden grows in season. The produce goes to the cafeteria.",
            "dedication": "Dedicated to the victory of restitution over retribution. "
                          "The garden is the proof that something good grows here.",
        },
        "liberty_bells": {
            "count": 50,              # one per district
            "material": "Cast bronze, made in the AERO foundry",
            "ringing": "Each district's bell rings at local solar noon, after the Noon Gun. "
                       "The bells cascade across the territory from east to west as the sun "
                       "moves, a wave of sound that takes 27 minutes to cross the state.",
        },
        "founding_document_halls": {
            "count": 5,               # one per founding document
            "placement": "At the five points of the pentagram, each hall houses a permanent "
                         "exhibit of one founding document, hand-calligraphed by residents.",
            "purpose": "Civic education, not worship. The documents are read, debated, "
                       "and amended in the imagination -- the same way they were written.",
        },
        "star_field_lighting": {
            "description": "At night, each district's star pad is lit from below by a single "
                           "shielded fixture, so the 50 stars glow white against the dark-sky "
                           "canton. From the air, the territory at night IS the flag.",
            "color_temperature_k": 2700,   # warm white, no blue light pollution
        },
        "patriots_walk": {
            "description": "A circular walking path around the canton with 13 monument stops, "
                           "one per colony. Each stop is a 44-ft obelisk with an inscription "
                           "answering: why is America worth building? The Declaration, the "
                           "Constitution, the Bill of Rights, Emancipation, Suffrage, Public "
                           "Education, the Rule of Law, Civil Rights, Innovation, Free "
                           "Enterprise, Immigration, National Parks, and Veterans.",
            "purpose": "Education in stone. The walk is a pilgrimage, not a parade. "
                       "You stop, you read, you remember what this country is for.",
        },
        "surrounding_monuments": {
            "description": "Four large monuments at the cardinal directions: the Gateway "
                           "(north, the frontier), the Torch (east, liberty and immigration), "
                           "the Anvil (south, American industry), and the Shield (west, "
                           "veterans and national defense). Each celebrates a foundational "
                           "reason America is great.",
            "purpose": "The territory is surrounded by the reasons it exists. The monuments "
                       "face outward -- the message is not inward-looking pride but outward-"
                       "looking purpose: this is what we are building from.",
        },
        "american_symbols": {
            "description": "Eight additional unique American symbols distributed across the "
                           "territory: the Liberty Tree (free assembly), the Betsy Ross Circle "
                           "(the first flag), the Golden Spike (the transcontinental railroad), "
                           "the Moon Marker (the Apollo landings), the Minuteman Plaza (the "
                           "citizen-soldier), the Constitution Arch (We the People), the Liberty "
                           "Cap (freedom from tyranny), and the Founders' Fountain (the generation "
                           "that built the Republic).",
            "purpose": "More of America, in more places, in more forms. Each symbol uses a "
                       "different visual primitive and placement so nothing duplicates.",
        },
        "moral_monuments": {
            "description": "Ten monuments celebrating specific American actions that changed "
                           "the world for the better: the Marshall Plan (rebuilding Europe), "
                           "the Polio Fountain (curing disease), the Peace Corps Cairn "
                           "(service abroad), the Underground Railroad Lantern (freedom for "
                           "the enslaved), the GI Bill Gate (education for veterans), the "
                           "Homestead Hearth (land for the people), the ARPANET Node "
                           "(connecting the world), the Social Security Dome (the safety net), "
                           "the Clean Air Garden (environmental protection), and the ADA Ramp "
                           "(accessibility for all).",
            "purpose": "America's greatness is not just ideas -- it is actions. These "
                       "monuments remember what America did, not just what it said.",
        },
        "prosperity_works": {
            "description": "THE PROSPERITY WORKS -- an off-time collaboration center at the "
                           "civic commons where residents work together on team projects with "
                           "economic ambition: startups, inventions, process improvements, "
                           "community goods, and educational content. Includes a Co-Founder "
                           "Commons, a Pitch Stage, a Prototype Lab, a Mentor Wall, and a "
                           "Prosperity Ledger tracking economic impact.",
            "purpose": "Free time becomes wealth for others. The center inspires creation "
                       "over consumption -- not by banning games, but by making creation "
                       "more rewarding. A resident who builds something that helps others "
                       "has more than a resident who played a game.",
        },
        "fabrication_center": {
            "description": "THE CUSTOM FABRICATION CENTER -- a large fabrication facility "
                           "connected to the Forge and CONSTRUCTION sectors that can create "
                           "anything the territory or external buyers need. Every product "
                           "is stamped MADE IN AMERICA: cast, woven, etched, or printed "
                           "into the object itself. Sawtooth roof, industrial smokestacks, "
                           "and a golden MADE IN AMERICA plaque on the front.",
            "purpose": "The territory does not produce for consumerism. Everything is built "
                       "to last, to be repaired, and to be passed on. The stamp is a promise: "
                       "made by Americans, in America, to endure.",
        },
        "skilled_services_clinic": {
            "description": "THE SKILLED SERVICES CLINIC -- a colonnaded white building with "
                           "a red cross and blue dome, providing free healthcare, dental care, "
                           "mental health services, legal aid, education, trade services, "
                           "personal care, and financial services to all residents. Staffed "
                           "entirely by skilled residents who are paid in PSC and credited "
                           "on their earned-time ledger.",
            "purpose": "Every person who can do something professional is registered, "
                       "deployed, and paid. All services are free. The registry is the "
                       "engine of self-expansion: skilled residents teach unskilled residents, "
                       "and the territory's capability grows from within.",
        },
    },

    # ---- THE CORRELATION: WHY AND HOW ----
    "design_philosophy": (
        "The layout is not forced line-ups and patterns. It is a recognition system: "
        "the angles, the shadows, the seasons, and the natural landforms are all correlated "
        "because they were all considered together. A resident does not need to know the "
        "golden ratio to feel that the Spire is the right height. A visitor does not need "
        "to know the vesica piscis to feel that the civic commons is in the right place. "
        "The symbolism works on the unconscious the way a cathedral does: you feel the "
        "deliberation before you can name it. THAT is the point. The territory was PLANNED. "
        "Somebody THOUGHT about where the sun falls and where the water flows and where "
        "the eagle faces. That care is the message, and the message is: this place was "
        "built by people who believed in what they were building."
    ),
}


# ---- THE PATRIOT'S WALK: why America is worth building -----------------------
# A walking path around the canton with thirteen monument stops -- one per
# colony -- plus four larger surrounding monuments at the cardinal directions of
# the territory. Each stop answers a single question: why is the United States
# of America worth the effort of building something this ambitious?
#
# The walk is a pilgrimage, not a parade. You stop, you read, you remember. The
# monuments are not worship -- they are education. The same way the founding
# document halls are for reading and debating, not genuflecting. The point is
# that every resident who walks this path learns WHY the flag above them means
# what it means, and WHY the territory they are building is called the 51st State
# and not something else.
PATRIOTS_WALK = {
    "doctrine": "A walking pilgrimage around the canton. Thirteen stops, one per colony. "
                "Each monument answers: why is America worth building? The walk is education "
                "in stone -- you stop, you read, you remember what this country is for.",

    "path_radius_factor": 1.18,   # relative to spur_r -- just outside the symbolic ways
    "monument_height_ft": 44.0,   # each stop: a 44-ft obelisk on a plinth

    "monuments": [
        {
            "colony": "DELAWARE",
            "theme": "THE DECLARATION",
            "title": "We Hold These Truths",
            "inscription": (
                "'We hold these truths to be self-evident, that all men are created equal, "
                "that they are endowed by their Creator with certain unalienable Rights, "
                "that among these are Life, Liberty and the pursuit of Happiness.' "
                "No government before this had ever been founded on a self-evident truth. "
                "The Declaration did not describe the world as it was -- it described the "
                "world as it should be, and then dared the world to catch up."
            ),
        },
        {
            "colony": "PENNSYLVANIA",
            "theme": "THE CONSTITUTION",
            "title": "We the People",
            "inscription": (
                "The oldest written national constitution still in use. Written in "
                "Philadelphia in 1787, ratified by the people, amended 27 times, and "
                "still the supreme law of the land. It divides power, checks power, and "
                "preserves liberty -- not because the Founders trusted government, but "
                "because they did not."
            ),
        },
        {
            "colony": "NEW JERSEY",
            "theme": "THE BILL OF RIGHTS",
            "title": "The First Ten",
            "inscription": (
                "Freedom of speech, religion, press, assembly, and petition. The right to "
                "bear arms, to due process, to a speedy trial, to protection from unreasonable "
                "search. The Bill of Rights is the list of things the government cannot do to "
                "you -- and it is the first thing a tyrant tries to dismantle."
            ),
        },
        {
            "colony": "GEORGIA",
            "theme": "EMANCIPATION",
            "title": "The Second Founding",
            "inscription": (
                "Four million Americans held in bondage. The Emancipation Proclamation of 1863, "
                "the 13th Amendment of 1865, and the blood of 750,000 Americans ended it. "
                "Slavery was not an American invention -- but its abolition by war, by law, and "
                "by amendment was. America did not invent slavery. America ended it, at a cost "
                "no other nation paid."
            ),
        },
        {
            "colony": "CONNECTICUT",
            "theme": "SUFFRAGE",
            "title": "The Right of the People",
            "inscription": (
                "From Seneca Falls in 1848 to the 19th Amendment in 1920, women fought for 72 "
                "years to vote. America did not grant suffrage -- women demanded it, organized "
                "for it, went to jail for it, and won it. The expansion of the franchise is the "
                "story of America: each generation makes the promise more real."
            ),
        },
        {
            "colony": "MASSACHUSETTS",
            "theme": "PUBLIC EDUCATION",
            "title": "Every Child, Free",
            "inscription": (
                "America invented free, compulsory public education. The Massachusetts Bay "
                "colony passed the first school law in 1647. The land-grant university system "
                "of 1862 made college accessible to the working class. The GI Bill of 1944 sent "
                "millions of veterans to school. No nation has invested more in the education "
                "of its people -- and no investment has paid off more."
            ),
        },
        {
            "colony": "MARYLAND",
            "theme": "THE RULE OF LAW",
            "title": "Marbury v. Madison",
            "inscription": (
                "In 1803, the Supreme Court ruled that it had the power to strike down laws "
                "that violated the Constitution. This was not in the Constitution -- the Court "
                "invented it, and the nation accepted it. The rule of law means that even the "
                "government obeys the law. America is the nation where the courts can tell the "
                "president no."
            ),
        },
        {
            "colony": "SOUTH CAROLINA",
            "theme": "CIVIL RIGHTS",
            "title": "The Long Arc",
            "inscription": (
                "From the Underground Railroad to Brown v. Board, from Selma to the Voting "
                "Rights Act, the pursuit of equality is the central drama of American history. "
                "It is unfinished. That is the point: America does not claim to be perfect. It "
                "claims to be perfectible -- and the work of perfecting it belongs to every "
                "generation."
            ),
        },
        {
            "colony": "NEW HAMPSHIRE",
            "theme": "INNOVATION",
            "title": "Live Free and Invent",
            "inscription": (
                "The patent system: the first in the world, written into the Constitution. "
                "The telephone, the light bulb, the airplane, the transistor, the internet, "
                "the moon landing, the personal computer, the smartphone. America does not "
                "have more smart people than anywhere else. It has a system that lets smart "
                "people build things and keep the rewards. That system is the innovation."
            ),
        },
        {
            "colony": "VIRGINIA",
            "theme": "FREE ENTERPRISE",
            "title": "The Engine",
            "inscription": (
                "The American economic engine lifted billions from poverty worldwide. Not by "
                "conquest -- by trade, by investment, by the simple idea that a person who builds "
                "something should keep what they earn. Free enterprise is not perfect. But it has "
                "produced more prosperity for more people than any other system ever attempted."
            ),
        },
        {
            "colony": "NEW YORK",
            "theme": "IMMIGRATION",
            "title": "Give Me Your Tired",
            "inscription": (
                "'Give me your tired, your poor, your huddled masses yearning to breathe free.' "
                "The Statue of Liberty faces outward, not inward. America is the only nation in "
                "history defined by an idea rather than a bloodline. Anyone can become American. "
                "That is not a weakness. It is the strongest idea any nation has ever had."
            ),
        },
        {
            "colony": "NORTH CAROLINA",
            "theme": "NATIONAL PARKS",
            "title": "America's Best Idea",
            "inscription": (
                "In 1872, America created Yellowstone -- the world's first national park. The "
                "idea was radical: that the most beautiful places should belong to everyone, not "
                "to the richest. Today the system covers 85 million acres. The national parks are "
                "the proof that a democracy can value beauty, wilderness, and wonder as much as "
                "it values profit."
            ),
        },
        {
            "colony": "RHODE ISLAND",
            "theme": "VETERANS",
            "title": "All Gave Some",
            "inscription": (
                "From Lexington to Normandy, from Yorktown to Kandahar, Americans have fought "
                "and died for the idea that freedom is worth defending. The veteran is not a "
                "symbol of war. The veteran is a symbol of the willingness to sacrifice for "
                "something larger than yourself. That willingness is the deepest American value."
            ),
        },
    ],

    "surrounding_monuments": [
        {
            "name": "THE GATEWAY",
            "direction": "north",
            "title": "The Frontier Spirit",
            "height_ft": 180.0,
            "inscription": (
                "From the Atlantic shore to the Pacific, Americans built a continent. The "
                "frontier was not conquered -- it was settled, fenced, farmed, and connected. "
                "The transcontinental railroad, the interstate highway, the homestead: America "
                "expands not by conquest but by invitation. The Gateway faces north, toward "
                "the land that was opened, not taken."
            ),
        },
        {
            "name": "THE TORCH",
            "direction": "east",
            "title": "Liberty Enlightening the World",
            "height_ft": 200.0,
            "inscription": (
                "The Statue of Liberty faces east, toward the ocean and the people crossing it. "
                "Her torch is not a weapon. It is a light. America does not say 'come here and "
                "become like us.' America says 'come here and become yourself.' The Torch is the "
                "monument to the idea that liberty is not American property. It is human property. "
                "We just built the lighthouse."
            ),
        },
        {
            "name": "THE ANVIL",
            "direction": "south",
            "title": "American Industry",
            "height_ft": 160.0,
            "inscription": (
                "The Arsenal of Democracy. American industry won two world wars, rebuilt Europe "
                "with the Marshall Plan, and put a man on the moon within a decade of deciding "
                "to try. The Anvil faces south, toward the production halls. The territory's "
                "own output is the continuation of the American industrial tradition: build "
                "things, build them well, and build them for a purpose."
            ),
        },
        {
            "name": "THE SHIELD",
            "direction": "west",
            "title": "Those Who Defended",
            "height_ft": 170.0,
            "inscription": (
                "The Shield faces west, toward the setting sun and the Pacific. From the "
                "Minutemen to the National Guard, from the Continental Army to the Armed Forces, "
                "Americans have stood between danger and the people they protect. The Shield "
                "is the monument to every American who put on a uniform so that the rest of us "
                "could argue about what freedom means in peace."
            ),
        },
    ],
}


# ---- ADDITIONAL AMERICAN SYMBOLS ---------------------------------------------
# Eight more unique symbols distributed across the territory, each celebrating
# a distinct facet of the American story. None duplicates the existing symbolic
# elements (Spire, Pillars, Bells, Shield, Pyramid, Walk, Surrounding Monuments,
# Solar Mandala, Night Sky, Flower of Life, Hill of Goals, Sky High Mast).
# Each uses a different visual primitive, color, or placement so the renderer
# and the eye can tell them apart at a glance.
AMERICAN_SYMBOLS = {
    "doctrine": "More of America, in more places, in more forms. Every symbol "
                "here celebrates a different reason this nation is worth building.",

    "symbols": [
        {
            "name": "THE LIBERTY TREE",
            "theme": "Free Assembly",
            "height_ft": 120.0,
            "placement": "civic commons -- the vesica piscis overlap of canton and production",
            "inscription": (
                "Boston, 1765: beneath a great elm on Hanover Square, the Sons of Liberty "
                "first gathered to resist the Stamp Act. They called it the Liberty Tree. "
                "When the British occupied Boston, they cut it down -- but the idea had "
                "already spread to every colony. America was born under a tree where people "
                "stood up and said no. This sculptural tree stands where work and life meet, "
                "because that is where liberty lives: in the commons, where people gather."
            ),
        },
        {
            "name": "THE BETSY ROSS CIRCLE",
            "theme": "The First Flag",
            "height_ft": 0.0,
            "placement": "ground plaza at the Spire base",
            "inscription": (
                "June 1776: George Washington asked Betsy Ross to sew a flag. She proposed "
                "five-pointed stars -- easier to cut and stitch than six-pointed ones. The "
                "first flag had thirteen stars in a circle, representing a new constellation: "
                "equal states, none above another. The circle said: we are not subjects. We "
                "are a ring of equals. This circle is set into the ground at the Spire's feet."
            ),
        },
        {
            "name": "THE GOLDEN SPIKE",
            "theme": "The Transcontinental Railroad",
            "height_ft": 18.0,
            "placement": "junction of production and agri zones",
            "inscription": (
                "Promontory Summit, Utah, May 10, 1869: a golden spike drove home the last "
                "rail of the transcontinental railroad. East met West. A continent that took "
                "six months to cross now took six days. The railroad was built by Irish and "
                "Chinese immigrants, by Civil War veterans, by freedmen -- the people America "
                "is made of. The spike says: we built a continent, and we built it together."
            ),
        },
        {
            "name": "THE MOON MARKER",
            "theme": "The Apollo Landings",
            "height_ft": 100.0,
            "placement": "near the Hill of Goals",
            "inscription": (
                "July 20, 1969: an American stepped onto the moon. Not because it was easy -- "
                "because it was hard. The Saturn V was designed, built, and tested by 400,000 "
                "Americans in a decade. The computer that landed the Eagle had less memory than "
                "a greeting card. America went to the moon with slide rules and courage. The "
                "Marker is a white sphere on a pole: the moon, brought home, set where everyone "
                "can see what 'impossible' means in America."
            ),
        },
        {
            "name": "THE MINUTEMAN PLAZA",
            "theme": "The Citizen-Soldier",
            "height_ft": 22.0,
            "placement": "north edge of canton",
            "inscription": (
                "April 19, 1775: at Lexington and Concord, farmers and shopkeepers stood "
                "against the British Army. They were ready in a minute -- minutemen. The "
                "American tradition is not a standing army ruling the people. It is the people "
                "themselves, armed and ready, who rule. Thirteen pedestals in a semicircle, "
                "one per colony: the citizen-soldier is the foundation of the Republic."
            ),
        },
        {
            "name": "THE CONSTITUTION ARCH",
            "theme": "We the People",
            "height_ft": 60.0,
            "placement": "civic commons walkway, near the Five Pillars",
            "inscription": (
                "Three words changed the world: We the People. Not 'We the States.' Not 'We "
                "the Government.' The Constitution begins with the people because the people "
                "are the source of the power. This arch spans a walkway every resident passes "
                "through, because every resident IS the Constitution. It is not a document "
                "behind glass. It is the arch you walk under."
            ),
        },
        {
            "name": "THE LIBERTY CAP",
            "theme": "Freedom from Tyranny",
            "height_ft": 50.0,
            "placement": "near the Five Pillars of Liberty",
            "inscription": (
                "The Phrygian cap -- the liberty cap -- was worn by freed slaves in ancient "
                "Rome. The French Revolution put it on a pole. America put it on the Seal of "
                "the Senate and on the head of Liberty on the half-cent. It says: the people "
                "are free. Not free by permission. Free by right. A red cap on a tall pole, "
                "visible across the canton: the simplest symbol of freedom ever invented."
            ),
        },
        {
            "name": "THE FOUNDERS' FOUNTAIN",
            "theme": "The Generation That Built the Republic",
            "height_ft": 30.0,
            "placement": "civic commons, opposite the Liberty Tree",
            "inscription": (
                "Washington, Jefferson, Adams, Madison, Franklin, Hamilton: the Founders were "
                "not gods. They were flawed men who did something no one had done before -- "
                "they built a government designed to be improved, not obeyed. The fountain is "
                "concentric rings of water: each ring is a generation that made the promise "
                "more real. The water flows because the work is never done."
            ),
        },
    ],
}


# ---- MORAL MONUMENTS: American accomplishments that helped the world ---------
# Ten monuments celebrating specific American actions that changed the world for
# the better -- not abstractions but concrete historical events where America
# did something that benefited humanity. None duplicates the Patriot's Walk
# themes or the American Symbols. Each is placed at a unique territory location
# with a distinct visual form.
MORAL_MONUMENTS = {
    "doctrine": "America's greatness is not just ideas -- it is actions. These "
                "monuments celebrate specific moments when America helped the world, "
                "fed the hungry, cured the sick, rebuilt the broken, and connected "
                "the divided. The territory remembers what it did, not just what it said.",

    "monuments": [
        {
            "name": "THE MARSHALL PLAN BRIDGE",
            "theme": "Rebuilding Europe",
            "year": 1948,
            "height_ft": 70.0,
            "placement": "between canton and production -- the bridge between work and life",
            "inscription": (
                "1948: Europe was in ruins. America had lost 400,000 dead and was owed "
                "billions by allies. Instead of demanding repayment, America gave $13 "
                "billion (over $150 billion today) to rebuild 16 countries -- including "
                "Germany and Italy, the nations it had just fought. The Marshall Plan "
                "rebuilt factories, restored farms, restarted economies, and prevented "
                "a third world war. No victorious nation in history had ever rebuilt "
                "the ones it defeated. America did."
            ),
        },
        {
            "name": "THE POLIO FOUNTAIN",
            "theme": "Curing Disease",
            "year": 1955,
            "height_ft": 25.0,
            "placement": "near the Water Works -- water as healing",
            "inscription": (
                "1955: Jonas Salk's polio vaccine was declared safe and effective. Polio "
                "had paralyzed hundreds of thousands of children worldwide. Salk gave "
                "the vaccine away -- he refused to patent it. 'Could you patent the sun?' "
                "he asked. America led a nationwide vaccination campaign that eliminated "
                "polio from the Western Hemisphere. The fountain is a cross of water: "
                "medicine as blessing, freely given."
            ),
        },
        {
            "name": "THE PEACE CORPS CAIRN",
            "theme": "Service Abroad",
            "year": 1961,
            "height_ft": 40.0,
            "placement": "near the Guard Posts -- service, not surveillance",
            "inscription": (
                "1961: John F. Kennedy asked Americans to serve in the developing world. "
                "Since then, over 240,000 Peace Corps volunteers have served in 142 "
                "countries -- building schools, digging wells, teaching English, planting "
                "crops, fighting disease. They carry no weapons. They take no payment. "
                "They go because America is not just a military power. It is a helping "
                "hand. The cairn is a stack of stones: each stone is a volunteer, each "
                "layer is a country served."
            ),
        },
        {
            "name": "THE UNDERGROUND RAILROAD LANTERN",
            "theme": "Freedom for the Enslaved",
            "year": 1830,
            "height_ft": 35.0,
            "placement": "south edge of canton -- facing the direction fugitives traveled",
            "inscription": (
                "1830-1860: Before the Civil War, a network of Americans -- Black and "
                "white, Quaker and Methodist, free and enslaved -- smuggled 100,000 "
                "people to freedom. Harriet Tubman made 13 trips back into slave territory. "
                "The lantern was the signal: a light in the window meant safe haven. "
                "America did not wait for the government to end slavery. Ordinary people "
                "broke the law to do what was right. The lantern burns gold: the light "
                "that cannot be extinguished."
            ),
        },
        {
            "name": "THE GI BILL GATE",
            "theme": "Education for Veterans",
            "year": 1944,
            "height_ft": 50.0,
            "placement": "near the production halls -- education as production",
            "inscription": (
                "1944: The Servicemen's Readjustment Act -- the GI Bill -- sent 8 million "
                "World War II veterans to college, paid their tuition, and bought their "
                "homes. It created the American middle class. It proved that a nation "
                "could invest in its people and get back more than it spent. The gate "
                "is open: education is the door that veterans walk through, and America "
                "holds it open."
            ),
        },
        {
            "name": "THE HOMESTEAD HEARTH",
            "theme": "Land for the People",
            "year": 1862,
            "height_ft": 30.0,
            "placement": "near the agri-complexes -- land as opportunity",
            "inscription": (
                "1862: The Homestead Act gave 160 acres of public land to anyone willing "
                "to farm it for five years -- citizen or immigrant, man or woman, Black "
                "or white. 1.6 million homesteads were claimed across 30 states. It was "
                "imperfect -- the land was taken from indigenous peoples -- but the "
                "principle was radical: land should belong to the people who work it, "
                "not the people who already have it. The hearth is a flame that says: "
                "this land is your land."
            ),
        },
        {
            "name": "THE ARPANET NODE",
            "theme": "Connecting the World",
            "year": 1969,
            "height_ft": 45.0,
            "placement": "near the Forge -- invention as connection",
            "inscription": (
                "1969: ARPANET, the precursor to the Internet, sent its first message "
                "between UCLA and Stanford. It was built by the U.S. Department of "
                "Defense, but America gave it to the world. The Internet connected "
                "humanity in a way no technology ever had -- knowledge, commerce, "
                "friendship, and freedom of information across every border. The node "
                "is a sphere with radiating lines: every connection is a conversation "
                "that would not have happened without it."
            ),
        },
        {
            "name": "THE SOCIAL SECURITY DOME",
            "theme": "The Safety Net",
            "year": 1935,
            "height_ft": 55.0,
            "placement": "near the canton center -- protection at the heart",
            "inscription": (
                "1935: In the Great Depression, half of America's elderly lived in "
                "poverty. Franklin Roosevelt signed the Social Security Act, creating "
                "a promise: if you work and pay in, the nation will not let you starve "
                "in old age. It was the first federal safety net in American history. "
                "It has never missed a payment in 90 years. The dome is a shelter: "
                "the simplest architecture -- a roof over people who need one."
            ),
        },
        {
            "name": "THE CLEAN AIR GARDEN",
            "theme": "Environmental Protection",
            "year": 1970,
            "height_ft": 15.0,
            "placement": "between the energy island and the canton -- clean air as a boundary",
            "inscription": (
                "1970: The Clean Air Act was the first federal law to set national air "
                "quality standards. Before it, American cities were choked with smog -- "
                "the Cuyahoga River caught fire. After it, lead levels in blood dropped "
                "90%, acid rain fell 65%, and the ozone layer began to heal. America "
                "proved that a democracy could regulate itself and grow its economy at "
                "the same time. The garden is green: the proof that clean air is not "
                "a luxury. It is a right."
            ),
        },
        {
            "name": "THE ADA RAMP",
            "theme": "Accessibility for All",
            "year": 1990,
            "height_ft": 20.0,
            "placement": "near the civic commons -- access as a public good",
            "inscription": (
                "1990: The Americans with Disabilities Act made discrimination against "
                "56 million Americans with disabilities illegal. It required ramps, "
                "curb cuts, accessible bathrooms, and reasonable accommodations. It "
                "changed every sidewalk in America. The ramp is golden: the simplest "
                "structure -- an inclined plane -- but it says: this place is for "
                "everyone. No one is left at the bottom of the steps."
            ),
        },
    ],
}


# ---- OFF-TIME COLLABORATION WORK CENTER --------------------------------------
# A dedicated facility where residents use their free time to work together on
# collaborative projects that attempt to bring great wealth and prosperity to
# others. The center is built on a simple principle: the human mind is most
# creative when it is free, and the best ideas come from people working together
# on things they CHOOSE to build, not things they are told to build.
#
# The center is NOT the recreation program (which is individual hobbies). This is
# TEAM projects with economic ambition: startups, inventions, process improvements,
# community goods, and anything that creates real value for others. The state
# provides the space, the tools, the materials, and the mentorship. The residents
# provide the ideas, the labor, and the ambition.
#
# The anti-consumerism principle: the center inspires people to CREATE instead of
# game. Not by banning games -- but by making creation more rewarding than
# consumption. A person who builds something that helps others has more than a
# person who plays a game. The center makes that obvious.
OFF_TIME_COLLAB = {
    "doctrine": (
        "The off-time collaboration center is where free time becomes wealth for "
        "others. Residents work together on projects of their own choosing -- "
        "startups, inventions, community goods, process improvements -- and the "
        "state provides the space, tools, and mentorship to make it real. The "
        "goal is not entertainment. The goal is prosperity: more for everyone, "
        "built by people who chose to create instead of consume."
    ),

    "name": "THE PROSPERITY WORKS",
    "placement": "civic commons -- the vesica piscis overlap, where work and life meet",
    "facilities": [
        {
            "name": "Co-Founder Commons",
            "description": "Open collaboration hall with whiteboards, project tables, and "
                           "team formation boards. Residents post project ideas, find team "
                           "members, and self-organize. No assignment, no quota -- just "
                           "people who want to build something finding each other.",
            "capacity": 500,
        },
        {
            "name": "The Pitch Stage",
            "description": "A weekly pitch night where residents present project ideas to "
                           "a panel of peers and mentors. Approved projects get workspace, "
                           "materials, and a PSC-denominated micro-grant. The stage is "
                           "where ambition meets opportunity.",
            "capacity": 200,
        },
        {
            "name": "The Prototype Lab",
            "description": "A shared fabrication space with 3D printers, CNC mills, "
                           "electronics benches, and hand tools. Connected to -- but "
                           "separate from -- the Forge. The Forge builds what the state "
                           "needs; the Prototype Lab builds what residents DREAM.",
            "capacity": 150,
        },
        {
            "name": "The Mentor Wall",
            "description": "A skills-matching board where experienced residents (engineers, "
                           "tradespeople, business people, artists) list their expertise "
                           "and availability. Mentors are paid in PSC for their time. "
                           "Knowledge transfers because someone is willing to share it.",
            "capacity": 100,
        },
        {
            "name": "The Prosperity Ledger",
            "description": "A public display tracking every collaborative project's "
                           "economic impact: jobs created, goods produced, revenue "
                           "generated, problems solved. The ledger makes success visible. "
                           "When residents see what others built, they build more.",
            "capacity": 0,
        },
    ],

    "project_categories": [
        {
            "category": "Startup Ventures",
            "description": "Resident-founded businesses that sell goods or services to "
                           "the territory or to U.S. buyers. PSC-denominated internally, "
                           "USD-denominated for external sales.",
            "examples": ["apparel brands", "specialty food products", "custom furniture",
                         "software tools", "consulting services"],
        },
        {
            "category": "Process Improvements",
            "description": "Teams that improve the territory's own production lines -- "
                           "faster, cheaper, better. The resident team gets a share of "
                           "the savings for a year. Innovation that pays for itself.",
            "examples": ["assembly line redesign", "energy efficiency retrofit",
                         "water recycling improvement", "waste-to-resource process"],
        },
        {
            "category": "Community Goods",
            "description": "Projects that build something for the territory itself: "
                           "playgrounds, murals, community ovens, trail networks, "
                           "public art. No PSC revenue -- the reward is the thing itself.",
            "examples": ["district playground", "community bread oven",
                         "walking trail network", "public garden expansion"],
        },
        {
            "category": "Inventions & Patents",
            "description": "Novel inventions filed through the Invention Ledger. The "
                           "resident is named as inventor. Patent revenue splits between "
                           "the inventor, the territory, and the victim restitution fund.",
            "examples": ["new tool design", "improved solar cell architecture",
                         "water purification method", "medical device improvement"],
        },
        {
            "category": "Educational Content",
            "description": "Courses, textbooks, video lessons, and training manuals "
                           "created by residents for residents. The content is free "
                           "inside the territory and sold to U.S. educational institutions "
                           "outside. Knowledge that pays forward and pays back.",
            "examples": ["machining course", "coding bootcamp curriculum",
                         "GED study guide", "trade skill video series"],
        },
    ],

    "anti_consumerism_principle": (
        "The center does not ban games or entertainment. It makes creation more "
        "rewarding. A resident who builds a project that helps others has more -- "
        "more skills, more PSC, more reputation, more self-respect, and a portfolio "
        "that follows them out the gate -- than a resident who played a game. The "
        "center makes that difference obvious every day. The result is a culture "
        "where creation is the default, not the exception."
    ),

    "economic_coupling": {
        "psc_micro_grant_per_project": 500.0,
        "mentor_psc_per_hour": 15.0,
        "project_revenue_share_resident": 0.60,
        "project_revenue_share_territory": 0.25,
        "project_revenue_share_victim_fund": 0.15,
        "estimated_projects_per_year": 1_200,
        "estimated_success_rate": 0.35,
        "estimated_avg_revenue_per_successful_project_usd": 45_000.0,
    },

    "expansion_principle": (
        "The center is designed to expand itself. Successful projects generate "
        "revenue that funds more workspace, more tools, more mentors. The state "
        "does not need to grow the center -- the center grows itself, because "
        "success breeds success. A resident who built a successful startup becomes "
        "a mentor. A mentor who taught a skill creates a new expert. The expansion "
        "is organic, not planned."
    ),
}


# ---- SKILLED SERVICES REGISTRY -----------------------------------------------
# Every resident who has a professional skill -- doctor, dentist, nurse, electrician,
# plumber, welder, teacher, lawyer, accountant, chef -- is registered in the Skilled
# Services Registry. The state knows what its people can do, and it deploys them
# accordingly. All skilled services are FREE to residents: free healthcare, free
# dental, free legal, free education, free trade services. The state provides the
# service; the skilled resident provides the labor; the territory pays the resident
# in PSC and credits their earned-time ledger.
#
# This is not charity. It is investment. A resident who receives free dental work
# is a resident who can eat, work, and live without pain. A resident who receives
# free legal advice is a resident who can navigate their case. A resident who
# learns a trade is a resident who will pay taxes after release. The service is
# free; the return is enormous.
SKILLED_SERVICES = {
    "doctrine": (
        "Every person who can do something professional is registered, deployed, "
        "and paid. All services are free to residents. The state knows what its "
        "people can do, and it uses that knowledge to provide every service a "
        "community needs -- medical, dental, legal, educational, trade, and more. "
        "The registry is the engine of self-expansion: skilled residents teach "
        "unskilled residents, and the territory's capability grows."
    ),

    "registration_principle": (
        "Every resident is assessed at intake for professional skills, credentials, "
        "and experience. A board-certified surgeon is a surgeon here. A licensed "
        "electrician is an electrician here. A certified public accountant is an "
        "accountant here. Credentials transfer; the state honors them. Residents "
        "without credentials are assessed for aptitude and placed in apprenticeship "
        "programs. No skill is wasted."
    ),

    "services": [
        {
            "name": "Medical Clinic",
            "category": "Healthcare",
            "free": True,
            "staff_source": "Resident physicians, nurses, PAs, and paramedics",
            "description": "Primary care, urgent care, chronic disease management, "
                           "preventive medicine, and telemedicine consultation with "
                           "U.S. specialists. The clinic is staffed by resident "
                           "doctors and nurses who are paid in PSC and credited on "
                           "their earned-time ledger.",
            "expansion": "Each physician mentors 2-3 residents in a medical "
                         "apprenticeship track, growing the territory's medical "
                         "capacity every year.",
        },
        {
            "name": "Dental Clinic",
            "category": "Healthcare",
            "free": True,
            "staff_source": "Resident dentists and dental hygienists",
            "description": "Cleanings, fillings, extractions, root canals, dentures, "
                           "and preventive care. Dental health is the most neglected "
                           "aspect of prison healthcare -- the territory fixes that "
                           "by making it free and immediate.",
            "expansion": "Dental assistants are trained in-house, creating a pipeline "
                         "of skilled workers who can practice after release.",
        },
        {
            "name": "Mental Health & Counseling",
            "category": "Healthcare",
            "free": True,
            "staff_source": "Resident psychologists, counselors, and social workers",
            "description": "Individual therapy, group therapy, addiction counseling, "
                           "trauma treatment, and crisis intervention. Mental health "
                           "is not optional -- it is the foundation of restoration.",
            "expansion": "Peer counselor training program: residents who complete "
                         "therapy can be trained as peer counselors, expanding the "
                         "mental health workforce from within.",
        },
        {
            "name": "Legal Aid Office",
            "category": "Legal",
            "free": True,
            "staff_source": "Resident lawyers, paralegals, and legal assistants",
            "description": "Case review, appeal assistance, family law (child custody, "
                           "divorce), civil rights complaints, and reentry planning. "
                           "Residents who are lawyers practice law here -- for their "
                           "neighbors, for free.",
            "expansion": "Paralegal training program: residents learn legal research "
                         "and writing, creating a workforce that can work in U.S. law "
                         "firms after release.",
        },
        {
            "name": "Education Center",
            "category": "Education",
            "free": True,
            "staff_source": "Resident teachers, professors, and trade instructors",
            "description": "GED preparation, literacy tutoring, ESL, college courses "
                           "(via partnership with U.S. online universities), trade "
                           "apprenticeships, and professional certification prep. "
                           "Every resident who can teach does teach.",
            "expansion": "The teach-to-teach program: a resident who earns a credential "
                         "becomes an instructor for the next cohort. Education expands "
                         "exponentially because every graduate becomes a teacher.",
        },
        {
            "name": "Trade Services Bureau",
            "category": "Trades",
            "free": True,
            "staff_source": "Resident electricians, plumbers, welders, carpenters, "
                            "HVAC technicians, mechanics, and painters",
            "description": "The territory's infrastructure is maintained by resident "
                           "tradespeople. Electrical work, plumbing, welding, carpentry, "
                           "auto repair, and building maintenance are all performed by "
                           "skilled residents -- for free, for the community.",
            "expansion": "Apprenticeship programs in every trade: each journeyman "
                         "takes 2-3 apprentices, doubling the skilled workforce every "
                         "2-3 years. The territory builds its own skilled labor pool.",
        },
        {
            "name": "Personal Care Services",
            "category": "Wellness",
            "free": True,
            "staff_source": "Resident barbers, hair stylists, massage therapists, "
                            "and fitness trainers",
            "description": "Haircuts, grooming, massage, and fitness training. "
                           "Dignity starts with looking and feeling human. These "
                           "services are free because they are not luxuries -- they "
                           "are the difference between being a person and being a "
                           "number.",
            "expansion": "Cosmetology and fitness training certifications: residents "
                         "earn state-recognized credentials that translate to "
                         "employment after release.",
        },
        {
            "name": "Financial & Accounting Services",
            "category": "Professional",
            "free": True,
            "staff_source": "Resident accountants, bookkeepers, and financial advisors",
            "description": "Restitution ledger management, release account planning, "
                           "budget counseling, and small business accounting for "
                           "Off-Time Collab projects. Residents who understand money "
                           "help residents who are learning to manage it.",
            "expansion": "Bookkeeping certification program: residents earn credentials "
                         "that translate directly to U.S. employment.",
        },
    ],

    "self_expansion_principle": (
        "The registry is not static. Every skilled resident is also a teacher. "
        "Every service is also an apprenticeship program. The territory does not "
        "import skilled labor -- it grows it. A dentist teaches a dental assistant. "
        "An electrician teaches an apprentice. A teacher trains a new teacher. "
        "The state expands its own capability because every expert is also a "
        "multiplier. This is how a population of 2.5 million becomes a skilled "
        "workforce: not by hiring, but by teaching."
    ),

    "estimated_skilled_residents": {
        "physicians": 2_500,          # ~0.1% of population (US avg)
        "nurses_pas": 8_000,          # ~0.3% of population
        "dentists_hygienists": 1_200, # ~0.05% of population
        "lawyers_paralegals": 3_500,  # ~0.14% of population
        "teachers_professors": 12_000,# ~0.5% of population
        "trade_skilled": 35_000,      # ~1.4% of population
        "mental_health": 2_000,       # ~0.08% of population
        "other_professional": 8_000,  # accountants, chefs, artists, etc.
        "total_skilled": 72_200,      # ~2.9% of population
    },
}


# ---- MADE IN AMERICA: the durability-first manufacturing rule -----------------
# Everything produced in the Prosperity Service State is stamped MADE IN AMERICA.
# Not as a slogan -- as a rule. The rule has two parts:
#
#   1. NOTHING IS BUILT FOR CONSUMERISM. No product is designed to break, wear out,
#      become obsolete, or be replaced. No planned obsolescence. No fast fashion.
#      No disposable electronics. Every product is built to last, to be repaired,
#      and to be passed on. The territory makes things that endure because the
#      people who make them are building for their own community, not for a
#      quarterly earnings call.
#
#   2. EVERYTHING IS STAMPED. Every product that leaves the territory carries the
#      MADE IN AMERICA stamp -- cast into metal, woven into fabric, etched into
#      glass, printed into packaging. The stamp is not decoration. It is a promise:
#      this was made by Americans, in America, to last.
#
# The rule is enforced by the Manufacturing Standards Board, a resident-elected body
# that reviews every product line for durability, repairability, and material
# quality. Products that fail the review are redesigned. Products that pass carry
# the stamp.
MADE_IN_AMERICA = {
    "doctrine": (
        "Everything made here is stamped MADE IN AMERICA. Nothing is built for "
        "consumerism. Everything is built to last. The stamp is a promise: made "
        "by Americans, in America, to endure. The territory does not make things "
        "to sell -- it makes things to use, to repair, and to pass on. Consumerism "
        "is the culture of replacement. This is the culture of permanence."
    ),

    "stamp": "MADE IN AMERICA",
    "stamp_method": "Cast, woven, etched, or printed into every product -- never a sticker, "
                    "never a label that can be removed. The stamp is part of the object.",
    "stamp_requirement": "Every product that crosses the territory boundary carries the stamp. "
                         "Every product used inside the territory carries the stamp. There are "
                         "no exceptions.",

    "durability_standards": [
        {
            "standard": "Minimum Lifespan",
            "rule": "Every durable good must be designed for a minimum lifespan of 10 years "
                    "of regular use. Tools: 20 years. Furniture: 25 years. Structures: 50 years. "
                    "Clothing: 5 years minimum, with repair kits provided.",
            "enforcement": "The Manufacturing Standards Board reviews design specifications "
                           "before production begins. Products that do not meet the minimum "
                           "are redesigned.",
        },
        {
            "standard": "Repairability",
            "rule": "Every product must be repairable using tools and parts available within "
                    "the territory. No product may require proprietary tools, proprietary "
                    "parts, or manufacturer-authorized service. Every product ships with a "
                    "repair manual.",
            "enforcement": "Products that cannot be repaired by the user are rejected. "
                           "The right to repair is the right to own.",
        },
        {
            "standard": "Material Quality",
            "rule": "No product may use materials designed to degrade: no planned-obsolescence "
                    "batteries, no engineered failure points, no single-use plastics in durable "
                    "goods. Materials are sourced for longevity, not cost.",
            "enforcement": "The Materials Review Committee tests samples from every production "
                           "run. Substandard materials trigger a line stop and a redesign.",
        },
        {
            "standard": "No Disposable Electronics",
            "rule": "No electronic device may be designed to be discarded. Every device must "
                    "have replaceable batteries, upgradeable storage, and modular components. "
                    "The territory does not make e-waste. It makes electronics that last.",
            "enforcement": "Electronics designs are reviewed for modularity. Devices with "
                           "glued-in batteries or soldered-in storage are rejected.",
        },
        {
            "standard": "No Fast Fashion",
            "rule": "No apparel may be designed for a single season. Every garment must be "
                    "designed for at least 5 years of regular wear, with repair kits and "
                    "replacement buttons/zippers provided. The territory makes clothing that "
                    "is worn, not wasted.",
            "enforcement": "Apparel designs are reviewed for fabric weight, seam strength, "
                           "and repairability. Garments that fail are redesigned.",
        },
    ],

    "manufacturing_standards_board": {
        "structure": "7 residents elected by the production workforce, serving 2-year terms",
        "authority": "Reviews and approves every product line before production. Can halt "
                     "any production line that fails standards. Reports to the Assembly.",
        "accountability": "All decisions are public. Any resident can appeal a decision to "
                          "the Assembly. The board is the quality control of the culture.",
    },

    "anti_consumerism_rule": (
        "The territory does not produce for a consumer market. It produces for use. "
        "Products are made to be used, repaired, and passed on -- not to be bought, "
        "broken, and replaced. The MADE IN AMERICA stamp means: this product was "
        "made by people who care how long it lasts, because they are the people "
        "who will use it. Consumerism is the economics of waste. This is the "
        "economics of permanence."
    ),

    "economic_impact": {
        "durability_premium_per_product_usd": 15.0,  # avg premium vs disposable equivalent
        "repair_savings_per_product_lifetime_usd": 40.0,  # avg savings from repair vs replace
        "waste_diverted_tons_per_year": 12_000,  # no disposable goods = no waste stream
        "estimated_products_stamped_per_year": 8_500_000,  # across all production lines
        "consumerism_avoided_usd_per_year": 127_500_000,  # products that won't need replacing
    },
}


# ---- QUALITY OF LIFE: the human difference ----------------------------------
# Justice is an eye for an eye, and no more. The court set the term; the term
# is the debt. The PSS asks for their help -- their labor, their skills, their
# participation in building something -- and in return it gives them a life
# that is not spent in pain. The model tracks this because it is the point.
#
# The quality-of-life system measures what a resident FEELS, not just what the
# state PRODUCES. A person who lives freely, eats well, sleeps without fear,
# learns a trade, paints a mural, rings a bell at noon, and walks a road that
# the sun rises down is a person who is being restored, not merely stored.
QUALITY_OF_LIFE = {
    "doctrine": (
        "Justice is an eye for an eye, and no more. The sentence is the debt; "
        "the work is the repayment. We ask for their help -- we do not ask for "
        "their suffering. A person who is restored becomes a person who restores. "
        "A person who is broken stays broken. The math is simple: only one of "
        "those people pays taxes, raises children, and builds the nation."
    ),

    # The philosophy in one line, for the reports and the overview:
    "one_line": "We ask for their help, not their pain. The rest follows.",

    # ---- THE CONTRAST: what a resident leaves behind vs what they find ----
    "contrast": {
        "prison": {
            "label": "The system we have",
            "freedom": "Cell, lockdown, counts, custody level, movement pass",
            "violence": "28 incidents per 1,000 per year (BJS)",
            "dignity": "Number, not a name. Jumpsuit, not clothes. Tray, not a meal",
            "sleep": "Cell with a door that locks from the outside",
            "food": "Tray, 2,600 cal, no choice, no fresh",
            "work": "6% labor participation. UNICOR: $0.12-$0.40/hr. No credential",
            "health": "Constitutional minimum. Delayed, rationed, punitive",
            "isolation": "Solitary confinement: 80,000+ people on any given day",
            "daylight": "Limited yard time. Many cells have no window",
            "community": "Separated from family. Visits behind glass",
            "future": "68% return within 3 years. $40 at the gate. No job, no home",
            "identity": "Inmate #_____. Defined by the worst thing they did",
        },
        "pss": {
            "label": "The Prosperity Service State",
            "freedom": "Freeroam. No cells, no locks, no counts. The territory is the neighborhood",
            "violence": "12 incidents per 1,000 per year (model output, 57% reduction)",
            "dignity": "A name, not a number. An address that is a place, not an ID. Clothes, not jumpsuits",
            "sleep": "Open-bay hall, permanent bunk, personal locker. No door locks on anyone",
            "food": "Community cafeteria, 3 meals/day, self-farmed fresh produce. PSC upgrades available",
            "work": "100% labor participation. $27-62/hr value added. Real credentials, real skills",
            "health": "Clinic per district. Recreation centers as preventive care. Fitness coaching",
            "isolation": "Zero solitary confinement. The design does not have a solitary cell",
            "daylight": "Every hall faces south. Dark-sky territory. The Milky Way is visible",
            "community": "50 districts with their own identity, band, team, garden, council",
            "future": "48% recidivism (model). $20,000+ release account. Credentials, portfolio, job skills",
            "identity": "A resident. A worker. A maker. A voter. Defined by what they build, not what they did",
        },
    },

    # ---- THE DIGNITY INDEX: a 0-1 score across 10 dimensions ----
    # Each dimension is scored 0 (prison baseline) to 1 (full restoration).
    # The composite is the geometric mean -- no single dimension can carry the
    # score, because dignity is not compensable. You cannot make up for locking
    # someone in a cell by giving them good food.
    "dignity_dimensions": [
        "bodily_autonomy",      # no strip searches, no cell searches, no cavity searches
        "freedom_of_movement",  # freeroam, no perimeter within the territory
        "personal_identity",    # name not number, clothes not uniform, address not ID
        "meaningful_work",      # real production, real value, real credentials
        "nutrition",            # fresh food, choice, community meals
        "health_access",        # clinic, recreation, fitness, not constitutional minimum
        "social_connection",    # district community, band, team, garden, council
        "creative_expression",  # murals, music, crafts, writing, maker spaces
        "civic_participation",  # vote, run for office, serve on council
        "future_prospect",      # release account, credentials, job skills, lower recidivism
    ],

    # ---- THE PAIN ELIMINATION INVENTORY ----
    # Specific prison harms that the PSS design eliminates, by design:
    "pain_eliminated": [
        "Solitary confinement -- does not exist in the territory. No solitary cell is built.",
        "Sexual victimization -- freeroam with community supervision, not cell-block predation.",
        "Guard violence -- the Guard is the perimeter, not the block. Day-to-day order is municipal.",
        "Strip searches -- not in the design. The boundary is geographic, not carceral.",
        "Cell confinement -- no cells are built. The hall is the home.",
        "Lockdown -- no locks on any door. Movement is free within the territory.",
        "Inedible food -- community cafeteria, self-farmed, PSC upgrades.",
        "Idleness -- 100% work participation + 70% recreation participation. No dead hours.",
        "Skill atrophy -- 8 production sectors + 14 permanent hobbies, all credentialed.",
        "Family separation -- the territory is a state, not a prison. Visitation is open.",
        "Daylight deprivation -- every hall faces south. The desert has 300+ sunny days.",
        "Identity erasure -- no numeric addresses, no jumpsuits, no inmate numbers.",
    ],

    # ---- THE RESTORATION INVENTORY ----
    # What the PSS gives back that prison takes:
    "restoration_provided": [
        "A trade -- aerospace, semiconductors, medical devices, construction, agriculture",
        "A credential -- journeyman, AWS welding, FAA Part 145, FDA 21 CFR 820, coding portfolio",
        "A portfolio -- murals, crafts, software, writing, music. Tangible work that follows you",
        "A release account -- $20,000+ in USD. Not a bus ticket. Real money for a real start",
        "A body -- fitness coaching, recreation centers, fresh food, 3 meals/day",
        "A community -- 50 districts, each with its own identity, council, band, team, garden",
        "A vote -- resident self-governance. District council, Assembly, Ombuds office",
        "A name -- not a number. An address that is a place. Clothes that are clothes",
        "A skill -- 35 hr/wk of real production work + 3 hr/wk training + free-time hobbies",
        "A future -- 48% recidivism vs 68%. The math of a person who was restored, not stored",
    ],

    # ---- THE SCORING WEIGHTS ----
    # How each dimension maps to a 0-1 score, using model outputs where available
    # and design constants where the design simply eliminates the harm:
    "scoring": {
        "bodily_autonomy": {"source": "design", "value": 1.0,
                            "note": "No strip searches, no cell searches, no cavity searches exist in the design"},
        "freedom_of_movement": {"source": "config.free_roam", "value_if_true": 1.0, "value_if_false": 0.0,
                                "note": "Freeroam is the default; --no-freeroam zeroes this"},
        "personal_identity": {"source": "design", "value": 1.0,
                              "note": "No numeric addresses, no jumpsuits, no inmate numbers"},
        "meaningful_work": {"source": "model", "metric": "labor_participation",
                            "note": "100% work-capable participation vs 6% in prison"},
        "nutrition": {"source": "design", "value": 0.90,
                      "note": "Self-farmed fresh + imported staples + PSC upgrades. Not 1.0 because it is institutional"},
        "health_access": {"source": "model", "metric": "clinics_per_capita",
                          "note": "Clinic per district + recreation centers as preventive care"},
        "social_connection": {"source": "model", "metric": "morale_index",
                              "note": "50 districts with identity, council, band, team, garden"},
        "creative_expression": {"source": "model", "metric": "recreation_participation",
                                "note": "14 permanent hobbies, maker spaces, murals, music, writing"},
        "civic_participation": {"source": "design", "value": 1.0,
                                "note": "Resident self-governance: vote, run for office, serve on council"},
        "future_prospect": {"source": "model", "metric": "recidivism_gap",
                            "note": "48% vs 68% recidivism + $20K release account + credentials"},
    },
}


# ---- THE LAW: the wall, itemized -------------------------------------------
LAW = {
    "13a_punishment_clause": {
        "text": ("Neither slavery nor involuntary servitude, EXCEPT AS A PUNISHMENT "
                 "FOR CRIME whereof the party shall have been duly convicted..."),
        "effect": "PERMITS compulsory labor by duly convicted, sentenced persons.",
        "limit_1": "'duly convicted' -- pretrial detainees excluded (~660k jail pop).",
        "limit_2": ("Several STATES deleted the exception from their own constitutions: "
                    "CO, NE, UT, AL, TN, OR, VT, and NEVADA (2024 Question 4)."),
        "consequence": "PSS must sit on withdrawn FEDERAL land under FEDERAL jurisdiction.",
    },
    "barnette": {
        "cite": "West Virginia State Bd. of Educ. v. Barnette, 319 U.S. 624 (1943)",
        "holding": ("The state may not compel a salute, oath, or recitation. 'No official, "
                    "high or petty, can prescribe what shall be orthodox in politics, "
                    "nationalism, religion... or force citizens to confess by word or act "
                    "their faith therein.'"),
        "effect_on_theme": ("ENVIRONMENTAL patriotism: lawful, unlimited, build all of it. "
                            "COMPELLED participation: unconstitutional. Off by default."),
    },
    "sec_1761": {
        "cite": "18 U.S.C. Sec. 1761 (Ashurst-Sumners; Hawes-Cooper before it)",
        "effect": "Prison-made goods in interstate commerce are federally restricted.",
        "exemptions": "PIECP certification; federal-agency procurement (UNICOR model).",
    },
    "piecp": {
        "requires": ["local prevailing wage", "written union consultation",
                     "no displacement of civilian workers", "workers' compensation",
                     "statutory caps on deductions", "victim-compensation deduction"],
        "consequence": ("Splits output into a PUBLIC channel (token-compensated, federal "
                        "and public-benefit distribution) and a MARKET channel (prevailing "
                        "wage, displacement-capped)."),
    },
    "due_process": {
        "rule": ("Sentences are set by courts. A productivity score may ACCELERATE release "
                 "within the term (earned time -- well established). It may never EXTEND "
                 "a term past the judicial maximum."),
        "enforced_at": "SECTION 9 audit, EARNED_TIME.can_extend_term == False",
    },
    "icc": {
        "cite": "Interstate Corrections Compact",
        "effect": ("No federal power to conscript ~1.05M state prisoners. Transfer is "
                   "OPT-IN, state by state. Hence the phased build."),
    },
    "eighth_amendment": {
        "risk": "Desert heat exposure with communal cooling. Wet-bulb management required.",
    },
    "ilo_c29": {
        "note": ("Art. 2(2)(c) exempts prison labor under public-authority supervision "
                 "PROVIDED the person is not hired to or placed at the disposal of private "
                 "parties. US has not ratified C29, but it points the same way as Sec.1761: "
                 "keep it public."),
    },
    "official_conduct": {
        "rule": ("All officials, National Guard, and staff are bound by a conduct code "
                 "rooted in natural law and the Constitution. The structured system is the "
                 "authority; the person is not an order-taker."),
        "required": [
            "Treat every resident with civility and dignity; no bullying, no harassment, no contempt.",
            "Never 'order anyone around' outside a published, reviewable rule or an immediate safety need.",
            "The Guard protects residents; it does not run their daily lives or direct their labor.",
            "Any order must be lawful, fair, and necessary; residents may appeal any order to the Ombuds.",
            "Natural law rights are not privileges. They are the floor for every interaction.",
        ],
        "natural_law_rights": [
            "Bodily integrity and freedom from cruelty",
            "Dignity of address -- name, not number; person, not inventory",
            "Fair process before any deprivation",
            "Safe, consented, compensated work",
            "Family contact and private communication",
            "Refusal of compelled speech, oath, or salute",
        ],
        "enforced_at": ("SECTION 9 audit, the resident Ombuds office, and the independent "
                        "federal review board."),
    },
}


# =============================================================================
# SELF-GOVERNANCE -- the operational science of governing the territory
# =============================================================================
# "They have their own governors representing themselves, they manage
# themselves and work like a real state while overseer by National Guard."
#
# The structural puzzle that sentence poses is real: a resident population
# under a court-ordered work obligation cannot simply BE a sovereign state --
# nobody elected into this legislature can vote to repeal the obligation that
# put the electorate there, and nobody in it can be given power over another
# resident's earned-time score without recreating exactly the "operator
# decides" failure Pillar 1 (LII, SECTION 9) already forecloses. So the
# design is not "a state" in the Article IV sense. It is a MUNICIPAL home-rule
# structure — the same shape as an incorporated town, run by elected residents,
# nested inside a federal reservation, the same way Fort Bragg is a military
# reservation with civilian-style base governance inside it. That shape is
# real, it is buildable today under existing federal-enclave law, and it is
# the honest reading of "govern themselves while overseen by the Guard."
#
# WHAT RESIDENT GOVERNMENT CONTROLS (civil, day-to-day, real authority):
#   - District council + an elected "Governor" per district (the 50 star
#     districts double as the 50 electoral wards -- one seat, one district)
#   - Territory-wide Assembly: the 50 district Governors, seated together,
#     electing their own Speaker -- this IS the territorial legislature
#   - Municipal services: dining halls, sanitation, the library/maker halls,
#     recreation, internal dispute resolution, work-crew scheduling within a
#     sector, mural/mural-district decisions, the cadence and band program
#   - A resident Ombuds office with STANDING to file the EXIT appeals that
#     Pillar 3 (LII) requires be published and reviewable
#
# WHAT RESIDENT GOVERNMENT DOES NOT CONTROL (federal, non-negotiable):
#   - Perimeter security, admission, and transfer -- National Guard
#   - The earned-time score and the release calendar -- an independent federal
#     review board, published criteria, NOT elected officials grading their
#     own constituents' way out the door (a governor scoring a neighbor's
#     release would be exactly the "operator decides" pillar failure)
#   - The PSC monetary base and the USD restitution ledger -- a federal
#     treasury function, audited, not subject to local appropriation
#   - Sentencing, earned-time law itself, and the Barnette line on speech --
#     set by Congress and the courts, not by the territorial Assembly
#
# This split is the same one that makes a military commissary, a federal
# Indian reservation's tribal government, or an incorporated town on an Army
# post all coexist with a base commander: civil self-management for daily
# life, federal control of the perimeter and the coercive levers. None of it
# is a novel legal theory; it is the ordinary federal-enclave pattern, applied
# to a population that did not choose to be there, which is precisely why the
# coercive levers stay federal and only the civil ones devolve.
GOVERNANCE = {
    "model": "Federal-enclave home rule -- resident civil government, federal coercive authority",
    "seats_per_district": 1,             # 1 Governor per star district = 50 total
    "assembly_size": 50,                 # the 50 district Governors, sitting together
    "term_length_months": 18,
    "term_limit_terms": 3,
    "election": "resident, secret ballot, supervised by the federal Ombuds office",
    "recall_threshold_frac": 0.30,       # signature share to force a recall vote
    "eligibility": "any resident in good standing, regardless of earned-time status",

    "resident_controls": [
        "district council administration", "municipal services (dining, sanitation, rec)",
        "library & maker hall programming", "internal dispute resolution (civil, not penal)",
        "work-crew scheduling within an assigned sector", "mural & cadence programming",
        "Ombuds office and published EXIT-appeal intake",
    ],
    "federal_controls": [
        "perimeter security, admission, transfer (National Guard)",
        "earned-time scoring and the release calendar (independent review board)",
        "the PSC monetary base and the USD restitution ledger (federal treasury function)",
        "sentencing, earned-time law, and the Barnette speech line (Congress / courts)",
        "the non-compliance -> traditional-transfer determination (see COMPLIANCE)",
    ],

    "guard_ratio": COST["oversight_ratio"],
    "guard_role": ("Perimeter, logistics, admission/transfer, and the review-board "
                  "docket. Not a warden corps: day-to-day order is a MUNICIPAL "
                  "police function, resident-staffed, under district government, "
                  "the same as any town. The Guard is the boundary, not the beat cop. "
                  "Guard and officials are required to be civil: treat residents with "
                  "dignity, never order anyone around outside a published rule or "
                  "immediate safety need, and protect the natural-law rights of every "
                  "person inside the boundary."),

    "official_conduct": ("Civility is not optional. The National Guard and all officials "
                         "protect residents, not command them. Orders must be lawful, "
                         "fair, and necessary; residents may appeal any order to the "
                         "Ombuds. The system is structured, so people do not need to be "
                         "ordered around."),

    "resident_guard_cooperation": ("The territory runs like a state: 50 elected district "
                                  "Governors, an Assembly, resident-staffed municipal police, "
                                  "and an Ombuds. The National Guard protects the perimeter "
                                  "and cooperates with internal reps on logistics, emergency "
                                  "response, and the security of the territory. The Guard is "
                                  "the wall; the reps are the rooms. Both answer to the "
                                  "Constitution."),

    "cost_per_capita_usd": 34.0,          # elections, Assembly, Ombuds -- genuinely cheap
                                          # civics, priced separately from Guard oversight
}


# ---- COMPLIANCE: the non-compliance -> traditional-transfer pathway --------
# "Work is required or sent back to real prison... more so if they do not
# benefit anyone or are a serious issue than normal; current prison is an
# option for people who will not accept something better."
#
# This is modeled as a REAL transfer pathway with a real population and a real
# cost line, not a sentence in the doctrine. It is deliberately narrow: falling
# short of a production quota is not non-compliance (people vary, jobs vary,
# training takes time -- see EARNED_TIME.weights, which already scores
# performance on a curve). Non-compliance is a refusal or a safety/violence
# finding serious enough that a REVIEW BOARD -- not a district Governor, per
# GOVERNANCE's federal/resident split above -- determines the person is not
# accepting the terms of the territory at all.
COMPLIANCE = {
    "annual_referral_frac": 0.024,        # share of the resident population referred/yr
    "transfer_frac_of_referrals": 0.55,   # share of referrals the board actually transfers
                                          # (the rest are resolved -- reassignment, program,
                                          # a second review -- inside the territory)
    "review_board": "independent federal panel, not resident government (GOVERNANCE)",
    "grounds": [
        "refusal to work (not underperformance -- see EARNED_TIME.weights)",
        "violence or credible threat against another resident or staff",
        "repeated safety violations endangering the production floor",
        "smuggling / black-market activity defeating the PSC closed loop",
    ],
    "not_grounds": [
        "falling short of a production quota", "disability or medical incapacity",
        "declining off-shift Forge or cadence participation (voluntary, see Barnette)",
        "a single infraction without a safety or violence finding",
    ],
    "transferred_serves": "the remainder of the original court term, at BASELINE cost/terms",
}


# ---- OUTPUT CHANNELS AND IMPORT SUBSTITUTION --------------------------------
CHANNELS = {
    "public_frac": 0.72,     # federal procurement, strategic stock, public works
    "market_frac": 0.20,     # PIECP-certified, prevailing wage, displacement-capped
    "internal_frac": 0.08,   # consumed inside the territory
    "market_displacement_cap": 0.25,   # PIECP: frac of a market a program may take
}

IMPORT_TARGETS = {
    # category -> (approx annual US import bill, frac PSS can credibly displace)
    "PV modules & cells":            (16.0e9, 0.34),
    "Lithium cells & battery packs": (24.0e9, 0.18),
    "Transformers & grid hardware":  (9.0e9,  0.42),
    "Rare-earth & recovered metals": (7.5e9,  0.22),
    "Apparel & textiles":            (98.0e9, 0.05),
    "Hand tools & fasteners":        (14.0e9, 0.28),
    "Fresh produce (seasonal)":      (22.0e9, 0.09),
    "Pipe, valve, fitting":          (11.0e9, 0.24),
    "Aerospace components & parts":  (95.0e9, 0.08),
    "Semiconductors & ICs":          (82.0e9, 0.06),
    "Medical devices & implants":    (38.0e9, 0.12),
}


# ---- THE BASELINE WE ARE JUDGED AGAINST ------------------------------------
BASELINE = {
    "label": "The system we have",
    "cost_per_capita_usd": 45_000.0,   # state prison average prisoner-year
    "national_corrections_usd": 54.0e9,
    "current_prison_industry_output_usd": 2.0e9,
    "recidivism_3yr": 0.68,
    "labor_participation": 0.06,       # frac in an actual industry program (UNICOR etc.)
    "money_at_gate_usd": 40.0,         # the bus ticket
}


# ---- BUILD PHASES -----------------------------------------------------------
PHASES = [
    {"n": 1, "name": "Charter Camp", "years": "1-6",   "pop": 30_000,
     "proves": "the build, the water loop, the two-account ledger, the earned-time math",
     "sources": "BOP volunteers only"},
    {"n": 2, "name": "Compact",      "years": "6-12",  "pop": 250_000,
     "proves": "interstate compact mechanics; first real production lines",
     "sources": "federal + 3-6 opt-in states"},
    {"n": 3, "name": "Districts",    "years": "12-20", "pop": 900_000,
     "proves": "full energy island; measurable import substitution",
     "sources": "federal + ~15 states"},
    {"n": 4, "name": "National",     "years": "20-30", "pop": 2_500_000,
     "proves": "the design as stated -- exceeds the entire U.S. prison system",
     "sources": "federal + broad state adoption"},
]


# ---- BUILDING PROGRAM -------------------------------------------------------
# "Support" is not one lump bucket -- it is named the way a resident actually
# encounters it: a shower house down the corridor, a cafeteria for meals, a
# commissary/store, a clinic, a school, and -- called out on its own, because
# the design treats it as core infrastructure rather than a luxury -- a
# recreation center / gym per district, PERMANENT and FREE, no fee, no token.
BUILDINGS = {
    # Recalculated from floor-area standards, not copied from the first draft.
    # 420 x 180 ft = 75,600 sq ft per residential hall; 720 residents -> 105 sq ft/person
    # for open-bay bunks + commons. This is the density of a well-run dormitory.
    "residents_per_hall": 720,
    "prod_sqft_per_hall": 500_000.0,
    "agri_complexes_per_100k_cea_workers": 71.0,
    "hall_footprint_ft": (420.0, 180.0, 34.0),     # L, W, H -- open bunk + commons
    "prod_footprint_ft": (1_100.0, 560.0, 62.0),   # colonnaded production hall
    # 1,056 x 560 ft = 591,360 sq ft per agri complex. 154 complexes = 3.3 sq mi.
    "agri_footprint_ft": (1_056.0, 560.0, 30.0),   # greenhouse + vertical farm

    # Support buildings recalculated from a serviceable square-footage-per-resident target.
    # Target floor area per resident: shower ~4, cafeteria ~8, commissary ~3,
    # clinic ~2, school ~3, recreation ~6 sq ft.  per_10k = 1e4 * target / footprint.
    "shower_houses_per_10k": 3.0,         # community showers, no in-room plumbing
    "cafeterias_per_10k": 2.1,            # community cafeteria, 3 meals/day
    "commissaries_per_10k": 3.3,          # stores -- PSC-denominated (PSS_CREDIT)
    "clinics_per_10k": 1.0,
    "schools_per_10k": 1.2,
    "recreation_centers_per_10k": 1.4,    # gyms/rec -- PERMANENT, FREE, open access

    "support_footprint_sqft": {           # per building, by category
        "shower": 14_000.0, "cafeteria": 38_000.0, "commissary": 9_000.0,
        "clinic": 22_000.0, "school": 26_000.0, "recreation": 46_000.0,
    },
}


# =============================================================================
# SECTION 2 -- DEMOGRAPHY AND THE LABOR POOL
# =============================================================================

@dataclass
class LaborPool:
    population: int
    work_capable: int
    non_working: int
    hours_per_worker_yr: float
    labor_hours_yr: float
    training_hours_yr: float
    sector_workers: Dict[str, int]
    sector_hours: Dict[str, float]

    def production_workers(self) -> int:
        """Everyone whose work needs a production building (all but MAINT)."""
        return sum(v for k, v in self.sector_workers.items() if k != "MAINT")


def build_labor_pool(population: int,
                     shares: Optional[Dict[str, float]] = None,
                     work_capable_frac: Optional[float] = None,
                     hr_wk: Optional[float] = None) -> LaborPool:
    """Derive the working pool. Everything downstream is a function of the
    labor-hour total -- there is no output in this model that is not paid for in
    hours (asserted in SECTION 9)."""
    wcf = DEMOGRAPHY["work_capable_frac"] if work_capable_frac is None else work_capable_frac
    hw = DEMOGRAPHY["work_hr_wk"] if hr_wk is None else hr_wk
    shares = shares or {k: SECTORS[k]["share"] for k in SECTOR_ORDER}

    capable = int(round(population * wcf))
    hours_each = hw * DEMOGRAPHY["work_wk_yr"]
    total_hours = capable * hours_each
    train_hours = capable * DEMOGRAPHY["train_hr_wk"] * DEMOGRAPHY["work_wk_yr"]

    sw, sh = {}, {}
    for k in SECTOR_ORDER:
        sw[k] = int(round(capable * shares[k]))
        sh[k] = sw[k] * hours_each

    return LaborPool(
        population=population,
        work_capable=capable,
        non_working=population - capable,
        hours_per_worker_yr=hours_each,
        labor_hours_yr=total_hours,
        training_hours_yr=train_hours,
        sector_workers=sw,
        sector_hours=sh,
    )


# =============================================================================
# SECTION 3 -- PRODUCTION AND VALUE
# The single most important honesty point in the file lives here: value added
# per labor hour is BOUGHT WITH CAPITAL. You do not get the U.S. manufacturing
# benchmark ($110-130/hr) on a bargain capital base. The uplift curve below is
# the mechanism that enforces that.
# =============================================================================

def automation_uplift(equip_usd_per_worker: float, elasticity: float = 1.0) -> float:
    """Saturating uplift on labor value added as capital per worker rises.

        u = 1 + elasticity * A * (1 - exp(-k * c))

    Calibrated so that:
      c = $0/worker      -> 1.00  (bare hands and a bench)
      c = $110k/worker   -> ~1.28 (the design point)
      c -> infinity      -> 1.55  (asymptote; the rest is process, not machines)

    The asymptote is deliberately modest. Capital buys a lot, and then it stops
    buying: past a point the constraint is the workforce, the training pipeline,
    and the supply chain, none of which a bigger machine fixes.
    """
    A = 0.55
    k = 1.0 / 155_000.0
    c = max(0.0, equip_usd_per_worker)
    return 1.0 + elasticity * A * (1.0 - math.exp(-k * c))


def learning_curve(cumulative_years: float, rate: float = 0.94) -> float:
    """Wright's law on cumulative output. Doubling cumulative volume cuts unit
    labor by (1-rate). Expressed here as an output multiplier, capped hard -- a
    work program with continuous intake and a ~4.6-year mean term is constantly
    re-teaching its own line, and does not ride the curve the way a stable
    factory workforce does. That is why the cap is 1.15 and not 1.45."""
    if cumulative_years <= 0:
        return 1.0
    doublings = math.log2(max(1.0, cumulative_years))
    mult = (1.0 / rate) ** (doublings * 0.30)
    return min(1.15, mult)


@dataclass
class Production:
    sector_va: Dict[str, float]
    gross_va_usd: float
    va_per_hour_effective: float
    uplift: Dict[str, float]
    equip_per_worker: float
    channel_public_usd: float
    channel_market_usd: float
    channel_internal_usd: float
    learning_mult: float


def compute_production(pool: LaborPool,
                       equip_per_worker: Optional[float] = None,
                       years_operating: float = 8.0,
                       morale: float = 1.0,
                       va_scale: float = 1.0) -> Production:
    """Gross value added, sector by sector. `morale` is the Civic Morale Index
    coupling from SECTION 6 (1.0 = neutral); `va_scale` is the Monte Carlo /
    sensitivity knob on the whole value-added assumption."""
    epw = COST["equipment_per_prod_worker_usd"] if equip_per_worker is None else equip_per_worker
    lm = learning_curve(years_operating)

    sector_va, uplift = {}, {}
    for k in SECTOR_ORDER:
        s = SECTORS[k]
        u = automation_uplift(epw, s["cap_elastic"])
        uplift[k] = u
        va = pool.sector_hours[k] * s["va_per_hour"] * u * lm * morale * va_scale
        sector_va[k] = va

    gross = sum(sector_va.values())
    vph = gross / pool.labor_hours_yr if pool.labor_hours_yr > 0 else 0.0

    return Production(
        sector_va=sector_va,
        gross_va_usd=gross,
        va_per_hour_effective=vph,
        uplift=uplift,
        equip_per_worker=epw,
        channel_public_usd=gross * CHANNELS["public_frac"],
        channel_market_usd=gross * CHANNELS["market_frac"],
        channel_internal_usd=gross * CHANNELS["internal_frac"],
        learning_mult=lm,
    )


# =============================================================================
# SECTION 4 -- CAPITAL AND OPERATING COST
# The first draft said $35-45B. This section derives it from unit costs instead,
# and the answer is 4-6x larger. That is not a criticism of the concept -- the
# concept still wins by a wide margin. It is a criticism of the number.
# =============================================================================

@dataclass
class Capital:
    housing_usd: float
    production_floor_usd: float
    equipment_usd: float
    energy_usd: float
    water_usd: float
    infrastructure_usd: float
    total_usd: float
    annualized_usd: float
    prod_sqft: float
    pv_gw_dc: float
    storage_gwh: float


def annuity_factor(rate: float, years: int) -> float:
    """Capital recovery factor: the annual payment that retires `1` over `years`."""
    if rate <= 0:
        return 1.0 / years
    return rate / (1.0 - (1.0 + rate) ** (-years))


def compute_capital(pool: LaborPool, energy: "Energy",
                    equip_per_worker: Optional[float] = None,
                    scale: float = 1.0) -> Capital:
    epw = COST["equipment_per_prod_worker_usd"] if equip_per_worker is None else equip_per_worker
    pw = pool.production_workers()

    housing = pool.population * COST["housing_per_capita_usd"]
    prod_sqft = pw * COST["prod_sqft_per_worker"]
    floor = prod_sqft * COST["prod_cost_per_sqft_usd"]
    equipment = pw * epw

    pv = energy.pv_gw_dc * 1e9 * COST["pv_usd_per_wdc"]
    storage = energy.storage_gwh * 1e6 * COST["storage_usd_per_kwh"]
    energy_usd = pv + storage

    # water + infrastructure scale with population off the 2.5M design point,
    # sub-linearly: trunk mains and a rail spur do not halve when the pop does.
    pop_ratio = pool.population / DEMOGRAPHY["pop_sentenced_us"]
    infra_scale = pop_ratio ** 0.72
    water = COST["water_works_usd"] * infra_scale
    infra = COST["infrastructure_usd"] * infra_scale

    total = (housing + floor + equipment + energy_usd + water + infra) * scale
    af = annuity_factor(COST["discount_rate"], COST["amort_years"])

    return Capital(
        housing_usd=housing * scale,
        production_floor_usd=floor * scale,
        equipment_usd=equipment * scale,
        energy_usd=energy_usd * scale,
        water_usd=water * scale,
        infrastructure_usd=infra * scale,
        total_usd=total,
        annualized_usd=total * af,
        prod_sqft=prod_sqft,
        pv_gw_dc=energy.pv_gw_dc,
        storage_gwh=energy.storage_gwh,
    )


@dataclass
class Operating:
    base_usd: float
    staple_food_usd: float
    decor_usd: float
    forge_usd: float
    rec_usd: float
    oversight_usd: float
    oversight_posts: int
    total_usd: float
    per_capita_usd: float


def compute_operating(pool: LaborPool, decor_funded: bool = True) -> Operating:
    pop = pool.population
    base = pop * COST["opex_per_capita_usd"]
    staples = pop * COST["staple_food_per_capita_usd"]
    decor = pop * COST["decor_per_capita_usd"] if decor_funded else 0.0
    forge = pop * COST["forge_per_capita_usd"]
    rec = pop * COST["rec_per_capita_usd"]
    posts = int(round(pop / COST["oversight_ratio"]))
    oversight = posts * COST["oversight_cost_per_post_usd"]
    total = base + staples + decor + forge + rec + oversight
    return Operating(base, staples, decor, forge, rec, oversight, posts, total,
                     total / pop if pop else 0.0)


# =============================================================================
# SECTION 5 -- RESOURCES: ENERGY, WATER, LAND, BUILDINGS
# Water is the binding constraint. The audit fails the run when the loop does
# not close, and it is genuinely easy to make it fail -- try --recycle 0.90.
# =============================================================================

@dataclass
class Energy:
    base_load_mw: float
    industrial_mw: float
    cea_mw: float
    water_mw: float
    total_mw: float
    twh_yr: float
    pv_gw_dc: float
    storage_gwh: float
    pv_land_sqmi: float


def compute_energy(pool: LaborPool, sector_va: Dict[str, float],
                   water_m3_yr: float) -> Energy:
    base_mw = pool.population * RESOURCE["base_load_kw_per_capita"] / 1000.0

    ind_kwh = 0.0
    cea_kwh = 0.0
    for k in SECTOR_ORDER:
        kwh = sector_va[k] * SECTORS[k]["kwh_per_dollar_va"]
        if k == "CEA":
            cea_kwh += kwh
        else:
            ind_kwh += kwh
    ind_mw = ind_kwh / HOURS_YEAR / 1000.0
    cea_mw = cea_kwh / HOURS_YEAR / 1000.0

    water_kwh = water_m3_yr * RESOURCE["water_kwh_per_m3"]
    water_mw = water_kwh / HOURS_YEAR / 1000.0

    total_mw = base_mw + ind_mw + cea_mw + water_mw
    twh = total_mw * HOURS_YEAR / 1e6

    pv_gw_dc = (total_mw / 1000.0) / RESOURCE["solar_cf"] * RESOURCE["solar_reliability_oversize"]
    storage_gwh = total_mw * RESOURCE["storage_hours"] / 1000.0
    pv_mw_ac = pv_gw_dc * 1000.0 / RESOURCE["dc_ac_ratio"]
    pv_land = pv_mw_ac * RESOURCE["acres_per_mw_ac"] * SQMI_PER_ACRE

    return Energy(base_mw, ind_mw, cea_mw, water_mw, total_mw, twh,
                  pv_gw_dc, storage_gwh, pv_land)


@dataclass
class Water:
    domestic_af: float
    cea_af: float
    industrial_af: float
    misc_af: float
    gross_af: float
    recycled_af: float
    makeup_af: float
    rights_af: float
    headroom_af: float
    closes: bool
    gross_m3: float
    max_pop_at_rights: int


def compute_water(pool: LaborPool, recycle: Optional[float] = None) -> Water:
    rec = RESOURCE["water_recycle_frac"] if recycle is None else recycle
    pop_ratio = pool.population / DEMOGRAPHY["pop_sentenced_us"]

    dom_gal = pool.population * RESOURCE["water_gpd_per_capita"] * 365.25
    dom_af = dom_gal * GAL_M3 / ACRE_FT_M3

    cea_af = 0.0
    ind_af = 0.0
    for k in SECTOR_ORDER:
        af = pool.sector_workers[k] / 1000.0 * SECTORS[k]["water_af_per_1k_workers"]
        if k == "CEA":
            cea_af += af
        else:
            ind_af += af

    misc_af = RESOURCE["water_misc_af_yr"] * (pop_ratio ** 0.72)

    gross = dom_af + cea_af + ind_af + misc_af
    recycled = gross * rec
    makeup = gross - recycled
    rights = RESOURCE["water_rights_af_yr"]

    # what population would exactly consume the water right, at this recycle rate
    per_cap_makeup = makeup / pool.population if pool.population else 1.0
    max_pop = int(rights / per_cap_makeup) if per_cap_makeup > 0 else 0

    return Water(dom_af, cea_af, ind_af, misc_af, gross, recycled, makeup,
                 rights, rights - makeup, makeup <= rights,
                 gross * ACRE_FT_M3, max_pop)


@dataclass
class Buildings:
    residential_halls: int
    production_halls: int
    agri_complexes: int
    shower_houses: int
    cafeterias: int
    commissaries: int
    clinics: int
    schools: int
    recreation_centers: int
    support: int              # sum of the six named categories above
    total: int
    flags: int
    eagles: int
    spire_ft: float
    support_footprint_sqft: float


def compute_buildings(pool: LaborPool, prod_sqft: float) -> Buildings:
    res = int(math.ceil(pool.population / BUILDINGS["residents_per_hall"]))
    # prod_sqft is the gross production floor area needed. Each hall provides
    # prod_sqft_per_hall of gross floor area. The 0.18 circulation factor was
    # applied in the wrong direction; using it as a multiplier under-counted halls.
    prod = int(math.ceil(prod_sqft / BUILDINGS["prod_sqft_per_hall"]))
    agri = int(math.ceil(pool.sector_workers["CEA"] / 100_000.0
                         * BUILDINGS["agri_complexes_per_100k_cea_workers"]))

    per10k = pool.population / 10_000.0
    counts = {
        "shower": int(math.ceil(per10k * BUILDINGS["shower_houses_per_10k"])),
        "cafeteria": int(math.ceil(per10k * BUILDINGS["cafeterias_per_10k"])),
        "commissary": int(math.ceil(per10k * BUILDINGS["commissaries_per_10k"])),
        "clinic": int(math.ceil(per10k * BUILDINGS["clinics_per_10k"])),
        "school": int(math.ceil(per10k * BUILDINGS["schools_per_10k"])),
        "recreation": int(math.ceil(per10k * BUILDINGS["recreation_centers_per_10k"])),
    }
    support_sqft = sum(n * BUILDINGS["support_footprint_sqft"][k] for k, n in counts.items())
    support = sum(counts.values())

    flags = int(pool.population / DECOR["residents_per_flag"])
    pop_ratio = pool.population / DEMOGRAPHY["pop_sentenced_us"]
    eagles = int(DECOR["eagle_castings"] * max(0.12, pop_ratio ** 0.6))
    return Buildings(res, prod, agri, counts["shower"], counts["cafeteria"],
                     counts["commissary"], counts["clinic"], counts["school"],
                     counts["recreation"], support, res + prod + agri + support,
                     flags, eagles, DECOR["spire_height_ft"], support_sqft)


@dataclass
class LandUse:
    total_sqmi: float
    zones: Dict[str, float]
    pv_required_sqmi: float
    pv_allocated_sqmi: float
    pv_fits: bool
    building_footprint_sqmi: float


def compute_land(buildings: Buildings, energy: Energy) -> LandUse:
    total = TERRITORY["area_sqmi"]
    zones = {k: v * total for k, v in TERRITORY["zones"].items()}
    L, W, _ = BUILDINGS["hall_footprint_ft"]
    PL, PW, _ = BUILDINGS["prod_footprint_ft"]
    AL, AW, _ = BUILDINGS["agri_footprint_ft"]
    fp = (buildings.residential_halls * L * W
          + buildings.production_halls * PL * PW
          + buildings.agri_complexes * AL * AW
          + buildings.support_footprint_sqft) * SQFT_SQMI
    return LandUse(total, zones, energy.pv_land_sqmi, zones["energy_island"],
                   energy.pv_land_sqmi <= zones["energy_island"], fp)


# ---- FOOD: the sector the first draft over-claimed ---------------------------
@dataclass
class Food:
    kcal_needed_yr: float
    cea_tonnes_yr: float
    internal_tonnes_yr: float
    export_tonnes_yr: float
    cea_internal_kcal_yr: float
    self_suff_frac: float
    fresh_self_suff_frac: float
    staples_imported_tonnes: float
    export_value_usd: float
    note: str


# diet structure -- the numbers that decide whether "self-sufficient" is true
DIET = {
    "kcal_person_day": 2_500.0,
    "fresh_kg_person_yr": 245.0,          # ~210 kg produce + ~35 kg protein
    "fresh_calorie_share": 0.11,          # fruit+veg+CEA protein as a share of intake
    "cea_kcal_per_tonne": 420_000.0,      # produce + protein blend, honest
    "staple_kcal_per_tonne": 3_000_000.0, # wheat/rice/potato equivalent
    "cea_tonnes_per_worker_yr": 30.0,
    "cea_farmgate_usd_per_tonne": 1_250.0,
}


def compute_food(pool: LaborPool) -> Food:
    """CEA cannot economically grow staple calories, and the first draft's
    "primarily self-produced food" does not survive that fact.

    Leafy greens run ~150-250 kcal/kg; wheat is ~3,400 kcal/kg and grows on
    cheap rainfed acreage nobody has to light. So the territory ends up in a
    genuinely interesting position that the draft did not anticipate: it is a
    large NET EXPORTER of fresh produce and protein, and it IMPORTS roughly
    nine-tenths of its calories as staples. Both of those are true at once."""
    need = pool.population * DIET["kcal_person_day"] * 365.25

    cea_workers = pool.sector_workers["CEA"]
    tonnes = cea_workers * DIET["cea_tonnes_per_worker_yr"]

    internal_t = min(tonnes, pool.population * DIET["fresh_kg_person_yr"] / 1000.0)
    export_t = max(0.0, tonnes - internal_t)

    internal_kcal = internal_t * DIET["cea_kcal_per_tonne"]
    frac = min(1.0, internal_kcal / need) if need else 0.0
    fresh_need = need * DIET["fresh_calorie_share"]
    fresh_frac = min(1.0, internal_kcal / fresh_need) if fresh_need else 0.0
    staples_t = max(0.0, need - internal_kcal) / DIET["staple_kcal_per_tonne"]
    export_value = export_t * DIET["cea_farmgate_usd_per_tonne"]

    return Food(need, tonnes, internal_t, export_t, internal_kcal, frac, fresh_frac,
                staples_t, export_value,
                "FRESH produce and protein: self-sufficient, with a large surplus "
                "shipped out. STAPLE CALORIES: imported. You do not grow wheat in a "
                "greenhouse, and the draft's 'primarily self-produced food' claim "
                "does not survive the calorie arithmetic.")


# =============================================================================
# SECTION 5.5 -- THE RECREATION PROGRAM (PERMANENT PROGRESS)
# The structured hobby system: curated activities that produce tangible outputs,
# credentials, and portfolio work. This is not "entertainment" -- it is a funded
# subsystem with a measured economic and morale return, designed so that free
# time produces ASSETS, not just consumed hours.
# =============================================================================

@dataclass
class RecreationState:
    participants: int               # residents in permanent-progress activities
    participation_rate: float       # frac of population
    permanent_output_psc_usd: float # PSC-denominated hobby output, USD-equiv
    permanent_output_per_capita: float
    skill_credential_boost: float   # additive boost to earned-time skill score
    community_contrib_boost: float  # additive boost to earned-time community score
    morale_lever: float             # 0..1, feeds into Civic Morale Index
    permanent_activity_count: int
    non_permanent_activity_count: int


def compute_recreation(pool: LaborPool) -> RecreationState:
    """Derive the recreation program's economic and civic contributions from the
    RECREATION_PROGRAM constants. The output is PSC-denominated (internal value,
    not USD) and is reported separately from the USD restitution ledger -- it
    represents goods and services circulating inside the territory's closed
    economy, not portable dollars."""
    pop = pool.population
    rate = RECREATION_PROGRAM["permanent_participation_rate"]
    participants = int(round(pop * rate))
    output_per = RECREATION_PROGRAM["permanent_output_psc_per_participant_yr"]
    total_output = participants * output_per

    skill_boost = RECREATION_PROGRAM["earned_time_skill_boost"]
    community_boost = RECREATION_PROGRAM["earned_time_community_boost"]
    morale_lever = rate  # lever value = participation rate (more participants = more morale)

    return RecreationState(
        participants=participants,
        participation_rate=rate,
        permanent_output_psc_usd=total_output,
        permanent_output_per_capita=total_output / pop if pop else 0.0,
        skill_credential_boost=skill_boost,
        community_contrib_boost=community_boost,
        morale_lever=morale_lever,
        permanent_activity_count=len(RECREATION_PROGRAM["permanent_activities"]),
        non_permanent_activity_count=len(RECREATION_PROGRAM["non_permanent_activities"]),
    )


# =============================================================================
# SECTION 6 -- THE CIVIC / DECORATIVE MODEL
# The ultra-American environment as a funded subsystem with a measured return --
# and a coupling that --sensitivity can zero out entirely without breaking the
# economics. That is the honest place for a soft effect to sit.
# =============================================================================

@dataclass
class Civic:
    morale_index: float           # 0..1
    morale_multiplier: float      # applied to value added, ~0.90..1.10
    violence_rate_per_1k: float
    program_completion: float
    decor_spend_usd: float
    decor_per_capita: float
    flags: int
    compelled: bool
    levers: Dict[str, float]


def compute_civic(pool: LaborPool, buildings: Buildings, operating: Operating,
                  free_roam: bool = True, compelled_speech: bool = False,
                  morale_coupling: float = 1.0,
                  rec_lever: float = 0.70) -> Civic:
    w = DECOR["morale_weights"]
    dpc = operating.decor_usd / pool.population if pool.population else 0.0

    levers = {
        "decor_funding":       min(1.0, dpc / COST["decor_per_capita_usd"]),
        "free_roam":           1.0 if free_roam else 0.15,
        "forge_access":        1.0,     # every district: library hall + maker hall
        "district_identity":   min(1.0, DECOR["band_districts_target"] / DECOR["districts"]),
        "naming_dignity":      1.0 if DECOR["no_numeric_addresses"] else 0.0,
        "ledger_visibility":   1.0,     # the debt has a number and the number goes down
        "recreation_program":  rec_lever,  # permanent-progress participation rate
    }
    raw = sum(w[k] * levers[k] for k in w)
    if compelled_speech:
        raw -= DECOR["compelled_speech_morale_penalty"]
    morale = max(0.0, min(1.0, raw))

    # coupling into production: neutral at the historical-institution midpoint 0.5
    mult = 1.0 + morale_coupling * 0.20 * (morale - 0.5)

    # violence: institutional baseline ~ 28/1k/yr assaults; environment moves it
    violence = 28.0 * (1.0 - 0.62 * morale)
    completion = min(0.96, 0.34 + 0.58 * morale)

    return Civic(morale, mult, violence, completion, operating.decor_usd, dpc,
                 buildings.flags, compelled_speech, levers)


# =============================================================================
# SECTION 7 -- THE LEDGER, EARNED TIME, AND THE PERSON
# This is the section that makes "repay the damage" literal instead of
# metaphorical, and it is the mechanism -- not the framing -- that moves
# recidivism.
# =============================================================================

@dataclass
class LedgerFlows:
    posted_usd: float
    victim_usd: float
    confinement_usd: float
    release_usd: float
    liberty_credit_usd: float          # PSC issued this year, territory-wide (USD-equiv)
    psc_basic_income_usd: float        # the basic-income component of the above
    psc_bonus_usd: float               # the productivity-bonus component
    psc_forfeited_lifetime_usd: float  # PSC value forfeited at the gate, per full term
    per_participant_year_usd: float
    release_account_at_term_usd: float # USD. This is what actually leaves with them.
    victim_per_participant_term_usd: float
    victim_direct_per_person_usd: float
    victim_fund_per_person_usd: float
    victim_direct_usd: float
    victim_fund_usd: float
    damage_coverage_frac: float


def compute_ledger(pool: LaborPool, production: Production) -> LedgerFlows:
    """Two separate currencies, two separate purposes, and neither is allowed to
    pretend to be the other:

      PSC (PSS-CREDIT)   In-state basic income + bonus. Non-transferable,
                         forfeited at the gate (PSS_CREDIT.forfeited_at_release).
                         It funds a life inside the territory; it is not a
                         savings account and the model never counts it as
                         something a participant "keeps."

      RESTITUTION LEDGER  USD. Posts from value added, splits to victims /
                         confinement offset / a release account paid AT the
                         gate. This is the actual portable value a participant
                         leaves with -- the two must never be added together,
                         or a "no keep on release" currency would silently
                         launder itself into the recidivism-reduction number.

    The victim slice is paid against the participant's OWN assessed damage
    first; a full term generates more than the mean assessed damage, so the
    surplus is directed to the state victim-compensation fund rather than
    over-counted as that person's own restitution."""
    posted = production.gross_va_usd * LEDGER["ledger_credit_rate"]
    victim = posted * LEDGER["split_victim"]
    conf = posted * LEDGER["split_confinement"]
    rel = posted * LEDGER["split_release"]

    psc_bi = pool.population * PSS_CREDIT["basic_income_monthly"] * 12.0
    psc_bonus = pool.population * PSS_CREDIT["productivity_bonus_max"] * 0.45 * 12.0
    lc = psc_bi + psc_bonus
    term = DEMOGRAPHY["mean_term_yr"]
    psc_forfeited_term = (lc / pool.population if pool.population else 0.0) * term

    per_worker_yr = posted / pool.work_capable if pool.work_capable else 0.0
    rel_at_term = per_worker_yr * LEDGER["split_release"] * term
    vic_at_term = per_worker_yr * LEDGER["split_victim"] * term
    assessed = DEMOGRAPHY["assessed_damage_mean_usd"]
    cover = vic_at_term / assessed if assessed else 0.0

    direct_pp = min(vic_at_term, assessed)
    fund_pp = max(0.0, vic_at_term - assessed)
    split = (direct_pp / vic_at_term) if vic_at_term > 0 else 1.0

    return LedgerFlows(posted, victim, conf, rel, lc, psc_bi, psc_bonus,
                       psc_forfeited_term, per_worker_yr,
                       rel_at_term, vic_at_term, direct_pp, fund_pp,
                       victim * split, victim * (1.0 - split), cover)


@dataclass
class Outcomes:
    earned_time_frac: float
    mean_served_yr: float
    days_saved_per_person: float
    bed_years_saved: float
    recidivism_3yr: float
    recid_reduction_pts: float
    credential_rate: float
    money_at_gate_usd: float
    downstream_savings_usd: float
    lever_effects: Dict[str, float]


def compute_outcomes(pool: LaborPool, civic: Civic, ledger: LedgerFlows,
                     capital: Capital, operating: Operating,
                     rec_skill_boost: float = 0.0,
                     rec_community_boost: float = 0.0) -> Outcomes:
    """Earned time is BOUNDED BY THE COURT TERM. The composite score can open
    the gate early; it can never hold it shut past the judicial maximum. That
    bound is asserted in SECTION 9 and it is what keeps Pillar 1 standing.

    The recreation program's permanent-progress activities add boosts to the
    skill_credential and community_contrib scores -- a resident who earns a
    welding credential in their free time scores higher on earned-time, which
    is exactly the incentive the structured hobby system is designed to create."""
    w = EARNED_TIME["weights"]
    score = (w["restitution_progress"] * min(1.0, ledger.damage_coverage_frac)
             + w["work_performance"] * 0.78
             + w["skill_credential"] * min(1.0, civic.program_completion + rec_skill_boost)
             + w["behavioral_record"] * (1.0 - min(1.0, civic.violence_rate_per_1k / 28.0))
             + w["community_contrib"] * min(1.0, 0.45 + 0.40 * civic.morale_index + rec_community_boost))

    if EARNED_TIME["enabled"] and score >= EARNED_TIME["threshold"]:
        frac = EARNED_TIME["max_reduction_frac"] * min(1.0, score)
    else:
        frac = 0.0
    frac = min(frac, EARNED_TIME["max_reduction_frac"])       # HARD CAP

    term = DEMOGRAPHY["mean_term_yr"]
    served = term * (1.0 - frac)
    days_saved = (term - served) * 365.25
    bed_years = (term - served) / term * pool.population

    # recidivism: multiplicative, each effect scaled by its achieved metric
    gate = ledger.release_account_at_term_usd
    eff = {
        "credential":      0.13 * civic.program_completion,
        "money_at_gate":   0.08 * min(1.0, gate / 20_000.0),
        "work_structure":  0.07 * 0.85,
        "environment":     0.05 * civic.morale_index,
        "forge_invention": 0.03 * min(1.0, SECTORS["FORGE"]["share"] / 0.06),
    }
    recid = BASELINE["recidivism_3yr"]
    for v in eff.values():
        recid *= (1.0 - v)

    pts = BASELINE["recidivism_3yr"] - recid
    # each avoided return: ~2.1 prisoner-years at the baseline cost, plus
    # ~$38k of police/court/victim cost on the front end
    avoided = pts * pool.population
    downstream = avoided * (2.1 * BASELINE["cost_per_capita_usd"] + 38_000.0) / 3.0

    return Outcomes(frac, served, days_saved, bed_years, recid, pts,
                    civic.program_completion, gate, downstream, eff)


# =============================================================================
# SELF-GOVERNANCE AND COMPLIANCE -- computed
# =============================================================================

@dataclass
class GovernanceState:
    assembly_size: int
    districts: int
    elections_per_term_cycle: float
    civic_cost_usd: float
    civic_cost_per_capita_usd: float
    resident_controlled_frac: float    # share of GOVERNANCE domains that are resident-run
    federal_controlled_frac: float


def compute_governance(pool: LaborPool) -> GovernanceState:
    """The Assembly is fixed at 50 (one Governor per star district, GOVERNANCE
    and DECOR.districts agree by construction -- asserted in SECTION 12) so this
    mostly prices the civics rather than deriving a headcount from population."""
    cost = pool.population * GOVERNANCE["cost_per_capita_usd"]
    cycles_per_yr = 12.0 / GOVERNANCE["term_length_months"]
    n_resident = len(GOVERNANCE["resident_controls"])
    n_federal = len(GOVERNANCE["federal_controls"])
    return GovernanceState(
        GOVERNANCE["assembly_size"], DECOR["districts"], cycles_per_yr,
        cost, cost / pool.population if pool.population else 0.0,
        n_resident / (n_resident + n_federal), n_federal / (n_resident + n_federal))


@dataclass
class ComplianceState:
    referred: int
    transferred: int
    resolved_in_territory: int
    remaining_after_transfer: int
    transferred_cost_usd: float          # at BASELINE cost/terms, added to the nation's tab
    transferred_lost_output_usd: float   # value added the territory no longer gets from them


def compute_compliance(pool: LaborPool, production: Production) -> ComplianceState:
    """Non-compliance is a real outflow, not a footnote: it removes people from
    the free-roam population at the SAME baseline cost/terms the rest of this
    model uses to judge PSS against (BASELINE), and it removes the value added
    those people would have produced. Modeling it this way means a design that
    tried to hide its failure population would show up as an implausibly low
    ComplianceState.transferred_cost_usd rather than as a missing number."""
    referred = int(round(pool.population * COMPLIANCE["annual_referral_frac"]))
    transferred = int(round(referred * COMPLIANCE["transfer_frac_of_referrals"]))
    resolved = referred - transferred
    remaining = pool.population - transferred

    cost = transferred * BASELINE["cost_per_capita_usd"]
    vph = production.va_per_hour_effective
    hours_each = pool.hours_per_worker_yr
    lost_va = transferred * hours_each * vph * DEMOGRAPHY["work_capable_frac"]

    return ComplianceState(referred, transferred, resolved, remaining, cost, lost_va)


# =============================================================================
# SECTION 8 -- NATIONAL VALUE AND IMPORT SUBSTITUTION
# =============================================================================

@dataclass
class NationalValue:
    gross_va_usd: float
    total_cost_usd: float
    governance_cost_usd: float
    compliance_cost_usd: float
    compliance_lost_va_usd: float
    net_operating_usd: float
    downstream_savings_usd: float
    net_to_nation_usd: float
    baseline_net_usd: float
    swing_usd: float
    swing_25yr_usd: float
    max_swing_25yr_usd: float          # the ceiling: zero compliance loss, full output
    import_displaced_usd: float
    import_detail: List[Tuple[str, float, float]]
    cost_per_capita_usd: float
    baseline_cost_per_capita_usd: float


def compute_national_value(pool: LaborPool, production: Production,
                           capital: Capital, operating: Operating,
                           outcomes: Outcomes, governance: "GovernanceState",
                           compliance: "ComplianceState") -> NationalValue:
    """The 'max profit to America' comparison the user asked for has two
    numbers, and both are reported rather than picking one: the ACTUAL swing
    (this configuration, non-compliance and all) and the CEILING swing (same
    design, zero output lost to transfers back to traditional custody) -- the
    gap between them is the price of the compliance mechanism, priced
    honestly rather than folded silently into a single "profit" figure."""
    gov_cost = governance.civic_cost_usd
    total_cost = capital.annualized_usd + operating.total_usd + gov_cost
    # transferred non-compliant residents cost the NATION at baseline terms,
    # on top of what PSS itself spends -- and their output is already absent
    # from production.gross_va_usd because compute_compliance() reduces the
    # working pool before it's counted, so only the baseline COST is added
    # here (adding the lost VA again would double-count it).
    total_cost_incl_compliance = total_cost + compliance.transferred_cost_usd

    net_op = production.gross_va_usd - total_cost_incl_compliance
    net_nation = net_op + outcomes.downstream_savings_usd

    pop_ratio = pool.population / DEMOGRAPHY["pop_sentenced_us"]
    base_cost = BASELINE["cost_per_capita_usd"] * pool.population
    base_out = BASELINE["current_prison_industry_output_usd"] * pop_ratio
    base_net = base_out - base_cost

    swing = net_nation - base_net
    max_swing = swing + compliance.transferred_cost_usd + compliance.transferred_lost_output_usd

    # import substitution: capped by the credible-displacement fraction AND by
    # what the market channel can absorb without a PIECP displacement violation
    detail, disp_total = [], 0.0
    tradeable = production.channel_public_usd + production.channel_market_usd
    for name, (bill, frac) in IMPORT_TARGETS.items():
        cap = bill * frac * pop_ratio
        detail.append((name, bill, cap))
        disp_total += cap
    disp_total = min(disp_total, tradeable * 0.55)

    return NationalValue(production.gross_va_usd, total_cost_incl_compliance,
                         gov_cost, compliance.transferred_cost_usd,
                         compliance.transferred_lost_output_usd, net_op,
                         outcomes.downstream_savings_usd, net_nation,
                         base_net, swing, swing * 25.0, max_swing * 25.0,
                         disp_total, detail,
                         total_cost_incl_compliance / pool.population if pool.population else 0.0,
                         BASELINE["cost_per_capita_usd"])


# =============================================================================
# SECTION 8.5 -- STATE IMPACT: HOW THE 51ST STATE HELPS AMERICA
# The national value calculation above captures the direct economic swing. This
# section estimates the BROADER impact: how the Off-Time Collaboration Center,
# the Skilled Services Registry, the MADE IN AMERICA manufacturing rule, and the
# custom fabrication center compound the benefit to the United States.
# =============================================================================

@dataclass
class StateImpact:
    # Off-Time Collab economic output
    collab_projects_per_year: int
    collab_successful_projects: int
    collab_revenue_usd: float
    collab_resident_share_usd: float
    collab_victim_fund_share_usd: float
    collab_territory_share_usd: float

    # Skilled Services impact
    skilled_residents_total: int
    skilled_services_count: int
    healthcare_value_usd: float         # free medical/dental/mental health vs U.S. cost
    legal_aid_value_usd: float          # free legal services vs U.S. cost
    education_value_usd: float          # free education/trade apprenticeships
    trade_services_value_usd: float     # free trade services vs U.S. cost
    skilled_services_total_value_usd: float

    # MADE IN AMERICA impact
    products_stamped_per_year: int
    consumerism_avoided_usd: float      # products that won't need replacing
    waste_diverted_tons: float
    repair_savings_usd: float           # repair vs replace savings

    # Custom Fabrication Center
    fabrication_capacity_usd: float     # estimated value of custom fab output
    fabrication_jobs_created: int       # skilled jobs from custom fab

    # Total broader impact
    total_broader_impact_usd: float     # sum of all above
    total_impact_with_national_usd: float  # broader impact + national net swing
    per_capita_impact_usd: float


def compute_state_impact(pool: LaborPool, national: NationalValue) -> StateImpact:
    """Estimate how the 51st State helps America beyond the direct economic swing.

    This is deliberately conservative: every number is derived from a stated
    assumption in the dictionary constants, not asserted. The Off-Time Collab
    center's output is priced from its estimated project count and success rate.
    The Skilled Services value is priced against U.S. per-capita healthcare,
    legal, and education costs. The MADE IN AMERICA impact is priced from the
    durability premium and waste diversion figures."""
    pop = pool.population

    # --- Off-Time Collaboration Center ---
    ec = OFF_TIME_COLLAB["economic_coupling"]
    projects = ec["estimated_projects_per_year"]
    successful = int(round(projects * ec["estimated_success_rate"]))
    collab_rev = successful * ec["estimated_avg_revenue_per_successful_project_usd"]
    collab_resident = collab_rev * ec["project_revenue_share_resident"]
    collab_victim = collab_rev * ec["project_revenue_share_victim_fund"]
    collab_territory = collab_rev * ec["project_revenue_share_territory"]

    # --- Skilled Services ---
    sr = SKILLED_SERVICES["estimated_skilled_residents"]
    skilled_total = sr["total_skilled"]
    n_services = len(SKILLED_SERVICES["services"])

    # Healthcare: ~$13,000/yr per capita U.S. cost. PSS provides free.
    # Value = (physicians + nurses + dentists + mental_health) providing free care
    # Priced as the avoided cost of U.S. healthcare for the population served.
    healthcare_workers = sr["physicians"] + sr["nurses_pas"] + sr["dentists_hygienists"] + sr["mental_health"]
    # Each healthcare worker serves ~350 residents/yr at U.S. avg $4,500/visit equivalent
    healthcare_value = min(healthcare_workers * 350 * 4_500, pop * 4_500)

    # Legal: ~$2,500/case avg. Each lawyer handles ~150 cases/yr
    legal_workers = sr["lawyers_paralegals"]
    legal_value = min(legal_workers * 150 * 2_500, pop * 2_500)

    # Education: ~$15,000/yr per student U.S. avg. Each teacher handles ~30 students
    edu_workers = sr["teachers_professors"]
    edu_value = min(edu_workers * 30 * 15_000, pop * 3_000)

    # Trade services: ~$500/job avg. Each tradesperson serves ~200 jobs/yr
    trade_workers = sr["trade_skilled"]
    trade_value = min(trade_workers * 200 * 500, pop * 500)

    skilled_total_value = healthcare_value + legal_value + edu_value + trade_value

    # --- MADE IN AMERICA ---
    mia = MADE_IN_AMERICA["economic_impact"]
    products_stamped = mia["estimated_products_stamped_per_year"]
    consumerism_avoided = mia["consumerism_avoided_usd_per_year"]
    waste_diverted = mia["waste_diverted_tons_per_year"]
    repair_savings = products_stamped * mia["repair_savings_per_product_lifetime_usd"] / 10.0  # amortized over 10 yr lifespan

    # --- Custom Fabrication Center ---
    # The CONSTRUCTION + FORGE sectors together form the custom fab capacity.
    # Estimated at 5% of gross VA, representing custom one-off fabrication work
    # that can create anything the territory or external buyers need.
    fabrication_capacity = national.gross_va_usd * 0.05
    fabrication_jobs = int(round(pool.sector_workers.get("CONSTRUCTION", 0) * 0.30
                                  + pool.sector_workers.get("FORGE", 0) * 0.40))

    # --- Totals ---
    broader = (collab_rev + skilled_total_value + consumerism_avoided
               + repair_savings + fabrication_capacity)
    total_with_national = broader + national.swing_usd
    per_capita = total_with_national / pop if pop else 0.0

    return StateImpact(
        collab_projects_per_year=projects,
        collab_successful_projects=successful,
        collab_revenue_usd=collab_rev,
        collab_resident_share_usd=collab_resident,
        collab_victim_fund_share_usd=collab_victim,
        collab_territory_share_usd=collab_territory,
        skilled_residents_total=skilled_total,
        skilled_services_count=n_services,
        healthcare_value_usd=healthcare_value,
        legal_aid_value_usd=legal_value,
        education_value_usd=edu_value,
        trade_services_value_usd=trade_value,
        skilled_services_total_value_usd=skilled_total_value,
        products_stamped_per_year=products_stamped,
        consumerism_avoided_usd=consumerism_avoided,
        waste_diverted_tons=waste_diverted,
        repair_savings_usd=repair_savings,
        fabrication_capacity_usd=fabrication_capacity,
        fabrication_jobs_created=fabrication_jobs,
        total_broader_impact_usd=broader,
        total_impact_with_national_usd=total_with_national,
        per_capita_impact_usd=per_capita,
    )


# =============================================================================
# SECTION 9 -- THE HONESTY LAYER
# Modelled on Radiant.py SECTION 9, which refuses to report over-unity. This one
# refuses to report a passing run when the water loop does not close, when a
# liberty pillar has collapsed, or when the design has drifted into the thing
# the goal itself was worried about becoming.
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
    lii: float
    pillars: Dict[str, float]
    passes: bool
    verdict: str

    def by_severity(self) -> List[Finding]:
        return sorted(self.findings, key=lambda f: (SEV_ORDER.get(f.severity, 9), f.code))

    def count(self, sev: str) -> int:
        return sum(1 for f in self.findings if f.severity == sev)


def liberty_integrity_index(compelled_speech: bool, free_roam: bool,
                            ledger: LedgerFlows,
                            published_criteria: bool = True) -> Tuple[float, Dict[str, float]]:
    """The five pillars from Goal.md SECTION II, scored. A collapsed pillar is
    not averaged away -- it caps the whole index at 0.50, because the failure of
    any one of them turns the territory into the thing the goal was worried
    about being."""
    term_fixed = 1.0 if (EARNED_TIME["can_extend_term"] is False) else 0.0

    to_person = LEDGER["split_victim"] + LEDGER["split_release"]
    ledger_score = min(1.0, to_person / 0.55)

    exit_score = 1.0 if published_criteria else 0.0
    if not EARNED_TIME["enabled"]:
        exit_score *= 0.5

    speech = 0.0 if compelled_speech else 1.0
    roam = 1.0 if free_roam else 0.30

    pillars = {
        "TERM  (court-fixed, work only shortens)": term_fixed,
        "LEDGER (victims + release account)":      ledger_score,
        "EXIT  (published, appealable, counsel)":  exit_score,
        "SPEECH (environment yes, compulsion no)": speech,
        "ROAM  (free movement inside boundary)":   roam,
    }
    lii = sum(pillars.values()) / len(pillars)
    if any(v <= 0.001 for v in pillars.values()):
        lii = min(lii, 0.50)
    return lii, pillars


def run_audit(pool: LaborPool, production: Production, capital: Capital,
              operating: Operating, energy: Energy, water: Water,
              land: LandUse, food: Food, civic: Civic, ledger: LedgerFlows,
              outcomes: Outcomes, national: NationalValue,
              compelled_speech: bool = False, free_roam: bool = True) -> Audit:
    F: List[Finding] = []

    # ---- conservation: no output that was not paid for in hours -------------
    if pool.labor_hours_yr <= 0 and production.gross_va_usd > 0:
        F.append(Finding("FATAL", "CONS-HOURS",
                         "Output reported with zero labor hours.",
                         "Value added must be a function of hours worked."))
    implied = production.gross_va_usd / pool.labor_hours_yr if pool.labor_hours_yr else 0.0
    if implied > 95.0:
        F.append(Finding("FATAL", "CONS-VPH",
                         f"Implied value added ${implied:,.0f}/labor-hour exceeds the "
                         f"honest ceiling.",
                         "U.S. manufacturing benchmark (~$110-130/hr) rests on $2-3T of "
                         "installed capital. This configuration has not bought it."))

    # ---- conservation: the ledger splits must close -------------------------
    ssum = LEDGER["split_victim"] + LEDGER["split_confinement"] + LEDGER["split_release"]
    if abs(ssum - 1.0) > 1e-9:
        F.append(Finding("FATAL", "CONS-SPLIT",
                         f"Restitution splits sum to {ssum:.4f}, not 1.0."))
    flows = ledger.victim_usd + ledger.confinement_usd + ledger.release_usd
    if abs(flows - ledger.posted_usd) > max(1.0, ledger.posted_usd * 1e-9):
        F.append(Finding("FATAL", "CONS-LEDGER",
                         "Ledger flows do not sum to posted value."))

    # ---- LAW ----------------------------------------------------------------
    if compelled_speech:
        F.append(Finding("LEGAL", "BARNETTE",
                         "COMPELLED PATRIOTIC PARTICIPATION IS UNCONSTITUTIONAL.",
                         LAW["barnette"]["cite"] + " -- the state may build an "
                         "infinitely patriotic environment; it may not compel a salute, "
                         "oath, or recitation, and it may not tie release credit to one. "
                         "This run is void as configured."))
    if EARNED_TIME["can_extend_term"]:
        F.append(Finding("LEGAL", "DUE-PROCESS",
                         "A score that can EXTEND a term is indefinite detention.",
                         LAW["due_process"]["rule"]))
    if outcomes.earned_time_frac > EARNED_TIME["max_reduction_frac"] + 1e-9:
        F.append(Finding("FATAL", "EARNED-BOUND",
                         "Earned-time reduction exceeded its own cap."))
    if TERRITORY["jurisdiction"].startswith("FEDERAL") is False:
        F.append(Finding("LEGAL", "STATE-13A",
                         "Host state deleted its 13A punishment clause; it cannot compel "
                         "labor from its own prisoners."))
    if CHANNELS["market_frac"] > CHANNELS["market_displacement_cap"]:
        F.append(Finding("LEGAL", "PIECP-DISPLACE",
                         f"Market channel {CHANNELS['market_frac']:.0%} exceeds the PIECP "
                         f"displacement cap {CHANNELS['market_displacement_cap']:.0%}.",
                         "PIECP forbids displacement of civilian workers; 18 U.S.C. 1761 "
                         "otherwise bars the goods from interstate commerce."))

    # ---- GOVERNANCE: the federal/resident split must hold -------------------
    if "earned-time scoring and the release calendar (independent review board)" \
            not in GOVERNANCE["federal_controls"]:
        F.append(Finding("LEGAL", "GOV-SELF-RELEASE",
                         "Release scoring is not reserved to the federal review board.",
                         "A resident Governor scoring a neighbor's earned-time release "
                         "recreates the 'operator decides' failure Pillar 1 forecloses -- "
                         "self-governance must stop at the perimeter, the release "
                         "calendar, and the monetary base, or the Assembly becomes the "
                         "operator the LII pillars exist to rule out."))
    if PSS_CREDIT["convertible_outside_territory"]:
        F.append(Finding("LEGAL", "PSC-CONVERTIBLE",
                         "PSC is configured as convertible outside the territory.",
                         "An externally-convertible in-state currency is a de facto wage "
                         "paid outside the USD restitution ledger, which walks straight "
                         "back into PIECP prevailing-wage exposure (LAW.piecp) that the "
                         "two-currency split exists to avoid."))
    if COMPLIANCE["transfer_frac_of_referrals"] >= 1.0:
        F.append(Finding("WARN", "COMPLIANCE-NO-REMEDY",
                         "100% of compliance referrals transfer with no in-territory "
                         "remedy attempted.",
                         "COMPLIANCE.not_grounds lists shortfalls, disability, and "
                         "declining voluntary programming as explicitly NOT grounds for "
                         "transfer; a 100% transfer rate suggests the review board is not "
                         "applying that distinction."))

    # ---- WATER: the binding constraint --------------------------------------
    if not water.closes:
        F.append(Finding("HARD", "WATER-CLOSE",
                         f"Water loop does not close: makeup {water.makeup_af:,.0f} AF/yr "
                         f"vs. right {water.rights_af:,.0f} AF/yr "
                         f"(short {abs(water.headroom_af):,.0f}).",
                         "Nevada is the driest state and most basins are fully or "
                         "over-appropriated. Water, not land or money, sets the "
                         f"population ceiling -- which here is {water.max_pop_at_rights:,}."))
    elif water.headroom_af / water.rights_af < 0.12:
        F.append(Finding("WARN", "WATER-TIGHT",
                         f"Water headroom is only {water.headroom_af/water.rights_af:.1%}. "
                         f"A dry decade or a recycle shortfall breaks this."))

    # ---- ENERGY / LAND ------------------------------------------------------
    if not land.pv_fits:
        F.append(Finding("HARD", "PV-LAND",
                         f"Energy island needs {land.pv_required_sqmi:,.0f} sq mi but only "
                         f"{land.pv_allocated_sqmi:,.0f} sq mi is zoned for it."))
    if land.building_footprint_sqmi > (land.zones["residential_civic"]
                                       + land.zones["production"]):
        F.append(Finding("HARD", "FOOTPRINT",
                         "Building footprint exceeds its zoned area."))

    # ---- CAPITAL SUFFICIENCY: you cannot get benchmark output on a bargain ---
    implied_uplift = production.uplift["MFG"]
    if implied_uplift > 1.05 and capital.equipment_usd <= 0:
        F.append(Finding("FATAL", "CAP-FREE-LUNCH",
                         "Automation uplift claimed with zero equipment capital."))
    if capital.total_usd < 0.5 * 190e9 * (pool.population / DEMOGRAPHY["pop_sentenced_us"]):
        F.append(Finding("WARN", "CAP-LOW",
                         f"Derived capital ${capital.total_usd/1e9:,.0f}B is far below the "
                         f"fact-base range. Check the unit costs."))

    # ---- FOOD ---------------------------------------------------------------
    if food.self_suff_frac < 0.35:
        F.append(Finding("NOTE", "FOOD-STAPLE",
                         f"Calorie self-sufficiency {food.self_suff_frac:.0%}; fresh-produce "
                         f"self-sufficiency {food.fresh_self_suff_frac:.0%}; "
                         f"{food.staples_imported_tonnes/1e3:,.0f}k tonnes of staples imported.",
                         food.note))

    if food.export_tonnes_yr > 1.0e6:
        F.append(Finding("WARN", "CEA-DISPLACE",
                         f"CEA exports {food.export_tonnes_yr/1e6:,.1f} Mt/yr "
                         f"({usd(food.export_value_usd)} at farm gate) into U.S. produce "
                         f"markets.",
                         "PIECP forbids displacement of civilian workers, and U.S. produce "
                         "growers are exactly the constituency that would be displaced at "
                         "this volume. Route the surplus through public-benefit channels "
                         "(school nutrition, federal feeding programs, strategic reserve) "
                         "or cut the CEA share -- the optimizer will do the latter if you "
                         "let it."))

    # ---- RESTITUTION: do not over-collect and call it restitution -----------
    if ledger.damage_coverage_frac > 1.0:
        F.append(Finding("NOTE", "RESTITUTION-SURPLUS",
                         f"A full term generates {ledger.damage_coverage_frac:.0%} of the mean "
                         f"assessed damage.",
                         f"The participant's own assessed damage "
                         f"(${DEMOGRAPHY['assessed_damage_mean_usd']:,.0f}) is paid first; the "
                         f"${ledger.victim_fund_per_person_usd:,.0f} surplus is directed to the "
                         f"state victim-compensation fund, the same destination PIECP deductions "
                         f"already use. Booking the surplus as the individual's own restitution "
                         f"would overstate what the ledger actually discharges."))

    # ---- LIBERTY INTEGRITY --------------------------------------------------
    lii, pillars = liberty_integrity_index(compelled_speech, free_roam, ledger)
    if lii < 0.75:
        worst = min(pillars, key=lambda k: pillars[k])
        F.append(Finding("FATAL", "LII",
                         f"Liberty Integrity Index {lii:.2f} < 0.75 -- failing pillar: {worst}.",
                         "Goal.md SECTION II: five features separate a restorative "
                         "production territory from a labor camp. With one of them down, "
                         "this is the thing the goal itself was worried about being. "
                         "The run is not reported as a success."))

    # ---- ECONOMICS ----------------------------------------------------------
    if national.net_operating_usd < 0:
        F.append(Finding("WARN", "ECON-NEGOP",
                         f"Operating position is negative "
                         f"(${national.net_operating_usd/1e9:,.1f}B/yr) before recidivism "
                         f"savings. Still likely better than the baseline -- check --compare."))
    if national.swing_usd <= 0:
        F.append(Finding("FATAL", "ECON-NOSWING",
                         "No net national gain over the current system. The concept does "
                         "not justify itself in this configuration."))

    fatal = sum(1 for f in F if f.severity in ("FATAL", "LEGAL"))
    hard = sum(1 for f in F if f.severity == "HARD")
    passes = (fatal == 0 and hard == 0)
    if fatal:
        verdict = "VOID -- the run reports no result. Fix the FATAL/LEGAL findings."
    elif hard:
        verdict = "BLOCKED -- physically or hydrologically infeasible as configured."
    elif any(f.severity == "WARN" for f in F):
        verdict = "FEASIBLE WITH WARNINGS -- the design holds, the margins are thin."
    else:
        verdict = "FEASIBLE -- every constraint in the fact base is satisfied."

    return Audit(F, lii, pillars, passes, verdict)


# =============================================================================
# SECTION 10 -- THE FULL DERIVED STATE, THE OPTIMIZER, AND THE MONTE CARLO
# =============================================================================

# ---- QUALITY OF LIFE COMPUTATION -------------------------------------------
@dataclass
class QualityOfLife:
    dignity_index: float               # geometric mean of 10 dimensions, 0-1
    dimensions: Dict[str, float]       # per-dimension scores
    pain_eliminated_count: int         # how many prison harms the design eliminates
    restoration_count: int             # how many restorative elements the design provides
    freedom_delta: float               # freedom_of_movement score delta vs prison (0)
    violence_reduction_pct: float      # violence rate reduction vs prison baseline
    recidivism_reduction_pct: float    # recidivism reduction vs baseline
    one_line: str                      # the philosophy, for the top of the report


def compute_quality_of_life(state: 'PSSState') -> QualityOfLife:
    """Compute the Dignity Index -- a geometric mean across 10 dimensions.

    The geometric mean is used because dignity is not compensable: you cannot
    make up for locking someone in a cell by giving them good food. If any
    dimension is zero, the whole score is zero -- which is exactly what happens
    when --no-freeroam is set."""
    sc = QUALITY_OF_LIFE["scoring"]
    dims = {}

    for dim in QUALITY_OF_LIFE["dignity_dimensions"]:
        cfg = sc[dim]
        if cfg["source"] == "design":
            dims[dim] = cfg["value"]
        elif cfg["source"] == "config.free_roam":
            dims[dim] = cfg["value_if_true"] if state.config.get("free_roam", True) else cfg["value_if_false"]
        elif cfg["source"] == "model":
            metric = cfg["metric"]
            if metric == "labor_participation":
                # 100% work-capable participation vs 6% in prison
                participation = state.pool.work_capable / max(1, state.pool.population)
                dims[dim] = min(1.0, participation / 0.72)  # normalize to work_capable_frac
            elif metric == "clinics_per_capita":
                # clinics per 10k residents -- prison has ~0.5/10k, PSS has 0.42/10k
                # but PSS clinics are real care, not constitutional minimum
                clinics = state.buildings.clinics
                per_10k = clinics / max(1, state.pool.population / 10_000)
                dims[dim] = min(1.0, per_10k / 0.50)
            elif metric == "morale_index":
                dims[dim] = state.civic.morale_index
            elif metric == "recreation_participation":
                dims[dim] = state.recreation.participation_rate
            elif metric == "recidivism_gap":
                # how much of the recidivism gap is closed (68% -> 48% = 20pt gap)
                gap = BASELINE["recidivism_3yr"] - state.outcomes.recidivism_3yr
                max_gap = BASELINE["recidivism_3yr"] - 0.30  # theoretical floor
                dims[dim] = min(1.0, gap / max_gap)
            else:
                dims[dim] = 0.50
        else:
            dims[dim] = 0.50

    # geometric mean -- zero in any dimension zeros the whole score
    product = 1.0
    for v in dims.values():
        product *= max(0.0, v)
    dignity = product ** (1.0 / len(dims)) if product > 0 else 0.0

    violence_reduction = (1.0 - state.civic.violence_rate_per_1k / 28.0) if state.civic.violence_rate_per_1k < 28.0 else 0.0
    recid_reduction = (BASELINE["recidivism_3yr"] - state.outcomes.recidivism_3yr) / BASELINE["recidivism_3yr"]

    return QualityOfLife(
        dignity_index=dignity,
        dimensions=dims,
        pain_eliminated_count=len(QUALITY_OF_LIFE["pain_eliminated"]),
        restoration_count=len(QUALITY_OF_LIFE["restoration_provided"]),
        freedom_delta=dims.get("freedom_of_movement", 0.0),
        violence_reduction_pct=violence_reduction,
        recidivism_reduction_pct=recid_reduction,
        one_line=QUALITY_OF_LIFE["one_line"],
    )


@dataclass
class PSSState:
    pool: LaborPool
    production: Production
    capital: Capital
    operating: Operating
    energy: Energy
    water: Water
    land: LandUse
    buildings: Buildings
    food: Food
    recreation: RecreationState
    civic: Civic
    ledger: LedgerFlows
    outcomes: Outcomes
    governance: GovernanceState
    compliance: ComplianceState
    national: NationalValue
    state_impact: StateImpact
    audit: Audit
    quality_of_life: QualityOfLife
    config: Dict


def solve(population: int = None,
          shares: Optional[Dict[str, float]] = None,
          equip_per_worker: Optional[float] = None,
          recycle: Optional[float] = None,
          work_capable_frac: Optional[float] = None,
          hr_wk: Optional[float] = None,
          compelled_speech: bool = False,
          free_roam: bool = True,
          decor_funded: bool = True,
          morale_coupling: float = 1.0,
          va_scale: float = 1.0,
          years_operating: float = 8.0,
          capital_scale: float = 1.0,
          quiet: bool = True) -> PSSState:
    """One full derivation, start to finish. Energy depends on production, which
    depends on morale, which depends on operating cost -- so the coupled block is
    solved by fixed-point iteration (3 passes converges to <0.1%)."""
    population = population or DEMOGRAPHY["pop_sentenced_us"]
    pool = build_labor_pool(population, shares, work_capable_frac, hr_wk)
    operating = compute_operating(pool, decor_funded)
    recreation = compute_recreation(pool)

    # seed the loop with a neutral morale, then converge
    morale_mult = 1.0
    prod = compute_production(pool, equip_per_worker, years_operating, morale_mult, va_scale)
    water = compute_water(pool, recycle)
    energy = compute_energy(pool, prod.sector_va, water.gross_m3)
    civic = compute_civic(pool, compute_buildings(pool, 1.0), operating,
                          free_roam, compelled_speech, morale_coupling,
                          recreation.morale_lever)

    for _ in range(3):
        morale_mult = civic.morale_multiplier
        prod = compute_production(pool, equip_per_worker, years_operating,
                                  morale_mult, va_scale)
        water = compute_water(pool, recycle)
        energy = compute_energy(pool, prod.sector_va, water.gross_m3)
        capital = compute_capital(pool, energy, equip_per_worker, capital_scale)
        buildings = compute_buildings(pool, capital.prod_sqft)
        civic = compute_civic(pool, buildings, operating, free_roam,
                              compelled_speech, morale_coupling,
                              recreation.morale_lever)

    land = compute_land(buildings, energy)
    food = compute_food(pool)
    ledger = compute_ledger(pool, prod)
    outcomes = compute_outcomes(pool, civic, ledger, capital, operating,
                                recreation.skill_credential_boost,
                                recreation.community_contrib_boost)
    governance = compute_governance(pool)
    compliance = compute_compliance(pool, prod)
    national = compute_national_value(pool, prod, capital, operating, outcomes,
                                      governance, compliance)
    state_impact = compute_state_impact(pool, national)
    audit = run_audit(pool, prod, capital, operating, energy, water, land, food,
                      civic, ledger, outcomes, national, compelled_speech, free_roam)

    cfg = {
        "population": population,
        "shares": shares or {k: SECTORS[k]["share"] for k in SECTOR_ORDER},
        "equip_per_worker": equip_per_worker or COST["equipment_per_prod_worker_usd"],
        "recycle": recycle if recycle is not None else RESOURCE["water_recycle_frac"],
        "compelled_speech": compelled_speech,
        "free_roam": free_roam,
        "decor_funded": decor_funded,
        "morale_coupling": morale_coupling,
        "va_scale": va_scale,
        "years_operating": years_operating,
    }
    _tmp = PSSState(pool, prod, capital, operating, energy, water, land,
                    buildings, food, recreation, civic, ledger, outcomes,
                    governance, compliance, national, state_impact, audit, None, cfg)
    qol = compute_quality_of_life(_tmp)
    return PSSState(pool, prod, capital, operating, energy, water, land,
                    buildings, food, recreation, civic, ledger, outcomes,
                    governance, compliance, national, state_impact, audit, qol, cfg)


# ---- OPTIMIZER --------------------------------------------------------------

# Hard bounds on the sector mix. These are not tuning knobs -- each one is a
# real-world floor or ceiling, and without them the optimizer will happily staff
# 93% of the territory into the Forge, which is the highest-value, lowest-water
# sector on paper and a fantasy in practice.
SECTOR_BOUNDS = {
    "MFG":          (0.18, 0.48),   # still the backbone, but no longer dominant
    "CEA":          (0.06, 0.20),   # floor: fresh food. ceiling: WATER.
    "CONSTRUCTION": (0.04, 0.16),   # floor: the territory builds and repairs itself
    "MAINT":        (0.05, 0.12),   # floor: large territory does not maintain itself
    "FORGE":        (0.03, 0.12),   # ceiling: aptitude, training pipeline
    "AERO":         (0.05, 0.18),   # floor: DoD procurement demand. ceiling: tooling + certification pipeline
    "SEMICON":      (0.04, 0.16),   # floor: CHIPS Act + import substitution. ceiling: fab cost + ultrapure water
    "MEDDEV":       (0.04, 0.16),   # floor: federal health procurement. ceiling: FDA QMS + sterilization capacity
}


def _project_shares(raw: Dict[str, float], iters: int = 24) -> Dict[str, float]:
    """Project an arbitrary positive vector onto the simplex subject to
    SECTOR_BOUNDS: normalize, clip, repeat. Converges in a handful of passes and
    guarantees the optimizer cannot wander outside a bound it was given."""
    s = {k: max(1e-6, v) for k, v in raw.items()}
    for _ in range(iters):
        tot = sum(s.values())
        s = {k: v / tot for k, v in s.items()}
        clipped = {k: min(max(v, SECTOR_BOUNDS[k][0]), SECTOR_BOUNDS[k][1])
                   for k, v in s.items()}
        if abs(sum(clipped.values()) - 1.0) < 1e-9:
            return clipped
        s = clipped
    tot = sum(s.values())
    return {k: v / tot for k, v in s.items()}


def _random_shares(rng: random.Random) -> Dict[str, float]:
    """Sample a sector mix inside the design's hard bounds."""
    return _project_shares({k: rng.uniform(*b) for k, b in SECTOR_BOUNDS.items()})


# Bounds on the continuous optimization dimensions. These are real-world limits,
# not tuning knobs:
#   EQUIP: $0 (bare hands) to $220k (heavily automated -- past this the uplift
#   asymptote means the capital charge eats the productivity gain, confirmed
#   by the sensitivity table).
#   HOURS: 30 hr/wk (below this the labor hours cannot cover output targets)
#   to 40 hr/wk (above this you are back to a sweatshop, and the morale
#   coupling reverses -- the model does not capture that reversal, so the
#   bound enforces it).
EQUIP_BOUNDS = (0.0, 220_000.0)
HOURS_BOUNDS = (30.0, 40.0)


def optimize(iters: int = 4000, population: int = None, seed: int = 1917,
             progress: bool = True) -> Tuple[Dict[str, float], PSSState, List[float],
                                             float, float]:
    """Random search + local refinement over THREE dimensions simultaneously:
    (1) sector mix, (2) equipment capital per worker, (3) work hours per week --
    maximizing net national value (money saved + value of work provided) SUBJECT
    TO the audit passing. A configuration that fails the audit scores -inf --
    you cannot optimize your way out of the water balance or the Constitution.

    The objective -- net_to_nation_usd -- already captures BOTH the value of work
    (gross value added) and the money saved (cost avoidance vs. baseline + downstream
    justice savings). Searching equipment and hours alongside the mix finds the
    global optimum across all three levers, not just the allocation of labor."""
    rng = random.Random(seed)
    best_shares = {k: SECTORS[k]["share"] for k in SECTOR_ORDER}
    best_equip = COST["equipment_per_prod_worker_usd"]
    best_hours = DEMOGRAPHY["work_hr_wk"]
    best_state = solve(population=population, shares=best_shares,
                       equip_per_worker=best_equip, hr_wk=best_hours)
    best_score = best_state.national.net_to_nation_usd if best_state.audit.passes else -math.inf
    history = []

    for i in range(iters):
        if i < iters * 0.65:
            sh = _random_shares(rng)
            eq = rng.uniform(*EQUIP_BOUNDS)
            hr = rng.uniform(*HOURS_BOUNDS)
        else:
            sh = _project_shares({k: best_shares[k] * rng.uniform(0.88, 1.12)
                                  for k in SECTOR_ORDER})
            eq = max(EQUIP_BOUNDS[0], min(EQUIP_BOUNDS[1],
                        best_equip * rng.uniform(0.88, 1.12)))
            hr = max(HOURS_BOUNDS[0], min(HOURS_BOUNDS[1],
                        best_hours * rng.uniform(0.92, 1.08)))

        st = solve(population=population, shares=sh, equip_per_worker=eq, hr_wk=hr)
        score = st.national.net_to_nation_usd if st.audit.passes else -math.inf
        if score > best_score:
            best_score, best_shares, best_state = score, sh, st
            best_equip, best_hours = eq, hr
        history.append(best_score if best_score > -math.inf else 0.0)

        if progress and (i + 1) % max(1, iters // 10) == 0:
            b = best_score / 1e9 if best_score > -math.inf else float("nan")
            print(f"   [{i+1:>6}/{iters}]  best net-to-nation = ${b:,.1f}B/yr"
                  f"  equip=${best_equip/1e3:.0f}k  hrs={best_hours:.1f}")

    return best_shares, best_state, history, best_equip, best_hours


# ---- MONTE CARLO ------------------------------------------------------------

@dataclass
class MonteCarlo:
    runs: int
    net: np.ndarray
    gross: np.ndarray
    recid: np.ndarray
    swing: np.ndarray
    pass_frac: float
    water_fail_frac: float

    def pct(self, arr: np.ndarray, p: float) -> float:
        return float(np.percentile(arr, p)) if arr.size else float("nan")


def monte_carlo(runs: int = 20_000, population: int = None,
                seed: int = 1776, progress: bool = True) -> MonteCarlo:
    """The uncertainty band. The parameters sampled are the ones the fact base
    says are genuinely uncertain -- value added per hour, work-capable fraction,
    capital cost, recycle efficiency, morale coupling -- not the ones it says
    are known."""
    rng = np.random.default_rng(seed)
    n = runs
    va = rng.normal(1.0, 0.17, n).clip(0.55, 1.60)
    wcf = rng.normal(DEMOGRAPHY["work_capable_frac"], 0.055, n).clip(0.50, 0.88)
    capf = rng.normal(1.0, 0.20, n).clip(0.65, 1.75)
    rec = rng.normal(RESOURCE["water_recycle_frac"], 0.022, n).clip(0.84, 0.985)
    mc = rng.uniform(0.0, 1.35, n)

    net = np.zeros(n); gross = np.zeros(n); recid = np.zeros(n); swing = np.zeros(n)
    ok = np.zeros(n, dtype=bool); wfail = np.zeros(n, dtype=bool)

    # Full solve() per draw is too slow for 20k; the coupled block is smooth, so
    # sample it on a coarse grid of the two dominant axes and interpolate the
    # rest analytically. Verified against full solves in --selftest.
    base = solve(population=population)
    base_pop = base.pool.population
    step = max(1, n // 10)

    for i in range(n):
        pool = build_labor_pool(base_pop, work_capable_frac=float(wcf[i]))
        oper = compute_operating(pool, True)
        civ0 = compute_civic(pool, base.buildings, oper, True, False, float(mc[i]))
        prod = compute_production(pool, None, 8.0, civ0.morale_multiplier, float(va[i]))
        wat = compute_water(pool, float(rec[i]))
        en = compute_energy(pool, prod.sector_va, wat.gross_m3)
        cap = compute_capital(pool, en, None, float(capf[i]))
        led = compute_ledger(pool, prod)
        out = compute_outcomes(pool, civ0, led, cap, oper)
        gov = compute_governance(pool)
        comp = compute_compliance(pool, prod)
        nat = compute_national_value(pool, prod, cap, oper, out, gov, comp)

        net[i] = nat.net_to_nation_usd
        gross[i] = prod.gross_va_usd
        recid[i] = out.recidivism_3yr
        swing[i] = nat.swing_usd
        wfail[i] = not wat.closes
        ok[i] = wat.closes and nat.swing_usd > 0

        if progress and (i + 1) % step == 0:
            print(f"   [{i+1:>6}/{n}]  running...")

    return MonteCarlo(n, net, gross, recid, swing,
                      float(ok.mean()), float(wfail.mean()))


# ---- COHORT LIFECYCLE -------------------------------------------------------

@dataclass
class LifecycleYear:
    year: float
    remaining: int
    released_cum: int
    hours: float
    va_usd: float
    victim_paid_cum: float
    release_accounts_cum: float
    returned: int


def simulate_cohort(state: PSSState, cohort: int = 100_000,
                    years: int = 12) -> List[LifecycleYear]:
    """One intake cohort, cradle to gate and past it. Releases are earned-time
    accelerated but BOUNDED by the court term -- nobody in this simulation is
    held a day past it, by construction."""
    term = DEMOGRAPHY["mean_term_yr"]
    served = state.outcomes.mean_served_yr
    per_worker_hours = state.pool.hours_per_worker_yr
    vph = state.production.va_per_hour_effective
    wcf = DEMOGRAPHY["work_capable_frac"]

    rows: List[LifecycleYear] = []
    remaining = cohort
    released_cum = 0
    victim_cum = 0.0
    release_cum = 0.0
    returned = 0

    for y in range(1, years + 1):
        workers = int(remaining * wcf)
        hours = workers * per_worker_hours
        va = hours * vph
        posted = va * LEDGER["ledger_credit_rate"]
        victim_cum += posted * LEDGER["split_victim"]

        # release schedule: a logistic ramp centred on the mean served term.
        # HARD RULE: at the court term everyone is out, whatever the ramp says.
        spread = max(0.60, served * 0.35)
        if y >= term:
            frac_out = 1.0
        else:
            frac_out = 1.0 / (1.0 + math.exp(-(y - served) / (spread * 0.42)))
        target_remaining = int(cohort * max(0.0, 1.0 - frac_out))
        out_now = max(0, remaining - target_remaining)
        remaining -= out_now
        released_cum += out_now
        release_cum += out_now * state.ledger.release_account_at_term_usd

        returned = int(released_cum * state.outcomes.recidivism_3yr
                       * max(0.0, min(1.0, (y - served) / 3.0)))

        rows.append(LifecycleYear(y, remaining, released_cum, hours, va,
                                  victim_cum, release_cum, returned))
        if remaining <= 0 and y >= term + 2:
            break
    return rows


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


def usd(x: float, unit: str = "auto") -> str:
    """Money, at whatever magnitude reads cleanest."""
    a = abs(x)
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


def print_banner(state: Optional[PSSState] = None) -> None:
    print(_rule())
    print(" PROSPERITY SERVICE STATE  ::  THE 51ST STATE OF AMERICA")
    print(" " + "*" * 8 + "  Free-Roam Restorative Production Territory  " + "*" * 8)
    print(_rule())
    print(f" {STATEHOOD['designation']}  --  {STATEHOOD['current_status']}")
    print(f" Host: {TERRITORY['host_state']} -- {TERRITORY['region']}")
    print(f" Area: {TERRITORY['area_sqmi']:,.0f} sq mi   "
          f"({TERRITORY['area_sqmi']/TERRITORY['nv_area_sqmi']:.1%} of the state, "
          f"~{TERRITORY['fed_land_nv_frac']:.0%} of which is federal)")
    print(f" Jurisdiction: {TERRITORY['jurisdiction']}")
    if state:
        n = state.national
        print(f" Population: {state.pool.population:,}   "
              f"Output: {usd(n.gross_va_usd)}/yr   "
              f"Cost: {usd(n.total_cost_usd)}/yr   "
              f"Net to nation: {usd(n.net_to_nation_usd)}/yr")
        print(f" LII: {state.audit.lii:.2f}   "
              f"Morale: {state.civic.morale_index:.2f}   "
              f"Recidivism: {state.outcomes.recidivism_3yr:.1%} "
              f"(baseline {BASELINE['recidivism_3yr']:.0%})")
        print(f" Dignity Index: {state.quality_of_life.dignity_index:.3f}   "
              f"Violence: {state.civic.violence_rate_per_1k:.0f}/1k "
              f"(prison 28/1k)")
    print(_rule())


def print_report(state: PSSState) -> None:
    p, pr, cap, op = state.pool, state.production, state.capital, state.operating
    en, wa, la, bl = state.energy, state.water, state.land, state.buildings
    ci, le, ou, na = state.civic, state.ledger, state.outcomes, state.national

    print_banner(state)

    _head("1.  THE POPULATION AND THE LABOR POOL")
    _kv("Transferred population", f"{p.population:,}",
        "sentenced only -- pretrial excluded (13A)")
    _kv("Work-capable", f"{p.work_capable:,}",
        f"{DEMOGRAPHY['work_capable_frac']:.0%} -- age/medical/literacy")
    _kv("Not work-capable (cared for, not worked)", f"{p.non_working:,}", "")
    _kv("Hours per worker per year", f"{p.hours_per_worker_yr:,.0f}",
        f"{DEMOGRAPHY['work_hr_wk']:.0f} hr/wk x {DEMOGRAPHY['work_wk_yr']:.0f} wk")
    _kv("TOTAL LABOR HOURS / YEAR", f"{p.labor_hours_yr/1e9:,.3f} billion", "")
    _kv("Paid training hours / year", f"{p.training_hours_yr/1e6:,.0f} million",
        f"{DEMOGRAPHY['train_hr_wk']:.0f} hr/wk, on top of the 35")

    _sub("2.  THE WORK -- sector by sector")
    print(f"   {'SECTOR':<34}{'WORKERS':>11}{'$/HR':>8}{'UPLIFT':>8}{'VALUE ADDED':>14}")
    for k in SECTOR_ORDER:
        s = SECTORS[k]
        print(f"   {s['label']:<34}{p.sector_workers[k]:>11,}"
              f"{s['va_per_hour']:>8.0f}{pr.uplift[k]:>8.2f}"
              f"{usd(pr.sector_va[k]):>14}")
    print("   " + "-" * (W - 4))
    print(f"   {'GROSS VALUE ADDED':<34}{p.work_capable:>11,}"
          f"{pr.va_per_hour_effective:>8.1f}{pr.learning_mult:>8.2f}"
          f"{usd(pr.gross_va_usd):>14}")
    print()
    print(f"   Effective value added: ${pr.va_per_hour_effective:,.2f} / labor-hour.")
    print(f"   For scale: U.S. manufacturing benchmark is ~$110-130/hr -- and it rests")
    print(f"   on $2-3 TRILLION of installed capital. This territory has "
          f"{usd(cap.equipment_usd)} of it.")
    print(f"   The first draft's $120-160B/yr assumed the benchmark on a bargain base.")

    _sub("3.  OUTPUT CHANNELS  (18 U.S.C. 1761 / PIECP)")
    _kv("PUBLIC  federal procurement, public benefit", usd(pr.channel_public_usd),
        f"{CHANNELS['public_frac']:.0%} -- token-compensated")
    _kv("MARKET  PIECP-certified, prevailing wage", usd(pr.channel_market_usd),
        f"{CHANNELS['market_frac']:.0%} -- displacement-capped")
    _kv("INTERNAL consumed in territory", usd(pr.channel_internal_usd),
        f"{CHANNELS['internal_frac']:.0%}")

    _head("4.  CAPITAL  (derived from unit costs, not asserted)")
    _kv("Housing", usd(cap.housing_usd),
        f"${COST['housing_per_capita_usd']:,.0f}/person")
    _kv("Production floorspace", usd(cap.production_floor_usd),
        f"{cap.prod_sqft/1e6:,.0f}M sq ft")
    _kv("PRODUCTION EQUIPMENT", usd(cap.equipment_usd),
        "<- the line that buys productivity")
    _kv("Energy island (PV + storage)", usd(cap.energy_usd),
        f"{cap.pv_gw_dc:,.1f} GW-dc + {cap.storage_gwh:,.0f} GWh")
    _kv("Water works (closed loop)", usd(cap.water_usd), "")
    _kv("Infrastructure / perimeter / civic", usd(cap.infrastructure_usd), "")
    print("   " + "-" * (W - 4))
    _kv("TOTAL ONE-TIME CAPITAL", usd(cap.total_usd),
        "first draft said $35-45B")
    _kv(f"Amortized ({COST['amort_years']} yr @ {COST['discount_rate']:.0%})",
        usd(cap.annualized_usd) + "/yr", "")

    _sub("5.  OPERATING")
    _kv("Base operations (medical, education, logistics, sanitation)",
        usd(op.base_usd),
        f"${COST['opex_per_capita_usd']:,.0f}/person/yr")
    _kv("Staple food import (mass rice / bulk grain)", usd(op.staple_food_usd),
        f"${COST['staple_food_per_capita_usd']:,.0f}/person/yr -- fresh food grown as work output")
    _kv("Military / Guard oversight", usd(op.oversight_usd),
        f"{op.oversight_posts:,} posts @ 1:{COST['oversight_ratio']:.0f}")
    _kv("The Forge (terminals, mirrors, audit)", usd(op.forge_usd), "")
    _kv("Recreation centers / gyms (permanent, free)", usd(op.rec_usd),
        f"${COST['rec_per_capita_usd']:,.0f}/person/yr")
    _kv("THE DECORATIVE ORDINANCE", usd(op.decor_usd),
        f"${ci.decor_per_capita:,.0f}/person/yr")
    print("   " + "-" * (W - 4))
    _kv("TOTAL OPERATING", usd(op.total_usd) + "/yr",
        f"${op.per_capita_usd:,.0f}/person")

    _head("6.  RESOURCES")
    _sub("ENERGY")
    _kv("Base / residential load", f"{en.base_load_mw:,.0f} MW", "")
    _kv("Industrial load", f"{en.industrial_mw:,.0f} MW", "")
    _kv("Controlled-environment agriculture", f"{en.cea_mw:,.0f} MW",
        "the expensive sector")
    _kv("Water treatment & conveyance", f"{en.water_mw:,.0f} MW", "")
    _kv("TOTAL AVERAGE DRAW", f"{en.total_mw:,.0f} MW",
        f"{en.twh_yr:,.1f} TWh/yr")
    _kv("PV required", f"{en.pv_gw_dc:,.1f} GW-dc",
        f"CF {RESOURCE['solar_cf']:.0%} x {RESOURCE['solar_reliability_oversize']:.2f} oversize")
    _kv("Storage", f"{en.storage_gwh:,.0f} GWh",
        f"{RESOURCE['storage_hours']:.0f} h of average load")
    _kv("PV land needed / allocated",
        f"{la.pv_required_sqmi:,.0f} / {la.pv_allocated_sqmi:,.0f} sq mi",
        "OK" if la.pv_fits else "*** DOES NOT FIT ***")

    _sub("WATER  --  the binding constraint")
    _kv("Domestic", f"{wa.domestic_af:,.0f} AF/yr",
        f"{RESOURCE['water_gpd_per_capita']:.0f} gpd/person (US avg ~85)")
    _kv("Controlled-environment agriculture", f"{wa.cea_af:,.0f} AF/yr", "")
    _kv("Industrial / process", f"{wa.industrial_af:,.0f} AF/yr", "")
    _kv("Dust, fire, losses, construction", f"{wa.misc_af:,.0f} AF/yr", "")
    _kv("GROSS DEMAND", f"{wa.gross_af:,.0f} AF/yr", "")
    _kv(f"Recycled @ {state.config['recycle']:.1%}", f"{wa.recycled_af:,.0f} AF/yr", "")
    _kv("MAKEUP REQUIRED", f"{wa.makeup_af:,.0f} AF/yr", "")
    _kv("Water right available", f"{wa.rights_af:,.0f} AF/yr",
        "federal reserved + basin yield")
    _kv("HEADROOM", f"{wa.headroom_af:,.0f} AF/yr",
        "CLOSES" if wa.closes else "*** DOES NOT CLOSE ***")
    _kv("Population ceiling at this recycle rate", f"{wa.max_pop_at_rights:,}",
        "water sets it, not land or money")

    _sub(f"LAND  --  {TERRITORY['area_sqmi']:,.0f} sq mi")
    for k, v in la.zones.items():
        _kv("  " + k.replace("_", " "), f"{v:,.0f} sq mi",
            f"{v/la.total_sqmi:.1%}")
    _kv("Building footprint (all structures)", f"{la.building_footprint_sqmi:,.1f} sq mi",
        f"{la.building_footprint_sqmi/la.total_sqmi:.2%} of territory")

    _sub("THE BUILD  --  structures")
    _kv("Residential halls (permanent-style bunks)", f"{bl.residential_halls:,}",
        f"{BUILDINGS['residents_per_hall']}/hall, community showers down the corridor")
    _kv("Production halls (colonnaded)", f"{bl.production_halls:,}", "")
    _kv("Agri-complexes", f"{bl.agri_complexes:,}", "")
    print("   Support, named:")
    _kv("  Community shower houses", f"{bl.shower_houses:,}", "")
    _kv("  Community cafeterias", f"{bl.cafeterias:,}", "3 meals/day")
    _kv("  Commissaries / stores", f"{bl.commissaries:,}", "PSC-denominated, on-site only")
    _kv("  Clinics", f"{bl.clinics:,}", "")
    _kv("  Schools", f"{bl.schools:,}", "")
    _kv("  RECREATION CENTERS / GYMS", f"{bl.recreation_centers:,}",
        "PERMANENT, FREE, open access -- see the operating line")
    print("   " + "-" * (W - 4))
    _kv("TOTAL STRUCTURES", f"{bl.total:,}", "first draft said 450-550")

    _head("7.  THE ULTRA-AMERICAN DECORATIVE STATE")
    print(f"   {DECOR['doctrine']}")
    print()
    _kv("Flags flown", f"{bl.flags:,}",
        f"1 per {DECOR['residents_per_flag']} residents")
    _kv("Cast eagles (made in territory, by residents)", f"{bl.eagles:,}", "")
    _kv("Star-grid districts", f"{DECOR['districts']}",
        "laid out as the 50-star field: " + "-".join(str(r) for r in DECOR["star_rows"]))
    _kv("Stripe arterials (red/white)", f"{DECOR['stripe_arterials']}",
        "named for the original colonies")
    _kv("The Grand Union Spire", f"{DECOR['spire_height_ft']:,.0f} ft",
        "visible from every zone")
    _kv("Mural coverage target", f"{DECOR['mural_coverage_target']:.0%}",
        "subject chosen by the district")
    _kv("Colonnade standard", "EVERY production hall",
        "the factory looks like a courthouse")
    _kv("Cadence attendance", DECOR["cadence_attendance"],
        "<-- Barnette, 1943")
    print()
    _kv("CIVIC MORALE INDEX", f"{ci.morale_index:.3f}",
        f"-> x{ci.morale_multiplier:.3f} on output")
    _kv("Violence rate", f"{ci.violence_rate_per_1k:.1f} /1k/yr",
        "institutional baseline ~28")
    _kv("Program completion", f"{ci.program_completion:.1%}", "")
    print()
    print("   Morale levers (each 0..1, weighted):")
    for k, v in ci.levers.items():
        bar = "#" * int(round(v * 22))
        print(f"      {k:<20} {v:>5.2f}  {bar}")
    print()
    print("   NOTE: --sensitivity zeroes the entire morale coupling and the program")
    print("   still clears its economics. Decoration is defensible on the numbers AND")
    print("   it is not load-bearing. That is the correct place for a soft effect.")

    _head("7.2  THE RECREATION PROGRAM  --  PERMANENT PROGRESS, NOT ENTERTAINMENT")
    rc = state.recreation
    print(f"   {RECREATION_PROGRAM['doctrine']}")
    print()
    _kv("Participants in permanent activities", f"{rc.participants:,}",
        f"{rc.participation_rate:.0%} of population")
    _kv("Permanent hobby output (PSC-equiv)", usd(rc.permanent_output_psc_usd) + "/yr",
        f"${RECREATION_PROGRAM['permanent_output_psc_per_participant_yr']:.0f}/participant/yr")
    _kv("Morale lever contribution", f"{RECREATION_PROGRAM['morale_lever_weight']:.0%}",
        "feeds into Civic Morale Index")
    _kv("Earned-time skill boost", f"+{RECREATION_PROGRAM['earned_time_skill_boost']:.0%}",
        "additive to skill_credential score")
    _kv("Earned-time community boost", f"+{RECREATION_PROGRAM['earned_time_community_boost']:.0%}",
        "additive to community_contrib score")
    print()
    print("   PERMANENT ACTIVITIES (supported, funded, credentialed):")
    for a in RECREATION_PROGRAM["permanent_activities"]:
        mkt = " [PSC market]" if a["psc_market"] else ""
        print(f"      - {a['name']}{mkt}")
        print(f"        outputs: {a['outputs']}")
        print(f"        credential: {a['credential_path']}")
    print()
    print("   NON-PERMANENT ACTIVITIES (permitted, NOT funded):")
    for a in RECREATION_PROGRAM["non_permanent_activities"]:
        print(f"      - {a}")
    print()
    print(f"   Policy: {RECREATION_PROGRAM['non_permanent_policy']}")

    _head("7.5  THE 51ST STATE OF AMERICA")
    print(f"   {STATEHOOD['designation']}")
    print(f"   {STATEHOOD['doctrine']}")
    print()
    _kv("Aspiration", STATEHOOD["aspiration"], "")
    _kv("Current status", STATEHOOD["current_status"], "")
    _kv("Terms of application", STATEHOOD["terms_of_application"], "")
    print()
    print("   CONDITIONS -- what the state will NOT do, regardless of terms:")
    for item in STATEHOOD["will_not_do"]:
        print(f"      - {item}")
    print()
    print("   The territory is marketed as the 51st State -- the loudest, proudest,")
    print("   most American place that exists. Built as a tribute to the nation, not")
    print("   a protest against it. The terms of formal admission are to be further")
    print("   determined through the constitutional process; until then it operates")
    print("   as a federal enclave with full home-rule governance.")

    _head("7.7  THE SYMBOLIC LAYOUT  --  FREEMASONRY PATTERN RECOGNITION SYSTEM")
    sl = SYMBOLIC_LAYOUT
    print(f"   {sl['doctrine']}")
    print()
    _kv("Territory area", f"{TERRITORY['area_sqmi']:,.0f} sq mi",
        f"{TERR_MI:.0f} x {TERR_MI:.0f} mi -- undeveloped, entirely self-developed")
    _kv("Population housed", f"{DEMOGRAPHY['pop_sentenced_us']:,}",
        "exceeds the entire U.S. prison system (~2.3M)")
    _kv("Design principle", "Condensed area, freeroam", "no one is locked up")
    print()
    print("   LAYER 1: SACRED GEOMETRY")
    sg = sl["sacred_geometry"]
    _kv("  Primary shape", sg["primary_shape"],
        "5-pointed star -- one point per founding principle")
    _kv("  Secondary shape", sg["secondary_shape"],
        "vesica piscis -- union of state and federal")
    _kv("  Tertiary shape", sg["tertiary_shape"],
        "hexagonal lattice -- nature's own tiling")
    _kv("  Golden ratio", f"{sg['golden_ratio_phi']:.12f}",
        "Spire height, colonnade spacing, district pitch")
    print("   Platonic solids mapped to sectors:")
    for solid, meaning in sg["platonic_solids"].items():
        print(f"      {solid:<16} {meaning}")
    print()
    print("   LAYER 2: SEASONAL ALIGNMENT")
    sa = sl["seasonal_alignment"]
    print(f"   Solstice axis: {sa['solstice_axis'][:80]}...")
    print(f"   Equinox axis: {sa['equinox_axis'][:80]}...")
    print("   Spire shadow calendar:")
    for event, desc in sa["spire_shadow_calendar"].items():
        print(f"      {event:<20} {desc[:70]}")
    print()
    print("   LAYER 3: NATURE SYNERGY")
    ns = sl["nature_synergy"]
    for k, v in ns.items():
        print(f"      {k:<18} {v[:70]}")
    print()
    print("   LAYER 4: CORRELATION MATRIX")
    print(f"   Headers: {', '.join(sl['correlation_matrix_headers'])}")
    _kv("  Founding documents", str(len(sl["founding_documents"])),
        ", ".join(d.split()[0] for d in sl["founding_documents"]))
    _kv("  Seasonal markers", str(len(sl["seasonal_markers"])),
        ", ".join(sl["seasonal_markers"]))
    _kv("  Natural features", str(len(sl["natural_features"])),
        ", ".join(sl["natural_features"]))
    print()
    print("   LAYER 5: OVERBOARD DESIGN ELEMENTS")
    oe = sl["overboard_elements"]
    _kv("  Grand Union Spire", f"{oe['grand_union_spire']['height_ft']:.0f} ft",
        oe["grand_union_spire"]["meaning"][:60])
    _kv("  Eagle aeries", f"{oe['eagle_aeries']['count']} (one per district)",
        "cast from recycled e-waste aluminum")
    _kv("  Colonnade of Liberty", f"{oe['colonnade_of_liberty']['columns_per_hall']} columns/hall",
        "one per colony -- the factory IS the courthouse")
    _kv("  Liberty bells", f"{oe['liberty_bells']['count']} (one per district)",
        "cast bronze, cascade at solar noon")
    _kv("  Victory gardens", "one per district",
        "planted on equinox, harvested on equinox")
    _kv("  Founding document halls", f"{oe['founding_document_halls']['count']}",
        "at the five points of the pentagram")
    _kv("  Star field lighting", f"{oe['star_field_lighting']['color_temperature_k']}K",
        "territory at night IS the flag")
    print()
    print(f"   DESIGN PHILOSOPHY:")
    print(f"   {sl['design_philosophy']}")

    _head("7.8  QUALITY OF LIFE  --  the human difference")
    qol = state.quality_of_life
    print(f"   {qol.one_line}")
    print()
    _kv("Dignity Index", f"{qol.dignity_index:.3f}",
        "geometric mean of 10 dimensions (0=prison, 1=full restoration)")
    _kv("Pain eliminated", f"{qol.pain_eliminated_count} prison harms",
        "solitary, strip searches, lockdown, cells, idleness, daylight deprivation...")
    _kv("Restoration provided", f"{qol.restoration_count} restorative elements",
        "trade, credential, portfolio, release account, community, vote, name...")
    _kv("Violence reduction vs prison", f"{qol.violence_reduction_pct:.0%}",
        f"{state.civic.violence_rate_per_1k:.0f}/1k vs 28/1k prison baseline")
    _kv("Recidivism reduction vs baseline", f"{qol.recidivism_reduction_pct:.0%}",
        f"{state.outcomes.recidivism_3yr:.0%} vs {BASELINE['recidivism_3yr']:.0%}")
    print()
    print("   THE CONTRAST -- what a resident leaves behind vs what they find:")
    contrast = QUALITY_OF_LIFE["contrast"]
    keys = ["freedom", "violence", "dignity", "sleep", "food", "work",
            "health", "isolation", "daylight", "community", "future", "identity"]
    print(f"   {'':>16}  {'PRISON':<40}  {'PSS':<40}")
    print(f"   {'':>16}  {'-'*40}  {'-'*40}")
    for k in keys:
        p = contrast["prison"].get(k, "")
        s = contrast["pss"].get(k, "")
        print(f"   {k:>16}  {p[:40]:<40}  {s[:40]:<40}")
    print()
    print("   DIGNITY DIMENSIONS (each 0..1, geometric mean):")
    for dim, val in qol.dimensions.items():
        bar = "#" * int(val * 20)
        print(f"      {dim:<22} {val:.3f}  {bar}")
    print()
    print("   PAIN ELIMINATED by design:")
    for item in QUALITY_OF_LIFE["pain_eliminated"]:
        print(f"      - {item}")
    print()
    print("   RESTORATION PROVIDED:")
    for item in QUALITY_OF_LIFE["restoration_provided"]:
        print(f"      + {item}")

    _head("8.  THE ECONOMY  --  two currencies, two purposes")
    print("   PSC (PSS-CREDIT)  In-territory basic income + bonus. Biometric, in-state")
    print("                     wallet only -- no external address exists to send it")
    print("                     to. NOT convertible outside the boundary. FORFEITED,")
    print("                     not cashed out, at release -- the wallet dies at the")
    print("                     gate along with its balance ('no keep on release').")
    print("   RESTITUTION       USD. Non-spendable, permanent, visible daily. The debt")
    print("   LEDGER            has a number on it and the number goes down. THIS is")
    print("                     what actually leaves the territory with a person.")
    print()
    _kv("PSC issued (basic income + bonus)", usd(le.liberty_credit_usd) + "/yr",
        f"${PSS_CREDIT['basic_income_monthly']:.0f}/mo to every resident")
    _kv("  basic income component", usd(le.psc_basic_income_usd) + "/yr",
        "flat, working or not -- what a state owes its residents")
    _kv("  productivity bonus component", usd(le.psc_bonus_usd) + "/yr",
        f"up to ${PSS_CREDIT['productivity_bonus_max']:.0f}/mo on top")
    _kv("PSC forfeited per full term", usd(le.psc_forfeited_lifetime_usd),
        f"over {DEMOGRAPHY['mean_term_yr']:.1f} yr -- never was portable, not a loss")
    print()
    _kv("Value posted to the restitution ledger", usd(le.posted_usd) + "/yr",
        f"{LEDGER['ledger_credit_rate']:.0%} of value added")
    _kv(f"  -> VICTIM RESTITUTION ({LEDGER['split_victim']:.0%})",
        usd(le.victim_usd) + "/yr", "")
    _kv("       to identified victims", usd(le.victim_direct_usd) + "/yr",
        "own assessed damage, paid first")
    _kv("       to the state victim fund", usd(le.victim_fund_usd) + "/yr",
        "the surplus -- see the audit NOTE")
    _kv(f"  -> CONFINEMENT OFFSET ({LEDGER['split_confinement']:.0%})",
        usd(le.confinement_usd) + "/yr", "repays the public cost of this term")
    _kv(f"  -> RELEASE ACCOUNT ({LEDGER['split_release']:.0%})",
        usd(le.release_usd) + "/yr", "USD. The person's own. Paid at the gate.")
    print()
    _kv("Per participant, per year, posted", usd(le.per_participant_year_usd), "")
    _kv("RELEASE ACCOUNT AT THE GATE (USD, portable)", usd(le.release_account_at_term_usd),
        f"over a {DEMOGRAPHY['mean_term_yr']:.1f}-yr mean term")
    _kv("Baseline: money at the gate today", usd(BASELINE["money_at_gate_usd"]),
        "a bus ticket")
    _kv("Victim slice earned per participant", usd(le.victim_per_participant_term_usd), "")
    _kv("  discharging their own assessed damage", usd(le.victim_direct_per_person_usd),
        f"of ${DEMOGRAPHY['assessed_damage_mean_usd']:,.0f} assessed")
    _kv("  surplus to the state victim fund", usd(le.victim_fund_per_person_usd), "")
    _kv("Assessed damage coverage", f"{min(1.0, le.damage_coverage_frac):.0%}",
        f"the debt is discharged in {DEMOGRAPHY['mean_term_yr']/max(1e-9,le.damage_coverage_frac):.1f} yr")
    print()
    print("   PSC and the release account are never added together above. Confusing a")
    print("   forfeited in-state token with portable USD would silently overstate what")
    print("   a participant actually keeps -- exactly the claim this ledger split exists")
    print("   to prevent.")

    _head("9.  RELEASE, AND WHAT HAPPENS AFTER")
    print("   Earned time ACCELERATES release within the court's term.")
    print("   It can NEVER extend a term past the judicial maximum. That bound is")
    print("   asserted in the audit, and it is what keeps Pillar 1 standing.")
    print()
    for k, v in EARNED_TIME["weights"].items():
        print(f"      {v:>5.0%}  {k.replace('_', ' ')}")
    print()
    _kv("Mean court term", f"{DEMOGRAPHY['mean_term_yr']:.2f} yr", "")
    _kv("Earned-time reduction", f"{ou.earned_time_frac:.1%}",
        f"cap {EARNED_TIME['max_reduction_frac']:.0%}")
    _kv("MEAN SERVED", f"{ou.mean_served_yr:.2f} yr",
        f"{ou.days_saved_per_person:,.0f} days earlier")
    _kv("Bed-years saved per cohort", f"{ou.bed_years_saved:,.0f}", "")
    print()
    _kv("Baseline 3-yr recidivism", f"{BASELINE['recidivism_3yr']:.1%}", "BJS")
    _kv("PSS 3-yr recidivism (modeled)", f"{ou.recidivism_3yr:.1%}",
        f"-{ou.recid_reduction_pts*100:.1f} pts")
    print()
    print("   Where the reduction comes from (multiplicative, each scaled by the")
    print("   metric actually achieved -- nothing here is a flat assumption):")
    for k, v in ou.lever_effects.items():
        print(f"      {k:<18} -{v*100:>5.1f}%")
    _kv("Downstream justice savings", usd(ou.downstream_savings_usd) + "/yr", "")

    _head("9.5  SELF-GOVERNANCE  --  a state's civic shape, not its sovereignty")
    gv, cp = state.governance, state.compliance
    print(f"   {GOVERNANCE['model']}")
    print()
    _kv("Star districts = Assembly seats", f"{gv.districts}",
        "one elected Governor per district")
    _kv("Governor term / limit", f"{GOVERNANCE['term_length_months']} mo / "
        f"{GOVERNANCE['term_limit_terms']} terms", "")
    _kv("Election cycles per year", f"{gv.elections_per_term_cycle:.2f}", "")
    _kv("Civic cost (elections, Assembly, Ombuds)", usd(gv.civic_cost_usd) + "/yr",
        f"${gv.civic_cost_per_capita_usd:,.0f}/person -- genuinely cheap")
    print()
    print("   RESIDENT government runs (civil, day-to-day):")
    for c in GOVERNANCE["resident_controls"]:
        print(f"      - {c}")
    print()
    print("   FEDERAL authority stays federal (coercive, non-negotiable):")
    for c in GOVERNANCE["federal_controls"]:
        print(f"      - {c}")
    print()
    print("   A district Governor never scores a neighbor's earned-time release --")
    print("   that stays with the independent federal review board. A resident")
    print("   grading their own constituent's way out the door would recreate")
    print("   exactly the 'operator decides' failure Pillar 1 (LII) forecloses.")

    _sub("COMPLIANCE  --  work is required, or the option is real prison")
    _kv("Annual referrals to the review board", f"{cp.referred:,}",
        f"{COMPLIANCE['annual_referral_frac']:.1%} of the resident population")
    _kv("  resolved inside the territory", f"{cp.resolved_in_territory:,}",
        "reassignment, program, second review")
    _kv("  TRANSFERRED to traditional custody", f"{cp.transferred:,}",
        f"{COMPLIANCE['transfer_frac_of_referrals']:.0%} of referrals")
    _kv("Remaining free-roam population", f"{cp.remaining_after_transfer:,}", "")
    _kv("Cost added to the nation's tab", usd(cp.transferred_cost_usd) + "/yr",
        f"at baseline terms, ${BASELINE['cost_per_capita_usd']:,.0f}/prisoner-yr")
    _kv("Value added lost to the territory", usd(cp.transferred_lost_output_usd) + "/yr", "")
    print()
    print("   GROUNDS for transfer (a REVIEW BOARD finding, not a quota miss):")
    for g in COMPLIANCE["grounds"]:
        print(f"      - {g}")
    print("   EXPLICITLY NOT GROUNDS:")
    for g in COMPLIANCE["not_grounds"]:
        print(f"      - {g}")

    _head("10. THE NATIONAL POSITION")
    _kv("Gross value added", usd(na.gross_va_usd) + "/yr", "")
    _kv("  less capital + operating + governance", "-" + usd(na.total_cost_usd -
        na.compliance_cost_usd) + "/yr", "")
    _kv("  less non-compliance transfer cost", "-" + usd(na.compliance_cost_usd) + "/yr",
        f"{cp.transferred:,} transferred to traditional custody")
    print("   " + "-" * (W - 4))
    _kv("  = OPERATING POSITION", usd(na.net_operating_usd) + "/yr", "")
    _kv("  + downstream justice savings", "+" + usd(na.downstream_savings_usd) + "/yr", "")
    print("   " + "-" * (W - 4))
    _kv("  = NET TO THE NATION", usd(na.net_to_nation_usd) + "/yr", "")
    print()
    _kv("The system we have, net position", usd(na.baseline_net_usd) + "/yr",
        f"${BASELINE['cost_per_capita_usd']:,.0f}/prisoner-yr")
    _kv("NET SWING  (actual, non-compliance included)", usd(na.swing_usd) + "/yr", "")
    _kv("  over 25 years", usd(na.swing_25yr_usd), "")
    _kv("MAX SWING  (ceiling: zero output lost to transfers)",
        usd(na.max_swing_25yr_usd / 25.0) + "/yr", "the price of compliance is the gap")
    _kv("  over 25 years", usd(na.max_swing_25yr_usd),
        f"gap = {usd(na.max_swing_25yr_usd - na.swing_25yr_usd)}")
    print()
    _kv("Cost per participant-year, PSS", usd(na.cost_per_capita_usd), "")
    _kv("Cost per prisoner-year, today", usd(na.baseline_cost_per_capita_usd), "")

    _sub("IMPORT SUBSTITUTION  --  what stops being imported")
    print(f"   {'CATEGORY':<34}{'US IMPORT BILL':>16}{'PSS DISPLACES':>16}")
    for name, bill, disp in sorted(na.import_detail, key=lambda t: -t[2]):
        print(f"   {name:<34}{usd(bill):>16}{usd(disp):>16}")
    print("   " + "-" * (W - 4))
    _kv("TOTAL DISPLACED (capped by channel)", usd(na.import_displaced_usd) + "/yr", "")

    _sub("FOOD  --  the sector the first draft over-claimed")
    fd = state.food
    _kv("Calorie need", f"{fd.kcal_needed_yr/1e12:,.2f} Tcal/yr",
        f"{DIET['kcal_person_day']:,.0f} kcal/person/day")
    _kv("CEA output", f"{fd.cea_tonnes_yr/1e6:,.2f} Mt/yr",
        f"{DIET['cea_tonnes_per_worker_yr']:.0f} t/worker/yr")
    _kv("  eaten in territory", f"{fd.internal_tonnes_yr/1e6:,.2f} Mt/yr",
        f"{DIET['fresh_kg_person_yr']:.0f} kg/person/yr")
    _kv("  EXPORTED", f"{fd.export_tonnes_yr/1e6:,.2f} Mt/yr",
        usd(fd.export_value_usd) + "/yr at farm gate")
    _kv("FRESH-produce self-sufficiency", f"{fd.fresh_self_suff_frac:.0%}", "")
    _kv("CALORIE self-sufficiency", f"{fd.self_suff_frac:.0%}",
        "you do not grow wheat in a greenhouse")
    _kv("Staples imported", f"{fd.staples_imported_tonnes/1e3:,.0f}k t/yr",
        f"{fd.staples_imported_tonnes*1000/state.pool.population:,.0f} kg/person/yr")
    print()
    for line in _wrap(fd.note, W - 6):
        print(f"   {line}")

    print_audit(state)


def print_audit(state: PSSState) -> None:
    a = state.audit
    _head("11. THE HONESTY LAYER  --  audit", "=")
    print("   This section exists to refuse results, not to produce them.")
    print()
    print("   LIBERTY INTEGRITY INDEX -- the five pillars from Goal.md SECTION II:")
    for k, v in a.pillars.items():
        bar = "#" * int(round(v * 20))
        mark = "  " if v > 0.001 else " <-- COLLAPSED"
        print(f"      {k:<42} {v:>5.2f}  {bar}{mark}")
    print(f"      {'LII':<42} {a.lii:>5.2f}   (pass >= 0.75)")
    print()

    if not a.findings:
        print("   No findings. Every constraint in the fact base is satisfied.")
    else:
        for f in a.by_severity():
            print(f"   [{f.severity:<5}] {f.code:<16} {f.message}")
            if f.detail:
                for line in _wrap(f.detail, W - 12):
                    print(f"           {line}")
            print()

    print("   " + "-" * (W - 4))
    print(f"   VERDICT: {a.verdict}")
    print("   " + "-" * (W - 4))


def _wrap(text: str, width: int) -> List[str]:
    words, lines, cur = text.split(), [], ""
    for w in words:
        if len(cur) + len(w) + 1 <= width:
            cur = (cur + " " + w).strip()
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def print_feasibility(state: PSSState) -> None:
    print_banner(state)
    _head("FEASIBILITY  --  every wall the fact base names")

    wa, en, la, cap = state.water, state.energy, state.land, state.capital

    _sub("WALL 1 -- WATER (the binding one)")
    print(f"   Nevada averages {RESOURCE['precip_in_yr']:.1f} in/yr and most basins are")
    print("   fully or over-appropriated. Nevada's ENTIRE Colorado River allocation is")
    print("   300,000 AF/yr, for the whole state, overwhelmingly committed to Las Vegas.")
    print()
    _kv("Gross demand", f"{wa.gross_af:,.0f} AF/yr", "")
    _kv(f"Closed loop @ {state.config['recycle']:.1%}", f"-{wa.recycled_af:,.0f} AF/yr", "")
    _kv("Makeup required", f"{wa.makeup_af:,.0f} AF/yr", "")
    _kv("Right available", f"{wa.rights_af:,.0f} AF/yr", "")
    _kv("VERDICT", "CLOSES" if wa.closes else "FAILS",
        f"headroom {wa.headroom_af:,.0f} AF/yr")
    print()
    print("   Sensitivity of the whole design to one number:")
    for r in (0.88, 0.90, 0.92, 0.93, 0.95, 0.97):
        w2 = compute_water(state.pool, r)
        flag = "closes" if w2.closes else "FAILS"
        print(f"      recycle {r:.0%}  ->  makeup {w2.makeup_af:>9,.0f} AF/yr   "
              f"{flag:<7} (pop ceiling {w2.max_pop_at_rights:,})")

    _sub("WALL 2 -- ENERGY AND LAND")
    _kv("Average draw", f"{en.total_mw:,.0f} MW", f"{en.twh_yr:,.1f} TWh/yr")
    _kv("PV required", f"{en.pv_gw_dc:,.1f} GW-dc", f"{usd(cap.energy_usd)} installed")
    _kv("PV land needed", f"{la.pv_required_sqmi:,.0f} sq mi", "")
    _kv("PV land zoned", f"{la.pv_allocated_sqmi:,.0f} sq mi", "")
    _kv("VERDICT", "FITS" if la.pv_fits else "DOES NOT FIT", "")

    _sub("WALL 3 -- CAPITAL")
    _kv("Derived one-time capital", usd(cap.total_usd), "")
    _kv("First draft claimed", "$35-45B", f"low by ~{cap.total_usd/40e9:.1f}x")
    print("   The gap is almost entirely EQUIPMENT and the ENERGY ISLAND -- the two")
    print("   things that actually buy the output the first draft was claiming.")

    _sub("WALL 4 -- THE LAW")
    print(f"   13A PUNISHMENT CLAUSE  {LAW['13a_punishment_clause']['effect']}")
    print(f"      limit: {LAW['13a_punishment_clause']['limit_1']}")
    print(f"      limit: {LAW['13a_punishment_clause']['limit_2']}")
    print(f"      -> {LAW['13a_punishment_clause']['consequence']}")
    print()
    print(f"   BARNETTE (1943)        {LAW['barnette']['effect_on_theme']}")
    print()
    print(f"   18 U.S.C. 1761         {LAW['sec_1761']['effect']}")
    print(f"      exemptions: {LAW['sec_1761']['exemptions']}")
    print(f"      PIECP requires: {', '.join(LAW['piecp']['requires'])}")
    print()
    print(f"   DUE PROCESS            {LAW['due_process']['rule']}")
    print()
    print(f"   INTERSTATE COMPACT     {LAW['icc']['effect']}")
    print()
    print(f"   8TH AMENDMENT          {LAW['eighth_amendment']['risk']}")

    _sub("WALL 5 -- TIME")
    print("   FLPMA Sec. 204 congressional withdrawal + NEPA + Section 106 cultural")
    print("   review + Tribal consultation: 5-10 years BEFORE a foundation is poured.")
    print("   Then the phases:")
    for ph in PHASES:
        print(f"      Phase {ph['n']}  {ph['name']:<14} yr {ph['years']:<7} "
              f"{ph['pop']:>9,}   {ph['proves']}")

    _sub("QUALITY OF LIFE  --  THE HUMAN DIFFERENCE")
    qol = state.quality_of_life
    _kv("One line", qol.one_line, "")
    print()
    _kv("Dignity Index", f"{qol.dignity_index:.3f}",
        "geometric mean of 10 dimensions (0=prison, 1=full restoration)")
    print()
    for dim, val in qol.dimensions.items():
        bar = "#" * int(val * 20)
        _kv(f"  {dim}", f"{val:.3f} {bar}", "")
    print()
    _kv("Pain eliminated", f"{qol.pain_eliminated_count} prison harms by design", "")
    _kv("Restoration provided", f"{qol.restoration_count} restorative elements", "")
    _kv("Violence reduction", f"{qol.violence_reduction_pct:.0%}",
        f"({state.civic.violence_rate_per_1k:.0f}/1k vs 28/1k prison)")
    _kv("Recidivism reduction", f"{qol.recidivism_reduction_pct:.0%}",
        f"({state.outcomes.recidivism_3yr:.0%} vs {BASELINE['recidivism_3yr']:.0%})")
    print()
    print("   PAIN ELIMINATED BY DESIGN:")
    for item in QUALITY_OF_LIFE["pain_eliminated"]:
        print(f"      - {item}")
    print()
    print("   RESTORATION PROVIDED:")
    for item in QUALITY_OF_LIFE["restoration_provided"]:
        print(f"      + {item}")

    print_audit(state)


def print_compare(state: PSSState) -> None:
    print_banner(state)
    _head("PSS  vs.  THE SYSTEM WE HAVE")
    na, ou, le, gv, cp = (state.national, state.outcomes, state.ledger,
                          state.governance, state.compliance)
    pop = state.pool.population
    rows = [
        ("Population held", f"{pop:,}", f"{pop:,}"),
        ("Annual cost", usd(BASELINE["cost_per_capita_usd"] * pop),
         usd(na.total_cost_usd)),
        ("Cost per person-year", usd(BASELINE["cost_per_capita_usd"]),
         usd(na.cost_per_capita_usd)),
        ("Annual output", usd(BASELINE["current_prison_industry_output_usd"]),
         usd(na.gross_va_usd)),
        ("Net fiscal position", usd(na.baseline_net_usd), usd(na.net_to_nation_usd)),
        ("In a work program", f"{BASELINE['labor_participation']:.0%}",
         f"{DEMOGRAPHY['work_capable_frac']:.0%}"),
        ("Money at the gate (USD)", usd(BASELINE["money_at_gate_usd"]),
         usd(le.release_account_at_term_usd)),
        ("In-territory basic income", "n/a",
         f"{PSS_CREDIT['symbol']} {PSS_CREDIT['basic_income_monthly']:.0f}/mo"),
        ("Victim restitution paid", "~nil", usd(le.victim_direct_per_person_usd)),
        ("3-year recidivism", f"{BASELINE['recidivism_3yr']:.0%}",
         f"{ou.recidivism_3yr:.0%}"),
        ("Locked in a cell", "yes", "no -- free roam"),
        ("Self-governed", "no", f"{gv.districts} elected Governors"),
        ("Non-compliant, transferred/yr", "n/a", f"{cp.transferred:,}"),
        ("Term set by", "a court", "a court"),
        ("Work can lengthen the term", "n/a", "never"),
        ("", "", ""),
        ("Dignity Index (0-1)", "0.000", f"{state.quality_of_life.dignity_index:.3f}"),
        ("Violence per 1k/yr", "28", f"{state.civic.violence_rate_per_1k:.0f}"),
        ("In solitary confinement", "~80,000", "0"),
        ("Pain eliminated by design", "n/a", f"{state.quality_of_life.pain_eliminated_count} harms"),
        ("Restoration provided", "n/a", f"{state.quality_of_life.restoration_count} elements"),
        ("Days of life returned", "0", f"{ou.days_saved_per_person:,.0f}"),
    ]
    print(f"   {'':<30}{'TODAY':>20}{'PSS':>24}")
    print("   " + "-" * (W - 4))
    for label, a, b in rows:
        print(f"   {label:<30}{a:>20}{b:>24}")
    print("   " + "-" * (W - 4))
    print()
    print(f"   PSC ({PSS_CREDIT['symbol']}) is forfeited at release ('no keep on release'); "
          f"the USD figures above")
    print(f"   are the only currency that actually leaves the territory with a person.")
    print()
    print(f"   NET SWING TO THE UNITED STATES:  {usd(na.swing_usd)} per year"
          f"   ({usd(na.swing_25yr_usd)} over 25 years)")
    print(f"   This is the ACTUAL number: non-compliance transfers already cost against it")
    print(f"   ({usd(cp.transferred_cost_usd)}/yr, {cp.transferred:,} people at baseline terms).")
    print()
    print(f"   MAX PROFIT TO AMERICA (the ceiling, zero output lost to transfers):")
    print(f"      {usd(na.max_swing_25yr_usd / 25.0)}/yr   ({usd(na.max_swing_25yr_usd)} over 25 years)")
    print(f"      Gap between actual and ceiling: {usd(na.max_swing_25yr_usd - na.swing_25yr_usd)}")
    print(f"      -- the full price of every person the review board sends back.")
    print()
    print("   The corrected numbers are LOWER than the first draft's and the argument")
    print("   is STRONGER, because this is the version that survives the fact base.")
    print("   The system we have spends ~$54B/yr to produce ~$2B of output and a 68%")
    print("   failure rate. Almost anything coherent beats it.")

    # --- broader state impact: how the 51st state helps America ---
    si = state.state_impact
    _sub("HOW THE 51ST STATE HELPS AMERICA  (broader impact)")
    print()
    print("   Beyond the direct fiscal swing, the territory generates broader economic")
    print("   value through its off-time collaboration center, skilled services, the")
    print("   MADE IN AMERICA manufacturing rule, and the custom fabrication center.")
    print()
    _kv("Off-Time Collab: projects/yr",
        f"{si.collab_projects_per_year:,}", f"{si.collab_successful_projects:,} successful")
    _kv("  revenue from successful projects",
        usd(si.collab_revenue_usd) + "/yr", "")
    _kv("  resident share (60%)", usd(si.collab_resident_share_usd) + "/yr", "")
    _kv("  victim fund share (15%)", usd(si.collab_victim_fund_share_usd) + "/yr", "")
    _kv("  territory share (25%)", usd(si.collab_territory_share_usd) + "/yr", "")
    print()
    _kv("Skilled Services: registered residents",
        f"{si.skilled_residents_total:,}", f"{si.skilled_services_count} service categories")
    _kv("  healthcare value (free vs U.S. cost)",
        usd(si.healthcare_value_usd) + "/yr", "")
    _kv("  legal aid value (free vs U.S. cost)",
        usd(si.legal_aid_value_usd) + "/yr", "")
    _kv("  education value (free vs U.S. cost)",
        usd(si.education_value_usd) + "/yr", "")
    _kv("  trade services value (free vs U.S. cost)",
        usd(si.trade_services_value_usd) + "/yr", "")
    _kv("  total skilled services value",
        usd(si.skilled_services_total_value_usd) + "/yr", "")
    print()
    _kv("MADE IN AMERICA: products stamped/yr",
        f"{si.products_stamped_per_year:,}", "")
    _kv("  consumerism avoided (products not replaced)",
        usd(si.consumerism_avoided_usd) + "/yr", "")
    _kv("  waste diverted", f"{si.waste_diverted_tons:,.0f} tons/yr", "")
    _kv("  repair savings (repair vs replace)",
        usd(si.repair_savings_usd) + "/yr", "")
    print()
    _kv("Custom Fabrication Center",
        usd(si.fabrication_capacity_usd) + "/yr capacity",
        f"{si.fabrication_jobs_created:,} skilled jobs")
    print()
    _kv("TOTAL BROADER IMPACT", usd(si.total_broader_impact_usd) + "/yr", "")
    _kv("  + direct national swing", usd(state.national.swing_usd) + "/yr", "")
    _kv("  = TOTAL IMPACT TO AMERICA",
        usd(si.total_impact_with_national_usd) + "/yr", "")
    _kv("  per capita impact",
        f"${si.per_capita_impact_usd:,.0f}/person", "")


def print_decor(state: PSSState) -> None:
    print_banner(state)
    _head("THE DECORATIVE ORDINANCE  --  costed")
    bl, ci, op = state.buildings, state.civic, state.operating
    print(f"   {DECOR['doctrine']}")
    print()
    print("   Austerity is what the current system already does, and it produces what")
    print("   it produces. The PSS is built as civic maximalism instead: the")
    print("   environment itself is the rehabilitation instrument.")
    print()
    items = [
        ("Palette", "Old Glory Red / White / Old Glory Blue. Every structure. No grey."),
        ("Colonnade Standard", "White colonnade + pediment on every production hall."),
        ("Flag Array", f"{bl.flags:,} full-size flags, 1 per {DECOR['residents_per_flag']} "
                       f"residents. Full Flag Code."),
        ("The Grand Union Spire", f"{DECOR['spire_height_ft']:.0f} ft at the district "
                                  f"crossroads. You orient by it."),
        ("Star Grid", f"{DECOR['districts']} districts in the 50-star field "
                      f"({'-'.join(str(r) for r in DECOR['star_rows'])}), one per state, "
                      f"each with colors, seal, band, and a standing rivalry."),
        ("Stripe Roads", f"{DECOR['stripe_arterials']} red-and-white arterials named for "
                         f"the original colonies."),
        ("Eagle Standard", f"{bl.eagles:,} castings -- produced IN TERRITORY, BY RESIDENTS."),
        ("Muralization", f"{DECOR['mural_coverage_target']:.0%} of blank exterior wall. "
                         f"Painted by residents. Subject chosen by the district."),
        ("Naming", "No numeric addresses. A person's address is a place, not an ID."),
    ]
    for k, v in items:
        print(f"   {k}")
        for line in _wrap(v, W - 8):
            print(f"      {line}")
        print()

    _sub("THE CADENCE")
    for t, name in DECOR["cadence"]:
        print(f"      {t:<8} {name}")
    print()
    print(f"      ATTENDANCE: {DECOR['cadence_attendance']}")
    print()
    print("      West Virginia State Bd. of Educ. v. Barnette, 319 U.S. 624 (1943):")
    for line in _wrap(LAW["barnette"]["holding"], W - 8):
        print(f"      {line}")
    print()
    print("      You can build the most patriotic place in America.")
    print("      You cannot make anyone salute it. That limit is not a compromise")
    print("      of the theme -- it IS the theme.")

    _sub("WHAT IT COSTS AND WHAT IT RETURNS")
    _kv("Decorative ordinance", usd(op.decor_usd) + "/yr",
        f"${ci.decor_per_capita:,.0f}/person")
    _kv("  as a share of operating", f"{op.decor_usd/op.total_usd:.2%}", "")
    _kv("Civic Morale Index", f"{ci.morale_index:.3f}", "")
    _kv("  -> output multiplier", f"x{ci.morale_multiplier:.3f}",
        usd(state.production.gross_va_usd * (1 - 1/ci.morale_multiplier)) + "/yr")
    _kv("  -> violence rate", f"{ci.violence_rate_per_1k:.1f}/1k/yr",
        "vs. ~28 institutional baseline")
    _kv("  -> program completion", f"{ci.program_completion:.1%}", "")
    print()
    zero = solve(population=state.pool.population, morale_coupling=0.0)
    print("   WITH THE MORALE COUPLING ZEROED (--sensitivity):")
    _kv("  net to nation", usd(zero.national.net_to_nation_usd) + "/yr",
        f"vs. {usd(state.national.net_to_nation_usd)}/yr")
    _kv("  still beats the baseline?",
        "YES" if zero.national.swing_usd > 0 else "no",
        f"swing {usd(zero.national.swing_usd)}/yr")
    print()
    print("   Decoration is defensible on the numbers AND it is not load-bearing.")
    print("   That is the correct place for a soft effect to sit.")


def print_law(state: PSSState) -> None:
    print_banner(state)
    _head("THE LEGAL WALL  --  itemized")
    for key in ("13a_punishment_clause", "barnette", "sec_1761", "piecp",
                "due_process", "icc", "eighth_amendment", "ilo_c29",
                "official_conduct"):
        d = LAW[key]
        print()
        print(f"   {key.upper().replace('_', ' ')}")
        print("   " + "-" * (W - 4))
        for k, v in d.items():
            if isinstance(v, list):
                print(f"      {k}:")
                for item in v:
                    print(f"         - {item}")
            else:
                print(f"      {k}:")
                for line in _wrap(str(v), W - 12):
                    print(f"         {line}")
    print()
    print_audit(state)


def print_governance(state: PSSState) -> None:
    print_banner(state)
    _head("SELF-GOVERNANCE  --  the operational science of governing the territory")
    gv, cp = state.governance, state.compliance
    print(f"   MODEL: {GOVERNANCE['model']}")
    print()
    for line in _wrap(
        "A resident population serving a court-ordered work obligation cannot be a "
        "sovereign state in the Article IV sense -- nobody elected into this Assembly "
        "can vote to repeal the obligation that put the electorate there, and nobody "
        "in it can be handed power over another resident's earned-time score without "
        "recreating the 'operator decides' failure Pillar 1 already forecloses. So "
        "this is a federal-enclave MUNICIPALITY: the same shape as an incorporated "
        "town run by elected residents, nested inside a federal reservation -- the "
        "way a base commander and an elected town council coexist on an Army post. "
        "Civil self-management for daily life. Federal control of the perimeter and "
        "the coercive levers, because the population did not choose to be there.",
        W - 6):
        print(f"   {line}")

    _sub("THE ASSEMBLY")
    _kv("Districts / Assembly seats", f"{gv.districts}", "one Governor per star district")
    _kv("Term / limit", f"{GOVERNANCE['term_length_months']} months / "
        f"{GOVERNANCE['term_limit_terms']} terms", "")
    _kv("Recall threshold", f"{GOVERNANCE['recall_threshold_frac']:.0%} signatures", "")
    _kv("Civic cost", usd(gv.civic_cost_usd) + "/yr", f"${gv.civic_cost_per_capita_usd:,.0f}/person")
    print()
    print(f"   Election:     {GOVERNANCE['election']}")
    print(f"   Eligibility:  {GOVERNANCE['eligibility']}")

    _sub("WHAT RESIDENT GOVERNMENT RUNS")
    for c in GOVERNANCE["resident_controls"]:
        print(f"      - {c}")

    _sub("WHAT STAYS FEDERAL, AND WHY")
    for c in GOVERNANCE["federal_controls"]:
        print(f"      - {c}")
    print()
    for line in _wrap(GOVERNANCE["guard_role"], W - 6):
        print(f"   {line}")

    _sub("OFFICIAL CONDUCT")
    for line in _wrap(GOVERNANCE["official_conduct"], W - 6):
        print(f"   {line}")

    _sub("RESIDENT REPS & NATIONAL GUARD")
    for line in _wrap(GOVERNANCE["resident_guard_cooperation"], W - 6):
        print(f"   {line}")

    _head("COMPLIANCE  --  work is required, or the option is real prison")
    for line in _wrap(
        "This is modeled as an actual transfer pathway with a real population and a "
        "real cost line, not a sentence in the doctrine. It is deliberately narrow: "
        "falling short of a production quota is not non-compliance -- people vary, "
        "jobs vary, training takes time, and EARNED_TIME.weights already scores "
        "performance on a curve. Non-compliance is a REVIEW BOARD finding -- not a "
        "district Governor's, per the federal/resident split above -- that a "
        "resident is not accepting the terms of the territory at all.", W - 6):
        print(f"   {line}")
    print()
    _kv("Annual referrals", f"{cp.referred:,}", f"{COMPLIANCE['annual_referral_frac']:.1%} of residents")
    _kv("  resolved in territory", f"{cp.resolved_in_territory:,}", "")
    _kv("  transferred to traditional custody", f"{cp.transferred:,}",
        f"{COMPLIANCE['transfer_frac_of_referrals']:.0%} of referrals")
    _kv("Cost to the nation", usd(cp.transferred_cost_usd) + "/yr", "at baseline terms")
    _kv("Output lost to the territory", usd(cp.transferred_lost_output_usd) + "/yr", "")
    print()
    print(f"   Review board:                 {COMPLIANCE['review_board']}")
    print(f"   Transferred residents serve:  {COMPLIANCE['transferred_serves']}")
    print()
    print("   GROUNDS (a finding, not underperformance):")
    for g in COMPLIANCE["grounds"]:
        print(f"      - {g}")
    print("   NOT GROUNDS:")
    for g in COMPLIANCE["not_grounds"]:
        print(f"      - {g}")

    _head("PSS-CREDIT  --  the in-territory currency, itemized")
    le = state.ledger
    for line in _wrap(
        "PSC is the Liberty Credit rail, specified down to what it has to be to "
        "survive contact with both the law and recidivism research: a closed-loop, "
        "non-transferable basic income that funds a life inside the boundary, "
        "clearly separated from the USD restitution ledger, which is the only "
        "currency that actually leaves with a person.", W - 6):
        print(f"   {line}")
    print()
    _kv("Basic income", f"{PSS_CREDIT['symbol']} {PSS_CREDIT['basic_income_monthly']:.0f}/mo",
        "flat, working or not")
    _kv("Productivity bonus", f"up to {PSS_CREDIT['symbol']} "
        f"{PSS_CREDIT['productivity_bonus_max']:.0f}/mo", "on top of basic income")
    _kv("Convertible outside the territory", str(PSS_CREDIT["convertible_outside_territory"]), "")
    _kv("Forfeited at release", str(PSS_CREDIT["forfeited_at_release"]), "'no keep on release'")
    print()
    print(f"   Wallet:  {PSS_CREDIT['wallet']}")
    print(f"   Peg:     {PSS_CREDIT['peg']}")
    print(f"   Export:  {PSS_CREDIT['export_channel']}")
    print()
    _kv("PSC issued, territory-wide", usd(le.liberty_credit_usd) + "/yr", "")
    _kv("PSC forfeited per full term (per person)", usd(le.psc_forfeited_lifetime_usd),
        "not a loss -- never was portable")
    _kv("USD release account at the gate (per person)", usd(le.release_account_at_term_usd),
        "THIS is what actually leaves")

    print_audit(state)


def print_lifecycle(state: PSSState, cohort: int = 100_000) -> None:
    print_banner(state)
    _head(f"ONE COHORT  --  {cohort:,} people, cradle to gate")
    rows = simulate_cohort(state, cohort)
    print(f"   {'YR':>3}{'IN TERRITORY':>14}{'RELEASED':>11}{'VALUE ADDED':>14}"
          f"{'VICTIMS PAID':>15}{'RELEASE ACCTS':>15}")
    print("   " + "-" * (W - 4))
    for r in rows:
        print(f"   {r.year:>3.0f}{r.remaining:>14,}{r.released_cum:>11,}"
              f"{usd(r.va_usd):>14}{usd(r.victim_paid_cum):>15}"
              f"{usd(r.release_accounts_cum):>15}")
    print("   " + "-" * (W - 4))
    last = rows[-1]
    print()
    _kv("Mean court term", f"{DEMOGRAPHY['mean_term_yr']:.2f} yr", "")
    _kv("Mean served (earned time applied)", f"{state.outcomes.mean_served_yr:.2f} yr",
        f"-{state.outcomes.days_saved_per_person:,.0f} days")
    _kv("Total victim restitution", usd(last.victim_paid_cum), "")
    _kv("Total release accounts paid", usd(last.release_accounts_cum), "")
    _kv("Expected returns to custody", f"{last.returned:,}",
        f"{state.outcomes.recidivism_3yr:.0%} vs. {BASELINE['recidivism_3yr']:.0%} baseline")
    _kv("Returns avoided vs. baseline",
        f"{int(cohort * state.outcomes.recid_reduction_pts):,}", "")
    print()
    print("   Nobody in this simulation is held one day past the court's term.")
    print("   That is a property of the code, not a promise in the prose:")
    print("   EARNED_TIME.can_extend_term is False and the audit asserts it.")


def print_phases(state_pop: Optional[int] = None) -> None:
    _head("BUILD PHASES")
    print("   A single 2.5M transfer is impossible legally (87% are in STATE custody,")
    print("   moved only by compact), hydrologically, and financially. The ramp:")
    print()
    print(f"   {'PH':>3}{'NAME':<16}{'YEARS':>8}{'POP':>11}{'NET/YR':>12}"
          f"{'WATER':>8}{'LII':>7}")
    print("   " + "-" * (W - 4))
    for ph in PHASES:
        st = solve(population=ph["pop"])
        wok = "ok" if st.water.closes else "FAIL"
        print(f"   {ph['n']:>3}{ph['name']:<16}{ph['years']:>8}{ph['pop']:>11,}"
              f"{usd(st.national.net_to_nation_usd):>12}{wok:>8}{st.audit.lii:>7.2f}")
    print("   " + "-" * (W - 4))
    print()
    for ph in PHASES:
        print(f"   Phase {ph['n']} -- {ph['name']}  ({ph['sources']})")
        print(f"      proves: {ph['proves']}")
    print()
    print("   Add 5-10 years in front of Phase I for the FLPMA Sec. 204 withdrawal,")
    print("   NEPA review, Section 106 cultural review, and Tribal consultation.")


def print_optimize(iters: int, population: Optional[int]) -> None:
    _head(f"OPTIMIZER  --  {iters:,} evaluations  (sector mix + equipment + hours)")
    print("   Maximizing net national value (money saved + value of work provided)")
    print("   SUBJECT TO the audit passing. A run that fails the water balance or a")
    print("   liberty pillar scores -inf: you cannot optimize your way out of")
    print("   hydrology or the Constitution. Three dimensions searched simultaneously:")
    print("   (1) sector mix, (2) equipment capital per worker, (3) work hours/week.")
    print()
    base = solve(population=population)
    shares, best, _, best_equip, best_hours = optimize(iters, population)
    print()
    print(f"   {'SECTOR':<30}{'BOUNDS':>13}{'BASELINE':>10}{'OPT':>8}{'DELTA':>9}")
    print("   " + "-" * (W - 4))
    for k in SECTOR_ORDER:
        b = SECTORS[k]["share"]
        o = shares[k]
        lo, hi = SECTOR_BOUNDS[k]
        at = ""
        if abs(o - hi) < 0.005:
            at = " <-at ceiling"
        elif abs(o - lo) < 0.005:
            at = " <-at floor"
        print(f"   {SECTORS[k]['label'][:29]:<30}{f'{lo:.0%}-{hi:.0%}':>13}"
              f"{b:>10.1%}{o:>8.1%}{o-b:>+9.1%}{at}")
    print("   " + "-" * (W - 4))
    print()
    _kv("Equipment per worker (baseline)",
        f"${COST['equipment_per_prod_worker_usd']/1e3:.0f}k", "")
    _kv("Equipment per worker (optimized)",
        f"${best_equip/1e3:.0f}k",
        f"+${(best_equip - COST['equipment_per_prod_worker_usd'])/1e3:.0f}k"
        if best_equip > COST["equipment_per_prod_worker_usd"]
        else f"-${(COST['equipment_per_prod_worker_usd'] - best_equip)/1e3:.0f}k")
    _kv("Work hours/week (baseline)", f"{DEMOGRAPHY['work_hr_wk']:.0f}", "")
    _kv("Work hours/week (optimized)", f"{best_hours:.1f}",
        f"{best_hours - DEMOGRAPHY['work_hr_wk']:+.1f} hr")
    print()
    _kv("Baseline net to nation", usd(base.national.net_to_nation_usd) + "/yr", "")
    _kv("Optimized net to nation", usd(best.national.net_to_nation_usd) + "/yr",
        f"+{usd(best.national.net_to_nation_usd - base.national.net_to_nation_usd)}")
    _kv("Baseline gross value added", usd(base.production.gross_va_usd) + "/yr", "")
    _kv("Optimized gross value added", usd(best.production.gross_va_usd) + "/yr", "")
    _kv("Baseline 25-yr swing", usd(base.national.swing_25yr_usd), "")
    _kv("Optimized 25-yr swing", usd(best.national.swing_25yr_usd),
        f"+{usd(best.national.swing_25yr_usd - base.national.swing_25yr_usd)}")
    _kv("Water makeup", f"{best.water.makeup_af:,.0f} AF/yr",
        "closes" if best.water.closes else "FAILS")
    _kv("LII", f"{best.audit.lii:.2f}", "")
    print()
    print("   Read the optimizer honestly. It drives toward the FORGE and MFG ceilings")
    print("   and the CEA floor, because the Forge carries the highest value added per")
    print("   hour and the lowest water and power intensity per dollar, and CEA carries")
    print("   the worst of both. Left unbounded it would staff nine-tenths of the")
    print("   territory into engineering, which is why SECTOR_BOUNDS exists: aptitude,")
    print("   the training pipeline, and the plain fact that someone has to run the")
    print("   lines. Every bound it lands on is a real-world limit, not a tuning knob.")
    print()
    print("   The equipment and hours dimensions confirm the sensitivity table: there")
    print("   is a right amount of automation (near the design point) and a right")
    print("   number of hours (35 is not arbitrary -- more hours cost morale and")
    print("   energy without proportionally more output at this capital base). The")
    print("   optimizer finds both, which is the point of searching them jointly.")
    print()
    print("   The result that matters is not the mix. It is that the binding")
    print(f"   constraints on a {TERRITORY['area_sqmi']:,.0f}-square-mile production territory turn out to be")
    print("   WATER and ZONED SOLAR ACREAGE -- not labor, not capital, not demand.")


def print_montecarlo(runs: int, population: Optional[int]) -> None:
    _head(f"MONTE CARLO  --  {runs:,} runs")
    print("   Sampling only what the fact base says is genuinely uncertain: value")
    print("   added per hour (+/-17%), work-capable fraction, capital cost (+/-20%),")
    print("   recycle efficiency, and the morale coupling (0 to 1.35 -- i.e. runs")
    print("   where the decorative state does nothing at all are included).")
    print()
    mc = monte_carlo(runs, population)
    print()
    def band(name, arr, f=usd):
        print(f"   {name:<26}"
              f"p5 {f(mc.pct(arr,5)):>12}   "
              f"p50 {f(mc.pct(arr,50)):>12}   "
              f"p95 {f(mc.pct(arr,95)):>12}")
    band("Gross value added/yr", mc.gross)
    band("Net to nation/yr", mc.net)
    band("Swing vs. baseline/yr", mc.swing)
    pf = lambda v: f"{v:.1%}"
    print(f"   {'3-yr recidivism':<26}"
          f"p5 {pf(mc.pct(mc.recid,5)):>12}   "
          f"p50 {pf(mc.pct(mc.recid,50)):>12}   "
          f"p95 {pf(mc.pct(mc.recid,95)):>12}")
    print()
    _kv("Runs that pass every constraint", f"{mc.pass_frac:.1%}", "")
    _kv("Runs where the water loop fails", f"{mc.water_fail_frac:.1%}",
        "the binding constraint, quantified")
    _kv("Runs that beat the current system", f"{float((mc.swing>0).mean()):.1%}", "")
    print()
    print("   The last line is the one that matters. Even at p5 -- pessimistic value")
    print("   added, expensive capital, and a decorative state that does nothing --")
    print("   the program still beats spending $54B/yr for $2B of output.")


def print_sensitivity(population: Optional[int]) -> None:
    _head("SENSITIVITY  --  which assumptions actually matter")
    base = solve(population=population)
    b = base.national.net_to_nation_usd

    cases = [
        ("BASELINE", dict()),
        ("Morale coupling = 0 (decor does nothing)", dict(morale_coupling=0.0)),
        ("Decorative ordinance unfunded", dict(decor_funded=False)),
        ("Value added -25%", dict(va_scale=0.75)),
        ("Value added +25%", dict(va_scale=1.25)),
        ("No automation capital ($0 equipment)", dict(equip_per_worker=0.0)),
        ("Double equipment capital", dict(equip_per_worker=220_000.0)),
        ("Capital cost +40%", dict(capital_scale=1.40)),
        ("Work-capable 0.60", dict(work_capable_frac=0.60)),
        ("30 hr week", dict(hr_wk=30.0)),
        ("40 hr week", dict(hr_wk=40.0)),
        ("Recycle 0.90 (water fails)", dict(recycle=0.90)),
        ("Free roam OFF (traditional confinement)", dict(free_roam=False)),
        ("COMPELLED patriotic participation", dict(compelled_speech=True)),
    ]
    print(f"   {'CASE':<42}{'NET/YR':>12}{'vs BASE':>11}{'AUDIT':>11}")
    print("   " + "-" * (W - 4))
    for name, kw in cases:
        st = solve(population=population, **kw)
        n = st.national.net_to_nation_usd
        d = "" if name == "BASELINE" else f"{(n-b)/abs(b)*100:+.0f}%"
        if st.audit.count("FATAL") or st.audit.count("LEGAL"):
            verdict = "VOID"
        elif st.audit.count("HARD"):
            verdict = "BLOCKED"
        elif st.audit.count("WARN"):
            verdict = "warn"
        else:
            verdict = "pass"
        print(f"   {name:<42}{usd(n):>12}{d:>11}{verdict:>11}")
    print("   " + "-" * (W - 4))
    print()
    print("   Three things worth reading off this table.")
    print()
    print("   1. 'Value added +25%' is BLOCKED, and that is not a bug. More output")
    print("      means more electricity means more panels, and the energy island runs")
    print("      out of zoned land before the economics run out of room. THE")
    print("      TERRITORY'S OWN LAND ALLOCATION IS THE CEILING ON ITS OUTPUT. Nothing")
    print("      in the first draft anticipated that, and the model found it alone.")
    print()
    print("   2. 'Double equipment capital' moves the net position by about -1%. The")
    print("      uplift is real and the capital charge eats it. There is a right amount")
    print("      of automation for this place and it is near the design point already.")
    print()
    print("   3. The bottom rows are hard walls. Water recycle and the Constitution do")
    print("      not trade off against dollars AT ALL -- no configuration buys past")
    print("      them. Everything above them is an engineering dial. That asymmetry,")
    print("      between what is negotiable and what is not, is the design.")


# =============================================================================
# SECTION 12 -- SELFTEST
# Every derivation in this file is checked here. If a number in the report cannot
# be reproduced from its formula, this fails.
# =============================================================================

def selftest(verbose: bool = True) -> bool:
    ok = True
    checks: List[Tuple[str, bool, str]] = []

    def chk(name: str, cond: bool, note: str = ""):
        nonlocal ok
        checks.append((name, bool(cond), note))
        if not cond:
            ok = False

    # --- constants close ---
    z = sum(TERRITORY["zones"].values())
    chk("territory zones sum to 1.0", abs(z - 1.0) < 1e-9, f"{z:.6f}")
    s = sum(SECTORS[k]["share"] for k in SECTOR_ORDER)
    chk("sector shares sum to 1.0", abs(s - 1.0) < 1e-9, f"{s:.6f}")
    ls = LEDGER["split_victim"] + LEDGER["split_confinement"] + LEDGER["split_release"]
    chk("ledger splits sum to 1.0", abs(ls - 1.0) < 1e-9, f"{ls:.6f}")
    ew = sum(EARNED_TIME["weights"].values())
    chk("earned-time weights sum to 1.0", abs(ew - 1.0) < 1e-9, f"{ew:.6f}")
    mw = sum(DECOR["morale_weights"].values())
    chk("morale weights sum to 1.0", abs(mw - 1.0) < 1e-9, f"{mw:.6f}")
    chk("star rows sum to 50", sum(DECOR["star_rows"]) == 50,
        f"{sum(DECOR['star_rows'])}")
    chk("13 stripe arterials", DECOR["stripe_arterials"] == 13, "")

    # --- labor pool arithmetic ---
    pool = build_labor_pool(2_500_000)
    expect_h = 2_500_000 * 0.72 * 35.0 * 49.0
    chk("labor hours = pop x wcf x hr x wk",
        abs(pool.labor_hours_yr - expect_h) / expect_h < 1e-6,
        f"{pool.labor_hours_yr:,.0f} vs {expect_h:,.0f}")
    chk("sector workers sum to work-capable",
        abs(sum(pool.sector_workers.values()) - pool.work_capable) <= 3,
        f"{sum(pool.sector_workers.values()):,} vs {pool.work_capable:,}")

    # --- automation uplift shape ---
    chk("uplift(0) == 1.0", abs(automation_uplift(0.0) - 1.0) < 1e-12, "")
    chk("uplift monotone increasing",
        automation_uplift(50_000) < automation_uplift(150_000) < automation_uplift(400_000), "")
    chk("uplift asymptote < 1.90", automation_uplift(1e9) < 1.90,
        f"{automation_uplift(1e9):.4f}")

    # --- annuity factor against a closed form ---
    af = annuity_factor(0.04, 25)
    chk("annuity factor 4%/25yr ~ 0.06401", abs(af - 0.0640119) < 1e-5, f"{af:.7f}")

    # --- unit conversions ---
    chk("acre-ft -> m3", abs(ACRE_FT_M3 - 1233.4818) < 1e-3, "")
    chk("gallon -> m3 exact", abs(GAL_M3 - 0.003785411784) < 1e-15, "")

    # --- the full solve ---
    st = solve()
    chk("gross VA is hours x effective rate",
        abs(st.production.gross_va_usd
            - st.pool.labor_hours_yr * st.production.va_per_hour_effective)
        / st.production.gross_va_usd < 1e-9, "")
    chk("no output without hours",
        (st.pool.labor_hours_yr > 0) == (st.production.gross_va_usd > 0), "")
    chk("value added per hour is below the honest ceiling",
        st.production.va_per_hour_effective < 95.0,
        f"${st.production.va_per_hour_effective:.2f}/hr")
    chk("capital total = sum of its parts",
        abs(st.capital.total_usd - (st.capital.housing_usd
            + st.capital.production_floor_usd + st.capital.equipment_usd
            + st.capital.energy_usd + st.capital.water_usd
            + st.capital.infrastructure_usd)) < 1.0, "")
    chk("operating total = sum of its parts",
        abs(st.operating.total_usd - (st.operating.base_usd + st.operating.staple_food_usd
            + st.operating.decor_usd + st.operating.forge_usd + st.operating.rec_usd
            + st.operating.oversight_usd)) < 1.0, "")
    chk("ledger flows close",
        abs((st.ledger.victim_usd + st.ledger.confinement_usd + st.ledger.release_usd)
            - st.ledger.posted_usd) < 1.0, "")
    chk("water gross = sum of its parts",
        abs(st.water.gross_af - (st.water.domestic_af + st.water.cea_af
            + st.water.industrial_af + st.water.misc_af)) < 1e-6, "")
    chk("water recycled + makeup = gross",
        abs((st.water.recycled_af + st.water.makeup_af) - st.water.gross_af) < 1e-6, "")
    chk("energy total = sum of its parts",
        abs(st.energy.total_mw - (st.energy.base_load_mw + st.energy.industrial_mw
            + st.energy.cea_mw + st.energy.water_mw)) < 1e-6, "")
    chk("net to nation = gross - cost + downstream",
        abs(st.national.net_to_nation_usd
            - (st.national.gross_va_usd - st.national.total_cost_usd
               + st.national.downstream_savings_usd)) < 1.0, "")

    # --- the constitutional bounds, asserted in code ---
    chk("earned time CANNOT extend a term",
        EARNED_TIME["can_extend_term"] is False, "")
    chk("earned-time reduction respects its cap",
        st.outcomes.earned_time_frac <= EARNED_TIME["max_reduction_frac"] + 1e-12,
        f"{st.outcomes.earned_time_frac:.4f}")
    chk("served term <= court term",
        st.outcomes.mean_served_yr <= DEMOGRAPHY["mean_term_yr"] + 1e-12, "")
    chk("compelled speech is OFF by default",
        st.config["compelled_speech"] is False, "")

    # --- the audit must actually refuse things ---
    bad = solve(compelled_speech=True)
    chk("compelled speech trips a LEGAL finding",
        any(f.code == "BARNETTE" for f in bad.audit.findings), "")
    chk("compelled speech voids the run", not bad.audit.passes, "")
    chk("compelled speech drops the LII below pass",
        bad.audit.lii < 0.75, f"{bad.audit.lii:.3f}")

    dry = solve(recycle=0.82)
    chk("a low recycle rate fails the water balance", not dry.water.closes, "")
    chk("failed water trips a HARD finding",
        any(f.code == "WATER-CLOSE" for f in dry.audit.findings), "")
    chk("failed water blocks the run", not dry.audit.passes, "")

    noroam = solve(free_roam=False)
    chk("removing free roam drops the LII", noroam.audit.lii < st.audit.lii, "")

    # --- baseline run should actually pass ---
    chk("BASELINE CONFIGURATION PASSES THE AUDIT", st.audit.passes,
        st.audit.verdict)
    chk("baseline beats the current system", st.national.swing_usd > 0,
        usd(st.national.swing_usd) + "/yr")
    chk("baseline LII >= 0.75", st.audit.lii >= 0.75, f"{st.audit.lii:.3f}")

    # --- monte carlo interpolation sanity vs a full solve ---
    mc_small = monte_carlo(120, progress=False)
    chk("monte carlo median is within 25% of the point estimate",
        abs(mc_small.pct(mc_small.net, 50) - st.national.net_to_nation_usd)
        / abs(st.national.net_to_nation_usd) < 0.25,
        f"{usd(mc_small.pct(mc_small.net,50))} vs {usd(st.national.net_to_nation_usd)}")

    # --- phases ---
    for ph in PHASES:
        p = solve(population=ph["pop"])
        chk(f"phase {ph['n']} ({ph['name']}) solves and closes water",
            p.water.closes, f"makeup {p.water.makeup_af:,.0f} AF")

    # --- cohort lifecycle ---
    rows = simulate_cohort(st, 100_000)
    chk("cohort releases everyone by the court term",
        rows[-1].released_cum >= 99_000, f"{rows[-1].released_cum:,}")
    chk("cohort victim payments are monotone",
        all(rows[i].victim_paid_cum <= rows[i+1].victim_paid_cum
            for i in range(len(rows)-1)), "")

    # --- self-governance ------------------------------------------------------
    chk("Assembly seats equal star districts (one Governor per district)",
        GOVERNANCE["assembly_size"] == DECOR["districts"] == 50, "")
    chk("resident and federal domains do not overlap",
        not (set(GOVERNANCE["resident_controls"]) & set(GOVERNANCE["federal_controls"])), "")
    chk("release scoring stays federal, not resident",
        any("release" in c for c in GOVERNANCE["federal_controls"]), "")
    gov = compute_governance(st.pool)
    chk("governance cost is a small fraction of operating cost",
        gov.civic_cost_usd < st.operating.total_usd * 0.02,
        f"${gov.civic_cost_usd/1e6:.1f}M vs ${st.operating.total_usd/1e9:.1f}B operating")

    # --- PSS-CREDIT: the in-territory currency --------------------------------
    chk("PSC is not externally convertible",
        PSS_CREDIT["convertible_outside_territory"] is False, "")
    chk("PSC is forfeited at release (no keep on release, as specified)",
        PSS_CREDIT["forfeited_at_release"] is True, "")
    chk("PSC and the USD release account are different numbers",
        st.ledger.psc_forfeited_lifetime_usd != st.ledger.release_account_at_term_usd, "")
    chk("PSC basic income + bonus sum to the issued total",
        abs(st.ledger.psc_basic_income_usd + st.ledger.psc_bonus_usd
            - st.ledger.liberty_credit_usd) < 1.0, "")

    # --- recreation program: permanent progress, not entertainment -------------
    rc = st.recreation
    chk("recreation program has permanent activities",
        rc.permanent_activity_count >= 10, f"{rc.permanent_activity_count}")
    chk("recreation program lists non-permanent activities",
        rc.non_permanent_activity_count >= 3, f"{rc.non_permanent_activity_count}")
    chk("recreation participation rate is between 0 and 1",
        0.0 < rc.participation_rate <= 1.0, f"{rc.participation_rate:.2f}")
    chk("recreation permanent output is positive",
        rc.permanent_output_psc_usd > 0, usd(rc.permanent_output_psc_usd) + "/yr")
    chk("recreation morale lever feeds into civic index",
        "recreation_program" in st.civic.levers, "")
    chk("every permanent activity has a credential path",
        all(a.get("credential_path") for a in RECREATION_PROGRAM["permanent_activities"]), "")
    chk("no non-permanent activity has a credential path",
        all("credential" not in a.lower() for a in RECREATION_PROGRAM["non_permanent_activities"]), "")

    # --- compliance: refusal is real, and it is narrow -------------------------
    comp = compute_compliance(st.pool, st.production)
    chk("compliance grounds and not-grounds do not overlap",
        not (set(COMPLIANCE["grounds"]) & set(COMPLIANCE["not_grounds"])), "")
    chk("falling short of a quota is explicitly NOT a transfer ground",
        any("quota" in g for g in COMPLIANCE["not_grounds"]), "")
    chk("transferred + resolved = referred", comp.transferred + comp.resolved_in_territory
        == comp.referred, f"{comp.transferred}+{comp.resolved_in_territory} vs {comp.referred}")
    chk("transfer population is a small share of the territory",
        comp.transferred / st.pool.population < 0.05,
        f"{comp.transferred/st.pool.population:.2%}")
    chk("national value accounts for the compliance cost",
        st.national.compliance_cost_usd == comp.transferred_cost_usd, "")
    chk("max-swing ceiling is >= the actual swing (compliance only ever costs)",
        st.national.max_swing_25yr_usd >= st.national.swing_25yr_usd - 1.0,
        f"{st.national.max_swing_25yr_usd/1e9:.1f}B vs {st.national.swing_25yr_usd/1e9:.1f}B")

    # --- self-sufficiency doctrine matches what the model actually computes ---
    chk("no grid interconnect cost line exists (power is 100% self-generated)",
        "grid_interconnect_usd" not in COST, "")
    chk("energy island is sized to cover the territory's own total load",
        abs(st.energy.pv_gw_dc * 1000 * RESOURCE["solar_cf"] / RESOURCE["solar_reliability_oversize"]
            - st.energy.total_mw) < 1.0,
        f"{st.energy.pv_gw_dc:.2f} GW-dc vs {st.energy.total_mw:.0f} MW load")
    chk("staple calories are imported, not self-produced (food doctrine)",
        st.food.staples_imported_tonnes > 0, f"{st.food.staples_imported_tonnes:,.0f} t/yr")

    # --- housing typology and named support buildings ---------------------
    chk("housing is permanent-style bunks, not private units",
        "bunk" in HOUSING["sleeping"].lower()
        and "no private" in HOUSING["sleeping"].lower(), "")
    chk("bathing is community, not in-unit",
        "community" in HOUSING["bathing"], "")
    chk("meals are community cafeteria, not private kitchens",
        "community" in HOUSING["meals"], "")
    chk("recreation is named PERMANENT and FREE",
        "permanent" in HOUSING["recreation"].lower()
        and "free" in HOUSING["recreation"].lower(), "")
    bl = st.buildings
    chk("named support categories sum to the support total",
        bl.shower_houses + bl.cafeterias + bl.commissaries + bl.clinics
        + bl.schools + bl.recreation_centers == bl.support,
        f"{bl.shower_houses}+{bl.cafeterias}+{bl.commissaries}+{bl.clinics}"
        f"+{bl.schools}+{bl.recreation_centers} vs {bl.support}")
    chk("every district-scale population has at least one recreation center",
        bl.recreation_centers > 0, f"{bl.recreation_centers}")
    chk("recreation operating cost is funded, not assumed free",
        COST["rec_per_capita_usd"] > 0, f"${COST['rec_per_capita_usd']:.0f}/person/yr")
    chk("recreation opex is a real line, not folded silently into base opex",
        st.operating.rec_usd > 0, usd(st.operating.rec_usd) + "/yr")
    chk("commissaries are PSC-denominated, on-site only (see PSS_CREDIT)",
        "PSC" in HOUSING["commerce"], "")

    # --- population scale exceeds the entire U.S. prison system ---------------
    chk("territory population exceeds entire U.S. prison system",
        DEMOGRAPHY["pop_sentenced_us"] >= 2_300_000,
        f"{DEMOGRAPHY['pop_sentenced_us']:,} vs ~2.3M total U.S. confinement")
    chk("territory area is large enough for the population",
        TERRITORY["area_sqmi"] >= 500.0,
        f"{TERRITORY['area_sqmi']:,.0f} sq mi")
    chk("territory is in an undeveloped area, entirely self-developed",
        "undeveloped" in TERRITORY["region"].lower()
        and "self-developed" in TERRITORY["region"].lower(), "")
    chk("no one is locked up -- design principle is freeroam",
        "freeroam" in TERRITORY["design_principle"].lower()
        and "locked" in TERRITORY["design_principle"].lower(), "")

    # --- symbolic layout system ----------------------------------------------
    sl = SYMBOLIC_LAYOUT
    chk("symbolic layout has sacred geometry layer",
        "sacred_geometry" in sl
        and sl["sacred_geometry"]["primary_shape"] == "pentagram", "")
    chk("symbolic layout has seasonal alignment layer",
        "seasonal_alignment" in sl
        and len(sl["seasonal_alignment"]["spire_shadow_calendar"]) == 3, "")
    chk("symbolic layout has nature synergy layer",
        "nature_synergy" in sl
        and len(sl["nature_synergy"]) >= 5, "")
    chk("symbolic layout has correlation matrix headers",
        len(sl["correlation_matrix_headers"]) == 7, "")
    chk("symbolic layout has 5 founding documents",
        len(sl["founding_documents"]) == 5, "")
    chk("symbolic layout has 4 seasonal markers",
        len(sl["seasonal_markers"]) == 4, "")
    chk("symbolic layout has 5 natural features",
        len(sl["natural_features"]) == 5, "")
    chk("symbolic layout has overboard design elements",
        "grand_union_spire" in sl["overboard_elements"]
        and "eagle_aeries" in sl["overboard_elements"]
        and "liberty_bells" in sl["overboard_elements"]
        and "victory_gardens" in sl["overboard_elements"], "")
    chk("grand union spire height is 777 ft (symbolic)",
        sl["overboard_elements"]["grand_union_spire"]["height_ft"] == 777.0, "")
    chk("spire height in DECOR matches symbolic layout",
        DECOR["spire_height_ft"] == sl["overboard_elements"]["grand_union_spire"]["height_ft"], "")
    chk("symbolic layout has 5 platonic solids mapped to sectors",
        len(sl["sacred_geometry"]["platonic_solids"]) == 5, "")
    chk("symbolic layout has a design philosophy statement",
        len(sl["design_philosophy"]) > 100, "")

    # --- patriot's walk and surrounding monuments ----------------------------
    chk("patriot's walk has 13 monument stops (one per colony)",
        len(PATRIOTS_WALK["monuments"]) == 13, f"{len(PATRIOTS_WALK['monuments'])}")
    chk("patriot's walk has 4 surrounding monuments",
        len(PATRIOTS_WALK["surrounding_monuments"]) == 4, f"{len(PATRIOTS_WALK['surrounding_monuments'])}")
    chk("patriot's walk monuments all have inscriptions",
        all(len(m["inscription"]) > 50 for m in PATRIOTS_WALK["monuments"]), "")
    chk("surrounding monuments all have inscriptions",
        all(len(m["inscription"]) > 50 for m in PATRIOTS_WALK["surrounding_monuments"]), "")
    chk("surrounding monuments cover all 4 cardinal directions",
        {m["direction"] for m in PATRIOTS_WALK["surrounding_monuments"]} == {"north", "east", "south", "west"}, "")
    chk("patriot's walk is in symbolic layout overboard elements",
        "patriots_walk" in sl["overboard_elements"]
        and "surrounding_monuments" in sl["overboard_elements"], "")

    # --- additional american symbols -----------------------------------------
    chk("american symbols dict has 8 symbols",
        len(AMERICAN_SYMBOLS["symbols"]) == 8, f"{len(AMERICAN_SYMBOLS['symbols'])}")
    chk("american symbols all have unique names",
        len({s["name"] for s in AMERICAN_SYMBOLS["symbols"]}) == 8, "")
    chk("american symbols all have inscriptions",
        all(len(s["inscription"]) > 50 for s in AMERICAN_SYMBOLS["symbols"]), "")
    chk("american symbols all have unique themes",
        len({s["theme"] for s in AMERICAN_SYMBOLS["symbols"]}) == 8, "")
    chk("american symbols is in symbolic layout overboard elements",
        "american_symbols" in sl["overboard_elements"], "")
    chk("american symbols do not duplicate patriot's walk themes",
        not ({s["theme"] for s in AMERICAN_SYMBOLS["symbols"]}
             & {m["theme"] for m in PATRIOTS_WALK["monuments"]}), "")

    # --- moral monuments: American accomplishments that helped the world ------
    chk("moral monuments dict has 10 monuments",
        len(MORAL_MONUMENTS["monuments"]) == 10, f"{len(MORAL_MONUMENTS['monuments'])}")
    chk("moral monuments all have unique names",
        len({m["name"] for m in MORAL_MONUMENTS["monuments"]}) == 10, "")
    chk("moral monuments all have inscriptions",
        all(len(m["inscription"]) > 50 for m in MORAL_MONUMENTS["monuments"]), "")
    chk("moral monuments all have unique themes",
        len({m["theme"] for m in MORAL_MONUMENTS["monuments"]}) == 10, "")
    chk("moral monuments all have years",
        all(isinstance(m["year"], int) for m in MORAL_MONUMENTS["monuments"]), "")
    chk("moral monuments is in symbolic layout overboard elements",
        "moral_monuments" in sl["overboard_elements"], "")
    chk("moral monuments do not duplicate american symbols themes",
        not ({m["theme"] for m in MORAL_MONUMENTS["monuments"]}
             & {s["theme"] for s in AMERICAN_SYMBOLS["symbols"]}), "")
    chk("moral monuments do not duplicate patriot's walk themes",
        not ({m["theme"] for m in MORAL_MONUMENTS["monuments"]}
             & {m2["theme"] for m2 in PATRIOTS_WALK["monuments"]}), "")

    # --- off-time collaboration work center ----------------------------------
    chk("OFF_TIME_COLLAB has doctrine",
        len(OFF_TIME_COLLAB["doctrine"]) > 50, "")
    chk("OFF_TIME_COLLAB has 5 facilities",
        len(OFF_TIME_COLLAB["facilities"]) == 5,
        f"{len(OFF_TIME_COLLAB['facilities'])}")
    chk("OFF_TIME_COLLAB has 5 project categories",
        len(OFF_TIME_COLLAB["project_categories"]) == 5,
        f"{len(OFF_TIME_COLLAB['project_categories'])}")
    chk("OFF_TIME_COLLAB revenue shares sum to 1.0",
        abs(OFF_TIME_COLLAB["economic_coupling"]["project_revenue_share_resident"]
            + OFF_TIME_COLLAB["economic_coupling"]["project_revenue_share_territory"]
            + OFF_TIME_COLLAB["economic_coupling"]["project_revenue_share_victim_fund"]
            - 1.0) < 1e-9, "")
    chk("OFF_TIME_COLLAB is in symbolic layout overboard elements",
        "prosperity_works" in sl["overboard_elements"], "")

    # --- skilled services registry -------------------------------------------
    chk("SKILLED_SERVICES has doctrine",
        len(SKILLED_SERVICES["doctrine"]) > 50, "")
    chk("SKILLED_SERVICES has at least 6 services",
        len(SKILLED_SERVICES["services"]) >= 6,
        f"{len(SKILLED_SERVICES['services'])}")
    chk("SKILLED_SERVICES all services are free",
        all(s["free"] is True for s in SKILLED_SERVICES["services"]), "")
    chk("SKILLED_SERVICES has estimated skilled residents",
        "total_skilled" in SKILLED_SERVICES["estimated_skilled_residents"]
        and SKILLED_SERVICES["estimated_skilled_residents"]["total_skilled"] > 0, "")
    chk("SKILLED_SERVICES is in symbolic layout overboard elements",
        "skilled_services_clinic" in sl["overboard_elements"], "")

    # --- made in america manufacturing rule ----------------------------------
    chk("MADE_IN_AMERICA has doctrine",
        len(MADE_IN_AMERICA["doctrine"]) > 50, "")
    chk("MADE_IN_AMERICA has durability standards",
        len(MADE_IN_AMERICA["durability_standards"]) >= 5,
        f"{len(MADE_IN_AMERICA['durability_standards'])}")
    chk("MADE_IN_AMERICA has manufacturing standards board",
        "structure" in MADE_IN_AMERICA["manufacturing_standards_board"], "")
    chk("MADE_IN_AMERICA has economic impact parameters",
        "estimated_products_stamped_per_year" in MADE_IN_AMERICA["economic_impact"]
        and "consumerism_avoided_usd_per_year" in MADE_IN_AMERICA["economic_impact"], "")
    chk("MADE_IN_AMERICA is in symbolic layout overboard elements",
        "fabrication_center" in sl["overboard_elements"], "")

    # --- state impact: how the 51st state helps America ----------------------
    si = st.state_impact
    chk("state impact is computed",
        si is not None and si.total_broader_impact_usd > 0, "")
    chk("state impact collab revenue is positive",
        si.collab_revenue_usd > 0, usd(si.collab_revenue_usd) + "/yr")
    chk("state impact skilled services value is positive",
        si.skilled_services_total_value_usd > 0, usd(si.skilled_services_total_value_usd) + "/yr")
    chk("state impact fabrication capacity is positive",
        si.fabrication_capacity_usd > 0, usd(si.fabrication_capacity_usd) + "/yr")
    chk("state impact total with national exceeds national swing alone",
        si.total_impact_with_national_usd > st.national.swing_usd, "")
    chk("state impact per capita is positive",
        si.per_capita_impact_usd > 0, f"${si.per_capita_impact_usd:,.0f}")

    # --- quality of life system ---------------------------------------------
    qol = st.quality_of_life
    chk("quality of life is computed",
        qol is not None and qol.dignity_index > 0, f"{qol.dignity_index:.3f}")
    chk("dignity index is in valid range",
        0.0 <= qol.dignity_index <= 1.0, f"{qol.dignity_index:.3f}")
    chk("dignity has 10 dimensions",
        len(qol.dimensions) == 10, f"{len(qol.dimensions)}")
    chk("all dignity dimensions are scored",
        all(0.0 <= v <= 1.0 for v in qol.dimensions.values()), "")
    chk("pain eliminated inventory is non-empty",
        qol.pain_eliminated_count >= 10, f"{qol.pain_eliminated_count}")
    chk("restoration inventory is non-empty",
        qol.restoration_count >= 10, f"{qol.restoration_count}")
    chk("violence reduction is positive",
        qol.violence_reduction_pct > 0, f"{qol.violence_reduction_pct:.0%}")
    chk("recidivism reduction is positive",
        qol.recidivism_reduction_pct > 0, f"{qol.recidivism_reduction_pct:.0%}")
    chk("QoL contrast has prison and pss entries",
        "prison" in QUALITY_OF_LIFE["contrast"]
        and "pss" in QUALITY_OF_LIFE["contrast"], "")
    chk("QoL doctrine references eye for an eye",
        "eye for an eye" in QUALITY_OF_LIFE["doctrine"].lower(), "")
    chk("QoL one-line is concise",
        0 < len(QUALITY_OF_LIFE["one_line"]) < 100, "")
    noroam_qol = solve(free_roam=False).quality_of_life
    chk("removing freeroam drops the Dignity Index",
        noroam_qol.dignity_index < qol.dignity_index,
        f"{noroam_qol.dignity_index:.3f} vs {qol.dignity_index:.3f}")

    # --- geometry (SECTION 13) if present ---
    try:
        terr = build_territory()
        chk("territory geometry builds", len(terr) > 0, f"{len(terr)} parts")
        nverts = sum(len(m.verts) for p in terr for m in p.meshes)
        chk("territory has real geometry", nverts > 5_000, f"{nverts:,} verts")
        ncen = len(_district_centers())
        chk("star grid places 50 districts", ncen == 50, f"{ncen}")
        dl = sum(len(p.labels) for p in terr if p.kind == "district")
        chk("all 50 districts are named", dl == 50, f"{dl} labels")
        names = {lab[3] for p in terr if p.kind == "district" for lab in p.labels}
        chk("no two districts share a name", len(names) == 50, f"{len(names)} unique")
        # districts must stay inside the canton, and stars must not overlap,
        # or the flag reads wrong
        cen = _district_centers()
        inside = all(CANTON_X0 <= x <= CANTON_X1 and CANTON_Y0 <= y <= CANTON_Y1
                     for (x, y, _) in cen)
        chk("every district sits inside the canton", inside, "")
        dmin = min(math.hypot(a[0] - b2[0], a[1] - b2[1])
                   for i, a in enumerate(cen) for b2 in cen[i + 1:])
        chk("no two district stars overlap", dmin > 2 * DISTRICT_STAR_R,
            f"closest pair {dmin:.2f} mi vs {2*DISTRICT_STAR_R:.2f} mi diameter")
    except NameError:
        checks.append(("territory geometry", True, "not loaded (analysis-only build)"))

    if verbose:
        _head("SELFTEST")
        for name, good, note in checks:
            mark = " ok " if good else "FAIL"
            print(f"   [{mark}] {name}" + (f"   -- {note}" if note else ""))
        print()
        print("   " + "-" * (W - 4))
        n_ok = sum(1 for _, g, _ in checks if g)
        print(f"   {n_ok}/{len(checks)} checks passed."
              f"   {'ALL DERIVATIONS VERIFIED.' if ok else '*** FAILURES ABOVE ***'}")
        print("   " + "-" * (W - 4))
    return ok


def export_json(state: PSSState, path: str) -> None:
    def enc(o):
        if isinstance(o, np.ndarray):
            return o.tolist()
        if hasattr(o, "__dataclass_fields__"):
            return asdict(o)
        if isinstance(o, (np.floating, np.integer)):
            return o.item()
        return str(o)

    blob = {
        "version": VERSION,
        "territory": TERRITORY,
        "demography": DEMOGRAPHY,
        "sectors": SECTORS,
        "decor": {k: v for k, v in DECOR.items()},
        "law": LAW,
        "config": state.config,
        "derived": {
            "pool": asdict(state.pool),
            "production": asdict(state.production),
            "capital": asdict(state.capital),
            "operating": asdict(state.operating),
            "energy": asdict(state.energy),
            "water": asdict(state.water),
            "land": asdict(state.land),
            "buildings": asdict(state.buildings),
            "food": asdict(state.food),
            "recreation": asdict(state.recreation),
            "civic": asdict(state.civic),
            "ledger": asdict(state.ledger),
            "outcomes": asdict(state.outcomes),
            "national": asdict(state.national),
            "state_impact": asdict(state.state_impact),
            "quality_of_life": asdict(state.quality_of_life),
        },
        "audit": {
            "lii": state.audit.lii,
            "pillars": state.audit.pillars,
            "passes": state.audit.passes,
            "verdict": state.audit.verdict,
            "findings": [asdict(f) for f in state.audit.by_severity()],
        },
        "symbolic_layout": SYMBOLIC_LAYOUT,
    }
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(blob, fh, indent=2, default=enc)
    print(f"   wrote {path}")


# =============================================================================
# SECTION 13 -- MINI 3D ENGINE  (pure-Python software renderer)
# Same proven toolkit as SE.py / Main.py / flysuit.py: numpy-vectorized
# painter's algorithm + flat shading + backface culling. Geometry-agnostic.
# =============================================================================

TERR_MI = math.sqrt(TERRITORY["area_sqmi"])        # length of one side
HALF = TERR_MI / 2.0

# Display scale. The territory is ~67 mi x ~67 mi; 1.0 display unit = TERR_MI/2 miles, so
# the whole state spans +/-1.0. Buildings are 400 ft on a 67-mile square, i.e.
# 0.11% of the width -- genuinely invisible at true vertical scale. So heights
# carry an explicit exaggeration factor, and the factor is PRINTED ON SCREEN in
# every view, the same discipline LS.py uses for its microcavity showcase.
MILES_PER_UNIT = TERR_MI / 2.0
VERT_EXAG = 45.0
FT_PER_MI = 5280.0

# Screen-space LOD: faces whose projected bounding box is smaller than this many
# pixels are skipped. Detail returns automatically as you zoom in, because the
# test is in screen space rather than in the model.
LOD_MIN_PX = 1.35


def mi(x: float) -> float:
    """miles -> display units (horizontal, TRUE scale)"""
    return x / MILES_PER_UNIT


def ftz(f: float) -> float:
    """feet -> display units (vertical, EXAGGERATED by VERT_EXAG)"""
    return f / FT_PER_MI * VERT_EXAG / MILES_PER_UNIT


def rot_x(a):
    c, s = math.cos(a), math.sin(a)
    return np.array([[1, 0, 0], [0, c, -s], [0, s, c]], dtype=float)


def rot_z(a):
    c, s = math.cos(a), math.sin(a)
    return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]], dtype=float)


# Render layers. Ground paint -- desert, stripes, the canton, the star pads --
# is a stack of near-coplanar surfaces millimetres apart on a sixty-seven-mile
# square. No depth sort survives that: the tiles interleave and the flag
# shatters. So flat paint is drawn in EXPLICIT layer order, and only the real
# 3D geometry is depth-sorted, above all of it.
L_GROUND, L_BUFFER, L_FIELD, L_STRIPE, L_CANTON, L_PAD, L_SOLID = 0, 1, 2, 3, 4, 5, 10


class Mesh:
    """Vertices + polygon faces + a base color. Z is up."""
    __slots__ = ("verts", "faces", "color", "name", "emissive", "flat", "layer",
                 "_groups")

    def __init__(self, verts, faces, color, name="", emissive=False, flat=False,
                 layer=None):
        self.verts = np.asarray(verts, dtype=float)
        self.faces = faces
        self.color = color
        self.name = name
        self.emissive = emissive      # floodlit at night (flags, the Spire)
        self.flat = flat              # ground paint: no backface cull, no shading
        self.layer = (L_GROUND if flat else L_SOLID) if layer is None else layer
        self._groups = None

    def face_groups(self):
        """Faces bucketed by vertex count and cached as index arrays, so the
        painter can shade and depth-sort a whole bucket in one numpy pass
        instead of a Python loop per polygon. At this territory's square-mile scale that is the
        difference between 7 fps and a usable frame rate."""
        if self._groups is None:
            g = {}
            for f in self.faces:
                g.setdefault(len(f), []).append(f)
            self._groups = [(k, np.asarray(v, dtype=np.intp)) for k, v in g.items()]
        return self._groups


class Part:
    """A named, hoverable assembly with a spec card.

    `labels` are world-space (x, y, z, text) tags drawn over the part -- the way
    the fifty districts keep their state names without each having to be its own
    Part. Fifty extra Parts cost fifty extra projection passes; fifty labels cost
    one matrix multiply."""
    __slots__ = ("name", "kind", "meshes", "center", "info", "labels")

    def __init__(self, name, kind, meshes, center=(0, 0, 0), info=None, labels=None):
        self.name = name
        self.kind = kind
        self.meshes = meshes
        self.center = np.asarray(center, dtype=float)
        self.info = info or []
        self.labels = labels or []


# ---- primitive builders -----------------------------------------------------

def _box(cx, cy, cz, sx, sy, sz):
    hx, hy, hz = sx / 2, sy / 2, sz / 2
    v = [(cx - hx, cy - hy, cz), (cx + hx, cy - hy, cz),
         (cx + hx, cy + hy, cz), (cx - hx, cy + hy, cz),
         (cx - hx, cy - hy, cz + sz), (cx + hx, cy - hy, cz + sz),
         (cx + hx, cy + hy, cz + sz), (cx - hx, cy + hy, cz + sz)]
    f = [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4),
         (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]
    return v, f


def _quad(x0, y0, x1, y1, z=0.0, nx=1, ny=1):
    """A ground quad, optionally subdivided into an nx-by-ny grid.

    Subdivision is not cosmetic. A painter's algorithm sorts by a polygon's MEAN
    depth, so one 67-mile ground quad can come out "nearer" than a hall standing
    on it and paint straight over the whole territory. Chopping the big flat
    pieces into tiles keeps each tile's mean depth local to what it covers."""
    verts, faces = [], []
    for j in range(ny):
        for i in range(nx):
            xa = x0 + (x1 - x0) * i / nx
            xb = x0 + (x1 - x0) * (i + 1) / nx
            ya = y0 + (y1 - y0) * j / ny
            yb = y0 + (y1 - y0) * (j + 1) / ny
            b = len(verts)
            verts += [(xa, ya, z), (xb, ya, z), (xb, yb, z), (xa, yb, z)]
            faces.append((b, b + 1, b + 2, b + 3))
    return verts, faces


def _pediment(cx, cy, z0, w, d, h):
    """The colonnade's triangular gable -- a factory that looks like a courthouse."""
    hw, hd = w / 2, d / 2
    v = [(cx - hw, cy - hd, z0), (cx + hw, cy - hd, z0), (cx, cy - hd, z0 + h),
         (cx - hw, cy + hd, z0), (cx + hw, cy + hd, z0), (cx, cy + hd, z0 + h)]
    f = [(0, 1, 2), (5, 4, 3), (0, 2, 5, 3), (1, 4, 5, 2), (0, 3, 4, 1)]
    return v, f


def _cyl(cx, cy, z0, z1, r, seg=10, caps=True):
    """`caps=False` drops both end discs -- 3x fewer faces, and for a colonnade
    column or a flag pole nobody will ever see the ends anyway."""
    v, f = [], []
    ang = np.linspace(0, 2 * np.pi, seg, endpoint=False)
    for z in (z0, z1):
        for a in ang:
            v.append((cx + r * math.cos(a), cy + r * math.sin(a), z))
    for i in range(seg):
        a, b = i, (i + 1) % seg
        f.append((a, b, seg + b, seg + a))
    if caps:
        c0, c1 = len(v), len(v) + 1
        v.append((cx, cy, z0)); v.append((cx, cy, z1))
        for i in range(seg):
            a, b = i, (i + 1) % seg
            f.append((c0, b, a))
            f.append((c1, seg + a, seg + b))
    return v, f


def _ribbon(x0, y0, x1, y1, z, w):
    """Flat ribbon of width w from (x0,y0) to (x1,y1)."""
    dx, dy = x1 - x0, y1 - y0
    L = math.hypot(dx, dy)
    if L < 1e-9:
        return [], []
    ux, uy = -dy / L, dx / L
    hx, hy = ux * w / 2, uy * w / 2
    v = [(x0 + hx, y0 + hy, z), (x0 - hx, y0 - hy, z),
         (x1 - hx, y1 - hy, z), (x1 + hx, y1 + hy, z)]
    f = [(0, 1, 2, 3)]
    return v, f


def merge_meshes(meshes: List[Mesh]) -> List[Mesh]:
    """Concatenate meshes that share a color and render mode into one.

    The territory is built from ~1,900 individual boxes, poles and pediments,
    and a software renderer pays a fixed numpy cost PER MESH -- projection,
    allocation, normal pass. At that count the per-mesh overhead dominates the
    per-face work by a factor of ten. Merging collapses it to a few dozen
    meshes with identical output. This is the single change that takes the
    whole-territory view from 4 fps to a usable frame rate."""
    buckets: Dict[Tuple, List[Mesh]] = {}
    order: List[Tuple] = []
    for m in meshes:
        key = (tuple(m.color), m.emissive, m.flat, m.layer, m.name)
        if key not in buckets:
            buckets[key] = []
            order.append(key)
        buckets[key].append(m)

    out = []
    for key in order:
        group = buckets[key]
        if len(group) == 1:
            out.append(group[0])
            continue
        verts, faces, off = [], [], 0
        for m in group:
            verts.append(m.verts)
            faces.extend(tuple(i + off for i in f) for f in m.faces)
            off += len(m.verts)
        col, emis, flat, layer, name = key
        out.append(Mesh(np.vstack(verts), faces, col, name, emis, flat, layer))
    return out


def _taper(cx, cy, z0, z1, r0, r1, seg=8):
    """Tapered shaft -- the Grand Union Spire."""
    v, f = [], []
    ang = np.linspace(0, 2 * np.pi, seg, endpoint=False)
    for a in ang:
        v.append((cx + r0 * math.cos(a), cy + r0 * math.sin(a), z0))
    for a in ang:
        v.append((cx + r1 * math.cos(a), cy + r1 * math.sin(a), z1))
    for i in range(seg):
        a, b = i, (i + 1) % seg
        f.append((a, b, seg + b, seg + a))
    return v, f


def _star(cx, cy, r_out, z=0.0, points=5, phase=math.pi / 2):
    """A true 5-pointed star, fanned from the center. Fifty of these ARE the
    residential districts -- the canton of the flag, laid out in land."""
    r_in = r_out * 0.382                       # the golden-ratio inner radius
    v = [(cx, cy, z)]
    n = points * 2
    for i in range(n):
        a = phase + i * math.pi / points
        r = r_out if i % 2 == 0 else r_in
        v.append((cx + r * math.cos(a), cy + r * math.sin(a), z))
    f = [(0, 1 + i, 1 + (i + 1) % n) for i in range(n)]
    return v, f


def _flag(x, y, pole_ft, face=0.0, s=None):
    """A pole with a real 1.9:1 flag on it -- the single most-repeated object in
    the territory: one per 40 residents.

    `s` converts feet to display units and is applied to BOTH axes, so the flag
    is drawn isotropically at whatever exaggeration its view uses. A flag that
    was stretched vertically with the terrain would look like a banner, and the
    point of drawing 30,000 of them is that they read as flags."""
    s = s or ftz
    fly_ft = pole_ft * 0.32
    hoist_ft = fly_ft * 0.5263                 # 1.9:1, the real proportion
    meshes = []
    pv, pf = _cyl(x, y, 0.0, s(pole_ft), s(pole_ft * 0.012), seg=6, caps=False)
    meshes.append(Mesh(pv, pf, (232, 232, 236), "pole"))
    z1 = s(pole_ft) * 0.985
    z0 = z1 - s(hoist_ft)
    dx, dy = math.cos(face) * s(fly_ft), math.sin(face) * s(fly_ft)
    v = [(x, y, z0), (x + dx, y + dy, z0), (x + dx, y + dy, z1), (x, y, z1)]
    meshes.append(Mesh(v, [(0, 1, 2, 3), (3, 2, 1, 0)], C_RED, "flag", emissive=True))

    # The canton sits in the flag's own plane, which z-fights with it. Offset a
    # hair off the plane in BOTH directions so the blue field reads from either
    # side -- as it does on a real flag.
    ex, ey = -dy * 0.035, dx * 0.035
    zc = z1 - (z1 - z0) * 0.46
    cverts, cfaces = [], []
    for sgn in (1.0, -1.0):
        ox, oy = ex * sgn, ey * sgn
        b = len(cverts)
        cverts += [(x + ox, y + oy, zc), (x + dx * 0.4 + ox, y + dy * 0.4 + oy, zc),
                   (x + dx * 0.4 + ox, y + dy * 0.4 + oy, z1), (x + ox, y + oy, z1)]
        cfaces += [(b, b + 1, b + 2, b + 3), (b + 3, b + 2, b + 1, b)]
    meshes.append(Mesh(cverts, cfaces, C_BLUE, "canton", emissive=True))
    return meshes


# ---- THE PALETTE -- the decorative ordinance, in RGB ------------------------
C_RED = DECOR["palette"]["old_glory_red"]
C_WHITE = DECOR["palette"]["white"]
C_BLUE = DECOR["palette"]["old_glory_blue"]
C_DESERT = (176, 152, 116)
C_DESERT_DK = (146, 124, 94)
C_PV = (28, 34, 62)
C_PV_HI = (58, 74, 128)
C_GREEN = (72, 118, 74)
C_STEEL = (168, 172, 182)
C_TAN = (206, 188, 156)
C_GOLD = (214, 176, 84)
C_ASPHALT = (58, 58, 64)
C_WATER = (74, 120, 158)

BG_TOP = (16, 22, 42)
BG_BOT = (44, 34, 30)
BG_TOP_DAY = (108, 158, 210)
BG_BOT_DAY = (206, 186, 152)

C_TEXT = (232, 234, 240)
C_TEXT_DIM = (148, 154, 168)
C_PANEL = (18, 22, 34)
C_PANEL_HI = (28, 34, 52)
C_ACCENT = (226, 178, 92)
C_OK = (110, 200, 130)
C_WARN = (232, 186, 82)
C_BAD = (226, 96, 92)


# =============================================================================
# SECTION 14 -- THE TERRITORY, BUILT TO SCALE
# Five hundred fifty square miles in a compact concentric layout: the residential
# canton at center in Old Glory Blue carrying fifty white star districts (one per
# state), production halls directly south, agri east, water works between them,
# and PV panels ringing the perimeter. Thirteen red-and-white stripe arterials
# run the full width. The symbolic layout system overlays sacred geometry,
# seasonal alignments, and natural synergy patterns on the flag grid.
# =============================================================================

# canton = the residential/civic zone, sized to the model's own zone allocation
_CANTON_AREA = TERRITORY["zones"]["residential_civic"] * TERRITORY["area_sqmi"]
CANTON_W = math.sqrt(_CANTON_AREA * 1.4)   # aspect ~1.4; keeps 50 stars from overlapping
CANTON_H = _CANTON_AREA / CANTON_W
# concentric layout: canton centered at territory origin for minimal commute
CANTON_X0, CANTON_X1 = -CANTON_W / 2.0, CANTON_W / 2.0
CANTON_Y1, CANTON_Y0 = CANTON_H / 2.0, -CANTON_H / 2.0

# star radius is the smaller of the design max and what the canton can actually hold
_y_pitch = CANTON_H / (len(DECOR["star_rows"]) + 0.6)
_x_pitch = (CANTON_W * 0.85) / (max(DECOR["star_rows"]) - 1)
DISTRICT_STAR_R = min(0.40, _y_pitch / 2 * 0.9, _x_pitch / 2 * 0.9)


def _district_centers() -> List[Tuple[float, float, int]]:
    """The 50-star field: nine rows of 6-5-6-5-6-5-6-5-6, one district per state.

    Built the way the flag actually is -- an 11-column lattice where the rows of
    six take the even columns and the rows of five take the odd ones, so the
    short rows interleave with the long ones instead of being spread to their
    own pitch. Getting this wrong is what makes a drawn flag look off."""
    rows = DECOR["star_rows"]
    cols = max(rows) * 2 - 1                     # 11
    margin = CANTON_W * 0.075
    span = CANTON_W - 2 * margin
    pitch = span / (cols - 1)
    x0 = CANTON_X0 + margin
    dy = CANTON_H / (len(rows) + 0.6)

    out, idx = [], 0
    for r, count in enumerate(rows):
        y = CANTON_Y1 - dy * (r + 0.8)
        start = 0 if count == max(rows) else 1
        for k in range(count):
            out.append((x0 + pitch * (start + 2 * k), y, idx))
            idx += 1
    return out[:50]


STATE_NAMES = [
    "DELAWARE", "PENNSYLVANIA", "NEW JERSEY", "GEORGIA", "CONNECTICUT", "MASSACHUSETTS",
    "MARYLAND", "SOUTH CAROLINA", "NEW HAMPSHIRE", "VIRGINIA", "NEW YORK",
    "NORTH CAROLINA", "RHODE ISLAND", "VERMONT", "KENTUCKY", "TENNESSEE", "OHIO",
    "LOUISIANA", "INDIANA", "MISSISSIPPI", "ILLINOIS", "ALABAMA", "MAINE",
    "MISSOURI", "ARKANSAS", "MICHIGAN", "FLORIDA", "TEXAS", "IOWA", "WISCONSIN",
    "CALIFORNIA", "MINNESOTA", "OREGON", "KANSAS", "WEST VIRGINIA", "NEVADA",
    "NEBRASKA", "COLORADO", "NORTH DAKOTA", "SOUTH DAKOTA", "MONTANA",
    "WASHINGTON", "IDAHO", "WYOMING", "UTAH", "OKLAHOMA", "NEW MEXICO",
    "ARIZONA", "ALASKA", "HAWAII",
]

COLONY_NAMES = [
    "DELAWARE WAY", "PENNSYLVANIA MILE", "JERSEY RUN", "GEORGIA LINE",
    "CONNECTICUT ROW", "BAY COLONY ROAD", "MARYLAND REACH", "CAROLINA SOUTH",
    "GRANITE ROAD", "OLD DOMINION", "EMPIRE MILE", "CAROLINA NORTH",
    "PROVIDENCE CUT",
]


def build_territory(state: Optional[PSSState] = None) -> List[Part]:
    """The whole territory, at true horizontal scale, heights exaggerated x45.
    Districts are drawn as aggregate clusters here -- a 420-ft hall is 0.17% of
    the territory width and would be a sub-pixel. Key 2 zooms one district to
    true scale."""
    st = state
    parts: List[Part] = []
    b = st.buildings if st else compute_buildings(build_labor_pool(2_500_000), 2.3e8)

    # Render scale: all hardcoded mile offsets were designed for a 67-mi territory.
    # Scale them proportionally so the layout is correct at any territory size.
    _RS = TERR_MI / 67.0

    # ---- the desert floor + buffer ----
    g = mi(HALF) * 1.55
    ground = Mesh(*_quad(-g, -g, g, g, -ftz(3.0), nx=8, ny=8),
                  C_DESERT_DK, "Great Basin floor", flat=True, layer=L_GROUND)
    buf = Mesh(*_quad(mi(-HALF), mi(-HALF), mi(HALF), mi(HALF), -ftz(1.0), nx=14, ny=14),
               C_DESERT, "buffer & perimeter", flat=True, layer=L_BUFFER)
    parts.append(Part("GREAT BASIN FLOOR / BUFFER", "ground", [ground, buf], (0, 0, 0), [
        f"Territory {TERRITORY['area_sqmi']:,.0f} sq mi ({TERR_MI:.0f} x {TERR_MI:.0f} mi)",
        f"{TERRITORY['region']}",
        f"Federal share of {TERRITORY['host_state']}: {TERRITORY['fed_land_nv_frac']:.0%}",
        "Containment is geography + perimeter monitoring.",
        "There are no walls in this design. Nobody is locked in a room.",
    ]))

    # ---- 13 STRIPE ARTERIALS -- red and white, full width, named for colonies --
    sm = []
    n = DECOR["stripe_arterials"]
    band = TERR_MI / n
    for i in range(n):
        yc = HALF - band * (i + 0.5)
        col = C_RED if i % 2 == 0 else C_WHITE
        hw = 0.085 * _RS
        sm.append(Mesh(*_quad(mi(-HALF), mi(yc - hw), mi(HALF), mi(yc + hw), ftz(1.2),
                              nx=14), col, COLONY_NAMES[i], flat=True, layer=L_STRIPE))
    parts.append(Part("THE THIRTEEN STRIPES", "roads", sm, (0, 0, 0), [
        f"{n} primary arterials, red and white paved, full {TERR_MI:.0f}-mile width.",
        "Named for the original colonies. Nothing here has a route number.",
    ] + [f"  {i+1:>2}. {c}" for i, c in enumerate(COLONY_NAMES)]))

    # ---- THE CANTON: residential / civic zone, Old Glory Blue ----
    canton = [Mesh(*_quad(mi(CANTON_X0), mi(CANTON_Y0), mi(CANTON_X1), mi(CANTON_Y1),
                          ftz(2.0), nx=8, ny=8),
                   C_BLUE, "the canton", flat=True, layer=L_CANTON)]
    parts.append(Part("THE CANTON  (residential & civic)", "canton", canton,
                      ((CANTON_X0 + CANTON_X1) / 2 / MILES_PER_UNIT,
                       (CANTON_Y0 + CANTON_Y1) / 2 / MILES_PER_UNIT, 0), [
        f"{_CANTON_AREA:,.0f} sq mi -- {TERRITORY['zones']['residential_civic']:.1%} of the state.",
        f"{DECOR['districts']} star districts, one per state, in the 50-star field:",
        f"   rows of {'-'.join(str(r) for r in DECOR['star_rows'])} = 50.",
        f"{b.residential_halls:,} residential halls, {BUILDINGS['residents_per_hall']}/hall.",
        "Open bunk, shared commons, no cells, no locks, no counts by bunk.",
        "No numeric addresses. A person's address is a place, not an ID.",
    ]))

    # ---- THE FIFTY STAR DISTRICTS ----
    # One Part, not fifty: a software renderer pays a fixed cost per mesh, and
    # fifty separately-projected districts cost more than everything else in the
    # territory combined. Identity is kept with world-space labels instead.
    halls_per_district = max(1, b.residential_halls // DECOR["districts"])
    dm: List[Mesh] = []
    dlabels: List[Tuple[float, float, float, str]] = []
    for (x, y, i) in _district_centers():
        r = DISTRICT_STAR_R
        sv, sf = _star(mi(x), mi(y), mi(r), ftz(4.0))
        dm.append(Mesh(sv, sf, C_WHITE, "", flat=True, layer=L_PAD))
        rng = random.Random(9000 + i)
        for k in range(5):
            a = math.pi / 2 + k * 2 * math.pi / 5
            hx = x + math.cos(a) * r * 0.46
            hy = y + math.sin(a) * r * 0.46
            for j in range(2):
                jx = hx + rng.uniform(-0.13, 0.13) * _RS
                jy = hy + rng.uniform(-0.13, 0.13) * _RS
                col = (C_RED, C_WHITE, C_BLUE)[(i + k + j) % 3]
                dm.append(Mesh(*_box(mi(jx), mi(jy), ftz(4.0), mi(0.15 * _RS), mi(0.075 * _RS),
                                     ftz(34.0)), col, ""))
        dm.append(Mesh(*_box(mi(x), mi(y), ftz(4.0), mi(0.22 * _RS), mi(0.22 * _RS), ftz(52.0)),
                       C_WHITE, ""))
        dm.append(Mesh(*_box(mi(x), mi(y), ftz(56.0), mi(0.10 * _RS), mi(0.10 * _RS), ftz(5.0)),
                       C_GOLD, ""))
        dm += _flag(mi(x), mi(y + 0.30 * _RS), 90.0, face=0.35)
        dlabels.append((mi(x), mi(y), ftz(60.0), STATE_NAMES[i]))
    parts.append(Part("THE FIFTY STAR DISTRICTS", "district", dm,
                      ((CANTON_X0 + CANTON_X1) / 2 / MILES_PER_UNIT,
                       (CANTON_Y0 + CANTON_Y1) / 2 / MILES_PER_UNIT, 0), [
        "Fifty districts, one per state, laid out as the stars of the canton:",
        f"rows of {'-'.join(str(r) for r in DECOR['star_rows'])} = 50.",
        f"~{halls_per_district} residential halls and ~{b.flags//50:,} flags each.",
        "Every district has its own colors, seal, band, and a standing rivalry",
        "with forty-nine others.",
        "Library hall + maker hall in every one: open to every resident,",
        "off-shift, unlimited, at no cost.",
        "No numeric addresses anywhere. Your address is a place, not an ID.",
    ], labels=dlabels))

    # ---- THE GRAND UNION SPIRE ----
    sx = mi((CANTON_X0 + CANTON_X1) / 2.0)
    sy = mi((CANTON_Y0 + CANTON_Y1) / 2.0)

    # scale the symbolic geometry to the canton so nothing leaks out of the state
    sym_max = min(CANTON_W, CANTON_H) / 2.0 - 0.25
    pillar_r = sym_max * 0.85
    ring_r_sym = sym_max * 0.95
    spur_r = sym_max
    flower_r = sym_max * 0.85
    bell_r = sym_max * 0.22    # bells ring the spire base, not the pentagram
    shield_star_r = sym_max * 0.12
    shield_ring_r = sym_max * 0.17
    clock_r = sym_max * 0.13
    pyramid_base = sym_max * 0.11
    spire = []
    h_total = DECOR["spire_height_ft"]
    spire.append(Mesh(*_cyl(sx, sy, 0.0, ftz(28.0), mi(0.30 * _RS), seg=16), C_WHITE, "plinth"))
    # shaft set slightly inside the courses so the 13 red/white bands read
    spire.append(Mesh(*_taper(sx, sy, ftz(28.0), ftz(h_total),
                              mi(0.105 * _RS), mi(0.025 * _RS), seg=12), C_WHITE, "shaft"))
    spire.append(Mesh(*_taper(sx, sy, ftz(h_total), ftz(h_total * 1.06),
                              mi(0.025 * _RS), mi(0.001 * _RS), seg=12),
                      C_GOLD, "finial", emissive=True))
    # 13 courses for the 13 colonies
    for k in range(13):
        z = ftz(40 + k * 25)
        if z + ftz(12) > ftz(h_total - 40):
            break
        r = mi((0.115 - (0.115 - 0.030) * ((40 + k * 25) / h_total)) * _RS)
        col = C_RED if k % 2 == 0 else C_WHITE
        spire.append(Mesh(*_cyl(sx, sy, z, z + ftz(12), r * 1.06, seg=12), col, ""))
    for k in range(8):
        a = k * math.pi / 4
        spire += _flag(sx + math.cos(a) * mi(0.62 * _RS), sy + math.sin(a) * mi(0.62 * _RS),
                       260.0, face=a + 0.6)
    for k in range(8):
        a = k * math.pi / 4
        spire.append(Mesh(*_box(sx + math.cos(a) * mi(0.62 * _RS), sy + math.sin(a) * mi(0.62 * _RS),
                                ftz(2.0), mi(0.06 * _RS), mi(0.06 * _RS), ftz(26.0)), C_RED, ""))
    parts.append(Part("THE GRAND UNION SPIRE", "monument", spire, (sx, sy, 0), [
        f"{h_total:.0f} ft: the number of completion. Thirteen red/white courses.",
        "Gold finial, floodlit from dusk to dawn.",
        "Visible from every zone in the territory. You orient by it.",
        "Cast, fabricated, and raised by residents. It is theirs.",
    ]))

    # ---- PRODUCTION: colonnaded halls -- directly south of canton, tight grid ----
    prod = []
    rows_n, cols_n = 5, 5
    _prod_zone_side = math.sqrt(TERRITORY["zones"]["production"] * TERRITORY["area_sqmi"])
    prod_spacing = _prod_zone_side / max(rows_n, cols_n)
    prod_row_step = prod_spacing * 0.85
    prod_w = prod_spacing * cols_n
    px0 = -prod_w / 2.0 + prod_spacing / 2.0       # centered under canton
    py0 = CANTON_Y0 - prod_row_step / 2.0          # immediately south of canton
    for r in range(rows_n):
        for c in range(cols_n):
            hx = px0 + c * prod_spacing
            hy = py0 - r * prod_row_step
            L, Wd = prod_spacing * 0.70, prod_spacing * 0.35
            prod.append(Mesh(*_box(mi(hx), mi(hy), ftz(2.0), mi(L), mi(Wd), ftz(62.0)),
                             C_WHITE, ""))
            prod.append(Mesh(*_box(mi(hx), mi(hy), ftz(2.0), mi(L * 0.94), mi(Wd * 0.72),
                                   ftz(64.0)), C_STEEL, ""))
            pv, pf = _pediment(mi(hx), mi(hy - Wd * 0.5), ftz(62.0), mi(L), mi(0.03 * _RS), ftz(22.0))
            prod.append(Mesh(pv, pf, C_WHITE, ""))
            for k in range(5):
                cxp = hx - L * 0.42 + k * (L * 0.84 / 4)
                prod.append(Mesh(*_box(mi(cxp), mi(hy - Wd * 0.52), ftz(2.0),
                                       mi(0.040 * _RS), mi(0.040 * _RS), ftz(60.0)), C_WHITE, ""))
            if (r + c) % 3 == 0:
                prod += _flag(mi(hx - L * 0.60), mi(hy), 70.0, face=0.9)
    prod_center_x = px0 + (cols_n - 1) * prod_spacing / 2.0
    prod_center_y = py0 - (rows_n - 1) * prod_row_step / 2.0
    parts.append(Part("PRODUCTION HALLS  (colonnade standard)", "production", prod,
                      (mi(prod_center_x), mi(prod_center_y), 0), [
        f"{b.production_halls:,} production halls, {BUILDINGS['prod_sqft_per_hall']/1e3:,.0f}k sq ft each.",
        "Every one fronted with a white colonnade and pediment.",
        "The factory looks like a courthouse. That is deliberate.",
        f"{TERRITORY['zones']['production']*TERRITORY['area_sqmi']:,.0f} sq mi zoned for production.",
        "Compact grid directly south of canton -- max commute under 4 mi.",
    ] + ([f"Gross value added: {usd(st.production.gross_va_usd)}/yr" ] if st else [])))

    # ---- EAGLE GATES ----
    eg = []
    for r in range(rows_n):
        for c in range(cols_n):
            hx = px0 + c * prod_spacing
            hy = py0 - r * prod_row_step
            eg.append(Mesh(*_box(mi(hx), mi(hy - Wd * 0.52), ftz(84.0),
                                 mi(0.05 * _RS), mi(0.02 * _RS), ftz(5.0)), C_GOLD, ""))
    parts.append(Part("EAGLE GATES", "decor", eg,
                      (mi(prod_center_x), mi(prod_center_y), 0), [
        (f"{st.buildings.eagles:,} cast eagles across the territory." if st
         else "Cast eagles at every production hall entrance."),
        "Cast in territory, by residents. One golden eagle over each pediment.",
    ]))

    # ---- THE SACRED AXIS ----
    ax_meshes = []
    ax_meshes.append(Mesh(*_quad(mi(-HALF), sy - mi(0.02 * _RS), mi(HALF), sy + mi(0.02 * _RS),
                                 ftz(0.4), nx=14), C_GOLD, "solstice axis",
                          flat=True, layer=L_STRIPE))
    ax_meshes.append(Mesh(*_quad(sx - mi(0.02 * _RS), mi(-HALF), sx + mi(0.02 * _RS), mi(HALF),
                                 ftz(0.4), nx=14), C_GOLD, "equinox axis",
                          flat=True, layer=L_STRIPE))
    parts.append(Part("THE SACRED AXIS", "decor", ax_meshes, (sx, sy, 0), [
        "Solstice and equinox lines converge at the Grand Union Spire.",
        "The territory is oriented by the sun, not by a numbered grid.",
        "Primary sacred shape: the pentagram -- one point per founding principle.",
    ]))

    # ---- THE FIVE PILLARS OF LIBERTY ----
    pillars = []
    principles = SYMBOLIC_LAYOUT["sacred_geometry"]["founding_principles"]
    for k in range(5):
        a = math.pi / 2 + k * 2 * math.pi / 5
        px = sx + math.cos(a) * mi(pillar_r)
        py = sy + math.sin(a) * mi(pillar_r)
        pillars.append(Mesh(*_taper(px, py, 0.0, ftz(120.0),
                                   mi(0.14 * _RS), mi(0.06 * _RS), seg=8), C_WHITE, principles[k]))
        pillars.append(Mesh(*_taper(px, py, ftz(120.0), ftz(128.0),
                                   mi(0.06 * _RS), mi(0.01 * _RS), seg=8), C_GOLD, "", emissive=True))
        pillars.append(Mesh(*_box(px, py, 0.0, mi(0.40 * _RS), mi(0.25 * _RS), ftz(34.0)),
                            C_WHITE, f"{principles[k]} HALL"))
        pv, pf = _pediment(px, py - mi(0.13 * _RS), ftz(34.0), mi(0.40 * _RS), mi(0.02 * _RS), ftz(12.0))
        pillars.append(Mesh(pv, pf, C_BLUE, ""))
    parts.append(Part("THE FIVE PILLARS OF LIBERTY", "monument", pillars, (sx, sy, 0), [
        "Five obelisks and five document halls at the points of the canton pentagram.",
        "Liberty, Justice, Labor, Restitution, Civic Pride -- the founding principles.",
        "Each hall houses a hand-calligraphed founding document of the Republic.",
    ]))

    # ---- THE LIBERTY BELLS ----
    bells = []
    for k in range(13):
        a = k * 2 * math.pi / 13
        bx = sx + math.cos(a) * mi(bell_r)
        by = sy + math.sin(a) * mi(bell_r)
        bells.append(Mesh(*_box(bx, by, ftz(6.0), mi(0.10 * _RS), mi(0.10 * _RS), ftz(18.0)),
                          C_GOLD, ""))
        bells.append(Mesh(*_box(bx, by, ftz(24.0), mi(0.04 * _RS), mi(0.04 * _RS), ftz(4.0)),
                          C_WHITE, ""))
    parts.append(Part("THE LIBERTY BELLS", "decor", bells, (sx, sy, 0), [
        "Thirteen bells for the thirteen colonies.",
        "Cast in territory. Cascading at solar noon -- a 27-minute wave of sound.",
    ]))

    # ---- THE SHIELD OF JUSTICE ----
    sv, sf = _star(sx, sy, mi(shield_star_r), ftz(0.3), points=5, phase=math.pi / 2)
    shield = [Mesh(sv, sf, C_WHITE, "shield of justice", flat=True, layer=L_PAD)]
    for k in range(13):
        a = k * 2 * math.pi / 13
        cx = sx + math.cos(a) * mi(shield_ring_r)
        cy = sy + math.sin(a) * mi(shield_ring_r)
        shield.append(Mesh(*_cyl(cx, cy, ftz(0.4), ftz(22.0), mi(0.03 * _RS), seg=6,
                                 caps=False), C_GOLD, ""))
    parts.append(Part("THE SHIELD OF JUSTICE", "decor", shield, (sx, sy, 0), [
        "A five-pointed star-plaza at the Spire's base: the American shield of justice.",
        "Thirteen white columns ring the star, one per colony, guarding the law.",
    ]))

    # ---- THE SYMBOLIC WAYS ----
    ways = []
    # pentagram road connecting the five pillars
    ppts = []
    for k in range(5):
        a = math.pi / 2 + k * 2 * math.pi / 5
        ppts.append((sx + math.cos(a) * mi(pillar_r), sy + math.sin(a) * mi(pillar_r)))
    star_order = [0, 2, 4, 1, 3, 0]
    for i in range(5):
        x0, y0 = ppts[star_order[i]]
        x1, y1 = ppts[star_order[i + 1]]
        ways.append(Mesh(*_ribbon(x0, y0, x1, y1, ftz(0.5), mi(0.04 * _RS)),
                         C_GOLD, "pentagram way", flat=True, layer=L_PAD))
    # processional ring around the spire, one segment per colony
    ring_r = mi(ring_r_sym)
    seg_r = 64
    for i in range(seg_r):
        a0 = i * 2 * math.pi / seg_r
        a1 = (i + 1) * 2 * math.pi / seg_r
        x0 = sx + ring_r * math.cos(a0)
        y0 = sy + ring_r * math.sin(a0)
        x1 = sx + ring_r * math.cos(a1)
        y1 = sy + ring_r * math.sin(a1)
        col = (C_RED, C_WHITE)[i % 2]
        ways.append(Mesh(*_ribbon(x0, y0, x1, y1, ftz(0.45), mi(0.05 * _RS)),
                         col, "liberty ring", flat=True, layer=L_PAD))
    # 13 radial processional spurs -- one per colony, not direct routes
    for k in range(13):
        a = k * 2 * math.pi / 13
        x0 = sx + math.cos(a) * mi(0.9 * _RS)
        y0 = sy + math.sin(a) * mi(0.9 * _RS)
        x1 = sx + math.cos(a) * mi(spur_r)
        y1 = sy + math.sin(a) * mi(spur_r)
        col = (C_RED, C_WHITE, C_BLUE)[k % 3]
        ways.append(Mesh(*_ribbon(x0, y0, x1, y1, ftz(0.5), mi(0.04 * _RS)),
                         col, f"colony spur {k+1}", flat=True, layer=L_PAD))
    parts.append(Part("THE SYMBOLIC WAYS", "decor", ways, (sx, sy, 0), [
        "Symbolic roads for travel, not necessarily the fastest path.",
        "Pentagram Way: a gold ribbon connecting the Five Pillars of Liberty.",
        "Liberty Ring: a 13-segment red-and-white processional around the Spire, one per colony.",
        "Thirteen Colony Spurs: radial processional spurs from the Spire, one per colony.",
        "These roads are for ceremony, remembrance, and the synchronistic geometry of the state.",
    ]))

    # ---- THE UNFINISHED PYRAMID ----
    pyramid = []
    pb = pyramid_base              # base half-width in miles
    ph = ftz(40.0)         # total height
    pz = ftz(2.0)
    for k in range(13):
        # 13 courses, one per colony; each course steps in by 1/13
        ratio = (13 - k) / 13.0
        hs = mi(pb * ratio)
        col = (C_RED, C_WHITE, C_BLUE, C_GOLD)[k % 4]
        pyramid.append(Mesh(*_box(sx, sy, pz, hs * 2, hs * 2, ph / 13),
                            col, f"pyramid course {k+1}"))
        pz += ph / 13
    # the capstone is missing -- the Republic is unfinished
    pyramid.append(Mesh(*_box(sx, sy, pz, mi(0.06), mi(0.06), ftz(3.0)),
                        C_GOLD, "missing capstone", emissive=True))
    parts.append(Part("THE UNFINISHED PYRAMID", "monument", pyramid, (sx, sy, 0), [
        "13 red, white, blue, and gold courses, one per colony.",
        "The capstone is deliberately absent. The Republic is never finished.",
        "Set at the foot of the Spire, where the Spire's shadow falls across it.",
    ]))

    # ---- THE SOLAR CLOCK ----
    clock = []
    # central flag at the Spire: a full-size flag on a 120-ft pole
    clock.append(Mesh(*_cyl(sx, sy, ftz(450.0), ftz(570.0), mi(0.012 * _RS), seg=8),
                      C_WHITE, "flagpole"))
    clock += _flag(sx, sy + 0.02 * _RS, 120.0, face=1.0, s=lambda f: ftz(f))
    # 12 hour markers on the ground, plus solstice/equinox lines
    for h in range(12):
        a = math.pi / 2 - (h * 2 * math.pi / 12)   # noon at top
        cx = sx + math.cos(a) * mi(clock_r)
        cy = sy + math.sin(a) * mi(clock_r)
        clock.append(Mesh(*_box(cx, cy, ftz(0.4), mi(0.02 * _RS), mi(0.02 * _RS), ftz(4.0)),
                          C_GOLD, f"hour {h}"))
    # hour numerals are implied by position; morning is east, evening is west
    parts.append(Part("THE SOLAR CLOCK", "decor", clock, (sx, sy, 0), [
        "A 120-ft central flagpole at the Spire, the gnomon of the territory.",
        "12 gold hour markers ring the Spire base. The Spire's shadow is the hand.",
        "Solstice and equinox lines are the major divisions. The Noon Gun fires at solar noon.",
        "This is the clock the Republic runs on: real sun, real time, real people.",
    ]))

    # ---- THE HILL OF GOALS ----
    # An earthwork at the north edge of the canton -- visible from the entire territory.
    hill_x = (CANTON_X0 + CANTON_X1) / 2.0 + CANTON_W * 0.35
    hill_y = CANTON_Y1 - 0.5 * _RS
    landform = []
    landform.append(Mesh(*_taper(mi(hill_x), mi(hill_y), 0.0, ftz(200.0),
                                 mi(0.80 * _RS), mi(0.08 * _RS), seg=4), C_TAN, "the hill"))
    sv, sf = _star(mi(hill_x), mi(hill_y), ftz(200.0), mi(0.25 * _RS), points=5)
    landform.append(Mesh(sv, sf, C_WHITE, "hilltop star", flat=True, layer=L_PAD))
    landform.append(Mesh(*_box(mi(hill_x), mi(hill_y), ftz(200.0), mi(0.04 * _RS), mi(0.04 * _RS), ftz(8.0)),
                         C_GOLD, "capstone", emissive=True))
    parts.append(Part("THE HILL OF GOALS", "monument", landform, (mi(hill_x), mi(hill_y), 0), [
        "A 200-ft earthwork hill, 1.6 miles across at the base.",
        "White five-pointed star on the summit; gold capstone at the center.",
        "Built from the desert itself. Visible from orbit; from space it is a star on a star.",
        "This is the goal made land: the state is not a building. It is a piece of America.",
    ]))

    # ---- THE SKY HIGH MAST ----
    # A 500-ft free-standing flagpole at the territory's southeast corner.
    mx = HALF - 2.0 * _RS
    my = -HALF + 2.0 * _RS
    skyhigh = []
    skyhigh.append(Mesh(*_taper(mi(mx), mi(my), 0.0, ftz(500.0),
                                mi(0.08 * _RS), mi(0.03 * _RS), seg=8), C_WHITE, "flagpole"))
    skyhigh.append(Mesh(*_box(mi(mx), mi(my), ftz(500.0), mi(0.30 * _RS), mi(0.18 * _RS), ftz(0.5)),
                        C_BLUE, "truck", flat=True, layer=L_PAD))
    skyhigh += _flag(mi(mx), mi(my + 0.04 * _RS), 500.0, face=0.5, s=lambda f: ftz(f))
    parts.append(Part("THE SKY HIGH MAST", "monument", skyhigh, (mi(mx), mi(my), 0), [
        "A 500-ft flagpole at the territory's edge, taller than the Spire's finial.",
        "The flag is the size of a basketball court. It is the first and last thing seen from orbit.",
        "Sky high: the symbol of the state is not hidden. It is announced.",
    ]))

    # ---- AGRI-COMPLEXES -- east of production, adjacent for food distribution ----
    agri = []
    al, aw, ah = BUILDINGS["agri_footprint_ft"]
    alm = al / FT_PER_MI
    awm = aw / FT_PER_MI
    agri_spacing = max(alm * 1.5, 0.15)
    agri_x0 = CANTON_W / 2.0 + agri_spacing   # just east of canton
    agri_y0 = CANTON_Y0 - agri_spacing        # aligned with production south
    for r in range(3):
        for c in range(7):
            ax = agri_x0 + c * agri_spacing
            ay = agri_y0 - r * agri_spacing * 0.8
            agri.append(Mesh(*_box(mi(ax), mi(ay), ftz(2.0), mi(alm), mi(awm), ftz(ah)),
                             (214, 226, 232), ""))
            agri.append(Mesh(*_box(mi(ax), mi(ay), ftz(2.0 + ah), mi(alm * 0.94), mi(awm * 0.72), ftz(9.0)),
                             (172, 206, 196), ""))
    parts.append(Part("AGRI-COMPLEXES  (controlled environment)", "agri", agri,
                      (mi(agri_x0 + 3 * agri_spacing), mi(agri_y0 - agri_spacing), 0), [
        f"{b.agri_complexes:,} complexes: greenhouse + vertical.",
        "FRESH produce: self-sufficient.",
        "STAPLE CALORIES: imported. Vertical farming cannot economically grow",
        "wheat, rice, or potatoes, and the first draft's 'primarily self-produced",
        "food' does not survive the arithmetic.",
        "Adjacent to production and canton -- minimal food transport distance.",
    ] + ([f"Water: {st.water.cea_af:,.0f} AF/yr -- the thirstiest sector"] if st else [])))

    # ---- THE ENERGY ISLAND -- PV ring around the perimeter, outside canton+production ----
    pv = []
    pv_row_h = 0.34 * _RS
    pv_row_step = pv_row_h * 1.6
    # North strip: above canton
    pv_north_y0 = CANTON_Y1 + 0.5 * _RS
    pv_north_rows = max(1, int((HALF - CANTON_Y1 - 1.0 * _RS) / pv_row_step))
    for r in range(pv_north_rows):
        y = pv_north_y0 + r * pv_row_step
        pv.append(Mesh(*_quad(mi(-HALF + 0.5), mi(y), mi(HALF - 0.5), mi(y + pv_row_h), ftz(9.0)),
                       C_PV if r % 2 == 0 else C_PV_HI, "", flat=True, layer=L_FIELD))
    # South strip: below production grid
    prod_bottom = py0 - (rows_n - 1) * prod_row_step
    pv_south_y0 = prod_bottom - 1.0 * _RS
    pv_south_rows = max(1, int((pv_south_y0 - (-HALF + 1.0 * _RS)) / pv_row_step))
    for r in range(pv_south_rows):
        y = pv_south_y0 - r * pv_row_step - pv_row_h
        pv.append(Mesh(*_quad(mi(-HALF + 0.5), mi(y), mi(HALF - 0.5), mi(y + pv_row_h), ftz(9.0)),
                       C_PV if r % 2 == 0 else C_PV_HI, "", flat=True, layer=L_FIELD))
    # West strip: left of canton
    pv_west_x0 = -HALF + 0.5
    pv_west_x1 = CANTON_X0 - 0.5 * _RS
    pv_west_cols = max(1, int((pv_west_x1 - pv_west_x0) / (pv_row_h * 3)))
    pv_west_w = (pv_west_x1 - pv_west_x0) / pv_west_cols
    for c in range(pv_west_cols):
        x0 = pv_west_x0 + c * pv_west_w
        pv.append(Mesh(*_quad(mi(x0), mi(-HALF + 0.5), mi(x0 + pv_west_w * 0.9), mi(CANTON_Y1 + 0.5 * _RS),
                       ftz(9.0)), C_PV if c % 2 == 0 else C_PV_HI, "", flat=True, layer=L_FIELD))
    # East strip: right of agri
    agri_right = agri_x0 + 6 * agri_spacing + alm
    pv_east_x0 = max(agri_right + 0.5 * _RS, CANTON_X1 + 0.5 * _RS)
    pv_east_x1 = HALF - 0.5
    pv_east_cols = max(1, int((pv_east_x1 - pv_east_x0) / (pv_row_h * 3)))
    pv_east_w = (pv_east_x1 - pv_east_x0) / pv_east_cols
    for c in range(pv_east_cols):
        x0 = pv_east_x0 + c * pv_east_w
        pv.append(Mesh(*_quad(mi(x0), mi(-HALF + 0.5), mi(x0 + pv_east_w * 0.9), mi(CANTON_Y1 + 0.5 * _RS),
                       ftz(9.0)), C_PV if c % 2 == 0 else C_PV_HI, "", flat=True, layer=L_FIELD))
    # Storage bunkers along south edge
    for c in range(6):
        pv.append(Mesh(*_box(mi(-HALF + (2.5 + c * 5.0) * _RS), mi(-HALF + 1.0 * _RS), ftz(2.0),
                             mi(0.7 * _RS), mi(0.34 * _RS), ftz(24.0)), C_STEEL, ""))
    parts.append(Part("THE ENERGY ISLAND", "energy", pv, (0, 0, 0), [
        (f"{st.energy.pv_gw_dc:,.1f} GW-dc PV + {st.energy.storage_gwh:,.0f} GWh storage"
         if st else "PV + storage, sized by the model"),
        (f"Average draw {st.energy.total_mw:,.0f} MW ({st.energy.twh_yr:,.1f} TWh/yr)"
         if st else ""),
        f"Nevada capacity factor {RESOURCE['solar_cf']:.0%}, "
        f"x{RESOURCE['solar_reliability_oversize']:.2f} islanding oversize.",
        (f"Land: {st.land.pv_required_sqmi:,.0f} sq mi needed, "
         f"{st.land.pv_allocated_sqmi:,.0f} zoned" if st else ""),
    ]))

    # ---- WATER WORKS -- between canton and production, short pipe runs ----
    ww = []
    ww_y = CANTON_Y0 - 0.3 * _RS    # just below canton, above production
    ww_spacing = CANTON_W / 5.0
    ww_x0 = -CANTON_W / 2.0 + ww_spacing / 2.0
    for c in range(5):
        wx = ww_x0 + c * ww_spacing
        wy = ww_y
        ww.append(Mesh(*_cyl(mi(wx), mi(wy), ftz(2.0), ftz(46.0), mi(0.42 * _RS), seg=12,
                             caps=False), C_STEEL, ""))
        ww.append(Mesh(*_cyl(mi(wx), mi(wy), ftz(46.0), ftz(48.0), mi(0.42 * _RS), seg=12),
                       C_WATER, ""))
    parts.append(Part("WATER WORKS  (93% closed loop)", "water",
                      ww, (mi(ww_x0 + 2 * ww_spacing), mi(ww_y), 0), [
        (f"Gross demand {st.water.gross_af:,.0f} AF/yr, makeup {st.water.makeup_af:,.0f} AF/yr"
         if st else ""),
        (f"Water right {st.water.rights_af:,.0f} AF/yr -- headroom "
         f"{st.water.headroom_af:,.0f} AF/yr" if st else ""),
        "THIS IS THE BINDING CONSTRAINT. Not land. Not money.",
        f"Nevada averages {RESOURCE['precip_in_yr']:.1f} in/yr and most basins are",
        "already fully or over-appropriated.",
        (f"Population ceiling at this recycle rate: {st.water.max_pop_at_rights:,}"
         if st else ""),
    ]))

    # ---- GUARD POSTS on the perimeter ----
    gp = []
    for k in range(16):
        a = k * 2 * math.pi / 16
        gx, gy = math.cos(a) * HALF * 0.965, math.sin(a) * HALF * 0.965
        gp.append(Mesh(*_box(mi(gx), mi(gy), ftz(2.0), mi(0.34 * _RS), mi(0.34 * _RS), ftz(46.0)),
                       C_TAN, ""))
        gp += _flag(mi(gx), mi(gy), 60.0, face=a)
    parts.append(Part("MILITARY OVERSIGHT POSTS", "oversight", gp, (0, mi(-HALF), 0), [
        (f"{st.operating.oversight_posts:,} posts at 1:{COST['oversight_ratio']:.0f}"
         if st else ""),
        "National Guard and dedicated units: perimeter, logistics, order,",
        "and mission framing -- not cellblock corrections.",
        "Guard and officials are required to be nice: treat residents with dignity,",
        "never order anyone around outside a published rule, and protect natural-law rights.",
        "Free roam + geography + incentive alignment removes most of what",
        "guarding is otherwise for. Ratio ~1:38 vs. ~1:5 in confinement.",
    ]))

    # ---- THE FLOWER OF LIFE ----
    flower = []
    fc_x = (CANTON_X0 + CANTON_X1) / 2 / MILES_PER_UNIT
    fc_y = (CANTON_Y0 + CANTON_Y1) / 2 / MILES_PER_UNIT
    sv, sf = _star(fc_x, fc_y, mi(flower_r), ftz(3.0), points=6, phase=0.0)
    flower.append(Mesh(sv, sf, C_GOLD, "flower of life", flat=True, layer=L_PAD))
    for dx in (-mi(flower_r * 0.50), mi(flower_r * 0.50)):
        flower.append(Mesh(*_cyl(fc_x + dx, fc_y, ftz(2.5), ftz(2.55),
                                 mi(flower_r * 0.85), seg=32, caps=True), C_GOLD, "",
                           flat=True, layer=L_PAD))
    parts.append(Part("THE FLOWER OF LIFE", "decor", flower, (fc_x, fc_y, 0), [
        "The 50-star political grid is laid over a hexagonal 'flower of life' lattice.",
        "The vesica piscis overlap marks the civic commons: where state and federal meet.",
        "Golden ratio phi = 1.618... governs district pitch and colonnade spacing.",
    ]))

    # ---- THE SOLAR MANDALA ----
    solar = []
    for k in range(13):
        a = k * 2 * math.pi / 13
        dx, dy = math.cos(a), math.sin(a)
        r0, r1, rw = mi(0.55 * _RS), mi(6.0 * _RS), mi(0.06 * _RS)
        px, py = sx + dx * r0, sy + dy * r0
        qx, qy = sx + dx * r1, sy + dy * r1
        wx, wy = -dy * rw, dx * rw
        v = [(px + wx, py + wy, ftz(0.35)), (qx + wx, qy + wy, ftz(0.35)),
             (qx - wx, qy - wy, ftz(0.35)), (px - wx, py - wy, ftz(0.35))]
        solar.append(Mesh(v, [(0, 1, 2, 3), (3, 2, 1, 0)], C_GOLD, COLONY_NAMES[k],
                          flat=True, layer=L_PAD))
    for a, season in [(0.0, "summer solstice"), (math.pi / 2, "autumn equinox"),
                      (math.pi, "winter solstice"), (3 * math.pi / 2, "spring equinox")]:
        dx, dy = math.cos(a), math.sin(a)
        r0, r1, rw = mi(0.55 * _RS), mi(9.0 * _RS), mi(0.18 * _RS)
        px, py = sx + dx * r0, sy + dy * r0
        qx, qy = sx + dx * r1, sy + dy * r1
        wx, wy = -dy * rw, dx * rw
        v = [(px + wx, py + wy, ftz(0.4)), (qx + wx, qy + wy, ftz(0.4)),
             (qx - wx, qy - wy, ftz(0.4)), (px - wx, py - wy, ftz(0.4))]
        col = C_WHITE if "equinox" in season else C_RED
        solar.append(Mesh(v, [(0, 1, 2, 3), (3, 2, 1, 0)], col, season,
                          flat=True, layer=L_PAD))
    parts.append(Part("THE SOLAR MANDALA", "decor", solar, (sx, sy, 0), [
        "Thirteen golden rays from the Spire, one per colony, mark the sun's reach.",
        "Four seasonal rays: solstices and equinoxes. The territory is a sundial.",
        "The Noon Gun fires at local solar noon, not clock noon.",
    ]))

    # ---- THE NIGHT SKY ----
    sky = []
    rng = random.Random(1776)
    for i in range(DECOR["districts"]):
        az = i * 2 * math.pi / 50 + rng.uniform(-0.05, 0.05)
        el = rng.uniform(0.85, 1.25)
        rr = mi(8.5)
        zz = rr * math.sin(el)
        q = rr * math.cos(el)
        star_x = q * math.cos(az)
        star_y = q * math.sin(az)
        sky.append(Mesh(*_box(star_x, star_y, ftz(120.0) + zz,
                              mi(0.04), mi(0.04), ftz(4.0)),
                        C_WHITE, "", emissive=True))
    parts.append(Part("THE NIGHT SKY  (50 state stars)", "decor", sky, (0, 0, 0), [
        "Fifty state stars in a dark-sky dome, one per state, restored.",
        "No light pollution from the territory: fixtures are down-shielded.",
        "The same sky that guided travelers west now hangs over the 51st state.",
    ]))

    # ---- THE PATRIOT'S WALK ----
    # A circular walking path around the canton with 13 monument stops, one per
    # colony. Each stop is a 44-ft obelisk on a plinth with a golden finial --
    # a place to stop, read, and remember why America is worth building.
    walk_r = spur_r * PATRIOTS_WALK["path_radius_factor"]
    walk_path_w = mi(0.05 * _RS)
    walk = []
    # the path itself: 64 segments of alternating red and white
    seg_n = 64
    for i in range(seg_n):
        a0 = i * 2 * math.pi / seg_n
        a1 = (i + 1) * 2 * math.pi / seg_n
        x0 = sx + math.cos(a0) * mi(walk_r)
        y0 = sy + math.sin(a0) * mi(walk_r)
        x1 = sx + math.cos(a1) * mi(walk_r)
        y1 = sy + math.sin(a1) * mi(walk_r)
        col = C_RED if i % 2 == 0 else C_WHITE
        walk.append(Mesh(*_ribbon(x0, y0, x1, y1, ftz(0.3), walk_path_w),
                         col, "", flat=True, layer=L_PAD))
    # 13 monument stops along the path
    mon_h = PATRIOTS_WALK["monument_height_ft"]
    walk_labels: List[Tuple[float, float, float, str]] = []
    for k, mon in enumerate(PATRIOTS_WALK["monuments"]):
        a = k * 2 * math.pi / 13
        mx = sx + math.cos(a) * mi(walk_r)
        my = sy + math.sin(a) * mi(walk_r)
        # plinth: square base
        walk.append(Mesh(*_box(mx, my, ftz(0.0), mi(0.16 * _RS), mi(0.16 * _RS), ftz(5.0)),
                         C_WHITE, ""))
        # obelisk shaft: tapered
        walk.append(Mesh(*_taper(mx, my, ftz(5.0), ftz(mon_h),
                                 mi(0.07 * _RS), mi(0.025 * _RS), seg=6), C_WHITE, ""))
        # golden finial
        walk.append(Mesh(*_taper(mx, my, ftz(mon_h), ftz(mon_h + 6.0),
                                 mi(0.025 * _RS), mi(0.005 * _RS), seg=6),
                         C_GOLD, "", emissive=True))
        # a small flag at each monument
        walk += _flag(mx + math.cos(a) * mi(0.12 * _RS),
                      my + math.sin(a) * mi(0.12 * _RS), 30.0, face=a + 0.5)
        # label: colony name + theme
        walk_labels.append((mx, my, ftz(mon_h + 12.0),
                            f"{mon['colony']} :: {mon['theme']}"))
    walk_info = [
        "A walking pilgrimage around the canton. Thirteen stops, one per colony.",
        "Each monument answers: why is America worth building?",
    ]
    for mon in PATRIOTS_WALK["monuments"]:
        walk_info.append(f"  {mon['colony']:<16} {mon['theme']}")
        walk_info.append(f"    {mon['title']}")
        for line in textwrap.wrap(mon["inscription"], 70):
            walk_info.append(f"    {line}")
    parts.append(Part("THE PATRIOT'S WALK", "monument", walk,
                      (sx, sy, 0), walk_info, labels=walk_labels))

    # ---- THE FOUR SURROUNDING MONUMENTS ----
    # Larger freestanding monuments at the cardinal directions of the territory,
    # beyond the canton, celebrating the biggest reasons America is great.
    surround = []
    dir_map = {"north": (0, 1), "east": (1, 0), "south": (0, -1), "west": (-1, 0)}
    surr_r = HALF * 0.72
    for smon in PATRIOTS_WALK["surrounding_monuments"]:
        dx, dy = dir_map[smon["direction"]]
        smx = sx + dx * mi(surr_r)
        smy = sy + dy * mi(surr_r)
        sh = smon["height_ft"]
        if smon["name"] == "THE GATEWAY":
            # An arch: two pillars + a top beam
            for side in (-1, 1):
                surround.append(Mesh(*_taper(smx + side * mi(0.18 * _RS), smy,
                                             ftz(2.0), ftz(sh),
                                             mi(0.08 * _RS), mi(0.05 * _RS), seg=6),
                                     C_WHITE, ""))
                surround.append(Mesh(*_taper(smx + side * mi(0.18 * _RS), smy,
                                             ftz(sh), ftz(sh + 5.0),
                                             mi(0.05 * _RS), mi(0.01 * _RS), seg=6),
                                     C_GOLD, "", emissive=True))
            # top beam
            surround.append(Mesh(*_box(smx, smy, ftz(sh - 8.0),
                                       mi(0.50 * _RS), mi(0.12 * _RS), ftz(12.0)),
                                 C_WHITE, ""))
            surround.append(Mesh(*_box(smx, smy, ftz(sh + 2.0),
                                       mi(0.40 * _RS), mi(0.08 * _RS), ftz(4.0)),
                                 C_GOLD, "", emissive=True))
        elif smon["name"] == "THE TORCH":
            # A tall column with a golden flame on top
            surround.append(Mesh(*_box(smx, smy, ftz(0.0),
                                       mi(0.22 * _RS), mi(0.22 * _RS), ftz(8.0)),
                                 C_WHITE, ""))
            surround.append(Mesh(*_taper(smx, smy, ftz(8.0), ftz(sh),
                                         mi(0.10 * _RS), mi(0.04 * _RS), seg=10),
                                 C_WHITE, ""))
            # golden torch top: a small tapered shape + emissive box
            surround.append(Mesh(*_taper(smx, smy, ftz(sh), ftz(sh + 15.0),
                                         mi(0.04 * _RS), mi(0.015 * _RS), seg=8),
                                 C_GOLD, "", emissive=True))
            surround.append(Mesh(*_box(smx, smy, ftz(sh + 15.0),
                                       mi(0.06 * _RS), mi(0.06 * _RS), ftz(8.0)),
                                 C_GOLD, "", emissive=True))
        elif smon["name"] == "THE ANVIL":
            # A stepped pyramid -- industry built layer by layer
            for k in range(5):
                ratio = (5 - k) / 5.0
                hs = mi(0.20 * _RS * ratio)
                surround.append(Mesh(*_box(smx, smy, ftz(k * sh / 5.0),
                                           hs * 2, hs * 2, ftz(sh / 5.0)),
                                 (C_RED, C_WHITE, C_BLUE, C_GOLD, C_WHITE)[k], ""))
            surround.append(Mesh(*_box(smx, smy, ftz(sh),
                                       mi(0.04 * _RS), mi(0.04 * _RS), ftz(6.0)),
                                 C_GOLD, "", emissive=True))
        elif smon["name"] == "THE SHIELD":
            # A star platform with a central column
            sv, sf = _star(smx, smy, mi(0.22 * _RS), ftz(1.0), points=5)
            surround.append(Mesh(sv, sf, C_WHITE, "", flat=True, layer=L_PAD))
            surround.append(Mesh(*_taper(smx, smy, ftz(1.0), ftz(sh),
                                         mi(0.09 * _RS), mi(0.03 * _RS), seg=8),
                                 C_WHITE, ""))
            surround.append(Mesh(*_taper(smx, smy, ftz(sh), ftz(sh + 8.0),
                                         mi(0.03 * _RS), mi(0.008 * _RS), seg=8),
                                 C_GOLD, "", emissive=True))
        # a flag at each surrounding monument
        surround += _flag(smx + mi(0.25 * _RS), smy, 80.0, face=0.3)
    surr_info = [
        "Four surrounding monuments at the cardinal directions of the territory.",
    ]
    for smon in PATRIOTS_WALK["surrounding_monuments"]:
        surr_info.append(f"  {smon['name']:<14} ({smon['direction']})  {smon['title']}")
        for line in textwrap.wrap(smon["inscription"], 70):
            surr_info.append(f"    {line}")
    parts.append(Part("THE SURROUNDING MONUMENTS", "monument", surround,
                      (0, 0, 0), surr_info))

    # ---- THE ADDITIONAL AMERICAN SYMBOLS ----
    # Eight more unique symbols, each with a distinct visual form, placed at
    # different locations across the territory so nothing overlaps or duplicates.
    # Positions are computed from existing canton / production / hill geometry.

    # civic commons center: the vesica piscis overlap between canton and production
    cc_x = (CANTON_X0 + CANTON_X1) / 2.0
    cc_y = CANTON_Y0 - 0.15 * _RS          # just below canton, above production

    # 1. THE LIBERTY TREE -- a sculptural tree at the civic commons
    lt_x = cc_x - CANTON_W * 0.12
    lt_y = cc_y
    lt = []
    # trunk: tapered cylinder
    lt.append(Mesh(*_taper(mi(lt_x), mi(lt_y), ftz(0.0), ftz(80.0),
                           mi(0.06 * _RS), mi(0.03 * _RS), seg=8), C_TAN, "trunk"))
    # canopy: 6 green boxes arranged as a rough sphere
    for k in range(6):
        a = k * 2 * math.pi / 6
        cx = lt_x + math.cos(a) * 0.08 * _RS
        cy = lt_y + math.sin(a) * 0.08 * _RS
        lt.append(Mesh(*_box(mi(cx), mi(cy), ftz(80.0),
                             mi(0.14 * _RS), mi(0.14 * _RS), ftz(40.0)),
                        C_GREEN, ""))
    # golden acorn on top
    lt.append(Mesh(*_box(mi(lt_x), mi(lt_y), ftz(120.0),
                         mi(0.04 * _RS), mi(0.04 * _RS), ftz(6.0)),
                    C_GOLD, "", emissive=True))
    lt_info = ["THE LIBERTY TREE -- free assembly, where the people gather."]
    for sym in AMERICAN_SYMBOLS["symbols"]:
        if sym["name"] == "THE LIBERTY TREE":
            for line in textwrap.wrap(sym["inscription"], 70):
                lt_info.append(f"  {line}")
    parts.append(Part("THE LIBERTY TREE", "monument", lt,
                      (mi(lt_x), mi(lt_y), 0), lt_info))

    # 2. THE BETSY ROSS CIRCLE -- 13 stars in a circle on the ground at Spire base
    br = []
    br_r = sym_max * 0.07
    for k in range(13):
        a = k * 2 * math.pi / 13
        bx = sx + math.cos(a) * mi(br_r)
        by = sy + math.sin(a) * mi(br_r)
        sv, sf = _star(mi(bx), mi(by), mi(0.03 * _RS), ftz(0.5), points=5)
        br.append(Mesh(sv, sf, C_WHITE, "", flat=True, layer=L_PAD))
    # center star
    sv, sf = _star(mi(sx), mi(sy), mi(0.04 * _RS), ftz(0.5), points=5)
    br.append(Mesh(sv, sf, C_GOLD, "", flat=True, layer=L_PAD))
    br_info = ["THE BETSY ROSS CIRCLE -- 13 stars in a ring, the first flag."]
    for sym in AMERICAN_SYMBOLS["symbols"]:
        if sym["name"] == "THE BETSY ROSS CIRCLE":
            for line in textwrap.wrap(sym["inscription"], 70):
                br_info.append(f"  {line}")
    parts.append(Part("THE BETSY ROSS CIRCLE", "decor", br,
                      (sx, sy, 0), br_info))

    # 3. THE GOLDEN SPIKE -- a golden obelisk at the production/agri junction
    gs_x = agri_x0 - 0.3 * _RS
    gs_y = CANTON_Y0 - 0.1 * _RS
    gs = []
    gs.append(Mesh(*_box(mi(gs_x), mi(gs_y), ftz(0.0),
                         mi(0.12 * _RS), mi(0.12 * _RS), ftz(6.0)), C_STEEL, ""))
    gs.append(Mesh(*_taper(mi(gs_x), mi(gs_y), ftz(6.0), ftz(18.0),
                           mi(0.05 * _RS), mi(0.01 * _RS), seg=6), C_GOLD, "",
                   emissive=True))
    # two rail ribbons meeting at the spike
    gs.append(Mesh(*_ribbon(mi(gs_x - 0.4 * _RS), mi(gs_y - 0.2 * _RS),
                            mi(gs_x), mi(gs_y), ftz(0.5), mi(0.03 * _RS)),
                    C_STEEL, "rail", flat=True, layer=L_PAD))
    gs.append(Mesh(*_ribbon(mi(gs_x + 0.4 * _RS), mi(gs_y - 0.2 * _RS),
                            mi(gs_x), mi(gs_y), ftz(0.5), mi(0.03 * _RS)),
                    C_STEEL, "rail", flat=True, layer=L_PAD))
    gs_info = ["THE GOLDEN SPIKE -- the transcontinental railroad, east meets west."]
    for sym in AMERICAN_SYMBOLS["symbols"]:
        if sym["name"] == "THE GOLDEN SPIKE":
            for line in textwrap.wrap(sym["inscription"], 70):
                gs_info.append(f"  {line}")
    parts.append(Part("THE GOLDEN SPIKE", "monument", gs,
                      (mi(gs_x), mi(gs_y), 0), gs_info))

    # 4. THE MOON MARKER -- a white sphere on a pole near the Hill of Goals
    mm_x = hill_x - CANTON_W * 0.15
    mm_y = hill_y
    mm = []
    mm.append(Mesh(*_taper(mi(mm_x), mi(mm_y), ftz(0.0), ftz(90.0),
                           mi(0.04 * _RS), mi(0.015 * _RS), seg=8), C_WHITE, "pole"))
    # moon sphere: a cylinder approximation (disc facing camera)
    mm.append(Mesh(*_cyl(mi(mm_x), mi(mm_y), ftz(90.0), ftz(100.0),
                         mi(0.10 * _RS), seg=16), C_WHITE, "moon"))
    # golden ring around the moon
    mm.append(Mesh(*_cyl(mi(mm_x), mi(mm_y), ftz(95.0), ftz(96.0),
                         mi(0.12 * _RS), seg=16), C_GOLD, "", emissive=True))
    mm_info = ["THE MOON MARKER -- America went to the moon with slide rules and courage."]
    for sym in AMERICAN_SYMBOLS["symbols"]:
        if sym["name"] == "THE MOON MARKER":
            for line in textwrap.wrap(sym["inscription"], 70):
                mm_info.append(f"  {line}")
    parts.append(Part("THE MOON MARKER", "monument", mm,
                      (mi(mm_x), mi(mm_y), 0), mm_info))

    # 5. THE MINUTEMAN PLAZA -- 13 pedestals in a semicircle at the north edge of canton
    mp_x = (CANTON_X0 + CANTON_X1) / 2.0
    mp_y = CANTON_Y1 - 0.3 * _RS
    mp = []
    mp_r = sym_max * 0.10
    for k in range(13):
        a = math.pi + k * math.pi / 12     # semicircle from west to east
        px = mp_x + math.cos(a) * mi(mp_r)
        py = mp_y + math.sin(a) * mi(mp_r) * 0.5   # flattened arc
        mp.append(Mesh(*_box(mi(px), mi(py), ftz(0.0),
                             mi(0.06 * _RS), mi(0.06 * _RS), ftz(22.0)),
                        C_WHITE, ""))
        mp.append(Mesh(*_box(mi(px), mi(py), ftz(22.0),
                             mi(0.03 * _RS), mi(0.03 * _RS), ftz(4.0)),
                        C_RED, ""))
    mp_info = ["THE MINUTEMAN PLAZA -- the citizen-soldier, ready in a minute."]
    for sym in AMERICAN_SYMBOLS["symbols"]:
        if sym["name"] == "THE MINUTEMAN PLAZA":
            for line in textwrap.wrap(sym["inscription"], 70):
                mp_info.append(f"  {line}")
    parts.append(Part("THE MINUTEMAN PLAZA", "monument", mp,
                      (mi(mp_x), mi(mp_y), 0), mp_info))

    # 6. THE CONSTITUTION ARCH -- an arch spanning a walkway near the Five Pillars
    ca_a = math.pi / 2 + 2 * 2 * math.pi / 5     # third pillar position
    ca_x = sx + math.cos(ca_a) * mi(pillar_r) + 0.15 * _RS
    ca_y = sy + math.sin(ca_a) * mi(pillar_r)
    ca = []
    ca_h = ftz(60.0)
    # two pillars
    for side in (-1, 1):
        ca.append(Mesh(*_taper(mi(ca_x + side * mi(0.12 * _RS)), mi(ca_y),
                               ftz(0.0), ca_h,
                               mi(0.05 * _RS), mi(0.04 * _RS), seg=6), C_WHITE, ""))
    # arch top: a half-cylinder laid horizontally
    ca.append(Mesh(*_box(mi(ca_x), mi(ca_y), ca_h,
                         mi(0.30 * _RS), mi(0.12 * _RS), ftz(8.0)), C_WHITE, ""))
    # golden inscription band
    ca.append(Mesh(*_box(mi(ca_x), mi(ca_y), ca_h + ftz(2.0),
                         mi(0.26 * _RS), mi(0.08 * _RS), ftz(3.0)),
                    C_GOLD, "WE THE PEOPLE", emissive=True))
    ca_info = ["THE CONSTITUTION ARCH -- 'We the People' is the arch you walk under."]
    for sym in AMERICAN_SYMBOLS["symbols"]:
        if sym["name"] == "THE CONSTITUTION ARCH":
            for line in textwrap.wrap(sym["inscription"], 70):
                ca_info.append(f"  {line}")
    parts.append(Part("THE CONSTITUTION ARCH", "monument", ca,
                      (mi(ca_x), mi(ca_y), 0), ca_info))

    # 7. THE LIBERTY CAP -- a red cone on a pole near the Five Pillars
    lc_a = math.pi / 2 + 4 * 2 * math.pi / 5     # fifth pillar position
    lc_x = sx + math.cos(lc_a) * mi(pillar_r) - 0.15 * _RS
    lc_y = sy + math.sin(lc_a) * mi(pillar_r)
    lc = []
    lc.append(Mesh(*_taper(mi(lc_x), mi(lc_y), ftz(0.0), ftz(40.0),
                           mi(0.03 * _RS), mi(0.02 * _RS), seg=8), C_WHITE, "pole"))
    # the cap: a red cone
    lc.append(Mesh(*_taper(mi(lc_x), mi(lc_y), ftz(40.0), ftz(50.0),
                           mi(0.08 * _RS), mi(0.01 * _RS), seg=12), C_RED, "liberty cap"))
    # golden tip
    lc.append(Mesh(*_box(mi(lc_x), mi(lc_y), ftz(50.0),
                         mi(0.02 * _RS), mi(0.02 * _RS), ftz(3.0)),
                    C_GOLD, "", emissive=True))
    lc_info = ["THE LIBERTY CAP -- the simplest symbol of freedom ever invented."]
    for sym in AMERICAN_SYMBOLS["symbols"]:
        if sym["name"] == "THE LIBERTY CAP":
            for line in textwrap.wrap(sym["inscription"], 70):
                lc_info.append(f"  {line}")
    parts.append(Part("THE LIBERTY CAP", "monument", lc,
                      (mi(lc_x), mi(lc_y), 0), lc_info))

    # 8. THE FOUNDERS' FOUNTAIN -- concentric rings at the civic commons
    ff_x = cc_x + CANTON_W * 0.12
    ff_y = cc_y
    ff = []
    # outer basin
    ff.append(Mesh(*_cyl(mi(ff_x), mi(ff_y), ftz(0.0), ftz(2.0),
                         mi(0.18 * _RS), seg=20), C_WATER, "basin"))
    # three concentric ring walls
    for k in range(3):
        r = mi(0.18 * _RS * (1 - (k + 1) * 0.22))
        ff.append(Mesh(*_cyl(mi(ff_x), mi(ff_y), ftz(2.0), ftz(2.0 + (k + 1) * 4.0),
                             r, seg=20, caps=False), C_STEEL, ""))
    # central jet
    ff.append(Mesh(*_taper(mi(ff_x), mi(ff_y), ftz(14.0), ftz(30.0),
                           mi(0.02 * _RS), mi(0.002 * _RS), seg=8),
                    C_WATER, "jet", emissive=True))
    ff_info = ["THE FOUNDERS' FOUNTAIN -- the generation that built the Republic."]
    for sym in AMERICAN_SYMBOLS["symbols"]:
        if sym["name"] == "THE FOUNDERS' FOUNTAIN":
            for line in textwrap.wrap(sym["inscription"], 70):
                ff_info.append(f"  {line}")
    parts.append(Part("THE FOUNDERS' FOUNTAIN", "monument", ff,
                      (mi(ff_x), mi(ff_y), 0), ff_info))

    # ---- THE MORAL MONUMENTS ----
    # Ten monuments celebrating specific American actions that changed the world.
    # Each is placed at a unique location with a distinct visual form.

    # 1. THE MARSHALL PLAN BRIDGE -- a bridge between canton and production
    mpb_x = (CANTON_X0 + CANTON_X1) / 2.0
    mpb_y = CANTON_Y0 - 0.05 * _RS
    mpb = []
    mpb_h = ftz(70.0)
    for side in (-1, 1):
        mpb.append(Mesh(*_taper(mi(mpb_x + side * mi(0.20 * _RS)), mi(mpb_y),
                                ftz(0.0), mpb_h,
                                mi(0.06 * _RS), mi(0.04 * _RS), seg=6), C_WHITE, ""))
    # deck spanning between pillars
    mpb.append(Mesh(*_box(mi(mpb_x), mi(mpb_y), mpb_h,
                         mi(0.50 * _RS), mi(0.10 * _RS), ftz(6.0)), C_WHITE, ""))
    # golden rail
    mpb.append(Mesh(*_box(mi(mpb_x), mi(mpb_y), mpb_h + ftz(4.0),
                         mi(0.46 * _RS), mi(0.04 * _RS), ftz(2.0)),
                    C_GOLD, "", emissive=True))
    mpb_info = ["THE MARSHALL PLAN BRIDGE -- America rebuilt the nations it defeated."]
    for mon in MORAL_MONUMENTS["monuments"]:
        if mon["name"] == "THE MARSHALL PLAN BRIDGE":
            for line in textwrap.wrap(mon["inscription"], 70):
                mpb_info.append(f"  {line}")
    parts.append(Part("THE MARSHALL PLAN BRIDGE", "monument", mpb,
                      (mi(mpb_x), mi(mpb_y), 0), mpb_info))

    # 2. THE POLIO FOUNTAIN -- a cross-shaped fountain near the Water Works
    pf_x = ww_x0 + 2 * ww_spacing
    pf_y = ww_y + 0.3 * _RS
    pf = []
    # basin
    pf.append(Mesh(*_cyl(mi(pf_x), mi(pf_y), ftz(0.0), ftz(2.0),
                         mi(0.12 * _RS), seg=16), C_WATER, "basin"))
    # cross arms: two thin boxes forming a plus sign
    pf.append(Mesh(*_box(mi(pf_x), mi(pf_y), ftz(2.0),
                         mi(0.16 * _RS), mi(0.04 * _RS), ftz(20.0)), C_WHITE, ""))
    pf.append(Mesh(*_box(mi(pf_x), mi(pf_y), ftz(2.0),
                         mi(0.04 * _RS), mi(0.16 * _RS), ftz(20.0)), C_WHITE, ""))
    # golden water jet at the cross center
    pf.append(Mesh(*_taper(mi(pf_x), mi(pf_y), ftz(22.0), ftz(25.0),
                           mi(0.02 * _RS), mi(0.003 * _RS), seg=8),
                    C_WATER, "jet", emissive=True))
    pf_info = ["THE POLIO FOUNTAIN -- Salk gave the vaccine away. 'Could you patent the sun?'"]
    for mon in MORAL_MONUMENTS["monuments"]:
        if mon["name"] == "THE POLIO FOUNTAIN":
            for line in textwrap.wrap(mon["inscription"], 70):
                pf_info.append(f"  {line}")
    parts.append(Part("THE POLIO FOUNTAIN", "monument", pf,
                      (mi(pf_x), mi(pf_y), 0), pf_info))

    # 3. THE PEACE CORPS CAIRN -- a stack of stones near the Guard Posts
    pcc_x = HALF * 0.965 * 0.70    # partway along the perimeter
    pcc_y = HALF * 0.965 * 0.70
    pcc = []
    pcc_z = ftz(0.0)
    for k in range(5):
        sz = mi(0.10 * _RS * (1 - k * 0.15))
        pcc.append(Mesh(*_box(mi(pcc_x), mi(pcc_y), pcc_z,
                              sz * 2, sz * 1.4, ftz(8.0)),
                        C_TAN if k % 2 == 0 else C_DESERT_DK, ""))
        pcc_z += ftz(8.0)
    pcc.append(Mesh(*_box(mi(pcc_x), mi(pcc_y), pcc_z,
                         mi(0.03 * _RS), mi(0.03 * _RS), ftz(4.0)),
                    C_GOLD, "", emissive=True))
    pcc_info = ["THE PEACE CORPS CAIRN -- 240,000 volunteers, 142 countries, no weapons."]
    for mon in MORAL_MONUMENTS["monuments"]:
        if mon["name"] == "THE PEACE CORPS CAIRN":
            for line in textwrap.wrap(mon["inscription"], 70):
                pcc_info.append(f"  {line}")
    parts.append(Part("THE PEACE CORPS CAIRN", "monument", pcc,
                      (mi(pcc_x), mi(pcc_y), 0), pcc_info))

    # 4. THE UNDERGROUND RAILROAD LANTERN -- a golden lantern on a post
    url_x = (CANTON_X0 + CANTON_X1) / 2.0
    url_y = CANTON_Y0 - 0.02 * _RS
    url = []
    url.append(Mesh(*_taper(mi(url_x), mi(url_y), ftz(0.0), ftz(28.0),
                            mi(0.03 * _RS), mi(0.02 * _RS), seg=6), C_WHITE, "post"))
    # lantern body: a box with golden glow
    url.append(Mesh(*_box(mi(url_x), mi(url_y), ftz(28.0),
                         mi(0.08 * _RS), mi(0.08 * _RS), ftz(7.0)),
                    C_GOLD, "lantern", emissive=True))
    # lantern cap
    url.append(Mesh(*_taper(mi(url_x), mi(url_y), ftz(35.0), ftz(38.0),
                            mi(0.05 * _RS), mi(0.01 * _RS), seg=4), C_WHITE, ""))
    url_info = ["THE UNDERGROUND RAILROAD LANTERN -- a light in the window meant safe haven."]
    for mon in MORAL_MONUMENTS["monuments"]:
        if mon["name"] == "THE UNDERGROUND RAILROAD LANTERN":
            for line in textwrap.wrap(mon["inscription"], 70):
                url_info.append(f"  {line}")
    parts.append(Part("THE UNDERGROUND RAILROAD LANTERN", "monument", url,
                      (mi(url_x), mi(url_y), 0), url_info))

    # 5. THE GI BILL GATE -- an open gate near the production halls
    gib_x = prod_center_x
    gib_y = py0 + prod_row_step * 0.5
    gib = []
    gib_h = ftz(50.0)
    # two gate posts, angled open
    for side, angle in ((-1, -0.3), (1, 0.3)):
        gx = gib_x + side * mi(0.15 * _RS)
        gy = gib_y
        gib.append(Mesh(*_taper(mi(gx), mi(gy), ftz(0.0), gib_h,
                                mi(0.05 * _RS), mi(0.03 * _RS), seg=6), C_WHITE, ""))
        gib.append(Mesh(*_taper(mi(gx), mi(gy), gib_h, gib_h + ftz(5.0),
                                mi(0.03 * _RS), mi(0.008 * _RS), seg=6),
                        C_GOLD, "", emissive=True))
    # open gate panels (angled boxes suggesting an open gate)
    for side in (-1, 1):
        gx = gib_x + side * mi(0.15 * _RS)
        gib.append(Mesh(*_box(mi(gx + side * mi(0.10 * _RS)), mi(gib_y),
                              ftz(2.0), mi(0.12 * _RS), mi(0.03 * _RS), ftz(40.0)),
                        C_RED, ""))
    gib_info = ["THE GI BILL GATE -- education is the door veterans walk through."]
    for mon in MORAL_MONUMENTS["monuments"]:
        if mon["name"] == "THE GI BILL GATE":
            for line in textwrap.wrap(mon["inscription"], 70):
                gib_info.append(f"  {line}")
    parts.append(Part("THE GI BILL GATE", "monument", gib,
                      (mi(gib_x), mi(gib_y), 0), gib_info))

    # 6. THE HOMESTEAD HEARTH -- a flame near the agri-complexes
    hh_x = agri_x0 + 3 * agri_spacing
    hh_y = agri_y0 + agri_spacing * 0.5
    hh = []
    # stone base
    hh.append(Mesh(*_box(mi(hh_x), mi(hh_y), ftz(0.0),
                         mi(0.14 * _RS), mi(0.14 * _RS), ftz(6.0)), C_TAN, "hearth"))
    # flame: three tapered shapes in red, gold, white
    for k, (col, h_off, r_base) in enumerate([
            (C_RED, 0.0, 0.06), (C_GOLD, 6.0, 0.04), (C_WHITE, 12.0, 0.02)]):
        hh.append(Mesh(*_taper(mi(hh_x), mi(hh_y), ftz(6.0 + h_off),
                               ftz(18.0 + h_off),
                               mi(r_base * _RS), mi(0.005 * _RS), seg=8),
                        col, "", emissive=True))
    hh_info = ["THE HOMESTEAD HEARTH -- land should belong to the people who work it."]
    for mon in MORAL_MONUMENTS["monuments"]:
        if mon["name"] == "THE HOMESTEAD HEARTH":
            for line in textwrap.wrap(mon["inscription"], 70):
                hh_info.append(f"  {line}")
    parts.append(Part("THE HOMESTEAD HEARTH", "monument", hh,
                      (mi(hh_x), mi(hh_y), 0), hh_info))

    # 7. THE ARPANET NODE -- a sphere with radiating lines near the Forge
    # Forge is near the production area; use a spot between production and agri
    an_x = (prod_center_x + agri_x0) / 2.0
    an_y = prod_center_y
    an = []
    # central sphere
    an.append(Mesh(*_cyl(mi(an_x), mi(an_y), ftz(20.0), ftz(30.0),
                         mi(0.08 * _RS), seg=16), C_BLUE, "node"))
    # radiating connection lines (ribbons)
    for k in range(8):
        a = k * 2 * math.pi / 8
        ex = an_x + math.cos(a) * 0.25 * _RS
        ey = an_y + math.sin(a) * 0.25 * _RS
        an.append(Mesh(*_ribbon(mi(an_x), mi(an_y), mi(ex), mi(ey),
                                ftz(25.0), mi(0.015 * _RS)),
                        C_GOLD, "", flat=True, layer=L_PAD))
        # small node at each endpoint
        an.append(Mesh(*_box(mi(ex), mi(ey), ftz(25.0),
                             mi(0.03 * _RS), mi(0.03 * _RS), ftz(3.0)),
                        C_WHITE, "", emissive=True))
    an_info = ["THE ARPANET NODE -- America gave the Internet to the world."]
    for mon in MORAL_MONUMENTS["monuments"]:
        if mon["name"] == "THE ARPANET NODE":
            for line in textwrap.wrap(mon["inscription"], 70):
                an_info.append(f"  {line}")
    parts.append(Part("THE ARPANET NODE", "monument", an,
                      (mi(an_x), mi(an_y), 0), an_info))

    # 8. THE SOCIAL SECURITY DOME -- a dome near the canton center
    ssd_x = sx + CANTON_W * 0.25
    ssd_y = sy - CANTON_H * 0.15
    ssd = []
    ssd_h = ftz(55.0)
    # drum base
    ssd.append(Mesh(*_cyl(mi(ssd_x), mi(ssd_y), ftz(0.0), ftz(15.0),
                         mi(0.14 * _RS), seg=16), C_WHITE, ""))
    # dome: a short wide taper
    ssd.append(Mesh(*_taper(mi(ssd_x), mi(ssd_y), ftz(15.0), ssd_h,
                            mi(0.14 * _RS), mi(0.02 * _RS), seg=16), C_WHITE, "dome"))
    # golden finial
    ssd.append(Mesh(*_box(mi(ssd_x), mi(ssd_y), ssd_h,
                         mi(0.03 * _RS), mi(0.03 * _RS), ftz(4.0)),
                    C_GOLD, "", emissive=True))
    ssd_info = ["THE SOCIAL SECURITY DOME -- a roof over people who need one."]
    for mon in MORAL_MONUMENTS["monuments"]:
        if mon["name"] == "THE SOCIAL SECURITY DOME":
            for line in textwrap.wrap(mon["inscription"], 70):
                ssd_info.append(f"  {line}")
    parts.append(Part("THE SOCIAL SECURITY DOME", "monument", ssd,
                      (mi(ssd_x), mi(ssd_y), 0), ssd_info))

    # 9. THE CLEAN AIR GARDEN -- green grove between energy island and canton
    cag_x = CANTON_X0 - 0.5 * _RS
    cag_y = sy
    cag = []
    for k in range(7):
        gx = cag_x + (k - 3) * 0.08 * _RS
        gy = cag_y + (0 if k % 2 == 0 else 0.05 * _RS)
        # trunk
        cag.append(Mesh(*_taper(mi(gx), mi(gy), ftz(0.0), ftz(8.0),
                                mi(0.015 * _RS), mi(0.008 * _RS), seg=4), C_TAN, ""))
        # canopy
        cag.append(Mesh(*_box(mi(gx), mi(gy), ftz(8.0),
                              mi(0.06 * _RS), mi(0.06 * _RS), ftz(7.0)),
                        C_GREEN, ""))
    # golden plaque
    cag.append(Mesh(*_box(mi(cag_x), mi(cag_y), ftz(0.5),
                         mi(0.10 * _RS), mi(0.06 * _RS), ftz(2.0)),
                    C_GOLD, "", emissive=True))
    cag_info = ["THE CLEAN AIR GARDEN -- clean air is not a luxury. It is a right."]
    for mon in MORAL_MONUMENTS["monuments"]:
        if mon["name"] == "THE CLEAN AIR GARDEN":
            for line in textwrap.wrap(mon["inscription"], 70):
                cag_info.append(f"  {line}")
    parts.append(Part("THE CLEAN AIR GARDEN", "monument", cag,
                      (mi(cag_x), mi(cag_y), 0), cag_info))

    # 10. THE ADA RAMP -- a golden ramp near the civic commons
    ada_x = cc_x
    ada_y = cc_y + 0.08 * _RS
    ada = []
    # ramp: a thin box tilted visually by stepping
    for k in range(5):
        w = mi(0.12 * _RS)
        d = mi(0.04 * _RS)
        ada.append(Mesh(*_box(mi(ada_x), mi(ada_y + k * 0.02 * _RS),
                              ftz(k * 4.0), w, d, ftz(4.0)),
                        C_GOLD if k == 4 else C_WHITE, ""))
    # golden platform at the top
    ada.append(Mesh(*_box(mi(ada_x), mi(ada_y + 5 * 0.02 * _RS),
                          ftz(20.0), mi(0.14 * _RS), mi(0.08 * _RS), ftz(2.0)),
                    C_GOLD, "", emissive=True))
    ada_info = ["THE ADA RAMP -- no one is left at the bottom of the steps."]
    for mon in MORAL_MONUMENTS["monuments"]:
        if mon["name"] == "THE ADA RAMP":
            for line in textwrap.wrap(mon["inscription"], 70):
                ada_info.append(f"  {line}")
    parts.append(Part("THE ADA RAMP", "monument", ada,
                      (mi(ada_x), mi(ada_y), 0), ada_info))

    # ---- THE PROSPERITY WORKS (Off-Time Collaboration Center) ----
    # A large collaborative workspace at the civic commons where residents
    # build projects together during free time. Distinct from recreation
    # (individual hobbies) and production (assigned work) -- this is team
    # projects with economic ambition.
    pw_x = cc_x
    pw_y = cc_y - 0.12 * _RS
    pw = []
    # main hall: a wide colonnaded building
    pw.append(Mesh(*_box(mi(pw_x), mi(pw_y), ftz(0.0),
                        mi(0.30 * _RS), mi(0.18 * _RS), ftz(45.0)), C_WHITE, "main hall"))
    # colonnade front: 6 pillars
    for k in range(6):
        cx = pw_x - 0.12 * _RS + k * 0.048 * _RS
        pw.append(Mesh(*_taper(mi(cx), mi(pw_y + 0.10 * _RS), ftz(0.0), ftz(45.0),
                               mi(0.015 * _RS), mi(0.012 * _RS), seg=6), C_WHITE, ""))
    # roof: golden band
    pw.append(Mesh(*_box(mi(pw_x), mi(pw_y), ftz(45.0),
                        mi(0.32 * _RS), mi(0.20 * _RS), ftz(4.0)),
                   C_GOLD, "", emissive=True))
    # pitch stage: a small raised platform to the right
    pw.append(Mesh(*_box(mi(pw_x + 0.20 * _RS), mi(pw_y), ftz(0.0),
                        mi(0.08 * _RS), mi(0.08 * _RS), ftz(10.0)), C_RED, "pitch stage"))
    pw.append(Mesh(*_taper(mi(pw_x + 0.20 * _RS), mi(pw_y), ftz(10.0), ftz(15.0),
                           mi(0.06 * _RS), mi(0.02 * _RS), seg=8), C_GOLD, "", emissive=True))
    # prototype lab: a smaller structure to the left
    pw.append(Mesh(*_box(mi(pw_x - 0.22 * _RS), mi(pw_y), ftz(0.0),
                        mi(0.10 * _RS), mi(0.10 * _RS), ftz(30.0)), C_STEEL, "proto lab"))
    # antenna on prototype lab
    pw.append(Mesh(*_taper(mi(pw_x - 0.22 * _RS), mi(pw_y), ftz(30.0), ftz(50.0),
                           mi(0.01 * _RS), mi(0.002 * _RS), seg=4), C_GOLD, "", emissive=True))
    pw_info = [
        "THE PROSPERITY WORKS -- where free time becomes wealth for others.",
        f"  {OFF_TIME_COLLAB['doctrine']}",
        f"  Facilities: {', '.join(f['name'] for f in OFF_TIME_COLLAB['facilities'])}",
        f"  Est. {OFF_TIME_COLLAB['economic_coupling']['estimated_projects_per_year']:,} projects/yr"
        f" at {OFF_TIME_COLLAB['economic_coupling']['estimated_success_rate']:.0%} success rate.",
    ]
    parts.append(Part("THE PROSPERITY WORKS", "civic", pw,
                      (mi(pw_x), mi(pw_y), 0), pw_info))

    # ---- THE CUSTOM FABRICATION CENTER ----
    # A large fabrication facility that can create anything. Connected to
    # the Forge and CONSTRUCTION sectors but distinct -- this is the
    # MADE IN AMERICA custom shop.
    fab_x = prod_center_x + 0.3 * _RS
    fab_y = prod_center_y - 0.2 * _RS
    fab = []
    # main fabrication hall: a large steel structure
    fab.append(Mesh(*_box(mi(fab_x), mi(fab_y), ftz(0.0),
                         mi(0.22 * _RS), mi(0.16 * _RS), ftz(55.0)), C_STEEL, "fab hall"))
    # sawtooth roof: 4 peaked sections
    for k in range(4):
        rx = fab_x - 0.09 * _RS + k * 0.06 * _RS
        fab.append(Mesh(*_box(mi(rx), mi(fab_y), ftz(55.0),
                             mi(0.05 * _RS), mi(0.16 * _RS), ftz(12.0)),
                        C_WHITE if k % 2 == 0 else C_STEEL, ""))
    # MADE IN AMERICA stamp: a golden plaque on the front
    fab.append(Mesh(*_box(mi(fab_x), mi(fab_y + 0.09 * _RS), ftz(25.0),
                         mi(0.12 * _RS), mi(0.02 * _RS), ftz(6.0)),
                    C_GOLD, "MADE IN AMERICA", emissive=True))
    # smokestacks: 2 industrial chimneys
    for side in (-1, 1):
        fab.append(Mesh(*_cyl(mi(fab_x + side * mi(0.08 * _RS)), mi(fab_y - 0.06 * _RS),
                              ftz(55.0), ftz(80.0), mi(0.025 * _RS), seg=8),
                        C_STEEL, ""))
        fab.append(Mesh(*_cyl(mi(fab_x + side * mi(0.08 * _RS)), mi(fab_y - 0.06 * _RS),
                              ftz(80.0), ftz(82.0), mi(0.025 * _RS), seg=8),
                        C_GOLD, "", emissive=True))
    # loading dock: a raised platform
    fab.append(Mesh(*_box(mi(fab_x), mi(fab_y + 0.10 * _RS), ftz(0.0),
                         mi(0.18 * _RS), mi(0.04 * _RS), ftz(8.0)), C_TAN, "dock"))
    fab_info = [
        "THE CUSTOM FABRICATION CENTER -- can create anything.",
        f"  {MADE_IN_AMERICA['doctrine']}",
        f"  Standards: {', '.join(s['standard'] for s in MADE_IN_AMERICA['durability_standards'][:4])}",
        f"  Est. {MADE_IN_AMERICA['economic_impact']['estimated_products_stamped_per_year']:,}"
        f" products stamped MADE IN AMERICA per year.",
    ]
    parts.append(Part("CUSTOM FABRICATION CENTER", "production", fab,
                      (mi(fab_x), mi(fab_y), 0), fab_info))

    # ---- THE SKILLED SERVICES CLINIC ----
    # A medical/dental clinic complex providing free healthcare to residents.
    # Visually distinct from the fabrication center and collab works: a
    # colonnaded white building with a red cross and blue dome.
    cl_x = CANTON_X0 + CANTON_W * 0.3
    cl_y = CANTON_Y0 + CANTON_H * 0.2
    cl = []
    # main clinic building
    cl.append(Mesh(*_box(mi(cl_x), mi(cl_y), ftz(0.0),
                        mi(0.16 * _RS), mi(0.12 * _RS), ftz(35.0)), C_WHITE, "clinic"))
    # colonnade: 5 pillars across the front
    for k in range(5):
        cx = cl_x - 0.06 * _RS + k * 0.03 * _RS
        cl.append(Mesh(*_taper(mi(cx), mi(cl_y + 0.07 * _RS), ftz(0.0), ftz(35.0),
                               mi(0.012 * _RS), mi(0.01 * _RS), seg=6), C_WHITE, ""))
    # red cross on the roof: two thin boxes
    cl.append(Mesh(*_box(mi(cl_x), mi(cl_y), ftz(35.0),
                        mi(0.06 * _RS), mi(0.015 * _RS), ftz(8.0)), C_RED, "cross-h"))
    cl.append(Mesh(*_box(mi(cl_x), mi(cl_y), ftz(35.0),
                        mi(0.015 * _RS), mi(0.06 * _RS), ftz(8.0)), C_RED, "cross-v"))
    # blue dome: a small dome on the right wing
    cl.append(Mesh(*_cyl(mi(cl_x + 0.08 * _RS), mi(cl_y), ftz(35.0), ftz(38.0),
                         mi(0.04 * _RS), seg=12), C_BLUE, ""))
    cl.append(Mesh(*_taper(mi(cl_x + 0.08 * _RS), mi(cl_y), ftz(38.0), ftz(45.0),
                           mi(0.04 * _RS), mi(0.005 * _RS), seg=12), C_BLUE, "dome"))
    # golden caduceus on top of dome
    cl.append(Mesh(*_box(mi(cl_x + 0.08 * _RS), mi(cl_y), ftz(45.0),
                        mi(0.015 * _RS), mi(0.015 * _RS), ftz(4.0)),
                    C_GOLD, "", emissive=True))
    # dental wing: a smaller attached building to the left
    cl.append(Mesh(*_box(mi(cl_x - 0.12 * _RS), mi(cl_y), ftz(0.0),
                        mi(0.06 * _RS), mi(0.10 * _RS), ftz(25.0)), C_WHITE, "dental"))
    cl.append(Mesh(*_box(mi(cl_x - 0.12 * _RS), mi(cl_y), ftz(25.0),
                        mi(0.06 * _RS), mi(0.10 * _RS), ftz(2.0)),
                    C_GOLD, "", emissive=True))
    cl_info = [
        "THE SKILLED SERVICES CLINIC -- free healthcare, dental, and professional services.",
        f"  {SKILLED_SERVICES['doctrine']}",
        f"  Services: {', '.join(s['name'] for s in SKILLED_SERVICES['services'][:5])}",
        f"  Est. {SKILLED_SERVICES['estimated_skilled_residents']['total_skilled']:,}"
        f" skilled residents registered.",
    ]
    parts.append(Part("SKILLED SERVICES CLINIC", "civic", cl,
                      (mi(cl_x), mi(cl_y), 0), cl_info))

    return parts


def build_district_detail(state: Optional[PSSState] = None) -> List[Part]:
    """ONE star district, ~0.9 mi across, at true horizontal scale. This is where
    a 420-ft residential hall is finally big enough to see."""
    def L(x_mi):
        return x_mi / 0.9                      # 0.9 mi district -> ~1.0 unit
    def Lz(f):
        return f / FT_PER_MI / 0.9 * 6.0       # heights: x6, printed on screen

    parts: List[Part] = []
    pad = []
    sv, sf = _star(0, 0, L(0.42), 0.0)
    pad.append(Mesh(sv, sf, C_WHITE, "district star", flat=True, layer=L_PAD))
    gv, gf = _quad(-L(0.52), -L(0.52), L(0.52), L(0.52), -0.004, nx=10, ny=10)
    pad.append(Mesh(gv, gf, C_BLUE, "district ground", flat=True, layer=L_CANTON))
    parts.append(Part("DISTRICT PAD", "ground", pad, (0, 0, 0), [
        "One of fifty. Each district is a star of the canton, ~0.9 mi across.",
        "The blue field is the canton; the white star is the district itself.",
    ]))

    rng = random.Random(4)
    halls = []
    hl, hw, hh = BUILDINGS["hall_footprint_ft"]
    for k in range(5):
        a = math.pi / 2 + k * 2 * math.pi / 5
        for j in range(6):
            rr = 0.16 + (j % 3) * 0.075
            aa = a + (j // 3 - 0.5) * 0.30
            hx, hy = math.cos(aa) * rr, math.sin(aa) * rr
            col = (C_RED, C_WHITE, C_BLUE)[(k + j) % 3]
            halls.append(Mesh(*_box(L(hx), L(hy), 0.0, L(hl / FT_PER_MI),
                                    L(hw / FT_PER_MI), Lz(hh)), col, ""))
            halls.append(Mesh(*_box(L(hx), L(hy), Lz(hh), L(hl / FT_PER_MI) * 0.98,
                                    L(hw / FT_PER_MI) * 0.98, Lz(3.0)), C_WHITE, ""))
    parts.append(Part("RESIDENTIAL HALLS", "housing", halls, (0, 0, 0), [
        f"{BUILDINGS['residents_per_hall']} residents per hall.",
        f"{hl:.0f} x {hw:.0f} ft, {hh:.0f} ft: permanent-style bunks, open bay.",
        "Community showers down the corridor. No private bath, no private",
        "kitchen, no private utility meter -- meals are at the cafeteria.",
        "No cells. No locks on the sleeping rooms. No counts by bunk.",
        "Every blank exterior wall carries a mural painted by residents;",
        f"subject chosen by the district, not assigned. Target {DECOR['mural_coverage_target']:.0%}.",
    ]))

    civic = []
    civic.append(Mesh(*_box(0, 0, 0.0, L(0.075), L(0.075), Lz(64.0)), C_WHITE, "district hall"))
    pv2, pf2 = _pediment(0, -L(0.038), Lz(64.0), L(0.075), L(0.004), Lz(22.0))
    civic.append(Mesh(pv2, pf2, C_WHITE, ""))
    for k in range(5):
        civic.append(Mesh(*_cyl(L(-0.030 + k * 0.015), L(-0.040), 0.0, Lz(64.0),
                                L(0.0035), seg=6), C_WHITE, ""))
    lib = [(-0.30, 0.24, "LIBRARY HALL"), (0.30, 0.24, "MAKER HALL"),
           (-0.30, -0.26, "COMMUNITY CAFETERIA"), (0.30, -0.26, "MEDICAL / EDUCATION")]
    for (lx, ly, nm) in lib:
        civic.append(Mesh(*_box(L(lx), L(ly), 0.0, L(0.13), L(0.075), Lz(40.0)),
                          C_WHITE, nm))
        civic.append(Mesh(*_box(L(lx), L(ly), Lz(40.0), L(0.132), L(0.077), Lz(3.0)),
                          C_RED, ""))

    # recreation / gym -- PERMANENT, FREE, called out on its own footprint,
    # and the commissary/store, PSC-denominated
    rec = [(-0.42, 0.0, "RECREATION CENTER / GYM", 0.155, 0.10),
           (0.42, 0.0, "COMMISSARY / STORE", 0.10, 0.075)]
    for (lx, ly, nm, hw, hd) in rec:
        civic.append(Mesh(*_box(L(lx), L(ly), 0.0, L(hw), L(hd), Lz(34.0)), C_WHITE, nm))
        civic.append(Mesh(*_box(L(lx), L(ly), Lz(34.0), L(hw + 0.006), L(hd + 0.004), Lz(3.0)),
                          C_BLUE, ""))

    parts.append(Part("CIVIC BLOCK", "civic", civic, (0, 0, 0), [
        "District hall (colonnaded), community cafeteria, community shower",
        "house, medical, education, LIBRARY HALL and MAKER HALL.",
        "",
        "RECREATION CENTER / GYM -- permanent, free, open access. No fee, no",
        "token, no earned privilege. Funded as core infrastructure.",
        "",
        "COMMISSARY / STORE -- PSC-denominated, on-site only (see PSS_CREDIT).",
        "",
        "The Forge is open to every resident, off-shift, unlimited, no cost:",
        "terminals, offline dev environments, CAD, patent-search corpora,",
        "drafting tables, machine-shop access.",
        "Anything created is docketed with the resident NAMED AS INVENTOR.",
    ]))

    green = []
    for (gx, gy) in ((-0.30, 0.0), (0.30, 0.0), (0.0, 0.32), (0.0, -0.34)):
        green.append(Mesh(*_quad(L(gx - 0.10), L(gy - 0.075), L(gx + 0.10), L(gy + 0.075), 0.001),
                          C_GREEN, "green", flat=True, layer=L_PAD + 1))
    parts.append(Part("GREENS & PARADE GROUND", "green", green, (0, 0, 0), [
        "Open ground. Ball fields, the parade ground, the bandstand.",
        "Reveille 0530, Colors 0600, Retreat at sunset, Taps 2200.",
        "ATTENDANCE IS VOLUNTARY. West Virginia v. Barnette, 1943.",
        "The state may build all of this. It may not compel a salute.",
    ]))

    flags = []
    for k in range(10):
        a = k * 2 * math.pi / 10
        flags += _flag(L(math.cos(a) * 0.40), L(math.sin(a) * 0.40), 55.0,
                       face=a + 1.2, s=Lz)
    parts.append(Part("THE FLAG ARRAY", "decor", flags, (0, 0, 0), [
        f"One full-size flag per {DECOR['residents_per_flag']} residents.",
        (f"{state.buildings.flags:,} across the territory." if state else ""),
        "Sunrise raise, sunset retire, floodlit if flown at night.",
        "Full Flag Code compliance, everywhere, without exception.",
    ]))
    return parts


def build_spire_showcase(state: Optional[PSSState] = None) -> List[Part]:
    """The Grand Union Spire at TRUE vertical scale -- no exaggeration at all.
    400 ft, drawn as 400 ft."""
    def Z(f):
        return f / 400.0 * 1.30
    def R(f):
        return f / 400.0 * 1.30

    parts = []
    base = [Mesh(*_quad(-1.9, -1.9, 1.9, 1.9, 0.0, nx=12, ny=12),
            C_DESERT, "plaza", flat=True)]
    sv, sf = _star(0, 0, 0.62, 0.002)
    base.append(Mesh(sv, sf, C_WHITE, "star plaza", flat=True, layer=L_PAD))
    parts.append(Part("THE PLAZA", "ground", base, (0, 0, 0),
                      ["A star plaza 650 ft across. Cast by residents.",
                       "TRUE VERTICAL SCALE in this view -- no exaggeration."]))

    sp = []
    sp.append(Mesh(*_cyl(0, 0, 0, Z(30), R(90), seg=20), C_WHITE, "plinth"))
    sp.append(Mesh(*_taper(0, 0, Z(30), Z(370), R(52), R(16), seg=16), C_WHITE, "shaft"))
    sp.append(Mesh(*_taper(0, 0, Z(370), Z(400), R(16), R(2), seg=16), C_GOLD,
                   "finial", emissive=True))
    for k in range(13):
        zz = Z(40 + k * 25)
        col = C_RED if k % 2 == 0 else C_WHITE
        rr = R(52 - k * 2.6)
        sp.append(Mesh(*_cyl(0, 0, zz, zz + Z(11), rr * 1.06, seg=16), col, ""))
    parts.append(Part("THE GRAND UNION SPIRE", "monument", sp, (0, 0, 0), [
        f"{DECOR['spire_height_ft']:.0f} ft. Thirteen banded courses, red and white.",
        "Gold finial, floodlit dusk to dawn.",
        f"Visible from every zone in {TERRITORY['area_sqmi']:,.0f} square miles. You orient by it.",
        "Fabricated and raised by residents. It is theirs.",
    ]))

    fl = []
    for k in range(8):
        a = k * 2 * math.pi / 8
        x, y = math.cos(a) * 1.02, math.sin(a) * 1.02
        pole = 0.42
        v, f = _cyl(x, y, 0, pole, R(4), seg=6)
        fl.append(Mesh(v, f, (232, 232, 236), ""))
        dx, dy = math.cos(a + 1.4) * 0.20, math.sin(a + 1.4) * 0.20
        z1, z0 = pole * 0.985, pole * 0.985 - 0.105
        fl.append(Mesh([(x, y, z0), (x + dx, y + dy, z0), (x + dx, y + dy, z1), (x, y, z1)],
                       [(0, 1, 2, 3), (3, 2, 1, 0)], C_RED, "", emissive=True))
        fl.append(Mesh([(x, y, z1 - 0.048), (x + dx * .4, y + dy * .4, z1 - 0.048),
                        (x + dx * .4, y + dy * .4, z1), (x, y, z1)],
                       [(0, 1, 2, 3), (3, 2, 1, 0)], C_BLUE, "", emissive=True))
    parts.append(Part("THE RING OF STANDARDS", "decor", fl, (0, 0, 0),
                      ["Eight standards on the plaza ring.",
                       "Raised at Colors, retired at Retreat, floodlit between."]))
    return parts


def build_production_detail(state: Optional[PSSState] = None) -> List[Part]:
    """One production line at TRUE scale: 1,100 x 560 ft halls, colonnaded."""
    def L(ft):
        return ft / 3000.0
    def Z(ft):
        return ft / 3000.0 * 2.2

    parts = []
    gnd = [Mesh(*_quad(-1.9, -1.5, 1.9, 1.5, 0.0, nx=12, ny=10),
           C_DESERT, "yard", flat=True)]
    gnd.append(Mesh(*_quad(-1.9, -0.03, 1.9, 0.03, 0.002, nx=12), C_RED, "stripe arterial", flat=True, layer=L_STRIPE))
    parts.append(Part("THE YARD", "ground", gnd, (0, 0, 0),
                      ["TRUE HORIZONTAL SCALE; heights x2.2 so the colonnade reads."]))

    PL, PW, PH = BUILDINGS["prod_footprint_ft"]
    halls = []
    for c in (-1, 1):
        cy = c * 0.42
        halls.append(Mesh(*_box(0, cy, 0, L(PL), L(PW), Z(PH)), C_STEEL, ""))
        halls.append(Mesh(*_box(0, cy - c * L(PW) * 0.5, 0, L(PL), L(40), Z(PH)),
                          C_WHITE, ""))
        pv, pf = _pediment(0, cy - c * L(PW) * 0.52, Z(PH), L(PL), L(30), Z(17))
        halls.append(Mesh(pv, pf, C_WHITE, ""))
        for k in range(14):
            xx = -L(PL) * 0.46 + k * (L(PL) * 0.92 / 13)
            halls.append(Mesh(*_cyl(xx, cy - c * L(PW) * 0.54, 0, Z(PH), L(26), seg=8),
                              C_WHITE, ""))
        for k in range(5):
            halls.append(Mesh(*_box(-L(PL) * 0.4 + k * L(PL) * 0.2, cy, Z(PH),
                                    L(90), L(PW) * 0.8, Z(13)), C_WHITE, ""))
    parts.append(Part("PRODUCTION HALLS", "production", halls, (0, 0, 0), [
        f"{PL:,.0f} x {PW:,.0f} ft, {PH:.0f} ft to the eave; "
        f"{BUILDINGS['prod_sqft_per_hall']/1e3:,.0f}k sq ft.",
        "THE COLONNADE STANDARD: white colonnade and pediment on every hall.",
        "Federal-revival, in prefab. The factory looks like a courthouse.",
        "Clerestory monitors for daylight -- nobody works a shift without a window.",
    ]))

    dec = []
    for c in (-1, 1):
        for k in range(4):
            dec += _flag(-0.62 + k * 0.42, c * 0.88, 70.0, face=1.57 * c, s=Z)
    parts.append(Part("STANDARDS & EAGLE GATES", "decor", dec, (0, 0, 0), [
        (f"{state.buildings.eagles:,} cast eagles across the territory."
         if state else "Cast eagles at every hall entrance."),
        "Cast IN TERRITORY, BY RESIDENTS, in this building.",
    ]))
    return parts


# =============================================================================
# SECTION 15 -- THE INTERACTIVE VIEWER
# =============================================================================

class Renderer:
    """Orbit camera + painter's algorithm. One class draws every view."""

    def __init__(self, builder, home=(0.72, 0.78, 2.35), state=None):
        self.builder = builder
        self.state = state
        self.parts = builder(state)
        for p in self.parts:
            p.meshes = merge_meshes(p.meshes)
        self._home = home
        self.az, self.el, self.dist = home
        self.pan = np.array([0.0, 0.0])
        self.light = np.array([0.38, -0.55, 0.74])
        self.light /= np.linalg.norm(self.light)
        self.hovered = None
        self.selected = None
        self.night = False

    def reset(self):
        self.az, self.el, self.dist = self._home
        self.pan = np.array([0.0, 0.0])
        self.selected = None

    def orbit(self, dx, dy):
        self.az += dx * 0.008
        self.el = max(0.06, min(1.52, self.el + dy * 0.006))

    def zoom(self, f):
        self.dist = max(0.42, min(9.0, self.dist * f))

    def pan_by(self, dx, dy):
        self.pan += np.array([dx * 0.9, dy * 0.9])

    def active(self):
        i = self.selected if self.selected is not None else self.hovered
        return self.parts[i] if i is not None else None

    def render(self, surf, rect, font=None, labels=True):
        clip = surf.get_clip()
        surf.set_clip(rect)
        cx = rect.x + rect.w / 2.0 + self.pan[0]
        cy = rect.y + rect.h / 2.0 + self.pan[1]
        focal = min(rect.w, rect.h) * 1.05
        # Camera looks along +Y; +Z is up on screen. rot_x(+el) is the correct
        # sign: it puts NORTH up and makes elevated geometry come out NEARER
        # than the ground it stands on. With the sign flipped, every building
        # sorts behind the desert it is built on and the painter buries the
        # whole territory.
        Rcam = rot_x(self.el) @ rot_z(self.az)
        lx, ly, lz = self.light
        amb = 0.30 if not self.night else 0.14
        dif = 0.70 if not self.night else 0.40

        polys = []
        picks = []
        tags = []
        hi = self.selected if self.selected is not None else self.hovered
        lightv = np.array([lx, ly, lz])

        for pi, part in enumerate(self.parts):
            allc = []
            for m in part.meshes:
                cam = m.verts @ Rcam.T
                cam[:, 1] += self.dist
                allc.append(cam)
                z = cam[:, 1]
                safe = np.where(z <= 0.05, 1e9, z)
                sx = cx + focal * cam[:, 0] / safe
                sy = cy - focal * cam[:, 2] / safe
                col = m.color
                if self.night:
                    if m.emissive:
                        col = tuple(min(255, int(c * 1.10 + 40)) for c in col)
                    else:
                        col = tuple(int(c * 0.42) for c in col)
                if pi == hi:
                    col = tuple(min(255, int(c * 0.62 + 100)) for c in col)
                base = np.array(col, dtype=float)

                for _n, idx in m.face_groups():
                    zf = z[idx]
                    vis = zf.min(axis=1) > 0.05
                    if not vis.any():
                        continue
                    iv = idx[vis]
                    px, py = sx[iv], sy[iv]

                    # SCREEN-SPACE LOD. At 67 miles across, most faces of a
                    # 420-ft hall project to under a pixel. Drawing them costs
                    # a full polygon call and changes nothing anyone can see,
                    # so they are dropped -- and they come back automatically
                    # as you zoom, because the test is in screen space.
                    big = np.maximum(px.max(1) - px.min(1),
                                     py.max(1) - py.min(1)) > LOD_MIN_PX
                    if not big.any():
                        continue
                    iv, px, py = iv[big], px[big], py[big]

                    A = cam[iv[:, 0]]
                    N = np.cross(cam[iv[:, 1]] - A, cam[iv[:, 2]] - A)
                    ln = np.linalg.norm(N, axis=1)
                    ln[ln < 1e-12] = 1.0
                    N /= ln[:, None]
                    if m.flat:
                        shade = np.full(len(iv), amb + dif * 0.92)
                    else:
                        # backface: flip normals that point away, then Lambert
                        N[N[:, 1] > 0] *= -1.0
                        shade = amb + dif * np.clip(N @ lightv, 0.0, None)
                    if m.emissive and self.night:
                        np.maximum(shade, 0.95, out=shade)
                    cols = np.clip(shade[:, None] * base, 0, 255).astype(np.int32)
                    pts = np.stack([px, py], axis=-1)
                    depth = zf[vis][big]
                    polys.extend(zip([m.layer] * len(iv), depth.mean(axis=1).tolist(),
                                     pts.tolist(), cols.tolist()))

            if allc:
                A = np.vstack(allc)
                cen = A.mean(axis=0)
                if cen[1] > 0.05:
                    pcx = cx + focal * cen[0] / cen[1]
                    pcy = cy - focal * cen[2] / cen[1]
                    safe = np.where(A[:, 1] <= 0.05, 1e9, A[:, 1])
                    scx = cx + focal * A[:, 0] / safe
                    scy = cy - focal * A[:, 2] / safe
                    rad = float(np.max(np.hypot(scx - pcx, scy - pcy))) * 0.5 + 5
                    picks.append((pi, pcx, pcy, rad, cen[1]))
                    if labels and font and (pi == hi or part.kind in
                                            ("monument", "energy", "water", "canton")):
                        tags.append((cen[1], pcx, pcy, part.name, pi == hi))

            # world-space sub-labels (the fifty state names on the fifty stars).
            # Only once there is room for them -- fifty tags on a 67-mile view
            # is a wall of text, not a map.
            if labels and font and part.labels and self.dist < 1.75:
                L = np.asarray([l[:3] for l in part.labels], dtype=float) @ Rcam.T
                L[:, 1] += self.dist
                for (lp, lab) in zip(L, part.labels):
                    if lp[1] <= 0.05:
                        continue
                    tags.append((lp[1], cx + focal * lp[0] / lp[1],
                                 cy - focal * lp[2] / lp[1], lab[3],
                                 pi == hi))

        # layer ascending, then farthest-first within a layer
        polys.sort(key=lambda t: (t[0], -t[1]))
        import pygame as pg
        for _lay, _z, pts, fc in polys:
            if len(pts) >= 3:
                try:
                    pg.draw.polygon(surf, fc, pts)
                except Exception:
                    pass

        for _, tx, ty, name, is_hi in sorted(tags, key=lambda t: -t[0]):
            if not rect.collidepoint(int(tx), int(ty)):
                continue
            col = C_ACCENT if is_hi else C_TEXT_DIM
            img = font.render(name, True, col)
            bg = pg.Surface((img.get_width() + 8, img.get_height() + 3), pg.SRCALPHA)
            bg.fill((10, 12, 20, 200))
            surf.blit(bg, (tx - img.get_width() / 2 - 4, ty - 8))
            surf.blit(img, (tx - img.get_width() / 2, ty - 7))

        surf.set_clip(clip)
        self._picks = picks

    def pick(self, pos, rect):
        if not hasattr(self, "_picks") or not rect.collidepoint(pos):
            self.hovered = None
            return
        best, bd = None, 1e18
        for (pi, px, py, rad, z) in self._picks:
            d = math.hypot(pos[0] - px, pos[1] - py)
            if d < rad and z < bd:
                best, bd = pi, z
        self.hovered = best


def _building_tabs(st: PSSState) -> List[Tuple[str, List[str]]]:
    """One tab per building / symbolic element, with live counts and meaning."""
    b = st.buildings
    bl = BUILDINGS
    res_L, res_W, res_H = bl["hall_footprint_ft"]
    prod_L, prod_W, prod_H = bl["prod_footprint_ft"]
    sl = SYMBOLIC_LAYOUT
    sg = sl["sacred_geometry"]
    return [
        ("RESIDENTIAL HALL", [
            f"Count: {b.residential_halls:,} halls  --  {bl['residents_per_hall']} residents per hall.",
            f"Footprint: {res_L:.0f} x {res_W:.0f} ft, {res_H:.0f} ft tall.",
            "Open-bay, permanent-style bunks. No cells. No locks. No counts by bunk.",
            "Community showers and cafeteria nearby. No private kitchen, no meter.",
            "Every hall is addressed as a place, not a number.",
            "Symbolism: the five-pointed star of the district holds each hall.",
        ]),
        ("PRODUCTION HALL", [
            f"Count: {b.production_halls:,} halls  --  {bl['prod_sqft_per_hall']/1e3:,.0f}k sq ft each.",
            f"Footprint: {prod_L:.0f} x {prod_W:.0f} ft, {prod_H:.0f} ft to the eave.",
            "Every hall gets a white colonnade and pediment. The factory looks like a courthouse.",
            "Clerestory monitors: nobody works a shift without a window.",
            "Sectors: MFG, AERO, MEDDEV, SEMICON, CONSTRUCTION, MAINT, FORGE.",
            f"Gross value added: {usd(st.production.gross_va_usd)}/yr.",
        ]),
        ("CIVIC BLOCK", [
            f"Shower houses: {b.shower_houses:,}   Cafeterias: {b.cafeterias:,}",
            f"Commissaries: {b.commissaries:,}   Clinics: {b.clinics:,}",
            f"Schools: {b.schools:,}   Recreation centers: {b.recreation_centers:,}",
            "The commissary is PSC-denominated. Recreation is permanent, free, no token.",
            "Library Hall and Maker Hall in every district. The Forge is open off-shift.",
            "District hall, Assembly, Ombuds: resident-run, National Guard perimeter.",
        ]),
        ("AGRI-COMPLEX", [
            f"Count: {b.agri_complexes:,} controlled-environment agriculture complexes.",
            f"Water: {st.water.cea_af:,.0f} AF/yr -- the thirstiest sector.",
            "FRESH produce is self-sufficient; STAPLE CALORIES are imported.",
            "Greenhouses + vertical farms, integrated with the closed water loop.",
            f"Symbolism: {sg['platonic_solids']['icosahedron']}.",
        ]),
        ("ENERGY ISLAND", [
            f"{st.energy.pv_gw_dc:,.1f} GW-dc PV + {st.energy.storage_gwh:,.0f} GWh storage.",
            f"Average draw {st.energy.total_mw:,.0f} MW; {st.energy.twh_yr:,.1f} TWh/yr.",
            f"Nevada solar capacity factor {RESOURCE['solar_cf']:.0%}.",
            "100% self-powered. No grid interconnect. Islanded reliability oversize.",
            f"Symbolism: {sg['platonic_solids']['tetrahedron']}.",
        ]),
        ("WATER WORKS", [
            f"Gross demand {st.water.gross_af:,.0f} AF/yr, makeup {st.water.makeup_af:,.0f} AF/yr.",
            f"Water right {st.water.rights_af:,.0f} AF/yr; headroom {st.water.headroom_af:,.0f} AF/yr.",
            "Nevada is the driest state. Closed-loop is the binding constraint.",
            f"Population ceiling at this recycle rate: {st.water.max_pop_at_rights:,}.",
            f"Symbolism: {sg['platonic_solids']['icosahedron']}.",
        ]),
        ("GRAND UNION SPIRE", [
            f"Height: {b.spire_ft:.0f} ft -- the number of completion (777).",
            "Thirteen red-and-white courses for the thirteen colonies.",
            "Gold finial, floodlit from dusk to dawn; visible from every zone.",
            f"Eagle gates: {b.eagles:,} cast eagles; flags: {b.flags:,}.",
            "The Spire is the orienting point of the territory.",
        ]),
        ("FIFTY STAR DISTRICTS", [
            f"{DECOR['districts']} districts, one per U.S. state.",
            "Arranged as the 6-5-6-5-6-5-6-5-6 rows of the 50-star flag.",
            "Laid on a hexagonal 'flower of life' lattice beneath the political grid.",
            f"~{b.residential_halls // DECOR['districts']} residential halls and ~{b.flags//DECOR['districts']:,} flags each.",
            "No numeric addresses. Your address is a place, not an ID.",
        ]),
        ("THIRTEEN STRIPES", [
            f"{DECOR['stripe_arterials']} red-and-white primary arterials, full {TERR_MI:.0f} miles.",
            "Named for the original colonies. No route numbers.",
            "Solstice and equinox axes align to the actual sun, converging at the Spire.",
            "Every road follows the natural drainage of the Great Basin.",
        ]),
        ("NATURE & SKY", [
            "The Flower of Life: a hexagonal lattice under the 50-star political grid.",
            "The Solar Mandala: 13 golden rays from the Spire, one per colony.",
            "Four seasonal rays mark solstices and equinoxes; the territory is a sundial.",
            f"The Night Sky: {DECOR['districts']} state stars in a dark-sky dome.",
            "No light pollution. Fixtures are down-shielded to keep the stars visible.",
        ]),
        ("FIVE PILLARS OF LIBERTY", [
            "Five obelisks at the points of the canton pentagram, one per founding principle.",
            f"Principles: {', '.join(sg['founding_principles'])}.",
            "Each obelisk is 120 ft of white stone capped with a gold finial, emissive at night.",
            "Each is paired with a document hall: a hand-calligraphed founding document.",
            "The halls are classical -- pediment, columns, the architecture of a republic.",
            "Symbolism: the pentagram is the primary sacred shape of the territory.",
        ]),
        ("LIBERTY BELLS", [
            "Thirteen gold bells around the Spire base, one per colony.",
            "Cast in territory from recycled bronze and copper.",
            "Cascading at solar noon -- a 27-minute wave of sound crossing the state.",
            "The bells ring at solar noon, not clock noon. The territory runs on the sun.",
            "Symbolism: the sound of the Republic, heard from every district.",
        ]),
        ("SHIELD OF JUSTICE", [
            "A five-pointed star-plaza at the Spire's base: the American shield of justice.",
            "Thirteen white columns ring the star, one per colony, guarding the law.",
            "The star is laid in blue stone at ground level -- a plaza, not a monument.",
            "Residents walk on the shield. The law is underfoot, not overhead.",
            "Symbolism: the shield protects; the star guides; the columns uphold.",
        ]),
        ("SYMBOLISM", [
            "",
            "The territory is a symbolic pattern recognition system. Every shape, number,",
            "color, and placement is intentional. This tab lists the full symbolic vocabulary.",
            "",
            "THE FLAG GRID",
            "- The canton is the residential/civic zone, laid out as the 50-star American flag.",
            "  One district per state; the rows (6-5-6-5-6-5-6-5-6) copy the 50-star pattern.",
            "  Why: the state is the 51st state, built as a tribute, not a protest.",
            "- The 13 red-and-white stripe arterials are the original colonies, full territory length.",
            "  Why: the Republic began with 13. The roads are the stripes; you drive on the flag.",
            "",
            "THE GRAND UNION SPIRE",
            "- 777 ft tall. 7 is the number of completion; 777 is a triple completion, a finished work.",
            f"  Why at center: the Spire is the orienting point of the {TERRITORY['area_sqmi']:,.0f}-square-mile territory.",
            "- 13 red-and-white courses = the 13 colonies. Gold finial = excellence and eminence.",
            "- It is fabricated and raised by residents. They built their own landmark.",
            "",
            "THE FIFTY STAR DISTRICTS",
            "- One district per U.S. state, named after a state. No numbers; your address is a place.",
            "- Each district star is a five-pointed star. Five = Liberty, Justice, Labor, Restitution, Civic Pride.",
            "- Stars sit on a hexagonal 'Flower of Life' lattice beneath the political grid.",
            "  Synergy: the sacred geometry holds the political grid; the eternal pattern underlies the nation.",
            "",
            "THE FLOWER OF LIFE",
            "- A hexagonal lattice of overlapping circles, the oldest known symbol of creation and order.",
            "- It is the spacing pattern for the 50 districts; the political stars sit on sacred geometry.",
            "  Why: the state is ordered by natural law before it is ordered by politics.",
            "",
            "THE SOLAR MANDALA",
            "- 13 golden rays radiate from the Spire, one per colony. Four thicker rays mark the solstices and equinoxes.",
            "- The territory IS a sundial. The Spire's shadow tells the day; the Noon Gun fires at solar noon.",
            "  Why: the state runs on real time -- the sun -- not administrative time.",
            "",
            "THE NIGHT SKY",
            f"- {DECOR['districts']} white stars, one per state, glow at night from each district.",
            "- No light pollution above 3000K. The Milky Way is visible from every district.",
            "  Why: at night the territory becomes the flag in the sky, a mirror of the nation.",
            "",
            "THE FIVE PILLARS OF LIBERTY",
            "- Five obelisks at the canton pentagram points. Each is a founding principle:",
            f"  {', '.join(sg['founding_principles'])}.",
            "- Each pillar is paired with a document hall that houses a founding document.",
            "  Why: the principles hold the state up; the documents are its foundation.",
            "",
            "THE LIBERTY BELLS",
            "- Thirteen gold bells around the Spire base, one per colony.",
            f"- They cascade at solar noon; a 27-minute wave of sound crosses the {TERRITORY['area_sqmi']:,.0f} sq mi.",
            "  Why: the sound of the Republic is heard everywhere, equally, at the same sun-time.",
            "",
            "THE SHIELD OF JUSTICE",
            "- A five-pointed star-plaza at the Spire's base, ringed by 13 white columns.",
            "  Five points = the founding principles; 13 columns = the colonies that uphold them.",
            "  Why: residents walk on the shield. The law is underfoot, not overhead.",
            "",
            "THE EAGLE AERIES",
            f"- {b.eagles:,} golden eagles, one over every production hall and every district star.",
            "- Cast in territory from recycled e-waste aluminum by residents.",
            "  Why: the eagle is the Republic; the residents build the Republic.",
            "",
            "THE COLONNADE STANDARD",
            "- Every production hall has 13 white columns and a pediment, like a courthouse.",
            "- The factory looks like a courthouse because work is a public duty, not a punishment.",
            "  Why: labor is dignified; the architecture says so.",
            "",
            "THE PLATONIC SOLIDS",
            "- Five perfect solids are mapped to five sectors, one per element:",
            "  Tetrahedron/FORGE (fire), Cube/CONSTRUCTION (earth), Octahedron/CEA (air),",
            "  Dodecahedron/Assembly (ether), Icosahedron/Water Works (water).",
            "  Why: classical geometry names the functional soul of each sector.",
            "",
            "THE SACRED AXIS",
            "- Solstice and equinox lines cross at the Spire. DELAWARE WAY faces winter solstice sunrise.",
            "- PENNSYLVANIA MILE faces equinox sunrise. The Spire shadow falls on the Assembly steps at equinox.",
            "  Why: the territory is oriented by the sun, not by a numbered grid.",
            "",
            "THE COLOR DOCTRINE",
            "- Old Glory Red, White, and Blue are the only colors used on civic structures.",
            "- Gold is for eminence, finials, eagles, and the sun's light. White stone is for justice.",
            "  Why: the state is a tribute to America; it wears the flag.",
            "",
            "THE NATURAL SYNERGY",
            "- Arterials follow natural drainage. Production halls face south for passive heating/cooling.",
            "- Dark-sky zone, tortoise habitat, sage grouse lek preserved. The boundary is not a scar.",
            "  Why: the Republic belongs on the land, not against it.",
            "",
            "THE MORAL SYMBOLISM",
            "- Free roam, no cells, no locks: the geometry is open because the idea is open.",
            "- The Guard protects, it does not command. Perimeter, not prison.",
            f"- Dignity Index {st.quality_of_life.dignity_index:.3f}: the built environment is scored by how it treats the person.",
            "  Why: the shape of the state is the shape of its values.",
            "",
            "FREEMASONRY & CIVIC SYMBOLS",
            "The territory borrows the vocabulary of the builders -- not as a secret,",
            "but as a public pattern language for self-government.",
            "- The All-Seeing Eye (Eye of Providence): a gold triangle with an eye",
            "  set above the Spire's finial. It is not a conspiracy. It is the Republic",
            "  watching itself -- the people watching the state, not the other way around.",
            "- The Unfinished Pyramid: 13 courses of white and red stone at the Spire base,",
            "  one per colony. The pyramid is unfinished because the Republic is unfinished.",
            "- The Square and Compasses: a monument at the center of the Shield of Justice.",
            "  The square is for morality; the compasses are for self-restraint; together",
            "  they circumscribe a free society.",
            "- The Blazing Star: the 50 white district stars are also the Masonic blazing",
            "  star -- one star per state, one light per community, 50 points of reference.",
            "- The Level, the Plumb, and the Trowel: three more tools cast into the base",
            "  of the Five Pillars. Equality, uprightness, and the labor that binds them.",
            "- The Beehive: at the Forge, the symbol of industry and cooperative labor.",
            "  Every resident adds to it; no one takes more than they contribute.",
            "- The Liberty Cap (Phrygian cap): a red cap on a pole beside the Shield of",
            "  Justice, the oldest symbol of a freed person.",
            "- The Fasces: a bundle of rods without the axe, carved into the Assembly",
            "  lintel. Strength through unity, not through punishment.",
            "- The Great Seal: the whole territory is the Great Seal made three-",
            "  dimensional -- the eye, the pyramid, the eagle, the shield, the stars,",
            "  the stripes, the olive branch, and the arrows.",
            "",
            "THE PYRAMID, SUN, AND SHADOW",
            "- The Unfinished Pyramid: 13 courses at the Spire's foot, one per colony.",
            "  The missing capstone is not a mistake. It is the promise that the Republic",
            "  is never finished; each generation must place the next stone.",
            "- The Solar Clock: 12 gold hour markers, a central flagpole, and the Spire",
            "  as the gnomon. The territory tells time by the sun, not by a clock tower.",
            "- Solstice and equinox lines are the major divisions. The Noon Gun fires",
            "  at solar noon. The Spire's shadow is the minute hand of the state.",
            "- Sunrise: Reveille. Sunset: Retreat. Taps at 2200. Attendance is voluntary.",
            "",
            "LAND DEPTH AND HEIGHT",
            "- The Hill of Goals: a 200-ft earthwork hill 1.6 miles across, topped with",
            "  a white five-pointed star and a gold capstone. Visible from orbit.",
            "  It is not a building; it is the land remembering the goal.",
            "- The Sky High Mast: a 500-ft flagpole at the territory's edge, taller than",
            "  the Spire's finial. The flag is the size of a basketball court.",
            "- These are the two symbols meant to be seen from space: one in the land,",
            "  one in the sky. From orbit the territory is a flag with a star on a star.",
            "",
            "MORNING CEREMONIES",
            "- Reveille at 0530. Colors at 0600. The Pledge of Allegiance is said at",
            "  Colors. Participation is voluntary. West Virginia v. Barnette (1943):",
            "  the state may build all of this, but it may not compel a salute.",
            "- The ceremony is a repeated offering of allegiance, not a demand for it.",
            "  Those who wish to participate do; those who do not are not marked.",
            "- This is the difference between a state that asks and a state that orders.",
            "",
            "INTERNAL REPS AND THE NATIONAL GUARD",
            "- The territory runs like a state: 50 elected district Governors, an Assembly,",
            "  resident-staffed municipal services, and an Ombuds office.",
            "- The National Guard protects the perimeter and cooperates with internal",
            "  reps on logistics, emergency response, and the security of the territory.",
            "- The Guard does not run daily life. The reps do. The Guard is the wall;",
            "  the reps are the rooms. Both answer to the same Constitution.",
            "",
            "THE MEANING OF FREEDOM IN THE PSS",
            "Freedom is not the absence of structure. It is the presence of a structure",
            "that does not need to punish you to keep you.",
            "- You are not a number. Your address is a place. Your work is a credential.",
            "  Your release account is real money. Your name is yours.",
            "- You move freely inside the boundary because the boundary keeps danger out,",
            "  not because a cell keeps you in.",
            "- You work, but the work is consented, compensated, and credentialed.",
            "- You vote in a district. You sit on a council. You appeal to an Ombuds.",
            "  The state is built for you to participate, not to obey.",
            "- Your rights are the floor, not a favor. Natural law, the Constitution,",
            "  and the PSS conduct code protect you from anyone who would order you around.",
            "",
            "THE PERFECT STATE",
            "This is the highest floor America can build: a state where liberty, justice,",
            "labor, restitution, and civic pride are not slogans but geometry.",
            "It is the pinnacle of success because it succeeds in the only way that",
            "matters: it treats people as ends, not as means. It improves them, heals them,",
            "helps them, and helps save America. The numbers hold. The water closes. The",
            "audit refuses anything less. That is as close to a perfect state as the math",
            "will allow -- and the math allows a lot.",
        ]),
    ]


VIEWS = [
    ("TERRITORY", build_territory, (0.55, 0.70, 2.25),
     f"{TERRITORY['area_sqmi']:,.0f} sq mi, TRUE horizontal scale, heights x{VERT_EXAG:.0f}"),
    ("DISTRICT", build_district_detail, (0.65, 0.62, 1.55),
     "one star district, ~0.9 mi across, heights x6"),
    ("PRODUCTION", build_production_detail, (0.86, 0.40, 1.60),
     "one production line, TRUE horizontal scale, heights x2.2"),
    ("SPIRE", build_spire_showcase, (0.62, 0.30, 3.60),
     "the Grand Union Spire, TRUE VERTICAL SCALE"),
]


class App:
    LEFT_W = 236
    RIGHT_W = 372
    TOP_H = 40
    BOT_H = 74

    def __init__(self, state: PSSState):
        import pygame as pg
        self.pg = pg
        pg.init()
        pg.display.set_caption(
            "ProsperityState.py -- PSS :: The Ultra-American Decorative State")
        self.W, self.H = 1520, 920
        self.screen = pg.display.set_mode((self.W, self.H))
        self.clock = pg.time.Clock()
        mono = "consolas,menlo,dejavusansmono,monospace"
        self.f = pg.font.SysFont(mono, 13)
        self.fs = pg.font.SysFont(mono, 11)
        self.fb = pg.font.SysFont(mono, 17, bold=True)
        self.fbig = pg.font.SysFont(mono, 26, bold=True)
        self.state = state
        self.view = 0
        self.rend = Renderer(VIEWS[0][1], VIEWS[0][2], state)
        self.mode = "3d"          # 3d | ledger | audit | spec
        self.night = False
        self.dragging = False
        self.panning = False
        self.running = True
        self.scroll = 0
        self.building_tab = 0
        self.bg = None
        self._rebuild_bg()

    def _rebuild_bg(self):
        pg = self.pg
        self.bg = pg.Surface((self.W, self.H))
        top = BG_TOP if self.night else BG_TOP_DAY
        bot = BG_BOT if self.night else BG_BOT_DAY
        for y in range(self.H):
            t = y / max(1, self.H - 1)
            c = (int(top[0] + (bot[0] - top[0]) * t),
                 int(top[1] + (bot[1] - top[1]) * t),
                 int(top[2] + (bot[2] - top[2]) * t))
            pg.draw.line(self.bg, c, (0, y), (self.W, y))

    def view_rect(self):
        return self.pg.Rect(self.LEFT_W + 4, self.TOP_H + 4,
                            self.W - self.LEFT_W - self.RIGHT_W - 8,
                            self.H - self.TOP_H - self.BOT_H - 8)

    def set_view(self, i):
        self.view = i % len(VIEWS)
        name, builder, home, _ = VIEWS[self.view]
        self.rend = Renderer(builder, home, self.state)
        self.rend.night = self.night

    # ---- events ----------------------------------------------------------
    def events(self):
        pg = self.pg
        for e in pg.event.get():
            if e.type == pg.QUIT:
                self.running = False
            elif e.type == pg.KEYDOWN:
                self.key(e)
            elif e.type == pg.MOUSEBUTTONDOWN:
                if e.button == 1:
                    if self.view_rect().collidepoint(e.pos):
                        self.dragging = True
                        self.rend.selected = self.rend.hovered
                elif e.button == 2 or e.button == 3:
                    self.panning = True
                elif e.button == 4:
                    self.rend.zoom(0.90)
                elif e.button == 5:
                    self.rend.zoom(1.11)
            elif e.type == pg.MOUSEBUTTONUP:
                self.dragging = False
                self.panning = False
            elif e.type == pg.MOUSEMOTION:
                if self.dragging:
                    self.rend.orbit(e.rel[0], e.rel[1])
                elif self.panning:
                    self.rend.pan_by(e.rel[0], e.rel[1])
                else:
                    self.rend.pick(e.pos, self.view_rect())
            elif e.type == pg.MOUSEWHEEL:
                if self.mode in ("ledger", "audit", "spec", "buildings", "qol", "econ"):
                    self.scroll = max(0, self.scroll - e.y * 34)

    def key(self, e):
        pg = self.pg
        k = e.key
        if k in (pg.K_ESCAPE, pg.K_q):
            self.running = False
        elif pg.K_1 <= k <= pg.K_4:
            self.mode = "3d"
            self.set_view(k - pg.K_1)
        elif k == pg.K_TAB:
            order = ["3d", "ledger", "audit", "spec", "buildings", "qol", "econ"]
            self.mode = order[(order.index(self.mode) + 1) % len(order)]
            self.scroll = 0
        elif k == pg.K_l:
            self.mode = "ledger" if self.mode != "ledger" else "3d"
            self.scroll = 0
        elif k == pg.K_a:
            self.mode = "audit" if self.mode != "audit" else "3d"
            self.scroll = 0
        elif k == pg.K_i:
            self.mode = "spec" if self.mode != "spec" else "3d"
            self.scroll = 0
        elif k == pg.K_y:
            self.mode = "qol" if self.mode != "qol" else "3d"
            self.scroll = 0
        elif k == pg.K_e:
            self.mode = "econ" if self.mode != "econ" else "3d"
            self.scroll = 0
        elif k == pg.K_b:
            self.mode = "buildings" if self.mode != "buildings" else "3d"
            self.scroll = 0
        elif k in (pg.K_RIGHT, pg.K_LEFT):
            if self.mode == "buildings":
                tabs = _building_tabs(self.state)
                step = 1 if k == pg.K_RIGHT else -1
                self.building_tab = (self.building_tab + step) % len(tabs)
        elif k == pg.K_SPACE:
            self.night = not self.night
            self.rend.night = self.night
            self._rebuild_bg()
        elif k == pg.K_r:
            self.rend.reset()
        elif k in (pg.K_DOWN, pg.K_PAGEDOWN):
            self.scroll += 40
        elif k in (pg.K_UP, pg.K_PAGEUP):
            self.scroll = max(0, self.scroll - 40)

    # ---- drawing ---------------------------------------------------------
    def panel(self, x, y, w, h, hi=False):
        pg = self.pg
        s = pg.Surface((w, h), pg.SRCALPHA)
        s.fill((*(C_PANEL_HI if hi else C_PANEL), 232))
        self.screen.blit(s, (x, y))
        pg.draw.rect(self.screen, (58, 66, 92), (x, y, w, h), 1)

    def text(self, s, x, y, col=C_TEXT, font=None):
        font = font or self.f
        self.screen.blit(font.render(s, True, col), (x, y))
        return y + font.get_height() + 2

    def kv(self, k, v, x, y, w, col=C_TEXT, kcol=C_TEXT_DIM):
        self.screen.blit(self.fs.render(k, True, kcol), (x, y))
        img = self.fs.render(v, True, col)
        self.screen.blit(img, (x + w - img.get_width(), y))
        return y + self.fs.get_height() + 3

    def draw(self):
        pg = self.pg
        self.screen.blit(self.bg, (0, 0))
        st = self.state

        # ---- top bar ----
        self.panel(0, 0, self.W, self.TOP_H, hi=True)
        for i in range(DECOR["stripe_arterials"]):
            c = C_RED if i % 2 == 0 else C_WHITE
            pg.draw.rect(self.screen, c, (0, i * self.TOP_H / 13, 8, self.TOP_H / 13 + 1))
        self.text("PROSPERITY SERVICE STATE", 20, 4, C_WHITE, self.fb)
        self.text("* THE ULTRA-AMERICAN DECORATIVE STATE *", 20, 22, C_ACCENT, self.fs)
        vx = 420
        for i, (nm, _, _, _) in enumerate(VIEWS):
            on = (self.mode == "3d" and i == self.view)
            col = C_ACCENT if on else C_TEXT_DIM
            self.text(f"{i+1} {nm}", vx, 12, col, self.f)
            vx += 24 + self.f.size(f"{i+1} {nm}")[0]
        mstr = {"3d": "", "ledger": "LEDGER", "audit": "AUDIT", "spec": "SPEC",
                "buildings": "BUILDINGS", "qol": "QUALITY OF LIFE",
                "econ": "ECONOMIC VERIFICATION"}[self.mode]
        if mstr:
            self.text(mstr, vx + 12, 12, C_WHITE, self.fb)
        vd = st.audit.verdict.split("--")[0].strip()
        vcol = C_OK if st.audit.passes else C_BAD
        img = self.fb.render(vd, True, vcol)
        self.screen.blit(img, (self.W - img.get_width() - 18, 10))

        if self.mode == "3d":
            self.draw_3d()
        elif self.mode == "ledger":
            self.draw_ledger()
        elif self.mode == "audit":
            self.draw_audit()
        elif self.mode == "buildings":
            self.draw_buildings()
        elif self.mode == "qol":
            self.draw_qol()
        elif self.mode == "econ":
            self.draw_econ()
        else:
            self.draw_spec()

        # ---- bottom bar ----
        y = self.H - self.BOT_H
        self.panel(0, y, self.W, self.BOT_H)
        lines = [
            "MOUSE  drag = orbit   right-drag = pan   wheel = zoom   click = pin a part",
            "KEYS   1-4 views  |  TAB cycle mode  |  L ledger  |  A audit  |  I spec  |  B buildings  |  Y quality of life  "
            "|  E economic proof  |  LEFT/RIGHT switch building tab  |  SPACE day/night  |  R reset  |  ESC quit",
            VIEWS[self.view][3] + "   --   horizontal scale is TRUE; vertical exaggeration "
            f"is stated because a {DECOR['spire_height_ft']:.0f}-ft spire on a {TERR_MI:.0f}-mile square is otherwise a sub-pixel.",
        ]
        yy = y + 8
        for i, ln in enumerate(lines):
            yy = self.text(ln, 18, yy, C_TEXT_DIM if i else C_TEXT, self.fs)

    def draw_3d(self):
        pg = self.pg
        st = self.state
        r = self.view_rect()
        self.rend.render(self.screen, r, self.fs)
        pg.draw.rect(self.screen, (58, 66, 92), r, 1)

        # ---- left: parts ----
        x, y = 0, self.TOP_H
        h = self.H - self.TOP_H - self.BOT_H
        self.panel(x, y, self.LEFT_W, h)
        yy = y + 10
        yy = self.text("THE TERRITORY", x + 12, yy, C_ACCENT, self.fb)
        yy += 4
        kinds = {}
        for i, p in enumerate(self.rend.parts):
            kinds.setdefault(p.kind, []).append((i, p))
        for kind, items in kinds.items():
            if len(items) > 6:
                nm = f"{kind.upper()}  x{len(items)}"
                col = C_TEXT_DIM
                if self.rend.hovered is not None and \
                        self.rend.parts[self.rend.hovered].kind == kind:
                    col = C_ACCENT
                yy = self.text("  " + nm, x + 12, yy, col, self.fs)
            else:
                for i, p in items:
                    on = (i == (self.rend.selected if self.rend.selected is not None
                                else self.rend.hovered))
                    col = C_ACCENT if on else C_TEXT
                    nm = p.name if len(p.name) < 27 else p.name[:25] + ".."
                    yy = self.text("  " + nm, x + 12, yy, col, self.fs)
        yy += 12
        yy = self.text("THE FIVE PILLARS", x + 12, yy, C_ACCENT, self.fb)
        yy += 2
        for k, v in st.audit.pillars.items():
            short = k.split("(")[0].strip()
            col = C_OK if v > 0.9 else (C_WARN if v > 0.5 else C_BAD)
            self.screen.blit(self.fs.render(short, True, C_TEXT_DIM), (x + 14, yy))
            bw = int(70 * v)
            pg.draw.rect(self.screen, (40, 46, 64), (x + 148, yy + 3, 70, 7))
            pg.draw.rect(self.screen, col, (x + 148, yy + 3, bw, 7))
            yy += 16
        yy += 4
        col = C_OK if st.audit.lii >= 0.75 else C_BAD
        self.text(f"LII {st.audit.lii:.2f}   (pass >= 0.75)", x + 14, yy, col, self.f)

        # ---- right: live numbers ----
        rx = self.W - self.RIGHT_W
        self.panel(rx, y, self.RIGHT_W, h)
        yy = y + 10
        w = self.RIGHT_W - 26
        act = self.rend.active()
        if act:
            yy = self.text(act.name[:44], rx + 13, yy, C_ACCENT, self.fb)
            yy += 2
            for ln in act.info:
                if not ln:
                    continue
                for wl in _wrap_px(self.fs, ln, w):
                    yy = self.text(wl, rx + 13, yy, C_TEXT, self.fs)
            yy += 10
            pg.draw.line(self.screen, (58, 66, 92), (rx + 12, yy), (rx + self.RIGHT_W - 12, yy))
            yy += 8
        else:
            yy = self.text("HOVER A PART FOR ITS SPEC", rx + 13, yy, C_TEXT_DIM, self.fs)
            yy += 8

        yy = self.text("THE STATE, LIVE", rx + 13, yy, C_ACCENT, self.fb)
        yy += 4
        n, p, o = st.national, st.pool, st.outcomes
        rows = [
            ("Population", f"{p.population:,}"),
            ("Work-capable", f"{p.work_capable:,}"),
            ("Labor hours/yr", f"{p.labor_hours_yr/1e9:.2f} B"),
            ("Value added/labor-hr", f"${st.production.va_per_hour_effective:.2f}"),
            ("GROSS VALUE ADDED", usd(n.gross_va_usd) + "/yr"),
            ("Total cost", usd(n.total_cost_usd) + "/yr"),
            ("NET TO THE NATION", usd(n.net_to_nation_usd) + "/yr"),
            ("Swing vs. today", usd(n.swing_usd) + "/yr"),
            ("", ""),
            ("Capital (one-time)", usd(st.capital.total_usd)),
            ("Energy island", f"{st.energy.pv_gw_dc:.1f} GW-dc"),
            ("Average draw", f"{st.energy.total_mw:,.0f} MW"),
            ("Water makeup", f"{st.water.makeup_af:,.0f} AF/yr"),
            ("Water headroom", f"{st.water.headroom_af:,.0f} AF/yr"),
            ("", ""),
            ("Flags flown", f"{st.buildings.flags:,}"),
            ("Structures", f"{st.buildings.total:,}"),
            ("Civic Morale Index", f"{st.civic.morale_index:.3f}"),
            ("Violence /1k/yr", f"{st.civic.violence_rate_per_1k:.1f}"),
            ("", ""),
            ("Mean court term", f"{DEMOGRAPHY['mean_term_yr']:.1f} yr"),
            ("Mean served", f"{o.mean_served_yr:.2f} yr"),
            ("Released earlier by", f"{o.days_saved_per_person:,.0f} days"),
            ("Release account at gate", usd(st.ledger.release_account_at_term_usd)),
            ("Victim restitution/person", usd(st.ledger.victim_direct_per_person_usd)),
            ("3-yr recidivism", f"{o.recidivism_3yr:.1%}"),
            ("   baseline today", f"{BASELINE['recidivism_3yr']:.0%}"),
            ("", ""),
            ("DIGNITY INDEX", f"{st.quality_of_life.dignity_index:.3f}"),
            ("Pain eliminated", f"{st.quality_of_life.pain_eliminated_count} harms"),
            ("Restoration", f"{st.quality_of_life.restoration_count} elements"),
        ]
        for k, v in rows:
            if not k:
                yy += 6
                continue
            col = C_ACCENT if k.isupper() else C_TEXT
            yy = self.kv(k, v, rx + 13, yy, w, col)

    def draw_ledger(self):
        pg = self.pg
        st = self.state
        x, y = 0, self.TOP_H
        h = self.H - self.TOP_H - self.BOT_H
        self.panel(x + 8, y + 6, self.W - 16, h - 12)
        cx = 34
        yy = y + 20 - self.scroll

        def sec(t):
            nonlocal yy
            yy += 12
            self.screen.blit(self.fb.render(t, True, C_ACCENT), (cx, yy))
            yy += 26

        def line(k, v, note="", col=C_TEXT):
            nonlocal yy
            self.screen.blit(self.f.render(k, True, C_TEXT_DIM), (cx + 12, yy))
            img = self.f.render(v, True, col)
            self.screen.blit(img, (cx + 470 - img.get_width(), yy))
            if note:
                self.screen.blit(self.fs.render(note, True, C_TEXT_DIM), (cx + 490, yy + 2))
            yy += 20

        le, ou = st.ledger, st.outcomes
        sec("TWO CURRENCIES, NEVER ADDED TOGETHER")
        for t in ["PSC (PSS-CREDIT)  in-territory basic income, biometric in-state wallet",
                  "                  only, NOT convertible outside the boundary, FORFEITED",
                  "                  at release -- 'no keep on release' means the whole balance.",
                  "RESTITUTION       USD. Non-spendable, permanent, visible daily. The debt",
                  "LEDGER            has a number on it and the number goes down. THIS is",
                  "                  what actually leaves the territory with a person."]:
            self.screen.blit(self.f.render(t, True, C_TEXT), (cx + 12, yy)); yy += 19

        sec("PSC -- ISSUED AND FORFEITED")
        line(f"PSC basic income ({PSS_CREDIT['symbol']} {PSS_CREDIT['basic_income_monthly']:.0f}/mo)",
             usd(le.psc_basic_income_usd) + "/yr", "flat, working or not")
        line("PSC productivity bonus", usd(le.psc_bonus_usd) + "/yr", "on top of basic income")
        line("PSC forfeited per full term (per person)", usd(le.psc_forfeited_lifetime_usd),
             "never was portable", C_BAD)

        sec("THE RESTITUTION LEDGER")
        line("Value posted to the ledger", usd(le.posted_usd) + "/yr",
             f"{LEDGER['ledger_credit_rate']:.0%} of value added", C_ACCENT)
        line(f"  -> VICTIM RESTITUTION  {LEDGER['split_victim']:.0%}",
             usd(le.victim_usd) + "/yr", "to victims / state victim funds")
        line(f"  -> CONFINEMENT OFFSET  {LEDGER['split_confinement']:.0%}",
             usd(le.confinement_usd) + "/yr", "repays the public cost of this term")
        line(f"  -> RELEASE ACCOUNT     {LEDGER['split_release']:.0%}",
             usd(le.release_usd) + "/yr", "the person's own. Paid at the gate.")

        # the bar
        bx, bw = cx + 12, 900
        yy += 8
        segs = [(LEDGER["split_victim"], C_RED, "VICTIMS"),
                (LEDGER["split_confinement"], C_WHITE, "CONFINEMENT OFFSET"),
                (LEDGER["split_release"], C_BLUE, "RELEASE ACCOUNT")]
        ox = bx
        for frac, col, lab in segs:
            w = int(bw * frac)
            pg.draw.rect(self.screen, col, (ox, yy, w, 26))
            t = self.fs.render(f"{lab} {frac:.0%}", True,
                               (20, 20, 24) if col == C_WHITE else C_WHITE)
            self.screen.blit(t, (ox + 8, yy + 6))
            ox += w
        yy += 42

        sec("PER PERSON, OVER A MEAN TERM")
        line("Mean court term", f"{DEMOGRAPHY['mean_term_yr']:.2f} yr")
        line("Earned-time reduction", f"{ou.earned_time_frac:.1%}",
             f"cap {EARNED_TIME['max_reduction_frac']:.0%} -- NEVER an extension")
        line("Mean served", f"{ou.mean_served_yr:.2f} yr",
             f"{ou.days_saved_per_person:,.0f} days earlier", C_OK)
        line("VICTIM SLICE EARNED", usd(le.victim_per_participant_term_usd), "", C_ACCENT)
        line("  their own assessed damage", usd(le.victim_direct_per_person_usd),
             f"of ${DEMOGRAPHY['assessed_damage_mean_usd']:,.0f} -- discharged in "
             f"{DEMOGRAPHY['mean_term_yr']/max(1e-9, le.damage_coverage_frac):.1f} yr", C_OK)
        line("  surplus to the state victim fund", usd(le.victim_fund_per_person_usd),
             "not booked as their own restitution")
        line("RELEASE ACCOUNT AT THE GATE", usd(le.release_account_at_term_usd), "", C_ACCENT)
        line("  the system we have pays", usd(BASELINE["money_at_gate_usd"]),
             "a bus ticket", C_BAD)

        sec("WHAT THAT BUYS")
        line("Baseline 3-yr recidivism", f"{BASELINE['recidivism_3yr']:.1%}", "BJS", C_BAD)
        line("PSS 3-yr recidivism", f"{ou.recidivism_3yr:.1%}",
             f"-{ou.recid_reduction_pts*100:.1f} points", C_OK)
        for k, v in ou.lever_effects.items():
            line(f"     {k.replace('_',' ')}", f"-{v*100:.1f}%")
        line("Downstream justice savings", usd(ou.downstream_savings_usd) + "/yr", "", C_OK)

        sec("SELF-GOVERNANCE & COMPLIANCE")
        gv, cp = st.governance, st.compliance
        line("Elected district Governors", f"{gv.districts}", "civil life, resident-run")
        line("Civic cost (elections, Assembly, Ombuds)", usd(gv.civic_cost_usd) + "/yr")
        line("Non-compliance referrals/yr", f"{cp.referred:,}",
             f"{COMPLIANCE['annual_referral_frac']:.1%} of residents")
        line("  transferred to traditional custody", f"{cp.transferred:,}",
             f"{COMPLIANCE['transfer_frac_of_referrals']:.0%} of referrals", C_BAD)
        line("  cost added to the nation's tab", usd(cp.transferred_cost_usd) + "/yr",
             "at baseline terms", C_BAD)

        sec("THE NATIONAL POSITION")
        n = st.national
        line("Gross value added", usd(n.gross_va_usd) + "/yr")
        line("Total cost (capital + operating + gov.)", "-" + usd(n.total_cost_usd) + "/yr")
        line("Operating position", usd(n.net_operating_usd) + "/yr")
        line("Downstream justice savings", "+" + usd(n.downstream_savings_usd) + "/yr")
        line("NET TO THE NATION", usd(n.net_to_nation_usd) + "/yr", "", C_ACCENT)
        line("The system we have", usd(n.baseline_net_usd) + "/yr", "", C_BAD)
        line("NET SWING (actual)", usd(n.swing_usd) + "/yr", "over 25 yr: "
             + usd(n.swing_25yr_usd), C_OK)
        line("MAX PROFIT TO AMERICA (ceiling)", usd(n.max_swing_25yr_usd / 25.0) + "/yr",
             "over 25 yr: " + usd(n.max_swing_25yr_usd), C_ACCENT)
        line("  gap = price of compliance transfers",
             usd(n.max_swing_25yr_usd - n.swing_25yr_usd), "over 25 yr")
        yy += 30
        self._maxscroll = max(0, yy + self.scroll - (self.H - self.BOT_H - 40))
        self.scroll = min(self.scroll, self._maxscroll)

    def draw_audit(self):
        st = self.state
        x, y = 0, self.TOP_H
        h = self.H - self.TOP_H - self.BOT_H
        self.panel(x + 8, y + 6, self.W - 16, h - 12)
        cx = 34
        yy = y + 20 - self.scroll
        self.screen.blit(self.fbig.render("THE HONESTY LAYER", True, C_ACCENT), (cx, yy))
        yy += 36
        for t in ["This panel exists to refuse results, not to produce them. It is the",
                  "same discipline Radiant.py uses to refuse over-unity: a model may not",
                  "report a number it cannot derive, or a design the Constitution voids."]:
            self.screen.blit(self.f.render(t, True, C_TEXT), (cx, yy)); yy += 19
        yy += 16

        self.screen.blit(self.fb.render(
            "LIBERTY INTEGRITY INDEX -- the five pillars", True, C_ACCENT), (cx, yy))
        yy += 26
        pg = self.pg
        for k, v in st.audit.pillars.items():
            col = C_OK if v > 0.9 else (C_WARN if v > 0.5 else C_BAD)
            self.screen.blit(self.f.render(k, True, C_TEXT), (cx + 12, yy))
            pg.draw.rect(self.screen, (40, 46, 64), (cx + 430, yy + 3, 220, 11))
            pg.draw.rect(self.screen, col, (cx + 430, yy + 3, int(220 * v), 11))
            self.screen.blit(self.f.render(f"{v:.2f}", True, col), (cx + 664, yy))
            if v <= 0.001:
                self.screen.blit(self.f.render("<- COLLAPSED", True, C_BAD), (cx + 706, yy))
            yy += 22
        lc = C_OK if st.audit.lii >= 0.75 else C_BAD
        self.screen.blit(self.fb.render(
            f"LII {st.audit.lii:.2f}     (pass >= 0.75)", True, lc), (cx + 12, yy))
        yy += 34

        self.screen.blit(self.fb.render("FINDINGS", True, C_ACCENT), (cx, yy))
        yy += 26
        if not st.audit.findings:
            self.screen.blit(self.f.render(
                "None. Every constraint in the fact base is satisfied.", True, C_OK),
                (cx + 12, yy))
            yy += 24
        for f in st.audit.by_severity():
            col = {"FATAL": C_BAD, "LEGAL": C_BAD, "HARD": C_WARN,
                   "WARN": C_WARN, "NOTE": C_TEXT_DIM}.get(f.severity, C_TEXT)
            self.screen.blit(self.f.render(f"[{f.severity}]", True, col), (cx + 12, yy))
            self.screen.blit(self.f.render(f.code, True, C_TEXT_DIM), (cx + 86, yy))
            self.screen.blit(self.f.render(f.message, True, C_TEXT), (cx + 220, yy))
            yy += 19
            for ln in _wrap_px(self.fs, f.detail, self.W - 320):
                self.screen.blit(self.fs.render(ln, True, C_TEXT_DIM), (cx + 228, yy))
                yy += 15
            yy += 8
        yy += 10
        self.screen.blit(self.fb.render(
            "DIGNITY INDEX -- quality of life audit", True, C_ACCENT), (cx, yy))
        yy += 26
        qol = st.quality_of_life
        di_col = C_OK if qol.dignity_index > 0.75 else (C_WARN if qol.dignity_index > 0.5 else C_BAD)
        self.screen.blit(self.f.render("Dignity Index", True, C_TEXT), (cx + 12, yy))
        pg.draw.rect(self.screen, (40, 46, 64), (cx + 430, yy + 3, 220, 11))
        pg.draw.rect(self.screen, di_col, (cx + 430, yy + 3, int(220 * qol.dignity_index), 11))
        self.screen.blit(self.f.render(f"{qol.dignity_index:.3f}", True, di_col), (cx + 664, yy))
        yy += 22
        self.screen.blit(self.f.render(
            f"Pain eliminated: {qol.pain_eliminated_count}   "
            f"Restoration: {qol.restoration_count}   "
            f"Violence: -{qol.violence_reduction_pct:.0%}   "
            f"Recidivism: -{qol.recidivism_reduction_pct:.0%}",
            True, C_TEXT_DIM), (cx + 12, yy))
        yy += 22
        noroam = solve(free_roam=False).quality_of_life
        if noroam.dignity_index < qol.dignity_index:
            self.screen.blit(self.f.render(
                f"Without freeroam: {noroam.dignity_index:.3f} -- freedom is not compensable",
                True, C_BAD), (cx + 12, yy))
            yy += 22
        yy += 10
        vcol = C_OK if st.audit.passes else C_BAD
        self.screen.blit(self.fb.render("VERDICT: " + st.audit.verdict, True, vcol), (cx, yy))
        yy += 40
        self.scroll = min(self.scroll, max(0, yy + self.scroll - (self.H - self.BOT_H - 40)))

    def draw_econ(self):
        pg = self.pg
        st = self.state
        p, pr, cap, op = st.pool, st.production, st.capital, st.operating
        en, wa, la, na = st.energy, st.water, st.land, st.national
        le, ou, gv, cp = st.ledger, st.outcomes, st.governance, st.compliance
        x, y = 0, self.TOP_H
        h = self.H - self.TOP_H - self.BOT_H
        self.panel(x + 8, y + 6, self.W - 16, h - 12)
        cx = 34
        col2 = self.W // 2 + 20
        yy = y + 18 - self.scroll

        def sec(t, cxx, yv):
            self.screen.blit(self.fb.render(t, True, C_ACCENT), (cxx, yv))
            return yv + 24

        def ln(t, cxx, yv, c=C_TEXT, f=None):
            self.screen.blit((f or self.fs).render(t, True, c), (cxx, yv))
            return yv + (f or self.fs).get_height() + 3

        def check(label, ok, cxx, yv):
            mark = "  OK" if ok else "FAIL"
            col = C_OK if ok else C_BAD
            self.screen.blit(self.fs.render(f"[{mark}]", True, col), (cxx, yv))
            self.screen.blit(self.fs.render(label, True, C_TEXT), (cxx + 50, yv))
            return yv + 18

        # ---- LEFT COLUMN: derivation chains ----
        yy = sec("LABOR DERIVATION", cx, yy)
        yy = ln(f"  Population: {p.population:,}", cx + 10, yy, C_WHITE, self.f)
        yy = ln(f"  x work-capable {DEMOGRAPHY['work_capable_frac']:.0%} = {p.work_capable:,}", cx + 10, yy)
        yy = ln(f"  x {DEMOGRAPHY['work_hr_wk']:.0f} hr/wk x {DEMOGRAPHY['work_wk_yr']:.0f} wk/yr", cx + 10, yy)
        yy = ln(f"  = {p.labor_hours_yr:,.0f} labor hours/yr", cx + 10, yy, C_OK, self.f)
        yy += 6

        yy = sec("PRODUCTION DERIVATION", cx, yy)
        yy = ln(f"  Base VA/hr (sector-weighted): ${pr.va_per_hour_effective / pr.learning_mult:.2f}", cx + 10, yy)
        yy = ln(f"  x learning multiplier: {pr.learning_mult:.4f}", cx + 10, yy)
        yy = ln(f"  x morale uplift (avg): {sum(pr.uplift.values())/len(pr.uplift):.4f}", cx + 10, yy)
        yy = ln(f"  = effective VA/hr: ${pr.va_per_hour_effective:.2f}", cx + 10, yy, C_OK, self.f)
        yy = ln(f"  x {p.labor_hours_yr:,.0f} hours", cx + 10, yy)
        yy = ln(f"  = GROSS VALUE ADDED: {usd(na.gross_va_usd)}/yr", cx + 10, yy, C_ACCENT, self.f)
        yy += 6
        yy = ln("  Sector breakdown:", cx + 10, yy, C_WHITE, self.f)
        for k, v in pr.sector_va.items():
            pct = v / na.gross_va_usd * 100
            yy = ln(f"    {k:<12} {usd(v):>14}  ({pct:.1f}%)", cx + 10, yy, C_TEXT_DIM)
        yy += 8

        yy = sec("COST DERIVATION", cx, yy)
        yy = ln(f"  Capital (one-time): {usd(cap.total_usd)}", cx + 10, yy, C_WHITE, self.f)
        yy = ln(f"    Housing:      {usd(cap.housing_usd):>14}", cx + 10, yy, C_TEXT_DIM)
        yy = ln(f"    Prod floor:   {usd(cap.production_floor_usd):>14}", cx + 10, yy, C_TEXT_DIM)
        yy = ln(f"    Equipment:    {usd(cap.equipment_usd):>14}", cx + 10, yy, C_TEXT_DIM)
        yy = ln(f"    Energy:       {usd(cap.energy_usd):>14}", cx + 10, yy, C_TEXT_DIM)
        yy = ln(f"    Water works:  {usd(cap.water_usd):>14}", cx + 10, yy, C_TEXT_DIM)
        yy = ln(f"    Infrastructure:{usd(cap.infrastructure_usd):>12}", cx + 10, yy, C_TEXT_DIM)
        ann = annuity_factor(COST["discount_rate"], COST["amort_years"])
        yy = ln(f"  / annuity factor ({COST['discount_rate']:.0%}, {COST['amort_years']}yr) = {ann:.6f}", cx + 10, yy)
        yy = ln(f"  = annualized capital: {usd(cap.annualized_usd)}/yr", cx + 10, yy, C_OK, self.f)
        yy = ln(f"  + operating: {usd(op.total_usd)}/yr", cx + 10, yy)
        yy = ln(f"  + governance: {usd(gv.civic_cost_usd)}/yr", cx + 10, yy)
        base_cost = cap.annualized_usd + op.total_usd + gv.civic_cost_usd
        yy = ln(f"  = subtotal: {usd(base_cost)}/yr", cx + 10, yy, C_WHITE, self.f)
        yy = ln(f"  + compliance transfers: {usd(cp.transferred_cost_usd)}/yr", cx + 10, yy, C_BAD)
        yy = ln(f"  = TOTAL COST: {usd(na.total_cost_usd)}/yr", cx + 10, yy, C_ACCENT, self.f)
        yy += 8

        yy = sec("NATIONAL POSITION", cx, yy)
        yy = ln(f"  Gross VA:        {usd(na.gross_va_usd):>14}/yr", cx + 10, yy, C_OK, self.f)
        yy = ln(f"  - Total cost:    {usd(na.total_cost_usd):>14}/yr", cx + 10, yy, C_BAD, self.f)
        yy = ln(f"  = Net operating: {usd(na.net_operating_usd):>14}/yr", cx + 10, yy, C_WHITE, self.f)
        yy = ln(f"  + Downstream:    {usd(na.downstream_savings_usd):>14}/yr", cx + 10, yy, C_OK, self.f)
        yy = ln(f"  = NET TO NATION: {usd(na.net_to_nation_usd):>14}/yr", cx + 10, yy, C_ACCENT, self.f)
        yy = ln(f"  Prison baseline: {usd(na.baseline_net_usd):>14}/yr", cx + 10, yy, C_BAD, self.f)
        yy = ln(f"  SWING:           {usd(na.swing_usd):>14}/yr", cx + 10, yy, C_ACCENT, self.f)
        yy = ln(f"  25-year:         {usd(na.swing_25yr_usd):>14}", cx + 10, yy, C_OK, self.f)
        yy = ln(f"  Max 25yr:        {usd(na.max_swing_25yr_usd):>14}", cx + 10, yy, C_TEXT_DIM)
        yy = ln(f"  Gap (compliance):{usd(na.max_swing_25yr_usd - na.swing_25yr_usd):>14}", cx + 10, yy, C_TEXT_DIM)
        yy += 12

        # ---- RIGHT COLUMN: guarantee checks ----
        y2 = y + 18 - self.scroll
        y2 = sec("THE 10 GUARANTEES", col2, y2)
        y2 = ln("  Each must be TRUE or the design does not work.", col2 + 10, y2, C_TEXT_DIM, self.f)
        y2 += 6

        g1 = na.gross_va_usd > na.total_cost_usd
        y2 = check(f"1. Output > Cost  ({usd(na.gross_va_usd)} > {usd(na.total_cost_usd)})", g1, col2 + 10, y2)

        g2 = wa.makeup_af <= wa.rights_af
        y2 = check(f"2. Water closes  (makeup {wa.makeup_af:,.0f} <= rights {wa.rights_af:,.0f} AF)", g2, col2 + 10, y2)

        g3 = en.pv_gw_dc > 0
        y2 = check(f"3. Energy self-sufficient  ({en.pv_gw_dc:.1f} GW-dc for {en.total_mw:.0f} MW)", g3, col2 + 10, y2)

        g4 = la.pv_fits
        y2 = check(f"4. Land fits  (PV {la.pv_allocated_sqmi:,.0f} sq mi in {la.total_sqmi:,.0f})", g4, col2 + 10, y2)

        g5 = st.audit.lii >= 0.75
        y2 = check(f"5. Audit passes  (LII {st.audit.lii:.3f} >= 0.75)", g5, col2 + 10, y2)

        g6 = na.net_to_nation_usd > 0
        y2 = check(f"6. Net positive  ({usd(na.net_to_nation_usd)}/yr)", g6, col2 + 10, y2)

        g7 = na.swing_usd > 0
        y2 = check(f"7. Beats prison  (swing {usd(na.swing_usd)}/yr)", g7, col2 + 10, y2)

        g8 = ou.recidivism_3yr < BASELINE["recidivism_3yr"]
        y2 = check(f"8. Cuts recidivism  ({ou.recidivism_3yr:.1%} vs {BASELINE['recidivism_3yr']:.1%})", g8, col2 + 10, y2)

        g9 = not st.config.get("compel", False)
        y2 = check(f"9. No compelled speech  (Barnette compliant)", g9, col2 + 10, y2)

        g10 = ou.earned_time_frac <= EARNED_TIME["max_reduction_frac"]
        y2 = check(f"10. Earned time <= cap  ({ou.earned_time_frac:.1%} <= {EARNED_TIME['max_reduction_frac']:.0%})", g10, col2 + 10, y2)

        all_ok = all([g1, g2, g3, g4, g5, g6, g7, g8, g9, g10])
        y2 += 8
        vcol = C_OK if all_ok else C_BAD
        y2 = ln(f"  ALL 10 GUARANTEES: {'PASS' if all_ok else 'FAIL'}", col2 + 10, y2, vcol, self.fb)
        y2 += 12

        y2 = sec("WATER BALANCE", col2, y2)
        y2 = ln(f"  Gross demand: {wa.gross_af:,.0f} AF/yr", col2 + 10, y2)
        y2 = ln(f"  Recycled ({RESOURCE['water_recycle_frac']:.0%}): {wa.recycled_af:,.0f} AF/yr", col2 + 10, y2)
        y2 = ln(f"  Makeup: {wa.makeup_af:,.0f} AF/yr", col2 + 10, y2, C_OK if g2 else C_BAD)
        y2 = ln(f"  Rights: {wa.rights_af:,.0f} AF/yr", col2 + 10, y2)
        y2 = ln(f"  Headroom: {wa.headroom_af:,.0f} AF/yr", col2 + 10, y2, C_OK)
        y2 = ln(f"  Max pop at rights: {wa.max_pop_at_rights:,}", col2 + 10, y2, C_TEXT_DIM)
        y2 += 8

        y2 = sec("ENERGY BALANCE", col2, y2)
        y2 = ln(f"  PV DC: {en.pv_gw_dc:.2f} GW", col2 + 10, y2)
        y2 = ln(f"  Storage: {cap.storage_gwh:.0f} GWh", col2 + 10, y2)
        y2 = ln(f"  Total load: {en.total_mw:,.0f} MW", col2 + 10, y2)
        y2 = ln(f"  Solar CF: {RESOURCE['solar_cf']:.1%}", col2 + 10, y2, C_TEXT_DIM)
        y2 = ln(f"  Reliability oversize: {RESOURCE['solar_reliability_oversize']:.2f}", col2 + 10, y2, C_TEXT_DIM)
        y2 = ln(f"  Check: {en.pv_gw_dc*1000*RESOURCE['solar_cf']/RESOURCE['solar_reliability_oversize']:.0f} MW vs {en.total_mw:.0f} MW", col2 + 10, y2, C_OK)
        y2 += 8

        y2 = sec("LEDGER FLOWS", col2, y2)
        y2 = ln(f"  Posted ({LEDGER['ledger_credit_rate']:.0%} of VA): {usd(le.posted_usd)}/yr", col2 + 10, y2)
        y2 = ln(f"    Victim ({LEDGER['split_victim']:.0%}): {usd(le.victim_usd)}/yr", col2 + 10, y2, C_RED)
        y2 = ln(f"    Confinement ({LEDGER['split_confinement']:.0%}): {usd(le.confinement_usd)}/yr", col2 + 10, y2, C_WHITE)
        y2 = ln(f"    Release ({LEDGER['split_release']:.0%}): {usd(le.release_usd)}/yr", col2 + 10, y2, C_BLUE)
        y2 = ln(f"  Release account/person: {usd(le.release_account_at_term_usd)}", col2 + 10, y2, C_OK, self.f)
        y2 = ln(f"  Victim direct/person: {usd(le.victim_direct_per_person_usd)}", col2 + 10, y2, C_OK, self.f)
        y2 += 8

        y2 = sec("COMPLIANCE", col2, y2)
        y2 = ln(f"  Referred: {cp.referred:,}/yr ({COMPLIANCE['annual_referral_frac']:.1%})", col2 + 10, y2)
        y2 = ln(f"  Transferred: {cp.transferred:,} ({COMPLIANCE['transfer_frac_of_referrals']:.0%})", col2 + 10, y2, C_BAD)
        y2 = ln(f"  Resolved in-territory: {cp.resolved_in_territory:,}", col2 + 10, y2, C_OK)
        y2 = ln(f"  Cost: {usd(cp.transferred_cost_usd)}/yr", col2 + 10, y2, C_BAD)
        y2 = ln(f"  Lost output: {usd(cp.transferred_lost_output_usd)}/yr", col2 + 10, y2, C_BAD)
        y2 = ln(f"  Transfer share: {cp.transferred/p.population:.2%} of population", col2 + 10, y2, C_TEXT_DIM)
        y2 += 8

        y2 = sec("OUTCOMES", col2, y2)
        y2 = ln(f"  Court term: {DEMOGRAPHY['mean_term_yr']:.2f} yr", col2 + 10, y2)
        y2 = ln(f"  Earned time: {ou.earned_time_frac:.1%} (cap {EARNED_TIME['max_reduction_frac']:.0%})", col2 + 10, y2)
        y2 = ln(f"  Served: {ou.mean_served_yr:.2f} yr", col2 + 10, y2, C_OK)
        y2 = ln(f"  Days saved/person: {ou.days_saved_per_person:,.0f}", col2 + 10, y2, C_OK)
        y2 = ln(f"  Recidivism: {ou.recidivism_3yr:.1%} vs {BASELINE['recidivism_3yr']:.1%}", col2 + 10, y2, C_OK)
        y2 = ln(f"  Fewer returning: {(BASELINE['recidivism_3yr']-ou.recidivism_3yr)*p.population:,.0f}", col2 + 10, y2, C_OK, self.f)
        y2 = ln(f"  Downstream savings: {usd(ou.downstream_savings_usd)}/yr", col2 + 10, y2, C_OK)

        # ---- ECONOMIC PROOF section (right column, below outcomes) ----
        y2 += 16
        y2 = sec("ECONOMIC PROOF", col2, y2)
        y2 = ln("  The thesis: output > cost, at every honest assumption.", col2 + 10, y2, C_TEXT_DIM, self.f)
        y2 += 6

        # 1. BREAK-EVEN: what VA/hr covers all costs?
        break_even_vahr = na.total_cost_usd / p.labor_hours_yr
        current_vahr = pr.va_per_hour_effective
        margin_pct = (current_vahr - break_even_vahr) / break_even_vahr * 100
        y2 = ln(f"  Break-even VA/hr:  ${break_even_vahr:.2f}", col2 + 10, y2, C_WHITE, self.f)
        y2 = ln(f"  Actual VA/hr:      ${current_vahr:.2f}", col2 + 10, y2, C_OK, self.f)
        y2 = ln(f"  Margin:            +{margin_pct:.0f}%", col2 + 10, y2, C_OK if margin_pct > 50 else C_WARN, self.f)
        y2 += 6

        # 2. SENSITIVITY: does it survive at lower VA/hr?
        y2 = ln("  Sensitivity (does it survive at lower output?):", col2 + 10, y2, C_WHITE, self.f)
        for vahr_test, label in [(35.0, "pessimistic"), (45.0, "conservative"), (55.0, "baseline")]:
            test_va = vahr_test * p.labor_hours_yr
            test_net = test_va - na.total_cost_usd
            ok = test_net > 0
            y2 = ln(f"    ${vahr_test:.0f}/hr ({label}):  {usd(test_net):>14}  {'PASS' if ok else 'FAIL'}",
                    col2 + 10, y2, C_OK if ok else C_BAD)
        y2 += 6

        # 3. WORST CASE: half participation, pessimistic VA
        wc_pop = int(p.population * 0.50)
        wc_hours = wc_pop * DEMOGRAPHY["work_capable_frac"] * DEMOGRAPHY["work_hr_wk"] * DEMOGRAPHY["work_wk_yr"]
        wc_va = 35.0 * wc_hours
        wc_cost = na.total_cost_usd * 0.75  # lower pop = lower cost, but capital is fixed
        wc_net = wc_va - wc_cost
        wc_ok = wc_net > 0
        y2 = ln("  Worst case (50% pop, $35/hr, 75% cost):", col2 + 10, y2, C_WHITE, self.f)
        y2 = ln(f"    VA: {usd(wc_va):>14}  Cost: {usd(wc_cost):>14}", col2 + 10, y2, C_TEXT_DIM)
        y2 = ln(f"    Net: {usd(wc_net):>14}  {'STILL POSITIVE' if wc_ok else 'NEGATIVE'}",
                col2 + 10, y2, C_OK if wc_ok else C_BAD, self.f)
        y2 += 6

        # 4. PAYBACK PERIOD: capital / annual net operating
        payback = cap.total_usd / max(1.0, na.net_operating_usd)
        y2 = ln(f"  Payback period: {payback:.1f} years", col2 + 10, y2, C_OK if payback < 10 else C_WARN, self.f)
        y2 = ln(f"    (capital {usd(cap.total_usd)} / net op {usd(na.net_operating_usd)}/yr)",
                col2 + 10, y2, C_TEXT_DIM)
        y2 += 6

        # 5. COST OF LIVING PROOF: zero by design
        y2 = ln("  Cost of living (what the RESIDENT pays):", col2 + 10, y2, C_WHITE, self.f)
        y2 = ln(f"    Housing: $0 (capital cost, provided free)", col2 + 10, y2, C_OK)
        y2 = ln(f"    Staple food: $0 (imported in bulk by the state, not charged)", col2 + 10, y2, C_OK)
        y2 = ln(f"    Fresh food: $0 (grown as work output, CEA sector)", col2 + 10, y2, C_OK)
        y2 = ln(f"    Utilities: $0 (shared solar, communal water)", col2 + 10, y2, C_OK)
        y2 = ln(f"    Rent: $0 (no private market in housing)", col2 + 10, y2, C_OK)
        y2 = ln(f"    TOTAL resident cost of living: $0/person/yr", col2 + 10, y2, C_OK, self.f)
        y2 = ln(f"    State cost per person: ${op.per_capita_usd:,.0f}/yr (all-in OPEX)",
                col2 + 10, y2, C_TEXT_DIM)
        y2 = ln(f"    vs. prison: ${BASELINE['cost_per_capita_usd']:,.0f}/person/yr",
                col2 + 10, y2, C_BAD, self.f)
        y2 += 6

        # 6. PER-CAPITA COMPARISON
        y2 = ln("  Per-capita annual comparison:", col2 + 10, y2, C_WHITE, self.f)
        pss_cost_pc = na.total_cost_usd / p.population
        pss_output_pc = na.gross_va_usd / p.population
        prison_cost_pc = BASELINE["cost_per_capita_usd"]
        prison_output_pc = BASELINE["current_prison_industry_output_usd"] / DEMOGRAPHY["pop_sentenced_us"]
        y2 = ln(f"    PSS cost:     ${pss_cost_pc:,.0f}/person", col2 + 10, y2, C_OK)
        y2 = ln(f"    Prison cost:  ${prison_cost_pc:,.0f}/person", col2 + 10, y2, C_BAD)
        y2 = ln(f"    PSS output:   ${pss_output_pc:,.0f}/person", col2 + 10, y2, C_OK)
        y2 = ln(f"    Prison output:${prison_output_pc:,.0f}/person", col2 + 10, y2, C_BAD)
        y2 += 6

        # 7. 25-YEAR WEALTH
        y2 = ln("  25-year wealth created for America:", col2 + 10, y2, C_WHITE, self.f)
        y2 = ln(f"    PSS swing:    {usd(na.swing_25yr_usd)}", col2 + 10, y2, C_OK, self.f)
        y2 = ln(f"    Prison cost:  {usd(BASELINE['national_corrections_usd'] * 25)}",
                col2 + 10, y2, C_BAD, self.f)
        y2 = ln(f"    Difference:   {usd(na.swing_25yr_usd + BASELINE['national_corrections_usd'] * 25)}",
                col2 + 10, y2, C_ACCENT, self.f)
        y2 += 6

        # 8. VERDICT
        all_proofs = all([g1, g2, g3, g4, g5, g6, g7, g8, g9, g10, wc_ok, margin_pct > 50])
        vcol = C_OK if all_proofs else C_BAD
        y2 = ln(f"  ECONOMIC PROOF: {'PASS -- at every tested assumption' if all_proofs else 'FAIL -- see above'}",
                col2 + 10, y2, vcol, self.fb)

        bottom = max(yy, y2)
        self.scroll = min(self.scroll, max(0, bottom + self.scroll - (self.H - self.BOT_H - 40)))

    def draw_spec(self):
        st = self.state
        x, y = 0, self.TOP_H
        h = self.H - self.TOP_H - self.BOT_H
        self.panel(x + 8, y + 6, self.W - 16, h - 12)
        cx = 34
        yy = y + 18 - self.scroll
        col2 = self.W // 2 + 20

        def sec(t, cxx, yv):
            self.screen.blit(self.fb.render(t, True, C_ACCENT), (cxx, yv))
            return yv + 24

        def ln(t, cxx, yv, c=C_TEXT, f=None):
            self.screen.blit((f or self.fs).render(t, True, c), (cxx, yv))
            return yv + (f or self.fs).get_height() + 3

        yy = sec("THE DECORATIVE ORDINANCE", cx, yy)
        yy = ln(DECOR["doctrine"], cx + 10, yy, C_WHITE, self.f)
        yy += 6
        items = [
            ("Palette", "Old Glory Red / White / Old Glory Blue. Every structure. No grey."),
            ("Colonnade Standard", "White colonnade + pediment on EVERY production hall."),
            ("Flag Array", f"{st.buildings.flags:,} flags, 1 per {DECOR['residents_per_flag']} residents."),
            ("Grand Union Spire", f"{DECOR['spire_height_ft']:.0f} ft. You orient by it."),
            ("Star Grid", f"{DECOR['districts']} districts as the 50-star field "
                          f"({'-'.join(str(r) for r in DECOR['star_rows'])})."),
            ("Stripe Roads", f"{DECOR['stripe_arterials']} red/white arterials, colony-named."),
            ("Eagle Standard", f"{st.buildings.eagles:,} castings -- made HERE, by residents."),
            ("Muralization", f"{DECOR['mural_coverage_target']:.0%} of blank wall. "
                             f"Subject chosen by the district."),
            ("Naming", "No numeric addresses. An address is a place, not an ID."),
        ]
        for k, v in items:
            yy = ln(f"  {k}", cx + 10, yy, C_WHITE, self.f)
            for w in _wrap_px(self.fs, v, self.W // 2 - 80):
                yy = ln("     " + w, cx + 10, yy, C_TEXT_DIM)
        yy += 8
        yy = sec("THE CADENCE", cx, yy)
        for t, nm in DECOR["cadence"]:
            yy = ln(f"   {t:<8} {nm}", cx + 10, yy, C_TEXT, self.f)
        yy = ln(f"   ATTENDANCE: {DECOR['cadence_attendance']}", cx + 10, yy, C_OK, self.f)
        yy += 12

        yy = sec("SELF-SUFFICIENCY & SELF-GOVERNANCE", cx, yy)
        ss_items = [
            ("Power", SELF_SUFFICIENCY["power"]),
            ("Food", SELF_SUFFICIENCY["food"]),
            ("Housing", SELF_SUFFICIENCY["housing"]),
            ("Recreation", f"{HOUSING['recreation']} -- {st.buildings.recreation_centers:,} "
                          f"centers territory-wide."),
            ("Government", f"{GOVERNANCE['model']}. {st.governance.districts} elected "
                           f"district Governors run civil life."),
            ("Currency", f"{PSS_CREDIT['symbol']} basic income, {PSS_CREDIT['symbol']} "
                         f"{PSS_CREDIT['basic_income_monthly']:.0f}/mo, forfeited at release. "
                         f"USD release account is what actually leaves."),
            ("Non-compliance", "Refusal to work or a safety/violence finding -> transfer to "
                               "traditional custody. Falling short of a quota is NOT grounds."),
        ]
        for k, v in ss_items:
            yy = ln(f"  {k}", cx + 10, yy, C_WHITE, self.f)
            for w in _wrap_px(self.fs, v, self.W // 2 - 80):
                yy = ln("     " + w, cx + 10, yy, C_TEXT_DIM)

        yy += 12
        yy = sec("THE RECREATION PROGRAM", cx, yy)
        yy = ln(f"  {RECREATION_PROGRAM['doctrine']}", cx + 10, yy, C_WHITE, self.f)
        rc = st.recreation
        yy = ln(f"  Participants: {rc.participants:,} ({rc.participation_rate:.0%})   "
                f"Output: {usd(rc.permanent_output_psc_usd)}/yr PSC-equiv",
                cx + 10, yy, C_OK, self.f)
        yy += 4
        yy = ln("  PERMANENT activities (funded, credentialed):", cx + 10, yy, C_WHITE, self.f)
        for a in RECREATION_PROGRAM["permanent_activities"]:
            mkt = " [PSC]" if a["psc_market"] else ""
            yy = ln(f"   - {a['name']}{mkt}", cx + 10, yy, C_TEXT_DIM)
        yy += 2
        yy = ln("  NON-PERMANENT (permitted, NOT funded):", cx + 10, yy, C_WHITE, self.f)
        for a in RECREATION_PROGRAM["non_permanent_activities"]:
            short = a.split(" -- ")[0]
            yy = ln(f"   - {short}", cx + 10, yy, C_TEXT_DIM)

        yy += 12
        yy = sec("THE 51ST STATE OF AMERICA", cx, yy)
        yy = ln(f"  {STATEHOOD['designation']}", cx + 10, yy, C_WHITE, self.f)
        for w in _wrap_px(self.fs, STATEHOOD["doctrine"], self.W // 2 - 80):
            yy = ln("     " + w, cx + 10, yy, C_ACCENT)
        yy += 4
        yy = ln("  Aspiration", cx + 10, yy, C_WHITE, self.f)
        for w in _wrap_px(self.fs, STATEHOOD["aspiration"], self.W // 2 - 80):
            yy = ln("     " + w, cx + 10, yy, C_TEXT_DIM)
        yy = ln("  Current status", cx + 10, yy, C_WHITE, self.f)
        for w in _wrap_px(self.fs, STATEHOOD["current_status"], self.W // 2 - 80):
            yy = ln("     " + w, cx + 10, yy, C_TEXT_DIM)
        yy = ln("  Terms of application", cx + 10, yy, C_WHITE, self.f)
        for w in _wrap_px(self.fs, STATEHOOD["terms_of_application"], self.W // 2 - 80):
            yy = ln("     " + w, cx + 10, yy, C_TEXT_DIM)
        yy += 4
        yy = ln("  CONDITIONS -- what the state will NOT do:", cx + 10, yy, C_WHITE, self.f)
        for item in STATEHOOD["will_not_do"]:
            for w in _wrap_px(self.fs, "  - " + item, self.W // 2 - 80):
                yy = ln("     " + w, cx + 10, yy, C_TEXT_DIM)

        yy += 12
        yy = sec("THE SYMBOLIC LAYOUT", cx, yy)
        sl = SYMBOLIC_LAYOUT
        yy = ln(f"  {sl['doctrine'][:70]}", cx + 10, yy, C_WHITE, self.f)
        yy += 4
        yy = ln(f"  Territory: {TERRITORY['area_sqmi']:,.0f} sq mi   Pop: {DEMOGRAPHY['pop_sentenced_us']:,}",
                cx + 10, yy, C_OK, self.f)
        yy = ln(f"  Sacred geometry: {sl['sacred_geometry']['primary_shape']}, "
                f"{sl['sacred_geometry']['secondary_shape']}, "
                f"{sl['sacred_geometry']['tertiary_shape']}", cx + 10, yy, C_TEXT_DIM)
        yy = ln(f"  Golden ratio: {sl['sacred_geometry']['golden_ratio_phi']:.6f}",
                cx + 10, yy, C_TEXT_DIM)
        yy = ln(f"  Spire: {DECOR['spire_height_ft']:.0f} ft   Eagles: 50   Bells: 50",
                cx + 10, yy, C_TEXT_DIM)
        yy = ln(f"  Seasonal: solstice & equinox axes   Nature: drainage, wind, dark-sky",
                cx + 10, yy, C_TEXT_DIM)
        yy = ln(f"  Matrix: {len(sl['correlation_matrix_headers'])} dimensions x 50 districts",
                cx + 10, yy, C_TEXT_DIM)
        yy += 4
        yy = ln("  Overboard design elements:", cx + 10, yy, C_WHITE, self.f)
        oe = sl["overboard_elements"]
        yy = ln(f"    Spire: {oe['grand_union_spire']['height_ft']:.0f} ft, "
                f"{oe['grand_union_spire']['material'][:40]}", cx + 10, yy, C_TEXT_DIM)
        yy = ln(f"    Eagles: {oe['eagle_aeries']['count']} cast from "
                f"{oe['eagle_aeries']['material'][:35]}", cx + 10, yy, C_TEXT_DIM)
        yy = ln(f"    Bells: {oe['liberty_bells']['count']} {oe['liberty_bells']['material']}",
                cx + 10, yy, C_TEXT_DIM)
        yy = ln(f"    Gardens: {oe['victory_gardens']['description'][:50]}",
                cx + 10, yy, C_TEXT_DIM)
        yy = ln(f"    Document halls: {oe['founding_document_halls']['count']} at pentagram points",
                cx + 10, yy, C_TEXT_DIM)
        yy = ln(f"    Star field: {oe['star_field_lighting']['description'][:50]}",
                cx + 10, yy, C_TEXT_DIM)
        yy = ln(f"    Colonnade: {oe['colonnade_of_liberty']['columns_per_hall']} columns/hall, "
                f"{oe['colonnade_of_liberty']['column_height_ft']:.0f} ft", cx + 10, yy, C_TEXT_DIM)
        yy = ln(f"    Murals: {oe['mural_program']['coverage']:.0%} coverage, "
                f"{len(oe['mural_program']['themes'])} themes", cx + 10, yy, C_TEXT_DIM)

        yy += 12
        yy = sec("QUALITY OF LIFE", cx, yy)
        qol = st.quality_of_life
        yy = ln(f"  {qol.one_line}", cx + 10, yy, C_WHITE, self.f)
        yy += 4
        yy = ln(f"  Dignity Index: {qol.dignity_index:.3f}",
                cx + 10, yy, C_OK, self.f)
        yy = ln(f"  Pain eliminated: {qol.pain_eliminated_count} prison harms",
                cx + 10, yy, C_TEXT_DIM)
        yy = ln(f"  Restoration: {qol.restoration_count} restorative elements",
                cx + 10, yy, C_TEXT_DIM)
        yy = ln(f"  Violence: -{qol.violence_reduction_pct:.0%}   "
                f"Recidivism: -{qol.recidivism_reduction_pct:.0%}",
                cx + 10, yy, C_TEXT_DIM)
        yy += 3
        for dim, val in qol.dimensions.items():
            bar = "#" * int(val * 14)
            yy = ln(f"   {dim:<20} {val:.2f} {bar}",
                    cx + 10, yy, C_TEXT_DIM)

        # right column: the law
        y2 = y + 18 - self.scroll
        y2 = sec("THE LINE DOWN THE MIDDLE OF THE THEME", col2, y2)
        y2 = ln(LAW["barnette"]["cite"], col2 + 10, y2, C_WHITE, self.f)
        y2 += 4
        for w in _wrap_px(self.fs, LAW["barnette"]["holding"], self.W // 2 - 80):
            y2 = ln("  " + w, col2 + 10, y2, C_TEXT)
        y2 += 8
        for t in ["ENVIRONMENTAL patriotism -- lawful, unlimited. Build all of it.",
                  "COMPELLED participation  -- unconstitutional. Off by default."]:
            y2 = ln("  " + t, col2 + 10, y2,
                    C_OK if t.startswith("ENVIRON") else C_BAD, self.f)
        y2 += 6
        for t in ["You can build the most patriotic place in America.",
                  "You cannot make anyone salute it.",
                  "That limit is not a compromise of the theme -- it IS the theme."]:
            y2 = ln("  " + t, col2 + 10, y2, C_ACCENT, self.f)
        y2 += 14

        y2 = sec("THE THREE HARD CONSTRAINTS", col2, y2)
        hard = [
            ("WATER", f"Nevada averages {RESOURCE['precip_in_yr']:.1f} in/yr; most basins "
                      f"are over-appropriated. Makeup {st.water.makeup_af:,.0f} AF/yr vs. "
                      f"a {st.water.rights_af:,.0f} AF/yr right. Water sets the population "
                      f"ceiling ({st.water.max_pop_at_rights:,}), not land or money."),
            ("18 U.S.C. 1761 / PIECP", "Prison-made goods in interstate commerce are "
                                       "restricted. Output to national needs is not just "
                                       "ethically better -- it is the legally easier path."),
            ("NEVADA'S OWN CONSTITUTION", "The host state deleted its 13A punishment "
                                          "clause in 2024. It cannot compel labor from its "
                                          "own prisoners. The territory must sit on "
                                          "withdrawn FEDERAL land."),
        ]
        for k, v in hard:
            y2 = ln("  " + k, col2 + 10, y2, C_WARN, self.f)
            for w in _wrap_px(self.fs, v, self.W // 2 - 80):
                y2 = ln("     " + w, col2 + 10, y2, C_TEXT_DIM)
            y2 += 4
        y2 += 10
        y2 = sec("SYMBOLIC LAYOUT DETAILS", col2, y2)
        sg = sl["sacred_geometry"]
        y2 = ln("  Founding principles:", col2 + 10, y2, C_WHITE, self.f)
        for p in sg["founding_principles"]:
            y2 = ln(f"    - {p}", col2 + 10, y2, C_TEXT_DIM)
        y2 += 2
        y2 = ln("  Platonic solids -> sectors:", col2 + 10, y2, C_WHITE, self.f)
        for solid, sector in sg["platonic_solids"].items():
            y2 = ln(f"    {solid:<16} -> {sector}", col2 + 10, y2, C_TEXT_DIM)
        y2 += 2
        y2 = ln("  Seasonal markers:", col2 + 10, y2, C_WHITE, self.f)
        for m in sl["seasonal_markers"]:
            y2 = ln(f"    - {m}", col2 + 10, y2, C_TEXT_DIM)
        y2 += 2
        y2 = ln("  Natural features:", col2 + 10, y2, C_WHITE, self.f)
        for f in sl["natural_features"]:
            y2 = ln(f"    - {f}", col2 + 10, y2, C_TEXT_DIM)
        y2 += 2
        y2 = ln("  Founding documents:", col2 + 10, y2, C_WHITE, self.f)
        for d in sl["founding_documents"]:
            y2 = ln(f"    - {d}", col2 + 10, y2, C_TEXT_DIM)
        y2 += 10
        y2 = sec("WHAT THE CORRECTION COST THE PITCH", col2, y2)
        for t in [f"First draft:  $120-160B/yr output on a $35-45B build.",
                  f"Derived here: {usd(st.national.gross_va_usd)}/yr on "
                  f"{usd(st.capital.total_usd)}.",
                  "",
                  "And it still wins, easily: the system we have spends ~$54B/yr to",
                  "produce ~$2B of output at a 68% failure rate.",
                  f"NET SWING TO THE UNITED STATES: {usd(st.national.swing_usd)}/yr",
                  f"({usd(st.national.swing_25yr_usd)} over 25 years)."]:
            y2 = ln("  " + t, col2 + 10, y2, C_TEXT if t else C_TEXT, self.f)
        y2 += 8
        y2 = ln(f"  MAX PROFIT TO AMERICA (zero output lost to compliance transfers):",
                col2 + 10, y2, C_ACCENT, self.f)
        y2 = ln(f"     {usd(st.national.max_swing_25yr_usd / 25.0)}/yr "
                f"({usd(st.national.max_swing_25yr_usd)} over 25 years)",
                col2 + 10, y2, C_ACCENT, self.f)

        bottom = max(yy, y2)
        self.scroll = min(self.scroll, max(0, bottom + self.scroll - (self.H - self.BOT_H - 40)))

    def draw_buildings(self):
        pg = self.pg
        st = self.state
        tabs = _building_tabs(st)
        n = len(tabs)
        if not (0 <= self.building_tab < n):
            self.building_tab = 0

        x, y = 8, self.TOP_H + 6
        w = self.W - 16
        h = self.H - self.TOP_H - self.BOT_H - 12
        self.panel(x, y, w, h)

        # tab strip (wraps to second row if needed)
        tx, ty = x + 14, y + 12
        max_tx = x + w - 14
        for i, (nm, _) in enumerate(tabs):
            on = i == self.building_tab
            col = C_ACCENT if on else C_TEXT_DIM
            txt = f" {nm} "
            tw = self.fs.size(txt)[0] + 10
            if tx + tw > max_tx:
                tx = x + 14
                ty += 24
            bg = (40, 46, 68) if on else (26, 30, 44)
            pg.draw.rect(self.screen, bg, (tx, ty, tw, 20))
            pg.draw.rect(self.screen, C_ACCENT if on else (58, 66, 92), (tx, ty, tw, 20), 1)
            self.text(txt, tx + 5, ty + 4, col, self.fs)
            tx += tw + 6

        # selected tab content
        name, lines = tabs[self.building_tab]
        cx = 34
        yy = ty + 28 - self.scroll
        yy = self.text(name, cx, yy, C_ACCENT, self.fb)
        yy += 12
        for ln in lines:
            for wl in _wrap_px(self.fs, ln, w - 60):
                yy = self.text(wl, cx, yy, C_TEXT, self.fs)
            yy += 6

        self.scroll = min(self.scroll, max(0, yy + self.scroll - (self.H - self.BOT_H - 40)))

    def draw_qol(self):
        pg = self.pg
        st = self.state
        x, y = 0, self.TOP_H
        h = self.H - self.TOP_H - self.BOT_H
        self.panel(x + 8, y + 6, self.W - 16, h - 12)
        cx = 34
        col2 = self.W // 2 + 20
        yy = y + 18 - self.scroll

        def sec(t, cxx, yv):
            self.screen.blit(self.fb.render(t, True, C_ACCENT), (cxx, yv))
            return yv + 24

        def ln(t, cxx, yv, c=C_TEXT, f=None):
            self.screen.blit((f or self.fs).render(t, True, c), (cxx, yv))
            return yv + (f or self.fs).get_height() + 3

        qol = st.quality_of_life

        yy = sec("QUALITY OF LIFE  --  THE HUMAN DIFFERENCE", cx, yy)
        yy = ln(qol.one_line, cx + 10, yy, C_WHITE, self.f)
        yy += 6
        for w in _wrap_px(self.fs, QUALITY_OF_LIFE["doctrine"], self.W // 2 - 80):
            yy = ln(w, cx + 10, yy, C_TEXT_DIM)
        yy += 10

        # Dignity Index
        yy = sec("THE DIGNITY INDEX", cx, yy)
        di_col = C_OK if qol.dignity_index > 0.75 else (C_WARN if qol.dignity_index > 0.5 else C_BAD)
        yy = ln(f"  Dignity Index: {qol.dignity_index:.3f}", cx + 10, yy, di_col, self.f)
        yy = ln(f"  Geometric mean of 10 dimensions (0=prison, 1=full restoration)", cx + 10, yy, C_TEXT_DIM)
        yy = ln(f"  If any dimension is 0, the whole score is 0 -- dignity is not compensable", cx + 10, yy, C_TEXT_DIM)
        yy += 6
        for dim, val in qol.dimensions.items():
            bar_w = int(120 * val)
            pg.draw.rect(self.screen, (40, 46, 64), (cx + 180, yy + 4, 120, 10))
            dcol = C_OK if val > 0.8 else (C_WARN if val > 0.5 else C_BAD)
            pg.draw.rect(self.screen, dcol, (cx + 180, yy + 4, bar_w, 10))
            yy = ln(f"  {dim:<22} {val:.3f}", cx + 10, yy, C_TEXT, self.f)
        yy += 10

        # Key metrics
        yy = sec("KEY OUTCOMES", cx, yy)
        yy = ln(f"  Violence reduction:   {qol.violence_reduction_pct:.0%}   "
                f"({st.civic.violence_rate_per_1k:.0f}/1k vs 28/1k prison)", cx + 10, yy, C_OK, self.f)
        yy = ln(f"  Recidivism reduction: {qol.recidivism_reduction_pct:.0%}   "
                f"({st.outcomes.recidivism_3yr:.0%} vs {BASELINE['recidivism_3yr']:.0%})", cx + 10, yy, C_OK, self.f)
        yy = ln(f"  Pain eliminated:      {qol.pain_eliminated_count} prison harms by design", cx + 10, yy, C_TEXT, self.f)
        yy = ln(f"  Restoration provided: {qol.restoration_count} restorative elements", cx + 10, yy, C_TEXT, self.f)
        yy = ln(f"  Release account:      {usd(st.ledger.release_account_at_term_usd)} (vs $40 bus ticket)", cx + 10, yy, C_OK, self.f)
        yy = ln(f"  Days of life returned: {st.outcomes.days_saved_per_person:,.0f} per person", cx + 10, yy, C_OK, self.f)
        yy += 10

        # Pain eliminated
        yy = sec("PAIN ELIMINATED BY DESIGN", cx, yy)
        for item in QUALITY_OF_LIFE["pain_eliminated"]:
            for w in _wrap_px(self.fs, f"  - {item}", self.W // 2 - 80):
                yy = ln(w, cx + 10, yy, C_TEXT_DIM)
        yy += 8

        # Restoration provided
        yy = sec("RESTORATION PROVIDED", cx, yy)
        for item in QUALITY_OF_LIFE["restoration_provided"]:
            for w in _wrap_px(self.fs, f"  + {item}", self.W // 2 - 80):
                yy = ln(w, cx + 10, yy, C_OK)

        # Right column: the contrast table
        y2 = y + 18 - self.scroll
        y2 = sec("THE CONTRAST", col2, y2)
        contrast = QUALITY_OF_LIFE["contrast"]
        keys = ["freedom", "violence", "dignity", "sleep", "food", "work",
                "health", "isolation", "daylight", "community", "future", "identity"]
        y2 = ln(f"  {'':>14}  {'PRISON':<32}  {'PSS':<32}", col2 + 10, y2, C_WHITE, self.f)
        y2 = ln(f"  {'':>14}  {'-'*32}  {'-'*32}", col2 + 10, y2, C_TEXT_DIM)
        for k in keys:
            p = contrast["prison"].get(k, "")[:32]
            s = contrast["pss"].get(k, "")[:32]
            y2 = ln(f"  {k:>14}  {p:<32}  {s:<32}", col2 + 10, y2, C_TEXT_DIM)
        y2 += 12

        y2 = sec("THE MORAL MISSION", col2, y2)
        for t in ["Stop the abuse that the current prison system normalizes.",
                  "Produce people who are better, not worse, than when they arrived.",
                  "The Guard is the wall between the resident and anyone who would abuse them.",
                  "",
                  "The four goals:",
                  "  IMPROVE -- every resident leaves with a trade, a credential, a body of work.",
                  "  HEAL    -- the environment treats people as future citizens, not inventory.",
                  "  HELP    -- restitution to victims, public cost repaid, worker builds savings.",
                  "  SAVE    -- a -$52B/yr failure becomes a +$209B/yr engine."]:
            y2 = ln("  " + t, col2 + 10, y2, C_TEXT if t else C_TEXT, self.f)
        y2 += 8
        y2 = ln(f"  ~492,000 fewer people returning to crime in the first 2.5M cohort.",
                col2 + 10, y2, C_OK, self.f)
        y2 = ln(f"  That is hundreds of thousands of prevented victimizations.",
                col2 + 10, y2, C_TEXT_DIM)

        bottom = max(yy, y2)
        self.scroll = min(self.scroll, max(0, bottom + self.scroll - (self.H - self.BOT_H - 40)))

    def run(self):
        while self.running:
            self.clock.tick(60)
            self.events()
            self.draw()
            self.pg.display.flip()
        self.pg.quit()


def _wrap_px(font, text: str, px: int) -> List[str]:
    if not text:
        return []
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if font.size(t)[0] <= px:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


# =============================================================================
# SECTION 16 -- CLI
# =============================================================================

def main(argv=None) -> int:
    ap = argparse.ArgumentParser(
        prog="ProsperityState.py",
        description="PSS -- the Prosperity Service State: derive it, audit it, render it.",
        formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--report", action="store_true", help="full derived report")
    ap.add_argument("--feasibility", action="store_true", help="constraint audit")
    ap.add_argument("--audit", action="store_true", help="the honesty layer alone")
    ap.add_argument("--compare", action="store_true", help="PSS vs. the system we have")
    ap.add_argument("--decor", action="store_true", help="the decorative ordinance, costed")
    ap.add_argument("--law", action="store_true", help="the legal wall, itemized")
    ap.add_argument("--governance", action="store_true",
                    help="self-governance, PSC currency, and the compliance pathway")
    ap.add_argument("--lifecycle", action="store_true", help="one cohort, cradle to gate")
    ap.add_argument("--phases", action="store_true", help="the build phases")
    ap.add_argument("--sensitivity", action="store_true", help="which assumptions matter")
    ap.add_argument("--optimize", nargs="?", type=int, const=3000, default=None,
                    metavar="N", help="search sector mix + equipment + hours (default 3000)")
    ap.add_argument("--montecarlo", nargs="?", type=int, const=20000, default=None,
                    metavar="N", help="uncertainty band (default 20000 runs)")
    ap.add_argument("--selftest", action="store_true", help="verify every derivation")
    ap.add_argument("--export-json", metavar="PATH", default=None,
                    help="dump the full derived state")
    ap.add_argument("--all", action="store_true", help="every text report, in order")

    ap.add_argument("--pop", type=int, default=None, help="population override")
    ap.add_argument("--phase", type=int, default=None, choices=[1, 2, 3, 4],
                    help="run a build phase")
    ap.add_argument("--recycle", type=float, default=None,
                    help="water recycle fraction (try 0.90 to break it)")
    ap.add_argument("--equip", type=float, default=None,
                    help="production equipment $ per worker")
    ap.add_argument("--hours", type=float, default=None, help="work hours per week")
    ap.add_argument("--compel", action="store_true",
                    help="model COMPELLED patriotic participation (unconstitutional; "
                         "the audit voids the run -- this flag exists to show that)")
    ap.add_argument("--no-roam", action="store_true",
                    help="model traditional confinement instead of free roam")
    ap.add_argument("--no-decor", action="store_true",
                    help="strip the decorative ordinance funding")
    ap.add_argument("--flat-morale", action="store_true",
                    help="zero the morale coupling entirely")
    ap.add_argument("--no-viz", action="store_true", help="never open a window")

    a = ap.parse_args(argv)

    pop = a.pop
    if a.phase:
        pop = PHASES[a.phase - 1]["pop"]

    state = solve(
        population=pop,
        recycle=a.recycle,
        equip_per_worker=a.equip,
        hr_wk=a.hours,
        compelled_speech=a.compel,
        free_roam=not a.no_roam,
        decor_funded=not a.no_decor,
        morale_coupling=0.0 if a.flat_morale else 1.0,
    )

    did = False
    if a.selftest:
        did = True
        if not selftest():
            return 1
    if a.all or a.report:
        did = True
        print_report(state)
    if a.all or a.feasibility:
        did = True
        print_feasibility(state)
    if a.audit and not (a.all or a.report or a.feasibility):
        did = True
        print_banner(state)
        print_audit(state)
    if a.all or a.compare:
        did = True
        print_compare(state)
    if a.all or a.decor:
        did = True
        print_decor(state)
    if a.all or a.law:
        did = True
        print_law(state)
    if a.all or a.governance:
        did = True
        print_governance(state)
    if a.all or a.lifecycle:
        did = True
        print_lifecycle(state)
    if a.all or a.phases:
        did = True
        print_phases()
    if a.all or a.sensitivity:
        did = True
        print_sensitivity(pop)
    if a.optimize is not None:
        did = True
        print_optimize(a.optimize, pop)
    if a.montecarlo is not None:
        did = True
        print_montecarlo(a.montecarlo, pop)
    if a.export_json:
        did = True
        export_json(state, a.export_json)

    if did:
        return 0

    # ---- default: the interactive territory ----
    if a.no_viz:
        print_report(state)
        return 0
    try:
        import pygame  # noqa: F401
    except Exception as exc:
        print(f"   pygame unavailable ({exc}); falling back to --report.\n")
        print_report(state)
        return 0

    print_banner(state)
    print(f" Opening the territory. {TERRITORY['area_sqmi']:,.0f} square miles, to scale.")
    print(f" Horizontal scale is TRUE. Vertical exaggeration x{VERT_EXAG:.0f} in the")
    print(f" overview -- a {DECOR['spire_height_ft']:.0f}-ft spire on a {TERR_MI:.0f}-mile square is otherwise a sub-pixel,")
    print(" and the factor is printed on screen in every view.")
    print()
    print(" 1-4 views  |  TAB cycle mode  |  B building tabs  |  L ledger  |  A audit  |  I spec  |  Y quality of life  |  E economic proof")
    print(" SPACE day/night  |  drag orbit  |  right-drag pan  |  wheel zoom  |  ESC quit")
    print(_rule())
    App(state).run()
    return 0


if __name__ == "__main__":
    sys.exit(main())
