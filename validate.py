"""Task 1 check: reference model of the specification (Python, not an HDL simulation)."""
import csv
from pathlib import Path

ROOT = Path(__file__).parent
FIELDS = ["reset", "enable", "input_a", "input_b"]


def model(row):
    """Return Y after a rising clock edge. Reject missing or non-binary inputs."""
    for f in FIELDS:
        v = (row.get(f) or "").strip()
        if v == "":
            raise ValueError(f"missing value for {f}")
        if v not in ("0", "1"):
            raise ValueError(f"{f}={v} is not 0 or 1")
    r, e, a, b = (int(row[f]) for f in FIELDS)
    return int((not r) and e and a and b)


def observe(row):
    try:
        return str(model(row))
    except ValueError as err:
        return f"REJECTED: {err}"


with open(ROOT / "input/practice-data.csv", newline="") as f:
    rows = list(csv.DictReader(f))

log, table = [], []
for row in rows:
    got = observe(row)
    ok = "PASS" if got == row["expected_output"] else "FAIL"
    table.append({**row, "model_output": got, "result": ok})
    log.append(f"{row['case_id']} R={row['reset']} E={row['enable']} A={row['input_a']} B={row['input_b']} "
               f"expected={row['expected_output']} observed={got} {ok}")

combos = {tuple(r[f] for f in FIELDS) for r in rows}
passed = sum(t["result"] == "PASS" for t in table)
log.append(f"Unique input combinations: {len(combos)}/16")
log.append(f"Truth table rows passed: {passed}/{len(rows)}")

base = dict(reset="0", enable="1", input_a="1", input_b="1")
cases = [
    ("T01", "Normal input: R=0 E=1 A=1 B=1", base, "1"),
    ("T02", "Missing input: input_b empty (synthetic)", {**base, "input_b": ""},
     "REJECTED: missing value for input_b"),
    ("T03", "Constraint violation: input_a=2 (synthetic)", {**base, "input_a": "2"},
     "REJECTED: input_a=2 is not 0 or 1"),
]
results = []
for tid, name, row, expected in cases:
    got = observe(row)
    ok = "PASS" if got == expected else "FAIL"
    results.append(dict(test_id=tid, test_case=name, expected=expected, observed=got,
                        pass_fail=ok, evidence="output/test_log.txt"))
    log.append(f"Validation {tid}: expected=[{expected}] observed=[{got}] {ok}")


def save(name, data):
    with open(ROOT / "output" / name, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(data[0]))
        w.writeheader()
        w.writerows(data)


save("truth-table.csv", table)
save("validation-results.csv", results)
(ROOT / "output/test_log.txt").write_text("\n".join(log) + "\n")
print("\n".join(log))
