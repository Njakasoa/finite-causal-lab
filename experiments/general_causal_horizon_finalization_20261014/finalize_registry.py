#!/usr/bin/env python3
"""Prepared G041 registry integration; never execute during preparation.

Only status/evidence of FCL-073 and FCL-075 may change among 262 claims.
The previous 42 milestones and every manuscript record remain unchanged.
"""
from verify_final import (
    HERE, REPO, LOT, CERT, REGISTRY, BEFORE, STATUS, ENTRY_ID,
    check_math, check_script_review, read, require, sha, write_json,
)

OLD_OPEN_STATUS = {
    "FCL-073": "le pont causal général identifiant M^(−T) au succès robuste et donc FCL-073 intégral restent ouverts",
    "FCL-075": "restent ouverts : raccord causal général FCL-073, FCL-075 intégral et identifications complètes D6/générales/opérationnelles, obligations arithmétiques historiques, hauteur/Presburger/corps minimal et antériorité. Une récupération directe des cibles irrationnelles peut rester une formalisation séparée ; aucune minimalité de période ni limite commune sans restriction de classe n’est affirmée",
}
OPEN_STATUS = (
    "FCL-073 et FCL-075 intégraux restent ouverts : variantes d’interface, identité spectrale et atteinte terminales pour T=0/1, budgets d’au plus m états et padding universel, minimax au-delà des observations indexées par les labels ou sans action neutre, rationalisation causale et approximants rationnels, graines générales et correspondances historiques encore distinctes ; FCL-071 historique, NP53.2–6, hauteur, Presburger, corps minimal, exigences pondérées et audit précis d’antériorité non clos. Aucune minimalité de période, égalité entre constantes de classes distinctes ou limite sans restriction de classe n’est affirmée ; objectif intégral actif, nouveauté et portée majeure externe non établies"
)
NEW_STATUS = {
    "FCL-073": [
        "G041 : modèle causal réel à horizon arbitraire, action avant observation, horloge externe et état interne comme seule mémoire persistante. Un même encodeur et les mêmes noyaux servent toutes les préparations et politiques comportementales adaptatives randomisées ; lois de préfixes et transcripts, préparations mélangées et source idéale définies et compilées",
        "G041 : pour m>0, T≥2, n=mq+r>0 et une action neutre, le vrai succès constant optimisé par supremum sur toutes les machines puis infimum sur les préparations ponctuelles vaut s=M^(−T), où M est le vrai minimum entier sur tous les tenseurs de masse n. Le vrai minimax TV sur politiques comportementales et préparations vaut ε=1−M^(−T), avec une seule machine atteignante commune ; aucun succès ni optimalité n’est postulé",
        "G041 : pour chaque machine commune, le vrai supremum sur TOUTES les lois de préparation et toutes les politiques comportementales est égal au supremum sur les préparations ponctuelles. Le minimax sur ces lois mélangées est défini séparément, identifié exactement, et son atteinte est compilée",
        "G041 : purification/redirection/pruning et calendrier spectral général, y compris cellules nulles et blocs vides, relient les vrais objectifs. La réalisation contrôlée domine ponctuellement le vrai transcript idéal pour toute politique adaptative randomisée. Les deux déficits opérationnels satisfont les bornes éventuelles uniformes en q de FCL-073, avec les vraies normalisations et sans hypothèse de classe",
        OPEN_STATUS,
    ],
    "FCL-075": [
        "G041 : les deux déficits opérationnels modulaires sont exactement les déficits tensoriels des vrais minima ; le terminal G040 est transporté aux limites causales avec les MÊMES D, famille finie, période P et constantes C_s choisis avant toutes les classes et toutes les suites divergentes finalement dans la classe. Les limites scalées valent T C_s ; classes nulles, positivité, finitude et atteinte déjà compilées en G040 sont préservées",
        "G041 : bijection exacte des modèles causaux D6 et général à T=3, identification des erreurs, vrais supremums et vrais infimums pour tout q naturel. Bijection des cellules D6/générales, égalité des domaines indépendants l3, normes, masses, marges et DEUX vrais minima entier/relaxé pour tous q. La référence scalaire historique conserve explicitement q≥6 ; pente et normalisation gamma sont identifiées sans réinterpréter les constantes de classes",
        OPEN_STATUS,
    ],
}


