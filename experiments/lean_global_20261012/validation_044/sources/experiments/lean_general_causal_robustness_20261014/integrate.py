#!/usr/bin/env python3
"""Integrate G042 after the independent pre-registry check; then freeze a receipt."""
import copy
import hashlib
import json
from pathlib import Path
import sys
from verify import (HERE,REPO,FOLDER,STATUS,SCOPE_KEY,BASE,read,sha,write,
                    preservation,scope_inputs,check_artifacts)

DOCUMENTS=("README.md","STATE.md","RESEARCH_QUESTION.md","formal/degree_six/README.md")
REGISTRY=REPO/"reports/claims.json"
CERT=FOLDER/"verification.json"
ENTRY="LEAN-GENERAL-CAUSAL-ROBUSTNESS-20261014"


def evidence():
    baseline,prior,_=preservation(check_registry=False)
    scope,inventory=scope_inputs(); r=read(CERT)
    check_artifacts(FOLDER,r,prior,scope,inventory)
    review=read(HERE/"independent_global_review.json")
    assert review["status"] == "PASS_G042_INDEPENDENT_GLOBAL_REVIEW"
    assert review["independent"] is True and "luna" in review["reviewer"].lower()
    assert review["returncode"] == 0 and review["verification_sha256"] == sha(CERT)
    assert review["performed_before_registry_mutation"] is True
    assert review["review_sha256"] == sha(HERE/"reviews/luna_global_review.md")
    assert review["counts"] == {"modules":478,"audited_declarations":3066,"new_audited_declarations":70,
        "freshly_recompiled_modules":8,"generation_checks":49}
    assert read(HERE/"goal_checkpoint.json")["goal"]["status"] == "active"
    assert (HERE/"next_goal_plan.md").read_text().strip()
    return baseline,scope,inventory,r


def section(r):
    return f"""## Lean : budgets d’états, noyaux rationnels et graines privées finies — 14 octobre 2026

**Le budget d’au plus m états est raccordé exactement.** Le transport par injection et rétraction préserve les vraies lois jointes de chaque préfixe, les transcripts et toutes préparations pour tout horizon. Une seule machine paddée précède toutes les politiques. Le domaine union de tous k≤m est défini séparément ; ses ensembles de valeurs et vrais infimums égalent ceux du budget exact. Le budget zéro est infaisable pour des labels non vides. Pour m>0, T≥2 et une réponse L→A→L avec action neutre, formule spectrale et atteinte G041 s’appliquent au budget d’au plus m.

**Les approximants rationnels causaux sont construits.** Si chaque loi initiale change d’au plus α en TV et chaque noyau JOINT observation/état suivant d’au plus β, l’erreur des vrais transcripts est au plus α+Tβ, uniformément sur toutes les préparations et politiques comportementales adaptatives. Une seule machine rationnelle exactement normalisée approche toute machine réelle, avec support nul conservé exactement. Dans le domaine spectral G041, les vrais infimum d’erreur et supremum de succès rationnels ont les mêmes valeurs que les objectifs réels. Des machines rationnelles ε-optimales communes sont construites ; aucune atteinte rationnelle générale n’est affirmée.

**Une graine initiale privée finie ne change pas le minimax.** La graine est indépendante de la préparation et des tirages de la machine, conservée dans le testeur et absente de tous noyaux M. Sa vraie récursion jointe seed/histoire/état est définie, puis le mélange conditionnel est prouvé. Le supremum sur toutes tailles de graines finies et toutes politiques conditionnelles, puis l’infimum sur les machines, sont exactement identifiés aux valeurs comportementales. La représentation de toute mémoire privée mise à jour, la construction universelle d’une politique équivalente et les graines mesurables arbitraires restent séparées et non compilées ; Claude fournit une preuve analytique ciblée, relue, sans audit primaire de ses références.

Le [certificat G042](experiments/lean_global_20261012/validation_042/verification.json) couvre **478 modules et 3066 théorèmes publics audités**, dont 70 nouveaux ; 22 définitions/abréviations nouvelles sont aussi compilées, soit 92 nouvelles déclarations au total. Les 470 objets et 1881 inputs G041 sont conservés ; 8 modules fraîchement recompilés, 49 contrôles de génération, {len(r['source_sha256'])} entrées gelées et 4976 fichiers historiques protégés. Rejeu {r['elapsed_seconds']:.3f} s, contrôle indépendant avant mutation du registre. Registre : 262 affirmations et 44 jalons formels. Le manuscrit/PDF 0.18 certifié de 43 pages reste intact ; G042 n’y est pas encore incorporé.

**L’objectif intégral reste actif.** FCL-073/075 intégraux, T=0/1 spectral, variantes d’interface, observations générales ou absence d’action neutre, graines générales, correspondances historiques d’énergies/profils, FCL-071 historique, NP53.2–6, hauteur, Presburger, corps minimal, exigences pondérées et antériorité primaire restent ouverts. Aucune minimalité de période, égalité de constantes entre classes distinctes ni limite sans restriction de classe n’est annoncée. Claude Opus 5.5 High via CLI WSL, un tour, plafond 128000 et 45 minutes strictes ; Sol Max et Luna Max conservés. Tout local, sans commit, push ni publication ; nouveauté non établie.

"""


