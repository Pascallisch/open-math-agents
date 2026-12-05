"""Report the retirement of the independent theorist for every scheduler review."""
import json


def report(rounds=None, now=None):
    return {"action": "retired", "active": False, "next_round_due": False, "due_from": None}


if __name__ == "__main__":
    print(json.dumps(report()))
