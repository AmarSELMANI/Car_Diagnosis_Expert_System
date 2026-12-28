"""Answers the questionnaire in every possible way, as the interface does, and checks what can be reached.

Run from the project folder:  python -m unittest discover tests
"""
import json
import unittest

RULES = json.load(open("engine/rules.json", encoding="utf-8"))
QUESTIONS = json.load(open("engine/questions.json", encoding="utf-8"))


def holds(conditions, facts):
    return all(facts.get(k) in v if isinstance(v, list) else facts.get(k) == v for k, v in conditions.items())


def infer(facts):
    changed = True
    while changed:
        changed = False
        for rule in RULES:
            if holds(rule["conditions"], facts):
                for k, v in rule["conclusion"].items():
                    if k not in facts:
                        facts[k] = v
                        changed = True
    return facts


def walk(facts, asked):
    """Every problem reachable from here. The interface stops at the first one."""
    if "problem" in facts:
        return {facts["problem"]}
    for q in QUESTIONS:
        if q["id"] not in asked and holds(q.get("prerequisite", {}), facts):
            found = set()
            for option in q["options"]:
                found |= walk(infer({**facts, **option["fact"]}), asked | {q["id"]})
            return found
    return set()


class Reachability(unittest.TestCase):
    def test_every_problem_can_be_diagnosed(self):
        known = {r["conclusion"]["problem"] for r in RULES if "problem" in r["conclusion"]}
        self.assertEqual(known - walk({}, frozenset()), set())

    def test_every_main_symptom_can_lead_to_a_diagnosis(self):
        dead = [o["text"] for o in QUESTIONS[0]["options"] if not walk(infer(dict(o["fact"])), frozenset({"main_symptom"}))]
        self.assertEqual(dead, [])

    def test_no_rule_leads_nowhere(self):
        used = {k for r in RULES for k in r["conditions"]} | {"problem"}
        self.assertEqual([r["id"] for r in RULES if not set(r["conclusion"]) & used], [])

    def test_the_engine_agrees(self):
        from engine.inference_engine import run_inference
        self.assertEqual(run_inference({"smoke_exhaust": True, "overheating": True})["diagnosis"], "Blown Head Gasket")


if __name__ == "__main__":
    unittest.main()