def integrate():
    assert not (HERE/"integration.json").exists()
    baseline,scope,inv,r=evidence()
    before=read(HERE/"registry_before.json")
    assert sha(REGISTRY)==baseline["registry_before"]["sha256"]
    data=copy.deepcopy(before)
    remaining=("FCL-073 et FCL-075 intégraux restent ouverts : graines privées générales et mémoires mises à jour, "
        "construction universelle de politique équivalente, identité spectrale T=0/1, variantes d’interface, "
        "observations non indexées par les labels ou absence d’action neutre, correspondances historiques d’énergies/profils, "
        "FCL-071 historique, NP53.2–6, hauteur, Presburger, corps minimal, exigences pondérées et antériorité primaire. "
        "G042 ferme le padding au plus m états et la rationalisation causale dans sa portée explicite. "
        "Objectif intégral actif ; nouveauté non établie")
    for claim in data["claims"]:
        if claim["id"] not in {"FCL-073","FCL-075"}:
            continue
        old=[i for i,s in enumerate(claim["status"]) if s.startswith("FCL-073 et FCL-075 intégraux restent ouverts")]
        assert len(old)==1
        claim["status"][old[0]]=remaining
        claim["status"].extend([
            "G042 : transport exact des lois jointes/transcripts par injection et rétraction des états ; vrai domaine union k≤m, égalité des ensembles de valeurs et infimums avec le budget exact, budget zéro exclu pour L non vide, formule spectrale et atteinte communes compilées",
            "G042 : stabilité TV uniforme α+Tβ pour toutes préparations et politiques adaptatives ; noyaux rationnels exactement normalisés avec supports nuls conservés, machines rationnelles ε-optimales communes et égalité des vrais infimum/supremum rationnels aux valeurs G041, sans atteinte rationnelle postulée",
            "G042 : vraie récursion jointe à graine initiale privée finie indépendante, marginale de graine conservée, mélange prouvé ; vrais extrema sur toutes tailles de graines finies identifiés. La réduction universelle par tables et le cas mesurable demeurent analytiques et non compilés"])
        for path in [*inv["sources_sha256"],str(CERT.relative_to(REPO)),
                     str((HERE/"scope.json").relative_to(REPO)),str((HERE/"reviewed_inventory.json").relative_to(REPO)),
                     str((HERE/"reviews/root_research_review.md").relative_to(REPO)),str((HERE/"reviews/luna_final_research_review.md").relative_to(REPO))]:
            if path not in claim["evidence"]:claim["evidence"].append(path)
    data["formal_verifications"].append({"id":ENTRY,"date":"2026-10-14","status":STATUS,"language":"Lean 4",
        "lean":r["lean"],"mathlib_commit":r["dependencies"]["mathlib"],"base_commit":r["base_commit"],
        "verification":str(CERT.relative_to(REPO)),"verification_sha256":sha(CERT),"compiled_modules":478,
        "audited_declarations":3066,"new_audited_declarations":70,"new_compiled_definitions":22,
        "freshly_recompiled_modules":8,"preserved_compiled_modules":470,"previous_milestone_inputs_preserved":1881,
        "frozen_inputs":len(r["source_sha256"]),"generation_checks":49,"elapsed_seconds":r["elapsed_seconds"],
        "scope":scope,"goal_complete":False,"novelty_established":False,"external_publication":False})
    old_note="43 jalons formels (dernier G041)"
    assert data["note"].count(old_note)==1
    data["note"]=data["note"].replace(old_note,"44 jalons formels (dernier G042)")
    inserted=section(r);staged={};chain={}
    for relative in DOCUMENTS:
        path=REPO/relative;old=path.read_text()
        assert sha(path)==baseline["g041"]["state_documents_sha256"][relative]
        end=old.index("\n")+1
        new=old[:end]+"\n"+inserted+old[end:]
        staged[path]=new;chain[relative]={"before_sha256":sha(path),"after_sha256":hashlib.sha256(new.encode()).hexdigest()}
    assert len(data["claims"])==262 and len(data["formal_verifications"])==44
    backups=HERE/"integration_baseline"
    assert not backups.exists()
    for relative in (*DOCUMENTS,"manuscripts/degree_six/README.md"):
        target=backups/relative;target.parent.mkdir(parents=True,exist_ok=True)
        target.write_bytes((REPO/relative).read_bytes())
    REGISTRY.write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n")
    for path,content in staged.items():path.write_text(content)
    write(HERE/"integration.json",{"status":"PASS_G042_LOCAL_INTEGRATION","verification_sha256":sha(CERT),
        "registry_before_sha256":baseline["registry_before"]["sha256"],"registry_after_sha256":sha(REGISTRY),
        "documents":chain,"inserted_section":inserted,"goal_complete":False})
    print("PASS_G042_LOCAL_INTEGRATION")


