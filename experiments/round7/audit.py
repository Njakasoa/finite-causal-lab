"""Targeted negative tests for the independent census checker; stdlib only."""
from copy import deepcopy
import json
from math import comb
from pathlib import Path
import time

from certificates.integer_matrix_spectrum import check_case, matrices, verify


def run():
    start = time.monotonic()
    data = json.loads((Path(__file__).with_name("certificate.json")).read_text())
    cases = []

    def rejected(name, mutation, whole=False, index=0):
        target = deepcopy(data if whole else data["cases"][index])
        mutation(target)
        try:
            if whole:
                verify(target)
            else:
                check_case(target, 7+index)
        except (ValueError, TypeError, KeyError):
            cases.append({"name": name, "rejected": True})
            return
        raise AssertionError("Tampering accepted: "+name)

    rejected("missing_case", lambda d: d["cases"].pop(), whole=True)
    rejected("empty_blocks_omitted", lambda d: d.update(empty_rows_and_columns_included=False), whole=True)
    rejected("wrong_entry_domain", lambda d: d.update(entry_domain="binary"))
    rejected("floating_separator", lambda d: d.update(separation_threshold=5.8))
    rejected("wrong_root", lambda d: d.update(optimal_norm_squared_interval=["5", "5"]))
    rejected("wrong_polynomial", lambda d: d["optimal_polynomial_ascending"].__setitem__(0, -15))
    rejected("wrong_characteristic", lambda d: d["minimal_types"][0]["gram_characteristic_ascending"].__setitem__(0, -15))
    rejected("wrong_matrix_sum", lambda d: d["minimal_types"][0]["matrix"][0].__setitem__(0, 1))
    rejected("repeated_type", lambda d: d["minimal_types"].append(deepcopy(d["minimal_types"][0])))
    rejected("missing_second_n8_type", lambda d: d["minimal_types"].pop(), index=1)
    rejected("wrong_orbit_count", lambda d: d["minimal_types"][0].update(multiplicity=35))
    rejected("wrong_coverage_count", lambda d: d.update(matrix_count=6434))
    rejected("wrong_exclusion_counter", lambda d: d["first_negative_minor_counts"].update({"0": 0}))
    enumeration = list(matrices(7))
    assert len(enumeration) == len(set(enumeration)) == comb(15, 8)
    assert all(len(a) == 9 and min(a) >= 0 and sum(a) == 7 for a in enumeration)
    assert (7, 0, 0, 0, 0, 0, 0, 0, 0) in enumeration
    assert (0, 0, 0, 0, 0, 0, 0, 0, 7) in enumeration
    return {"tampering_cases": cases, "rejected_count": len(cases),
            "enumeration_n7_unique_count": len(enumeration), "empty_blocks_present": True,
            "elapsed_seconds": time.monotonic()-start, "workers": 1}


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
