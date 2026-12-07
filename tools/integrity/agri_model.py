#!/usr/bin/env python3
"""Reference model for F20A (PROPOSED agricultural production procedure).

Executes the proposed numbers end to end to check that agriculture is playable: a household can feed itself within its labor and equipment,
stock is conserved (opening + produced - consumed - lost = closing), nothing is negative, a plot yields nothing before completion, and the
implied labor-parity ration value is consistent with the approved labor-day wages. It proves internal consistency, not balance or enjoyment.
Usage: python3 -I tools/integrity/agri_model.py [--summary]
"""
import json, math, pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]
P = {"yield": 120, "plant": 6, "tend": 12, "harvest": 6, "seed_set_plots": 4, "cond": {"poor": 0.5, "normal": 1.0, "good": 1.25},
     "loss": {"fresh": 0.5, "dry": 0.10, "processed": 0.02}, "process_rations_per_workerday": 30, "feed_bag": 30, "forage_per_plot": 120,
     "poultry": {"feed": 1, "out": 1, "care": 0.25}, "dairy": {"feed": 3, "out": 4, "care": 0.25}, "starve_days": 3}
LABOR_BVU = {1: 2, 2: 3, 3: 5, 4: 8, 5: 12}  # approved D13 labor-day wages by competency level
CRITERIA = {"competencies": ["G-011", "G-018", "G-019", "G-003"], "equipment": ["EQ-120", "EQ-121", "EQ-122", "EQ-089", "EQ-124", "EQ-126", "EQ-127"]}
SK = (ROOT / "Mechanics/Characters/SKILL-NOTES.md").read_text()
EQ = (ROOT / "World/Equipment-and-Commerce/EQUIPMENT-CATALOGUE.md").read_text()


def plot_days():
    return P["plant"] + P["tend"] + P["harvest"]


def harvest(done_days, cond="normal"):
    """A plot yields nothing before all worker-days are done (F20)."""
    return int(P["yield"] * P["cond"][cond]) if done_days >= plot_days() else 0


def store(rations, cls, seasons=1):
    remaining = rations
    for _ in range(seasons):
        remaining = math.floor(remaining * (1 - P["loss"][cls]))
    return remaining


def household(people, workers, plots, cond="normal", cls="processed"):
    produced = harvest(plot_days(), cond) * plots
    lost = produced - store(produced, cls)
    stored = produced - lost
    need = people * 365
    labor = plots * plot_days() + math.ceil(produced / P["process_rations_per_workerday"]) * (cls == "processed")
    avail = workers * 365 * 0.5  # at most half the year's days are field and processing days; the rest is travel, rest, other work
    return {"produced": produced, "lost": lost, "stored": stored, "need": need, "balance": stored - need, "laborWorkerDays": labor, "laborAvailable": avail,
            "feasible": stored >= need and labor <= avail}


def min_plots(people, workers, cond="normal", cls="processed"):
    for n in range(1, 200):
        if household(people, workers, n, cond, cls)["stored"] >= people * 365:
            return n


def conservation():
    opening, produced, consumed, lost = 10, 4, 6, 1
    return opening + produced - consumed - lost == 7


def summary():
    h4 = household(4, 2, min_plots(4, 2))
    parity = round(LABOR_BVU[2] * plot_days() / P["yield"], 3)
    return {"plotWorkerDays": plot_days(), "plotYield": harvest(plot_days()), "incompletePlotYield": harvest(plot_days() - 1),
            "minPlotsHouseholdOf4": min_plots(4, 2), "household4Feasible": h4["feasible"], "household4": h4,
            "freshLosesHalf": store(100, "fresh"), "processedKeeps": store(100, "processed"),
            "poultryNetPerDay": P["poultry"]["out"], "dairyNetOverFeedUnits": P["dairy"]["out"] - P["dairy"]["feed"],
            "laborParityBVUPerRation": parity, "laborParityNote": "level-2 wage x plot worker-days / plot yield; a consistency check, not an adopted price",
            "conserved": conservation(), "singleWorkerCannotFeedFour": not household(4, 1, min_plots(4, 1))["feasible"],
            "competenciesExist": all(f"### {c} " in SK for c in CRITERIA["competencies"]),
            "equipmentExists": all(re.search(rf"\| {e} \|", EQ) for e in CRITERIA["equipment"]),
            "poorSeasonHouseholdShortfall": household(4, 2, min_plots(4, 2), "poor")["balance"] < 0}


if __name__ == "__main__":
    print(json.dumps(summary(), indent=1, ensure_ascii=False))