def main():
    require(not (HERE / "registry_integration.json").exists(), "Registry integration record already exists")
    check_script_review()
    _base, before, r, scope = check_math()
    require(REGISTRY.read_bytes() == BEFORE.read_bytes(), "Registry no longer equals the preserved G040 baseline")
    data = read(REGISTRY)
    evidence = [f"formal/degree_six/DegreeSix/{module}.lean" for module in scope["proof_modules"]]
    evidence += [str(path.relative_to(REPO)) for path in (CERT, LOT / "scope.json", LOT / "reviewed_inventory.json")]
    evidence += [path for path in scope["reviewed_notes"] if path.startswith(str(LOT.relative_to(REPO)) + "/reviews/")]
    require(len(evidence) == len(set(evidence)), "Duplicate G041 evidence")
    for relative in evidence:
        require(relative == str(CERT.relative_to(REPO)) or r["source_sha256"].get(relative) == sha(REPO / relative),
                f"Evidence not frozen in G041: {relative}")
    for claim_id in ("FCL-073", "FCL-075"):
        claim = next(c for c in data["claims"] if c["id"] == claim_id)
        original = next(c for c in before["claims"] if c["id"] == claim_id)
        require(claim["status"][-1] == OLD_OPEN_STATUS[claim_id], f"Exact G040 obligations line differs: {claim_id}")
        require(not set(evidence) & set(claim["evidence"]), f"Already registered G041 evidence: {claim_id}")
        claim["status"].pop()
        claim["status"].extend(NEW_STATUS[claim_id])
        claim["evidence"].extend(evidence)
        for key in original:
            if key not in {"status", "evidence"}:
                require(claim[key] == original[key], f"Unauthorized claim field changed: {claim_id}.{key}")
    require(not any(v["id"] == ENTRY_ID for v in data["formal_verifications"]), "G041 milestone already registered")
    data["formal_verifications"].append({
        "id": ENTRY_ID, "date": "2026-10-14", "status": STATUS, "language": "Lean 4",
        "lean": r["lean"], "mathlib_commit": r["dependencies"]["mathlib"], "base_commit": r["base_commit"],
        "verification": str(CERT.relative_to(REPO)), "verification_sha256": sha(CERT),
        "compiled_modules": len(r["builds"]), "audited_declarations": r["audited_declarations"],
        "new_audited_declarations": r["new_audited_declarations"], "freshly_recompiled_modules": r["freshly_recompiled_modules"],
        "preserved_compiled_modules": r["preserved_compiled_modules"],
        "previous_milestone_inputs_preserved": r["previous_milestone_inputs_preserved"],
        "frozen_inputs": len(r["source_sha256"]), "generation_checks": len(r["generation"]),
        "elapsed_seconds": r["elapsed_seconds"], "scope": scope, "development_attempts": r["development_attempts"],
        "behavioral_causal_minimax_identity_compiled": True, "common_machine_for_all_preparations_and_policies": True,
        "same_g040_class_data_in_operational_limits": True, "d6_models_and_two_true_minima_exactly_identified": True,
        "fcl073_full_claim_closed": False, "fcl075_full_claim_closed": False,
        "full_historical_arithmetic_claims_closed": False, "goal_complete": False,
        "novelty_established": False, "external_publication": False,
    })
    old_note, new_note = "42 jalons formels (dernier G040)", "43 jalons formels (dernier G041)"
    require(data["note"].count(old_note) == 1, "Registry milestone note differs")
    data["note"] = data["note"].replace(old_note, new_note, 1)
    data["audit_date"] = "2026-10-14"
    changed = [a["id"] for a, b in zip(before["claims"], data["claims"]) if a != b]
    require(changed == ["FCL-073", "FCL-075"], "A claim outside the accepted pair changed")
    require(data["formal_verifications"][:-1] == before["formal_verifications"] and
            len(data["claims"]) == 262 and len(data["formal_verifications"]) == 43, "Formal milestones differ")
    for key in before:
        if key not in {"claims", "formal_verifications", "audit_date", "note"}:
            require(data[key] == before[key], f"Unrelated registry field changed: {key}")
    write_json(REGISTRY, data)
    write_json(HERE / "registry_integration.json", {
        "status": "PASS_G041_CAUSAL_HORIZON_SCOPE_INTEGRATION", "changed_claims": changed,
        "registry_before_sha256": sha(BEFORE), "registry_after_sha256": sha(REGISTRY),
        "verification_sha256": sha(CERT), "claims": 262, "formal_verifications": 43,
        "old_obligations_lines_removed_exactly": OLD_OPEN_STATUS, "goal_complete": False,
    }, new=True)
    print('{"status":"PASS_G041_CAUSAL_HORIZON_SCOPE_INTEGRATION","goal_complete":false}')


if __name__ == "__main__":
    main()
