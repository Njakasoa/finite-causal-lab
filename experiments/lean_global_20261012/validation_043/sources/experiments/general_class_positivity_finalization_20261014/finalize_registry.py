#!/usr/bin/env python3
"""Prepared local G040 registry integration; execute only after replay/review.

Only FCL-075 may change among the 262 claims. The 41 old formal milestones
and every manuscript record are preserved; the integral research goal stays open.
"""
from verify_final import (
    HERE, REPO, LOT, CERT, REGISTRY, BEFORE, STATUS, ENTRY_ID, PROOF_SHA256,
    check_math, check_script_review, read, require, sha, write_json,
)

OLD_OPEN_STATUS = (
    "restent ouverts : classification et positivité des classes obstructives, critère complet du noyau et formule pseudo-inverse, "
    "constantes des déficits inverse-puissance et correspondances complètes D6/générales/opérationnelles, "
    "récupération directe des cibles irrationnelles si requise séparément ; FCL-075 intégral non clos. "
    "La limite normique par classe est désormais compilée, sans égalité entre constantes de classes distinctes ni minimalité de période affirmée"
)
NEW_STATUS = [
    "G040 : noyau IG complet sur le véritable espace centré construit par l’incidence pondérée ; une énergie physique est finie exactement lorsque le profil annihile tout ce noyau, y compris supports singuliers et déconnectés ; sinon elle vaut +∞. Les contraintes de support et une vraie solution normale sont dérivées, sans inversibilité postulée",
    "G040 : pseudo-inverse de Moore–Penrose construite sur l’espace centré avec projection orthogonale ; les quatre équations de Penrose, les produits de projection et les adjoints sont compilés. La dichotomie énergie finie / +∞, la formule pseudo-inverse et tous les maximiseurs modulo le noyau sont prouvés",
    "G040 : l’énergie IG est nulle exactement pour le profil centré nul. Le minimum variationnel de classe est nul exactement quand une vraie graine de profil nul existe, sans graine minimisante, fibre faisable ou finitude postulées ; non-vacuité et référence canonique transportée sont construites",
    "G040 : pour D≥0, la classe est nulle exactement lorsqu’une taille q≥2mT de cette classe satisfait les deux divisibilités GH G032, équivalemment M_q=λ_q à une telle taille ; elle est strictement positive en leur absence. Une période commune positive, choisie avant les classes, conserve l’atteinte finie et la limite G039 et donne C_s=0 si et seulement si M_q=λ_q pour TOUT q assez grand de la classe, par récupération entière de profil exactement nul",
    "G040 : un unique terminal choisit les mêmes D, P et C_s avant toutes les classes et toutes les suites divergentes finalement congrues ; q³(M_q−λ_q)→C_s et les deux déficits inverse-puissance tensoriels scalés tendent vers T C_s. Les vrais dénominateurs sont positifs dès q≥1 ; le cas C_s=0 et l’exception matricielle sont inclus",
    "restent ouverts : raccord causal général FCL-073, FCL-075 intégral et identifications complètes D6/générales/opérationnelles, obligations arithmétiques historiques, hauteur/Presburger/corps minimal et antériorité. Une récupération directe des cibles irrationnelles peut rester une formalisation séparée ; aucune minimalité de période ni limite commune sans restriction de classe n’est affirmée",
]


