#!/usr/bin/env python3
"""Prepared 0.18 integration; requires WSL evidence and independent visuals.

This script performs no manuscript generation/compilation. All evidence and
preservation checks run before any registry or summary write is staged.
"""
import hashlib
import json
from verify_final import (
    HERE, REPO, CERT, MANU, REGISTRY, STATE_DOCUMENTS, MANUSCRIPT_PENDING_TEXT,
    check_math, check_manuscript, check_script_review, read, require, sha, write_json,
)


def main():
    require(not (HERE / "manuscript_integration.json").exists(), "Manuscript integration record already exists")
    check_script_review()
    base, baseline, r, _scope = check_math()
    m, _visual = check_manuscript(r)
    ri, si = read(HERE / "registry_integration.json"), read(HERE / "state_integration.json")
    require(ri["verification_sha256"] == si["verification_sha256"] == sha(CERT) and
            sha(REGISTRY) == ri["registry_after_sha256"] == si["registry_sha256"], "Earlier integration chain differs")
    before, data = read(REGISTRY), read(REGISTRY)
    require(len(data["claims"]) == 262 and len(data["formal_verifications"]) == 43, "G041 registry stage missing")
    require(data["manuscript_drafts"] == baseline["manuscript_drafts"] and data["manuscript_outputs"] == baseline["manuscript_outputs"], "Prior manuscript records changed")
    require(not any(item["version"] == "0.18-local" for item in data["manuscript_drafts"] + data["manuscript_outputs"]), "0.18 already registered")
    data["manuscript_drafts"].append(m["registry_draft"])
    data["manuscript_outputs"].append(m["registry_output"])
    for key in before:
        if key not in {"manuscript_drafts", "manuscript_outputs"}:
            require(data[key] == before[key], f"Unrelated registry field changed: {key}")
    count = len(m["audited_lean_identifiers"])
    sync = (
        f"Les 32 fichiers manuscrits 0.2–0.17 et 254 artefacts de vérification antérieurs sont préservés ; "
        f"manuscrit 0.18-local et PDF WSL de {m['pages']} pages synchronisés avec G041, {count} identifiants Lean audités, "
        "172 anciens identifiants, 14 énoncés, 13 preuves et 15 références préservés ; revue visuelle indépendante acceptée."
    )
    staged, after_hashes = [], {}
    for relative in STATE_DOCUMENTS:
        path, old = REPO / relative, (REPO / relative).read_text()
        require(sha(path) == si["documents"][relative]["after_sha256"] and old.count(MANUSCRIPT_PENDING_TEXT) == 1,
                f"State document changed before manuscript integration: {relative}")
        content = old.replace(MANUSCRIPT_PENDING_TEXT, sync, 1)
        staged.append((path, content))
        after_hashes[relative] = hashlib.sha256(content.encode()).hexdigest()
    manu_readme = REPO / "manuscripts/degree_six/README.md"
    previous = read(REPO / base["previous_final_integrity"])
    require(sha(manu_readme) == previous["state_documents_sha256"]["manuscripts/degree_six/README.md"], "Historical manuscript README changed")
    old_readme_sha, old_readme = sha(manu_readme), manu_readme.read_text()
    heading = "## Version 0.18-local — minimax causal et limites opérationnelles, 14 octobre 2026"
    require(heading not in old_readme and "\n" in old_readme, "0.18 README section already present or malformed")
    note = f'''{heading}

[Source 0.18](main_v0_18.tex) et [PDF WSL](main_v0_18.pdf), {m['pages']} pages, synchronisent G041 : vrai modèle causal comportemental à horizon T, succès optimisé s=M^(−T) et minimax ε=1−M^(−T) pour T≥2, avec une seule machine commune à toutes préparations et politiques adaptatives randomisées. Le terminal opérationnel conserve les mêmes D, P et C_s de G040 et les deux limites scalées T C_s. Les modèles D6/général et les deux vrais minima tensoriels sont exactement identifiés ; la référence scalaire historique conserve q≥6. Les 32 fichiers manuscrits précédents, 254 artefacts de vérification, 172 anciens identifiants Lean, 14 énoncés, 13 preuves et 15 références sont préservés ; {count} identifiants sont audités dans cette version. FCL-073 et FCL-075 intégraux restent ouverts pour variantes, padding, rationalisation, graines générales et correspondances historiques distinctes ; objectif intégral actif, antériorité non établie. Certificat : `experiments/manuscript_general_causal_horizon_sync_20261014/verification.json` ; revue visuelle indépendante liée aux empreintes du candidat. Tout local, non soumis.

'''
    end = old_readme.index("\n") + 1
    new_readme = old_readme[:end] + "\n" + note + old_readme[end:]
    registry_before_sha = sha(REGISTRY)
    write_json(REGISTRY, data)
    for path, content in staged:
        path.write_text(content)
    manu_readme.write_text(new_readme)
    write_json(HERE / "manuscript_integration.json", {
        "status": "PASS_G041_LOCAL_MANUSCRIPT_INTEGRATION", "verification_sha256": sha(MANU),
        "lean_verification_sha256": sha(CERT), "visual_review_sha256": sha(HERE / "manuscript_visual_review.json"),
        "registry_before_sha256": registry_before_sha, "registry_after_sha256": sha(REGISTRY),
        "pages": m["pages"], "audited_lean_identifiers": count, "source_sha256": m["registry_draft"]["source_sha256"],
        "pdf_sha256": m["registry_output"]["sha256"], "manuscript_sync_text": sync,
        "state_documents_after_sha256": after_hashes, "manuscript_readme_before_sha256": old_readme_sha,
        "manuscript_readme_after_sha256": sha(manu_readme), "manuscript_readme_section": note, "goal_complete": False,
    }, new=True)
    print(json.dumps({"status": "PASS_G041_LOCAL_MANUSCRIPT_INTEGRATION", "pages": m["pages"], "goal_complete": False}))


if __name__ == "__main__":
    main()
