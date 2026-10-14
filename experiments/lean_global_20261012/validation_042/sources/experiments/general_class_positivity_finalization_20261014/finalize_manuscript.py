#!/usr/bin/env python3
"""Prepared 0.17 integration; waits for WSL evidence and independent visuals.

No manuscript generation or compilation occurs here. All gates are checked
before the registry or any summary is changed.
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
    require(ri["verification_sha256"] == si["verification_sha256"] == sha(CERT), "Earlier integration certificate differs")
    require(sha(REGISTRY) == ri["registry_after_sha256"] == si["registry_sha256"], "Registry changed after G040 integration")
    before = read(REGISTRY)
    data = read(REGISTRY)
    require(len(data["claims"]) == 262 and len(data["formal_verifications"]) == 42, "Registry must contain the G040 milestone")
    require(data["manuscript_drafts"] == baseline["manuscript_drafts"] and data["manuscript_outputs"] == baseline["manuscript_outputs"], "Prior manuscript records changed")
    require(not any(item["version"] == "0.17-local" for item in data["manuscript_drafts"] + data["manuscript_outputs"]), "0.17 already registered")
    data["manuscript_drafts"].append(m["registry_draft"])
    data["manuscript_outputs"].append(m["registry_output"])
    for key in before:
        if key not in {"manuscript_drafts", "manuscript_outputs"}:
            require(data[key] == before[key], f"Unrelated registry field changed: {key}")
    count = len(m["audited_lean_identifiers"])
    sync = (
        f"Les 30 fichiers manuscrits 0.2–0.16 et 201 artefacts de vérification antérieurs sont préservés ; "
        f"manuscrit 0.17-local et PDF WSL de {m['pages']} pages synchronisés avec G040, {count} identifiants Lean audités, "
        "14 énoncés, 13 preuves et 15 références antérieurs préservés ; revue visuelle indépendante acceptée."
    )
    staged, after_hashes = [], {}
    for relative in STATE_DOCUMENTS:
        path = REPO / relative
        old = path.read_text()
        require(sha(path) == si["documents"][relative]["after_sha256"], f"State document changed before manuscript integration: {relative}")
        require(old.count(MANUSCRIPT_PENDING_TEXT) == 1, f"Pending manuscript marker differs: {relative}")
        content = old.replace(MANUSCRIPT_PENDING_TEXT, sync, 1)
        staged.append((path, content))
        after_hashes[relative] = hashlib.sha256(content.encode()).hexdigest()
    manu_readme = REPO / "manuscripts/degree_six/README.md"
    previous = read(REPO / base["previous_final_integrity"])
    require(sha(manu_readme) == previous["state_documents_sha256"]["manuscripts/degree_six/README.md"], "Historical manuscript README changed")
    old_readme_sha = sha(manu_readme)
    old_readme = manu_readme.read_text()
    heading = "## Version 0.17-local — noyau, classes et déficits, 14 octobre 2026"
    require(heading not in old_readme and "\n" in old_readme, "0.17 README section already present or malformed")
    note = f'''{heading}

[Source 0.17](main_v0_17.tex) et [PDF WSL](main_v0_17.pdf), {m['pages']} pages, synchronisent G040 : noyau IG complet sur l’espace centré, critère exact de finitude de l’énergie, pseudo-inverse construite avec les quatre équations de Penrose, formule énergétique et maximiseurs modulo le noyau. Une même famille finie et une période commune sont choisies avant toutes les classes ; C_s=0 équivaut aux divisibilités GH à une taille de la classe et à l’égalité M_q=λ_q pour tout q assez grand dans cette classe. C_s>0 équivaut à l’absence d’une telle taille. Le même C_s gouverne la limite normique et les deux déficits tensoriels inverse-puissance, y compris le cas nul et l’exception matricielle. FCL-073 causal, FCL-075 intégral, raccord D6 opérationnel, obligations historiques et antériorité restent ouverts. Les 30 fichiers manuscrits précédents, 201 artefacts de vérification, 154 anciens identifiants Lean, 14 énoncés, 13 preuves et 15 références sont préservés ; {count} identifiants Lean sont audités dans cette version. Certificat : `experiments/manuscript_general_class_positivity_sync_20261014/verification.json` ; revue visuelle indépendante liée aux empreintes du candidat. Tout local, non soumis.

'''
    end = old_readme.index("\n") + 1
    new_readme = old_readme[:end] + "\n" + note + old_readme[end:]
    registry_before_sha = sha(REGISTRY)
    write_json(REGISTRY, data)
    for path, content in staged:
        path.write_text(content)
    manu_readme.write_text(new_readme)
    write_json(HERE / "manuscript_integration.json", {
        "status": "PASS_G040_LOCAL_MANUSCRIPT_INTEGRATION",
        "verification_sha256": sha(MANU), "lean_verification_sha256": sha(CERT),
        "visual_review_sha256": sha(HERE / "manuscript_visual_review.json"),
        "registry_before_sha256": registry_before_sha, "registry_after_sha256": sha(REGISTRY),
        "pages": m["pages"], "audited_lean_identifiers": count,
        "source_sha256": m["registry_draft"]["source_sha256"], "pdf_sha256": m["registry_output"]["sha256"],
        "manuscript_sync_text": sync, "state_documents_after_sha256": after_hashes,
        "manuscript_readme_before_sha256": old_readme_sha,
        "manuscript_readme_after_sha256": sha(manu_readme), "manuscript_readme_section": note,
        "goal_complete": False,
    }, new=True)
    print(json.dumps({"status": "PASS_G040_LOCAL_MANUSCRIPT_INTEGRATION", "pages": m["pages"], "goal_complete": False}))


if __name__ == "__main__":
    main()