def main():
    require(not (HERE / "registry_integration.json").exists(), "Registry integration record already exists")
    check_script_review()
    base, before, r, scope = check_math()
    require(REGISTRY.read_bytes() == BEFORE.read_bytes(), "Registry no longer equals the preserved G039 baseline")
    data = read(REGISTRY)
    claim = next(c for c in data["claims"] if c["id"] == "FCL-075")
    original_claim = next(c for c in before["claims"] if c["id"] == "FCL-075")
    require(claim["status"][-1] == OLD_OPEN_STATUS, "Exact last G039 obligations line differs")
    claim["status"].pop()
    claim["status"].extend(NEW_STATUS)
    evidence = [f"formal/degree_six/DegreeSix/{module}.lean" for module in PROOF_SHA256]
    evidence += [str(path.relative_to(REPO)) for path in (
        CERT, LOT / "scope.json", LOT / "kernel_pseudoinverse_independent_review.md",
        LOT / "class_positivity_inverse_power_independent_review.md",
    )]
    require(len(evidence) == len(set(evidence)) and not set(evidence) & set(claim["evidence"]), "Duplicate or already registered G040 evidence")
    for relative in evidence:
        require(r["source_sha256"].get(relative) == sha(REPO / relative) or relative == str(CERT.relative_to(REPO)), f"Evidence not frozen in G040: {relative}")
    claim["evidence"].extend(evidence)
    for key in original_claim:
        if key not in {"status", "evidence"}:
            require(claim[key] == original_claim[key], f"FCL-075 field changed: {key}")
    require(not any(v["id"] == ENTRY_ID for v in data["formal_verifications"]), "G040 milestone already registered")
    entry = {
        "id": ENTRY_ID, "date": "2026-10-14", "status": STATUS, "language": "Lean 4",
        "lean": r["lean"], "mathlib_commit": r["dependencies"]["mathlib"], "base_commit": r["base_commit"],
        "verification": str(CERT.relative_to(REPO)), "verification_sha256": sha(CERT),
        "compiled_modules": len(r["builds"]), "audited_declarations": r["audited_declarations"],
        "new_audited_declarations": r["new_audited_declarations"], "freshly_recompiled_modules": r["freshly_recompiled_modules"],
        "preserved_compiled_modules": r["preserved_compiled_modules"],
        "previous_milestone_inputs_preserved": r["previous_milestone_inputs_preserved"],
        "frozen_inputs": len(r["source_sha256"]), "generation_checks": len(r["generation"]),
        "elapsed_seconds": r["elapsed_seconds"], "scope": scope, "development_attempts": r["development_attempts"],
        "full_kernel_pseudoinverse_closed": True, "four_penrose_equations_compiled": True,
        "obstructive_class_positivity_closed": True, "zero_class_eventual_exact_minimum_equality_closed": True,
        "classwise_inverse_power_constants_formalized": True, "same_period_and_constant_for_all_conclusions": True,
        "class_minimum_finite_attained": True, "all_divergent_sequences_eventually_in_class": True,
        "period_minimality_claimed": False, "universal_energy_finiteness_claimed": False,
        "unrestricted_cross_residue_limit_asserted": False, "direct_irrational_target_recovery_closed": False,
        "fcl073_full_claim_closed": False, "fcl075_full_claim_closed": False, "d6_operational_bridge_closed": False,
        "full_historical_arithmetic_claims_closed": False, "goal_complete": False,
        "novelty_established": False, "external_publication": False,
    }
    data["formal_verifications"].append(entry)
    old_note, new_note = "41 jalons formels (dernier G039)", "42 jalons formels (dernier G040)"
    require(data["note"].count(old_note) == 1, "Registry milestone note differs")
    data["note"] = data["note"].replace(old_note, new_note, 1)
    data["audit_date"] = "2026-10-14"
    changed = [a["id"] for a, b in zip(before["claims"], data["claims"]) if a != b]
    require(changed == ["FCL-075"], "A claim other than FCL-075 changed")
    require(data["formal_verifications"][:-1] == before["formal_verifications"], "Old formal milestones changed")
    require(len(data["claims"]) == 262 and len(data["formal_verifications"]) == 42, "Wrong new registry counts")
    for key in before:
        if key not in {"claims", "formal_verifications", "audit_date", "note"}:
            require(data[key] == before[key], f"Unrelated registry field changed: {key}")
    write_json(REGISTRY, data)
    write_json(HERE / "registry_integration.json", {
        "status": "PASS_G040_CLASS_POSITIVITY_SCOPE_INTEGRATION", "changed_claims": changed,
        "registry_before_sha256": sha(BEFORE), "registry_after_sha256": sha(REGISTRY),
        "verification_sha256": sha(CERT), "claims": 262, "formal_verifications": 42,
        "old_obligations_line_removed_exactly": OLD_OPEN_STATUS, "goal_complete": False,
    }, new=True)
    print('{"status":"PASS_G040_CLASS_POSITIVITY_SCOPE_INTEGRATION","goal_complete":false}')


if __name__ == "__main__":
    main()
