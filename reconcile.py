"""Synthetic ERP/MES reconciliation demonstration; no network or secrets."""
import json
import sys
from copy import deepcopy

ORDERS = [{"order": "WO-1001", "sku": "P-100", "planned": 500},
          {"order": "WO-1002", "sku": "P-200", "planned": 300}]
MAPPING = {"ITEM-A": "P-100", "ITEM-B": "P-200"}
EVENTS = [{"id": "E-01", "order": "WO-1001", "item": "ITEM-A", "finished": 470, "reject": 12},
          {"id": "E-02", "order": "WO-1002", "item": "ITEM-B", "finished": 290, "reject": 5},
          {"id": "E-03", "order": "WO-1001", "item": "ALIAS-A", "finished": 20, "reject": 0},
          {"id": "E-02", "order": "WO-1002", "item": "ITEM-B", "finished": 290, "reject": 5},
          {"id": "E-04", "order": "WO-1002", "item": "ITEM-A", "finished": 25, "reject": 0}]


def nonnegative_int(value):
    return type(value) is int and value >= 0


def reconcile(orders, mapping, events):
    master = {}
    for o in orders:
        if not o.get("order") or o["order"] in master or not o.get("sku") or not nonnegative_int(o.get("planned")):
            raise ValueError("ERP orders must have unique order IDs, SKU and non-negative integer plans")
        master[o["order"]] = o
    accepted = {key: 0 for key in master}
    seen, errors, valid = set(), [], 0
    for e in events:
        eid, order = e.get("id"), e.get("order")
        if not eid:
            reason = "Missing event ID"
        elif eid in seen:
            reason = "Duplicate event ID"
        else:
            seen.add(eid)
            if order not in master:
                reason = "Unknown ERP order"
            elif not mapping.get(e.get("item")):
                reason = "Unmapped source item"
            elif mapping[e["item"]] != master[order]["sku"]:
                reason = "Mapped SKU differs from order SKU"
            elif not nonnegative_int(e.get("finished")) or not nonnegative_int(e.get("reject")) or e["reject"] > e["finished"]:
                reason = "Invalid finished or reject quantity"
            else:
                valid += 1
                accepted[order] += e["finished"] - e["reject"]
                continue
        errors.append({"event": eid, "order": order, "reason": reason})
    rows = []
    for key, o in master.items():
        done = accepted[key]
        rows.append({"order": key, "sku": o["sku"], "planned": o["planned"], "accepted": done,
                     "shortage": max(0, o["planned"] - done), "excess": max(0, done - o["planned"])})
    return {"orders": rows, "valid_events": valid, "flagged_events": len(errors), "exceptions": errors}


def self_test():
    base = reconcile(ORDERS, MAPPING, EVENTS)
    assert base["valid_events"] == 2 and base["flagged_events"] == 3
    assert base["orders"][0]["accepted"] == 458 and base["orders"][0]["shortage"] == 42
    updated = reconcile(ORDERS, {**MAPPING, "ALIAS-A": "P-100"}, EVENTS)
    assert updated["orders"][0]["accepted"] == 478 and updated["flagged_events"] == 2
    invalid = deepcopy(EVENTS)
    invalid[0]["reject"] = 999
    assert reconcile(ORDERS, MAPPING, invalid)["orders"][0]["accepted"] == 0
    print("PASS: baseline, alias mapping, invalid quantity")


if __name__ == "__main__":
    if "--self-test" in sys.argv:
        self_test()
    else:
        print(json.dumps(reconcile(ORDERS, MAPPING, EVENTS), indent=2))
