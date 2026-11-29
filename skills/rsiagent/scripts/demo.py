"""Exercise the RSIAgent protocol with scripted roles and public toy tasks."""

import json
from types import SimpleNamespace

from rsi import FrozenMemory, Protocol


class DemoHost:
    def run_actor(self, task, memory):
        family, value = task
        adjustment = next(
            (lesson["adjustment"] for lesson in memory if lesson["family"] == family),
            0,
        )
        if family == "offset" and value == 1:
            adjustment = 3  # Practice task exposes the rule.
        return SimpleNamespace(public={"answer": value + adjustment})

    def verify(self, task, public):
        family, value = task
        expected = value + (3 if family == "offset" else 0)
        return "PASS" if public["answer"] == expected else "FAIL"

    def consolidate(self, memory, task, candidate, verdict):
        family, value = task
        if verdict == "PASS" and all(lesson["family"] != family for lesson in memory):
            memory.append({"family": family, "adjustment": candidate.public["answer"] - value})
        return memory

    def curriculum_review(self, task, verdict, memory):
        return ["offset", 1] if verdict == "FAIL" else None


def main():
    host = DemoHost()
    protocol = Protocol(host)
    broad = protocol.broad_wave([["identity", 2], ["identity", 4]])
    target = ["offset", 2]
    before = protocol.evaluate(target, protocol.freeze())[1]
    after = protocol.deep(target, max_practices=1)
    frozen = protocol.freeze()
    holdout = ["offset", 7]
    baseline = protocol.evaluate(holdout, FrozenMemory.create([]))[1]
    evolved = protocol.evaluate(holdout, frozen)[1]
    print(json.dumps({
        "broad": broad,
        "target_before_practice": before,
        "target_after_practice": after,
        "holdout_baseline": baseline,
        "holdout_frozen": evolved,
        "memory_sha256": frozen.sha256,
    }, indent=2))
    if (broad, before, after, baseline, evolved) != (
        ["PASS", "PASS"], "FAIL", "PASS", "FAIL", "PASS"
    ):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