def final_check():
    assert not (HERE/"final_integrity.json").exists()
    baseline,scope,inv,r=evidence(); integration=read(HERE/"integration.json")
    before=read(HERE/"registry_before.json");data=read(REGISTRY)
    assert sha(REGISTRY)==integration["registry_after_sha256"]
    assert integration["verification_sha256"]==sha(CERT)
    assert len(data["claims"])==262 and len(data["formal_verifications"])==44
    changed=[]
    for old,new in zip(before["claims"],data["claims"]):
        if old!=new:changed.append(old["id"])
        assert set(old)==set(new)
        for key in old:
            if old["id"] not in {"FCL-073","FCL-075"} or key not in {"status","evidence"}:assert old[key]==new[key]
    assert changed==["FCL-073","FCL-075"]
    assert data["formal_verifications"][:-1]==before["formal_verifications"] and data["formal_verifications"][-1]["id"]==ENTRY
    for key in before:
        if key not in {"claims","formal_verifications","note"}:assert data[key]==before[key]
    for relative in DOCUMENTS:
        path=REPO/relative;content=path.read_text();piece="\n"+integration["inserted_section"]
        assert sha(path)==integration["documents"][relative]["after_sha256"] and content.count(piece)==1
        assert hashlib.sha256(content.replace(piece,"",1).encode()).hexdigest()==integration["documents"][relative]["before_sha256"]
        assert sha(HERE/"integration_baseline"/relative)==integration["documents"][relative]["before_sha256"]
    assert sha(REPO/"manuscripts/degree_six/README.md")==baseline["g041"]["state_documents_sha256"]["manuscripts/degree_six/README.md"]
    result={"status":"PASS_GENERAL_CAUSAL_ROBUSTNESS_FINALIZATION","math_validation_sha256":sha(CERT),
        "previous_final_integrity_sha256":baseline["g041"]["final_integrity_sha256"],
        "independent_global_review_sha256":sha(HERE/"independent_global_review.json"),
        "independent_global_review_note_sha256":sha(HERE/"reviews/luna_global_review.md"),"compiled_modules":478,
        "audited_declarations":3066,"new_audited_declarations":70,"new_compiled_definitions":22,
        "freshly_recompiled_modules":8,"generation_checks":49,"frozen_inputs_preserved":len(r["source_sha256"]),
        "registry_claims":262,"registry_formal_verifications":44,"registry_sha256":sha(REGISTRY),
        "state_documents_sha256":{p:sha(REPO/p) for p in (*DOCUMENTS,"manuscripts/degree_six/README.md")},
        "session_notes":"experiments/lean_general_causal_robustness_20261014/notes/session.md",
        "session_notes_sha256":sha(HERE/"notes/session.md"),
        "post_validation_artifacts_sha256":{str(p.relative_to(REPO)):sha(p) for p in HERE.iterdir() if p.is_file() and p.name!="final_integrity.json"},
        "integration_baseline_sha256":{str(p.relative_to(REPO)):sha(p) for p in (HERE/"integration_baseline").rglob("*") if p.is_file()},
        "goal_status":"active","goal_complete":False,"fcl073_full_claim_closed":False,"fcl075_full_claim_closed":False,
        "novelty_established":False,"external_publication":False,"base_commit":r["base_commit"]}
    write(HERE/"final_integrity.json",result)
    print(json.dumps({"status":result["status"],"sha256":sha(HERE/"final_integrity.json"),"goal_complete":False}))


if __name__ == "__main__":
    assert sys.argv[1:] in (["integrate"],["final-check"])
    integrate() if sys.argv[1]=="integrate" else final_check()
