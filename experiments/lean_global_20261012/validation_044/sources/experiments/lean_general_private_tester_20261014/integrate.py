#!/usr/bin/env python3
"""Integrate G043 after the independent pre-registry check; then freeze a receipt."""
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
ENTRY="LEAN-GENERAL-PRIVATE-TESTER-20261014"


def evidence():
    baseline,prior,_=preservation(check_registry=False)
    scope,inventory=scope_inputs(); r=read(CERT)
    check_artifacts(FOLDER,r,prior,scope,inventory)
    review=read(HERE/"independent_global_review.json")
    assert review["status"] == "PASS_G043_INDEPENDENT_GLOBAL_REVIEW"
    assert review["independent"] is True and "luna" in review["reviewer"].lower()
    assert review["returncode"] == 0 and review["verification_sha256"] == sha(CERT)
    assert review["performed_before_registry_mutation"] is True
    assert review["review_sha256"] == sha(HERE/"reviews/luna_global_review.md")
    assert inventory["compiled_non_theorem_declarations"] == 36
    assert review["counts"] == {"modules":len(r["builds"]),"audited_declarations":r["audited_declarations"],
        "new_audited_declarations":r["new_audited_declarations"],"freshly_recompiled_modules":r["freshly_recompiled_modules"],
        "generation_checks":len(r["generation"])}
    assert review["counts"] == {"modules":487,"audited_declarations":3137,"new_audited_declarations":71,
        "freshly_recompiled_modules":9,"generation_checks":50}
    assert read(HERE/"goal_checkpoint.json")["goal"]["status"] == "active"
    assert (HERE/"next_goal_plan.md").read_text().strip()
    return baseline,scope,inventory,r


def section(r):
    return f"""## Lean : réduction universelle des testeurs privés et terminal rationnel — 14 octobre 2026

**Les tables contingentes et politiques comportementales sont exactement équivalentes.** La factorisation de la vraie loi de préfixe sépare le poids du testeur et le poids interventional de l’environnement. Les poids W et V des tables compatibles construisent une seule politique avant toutes machines, labels et préparations ; W·π=V reste valable lorsque W=0. Le produit indépendant sur tous les nœuds fournit le sens inverse. Les vraies lois jointes préfixe/état, transcripts et préparations sont identifiées pour tout horizon naturel, sans hypothèse d’observations non vides. Le passé retient actions et observations, avec action avant émission.

**Les graines privées mesurables sont raccordées aux vraies lois.** Pour tout espace de probabilité et toute famille de décisions contingentes mesurables, le pushforward sur les tables finies est construit et normalisé. Les intégrales des véritables lois causales conditionnelles sont définies ; intégrabilité et bornitude découlent de leurs probabilités normalisées. Une seule politique comportementale indépendante de M/i/ρ reproduit ces lois. Le vrai supremum sur tous espaces Seed:Type u, toutes tribus, mesures de probabilité, décisions mesurables et préparations est égal au supremum comportemental, pour chaque machine. L’infimum réel, sa formule et son atteinte sont prouvés. Cette portée concerne les lois observables et préfixe/état après intégration ; la mesure jointe complète Ω×paths n’est pas utilisée comme définition et les représentations générales de mémoire privée mise à jour restent séparées.

**Un terminal réunit budget, rationalité et graines mesurables.** Le vrai infimum sur l’union de tous budgets k≤m, restreinte aux encodeurs/noyaux rationnels normalisés, prend le véritable supremum mesurable. Pour m>0, T≥2, labels non vides de cardinal mq+r et réponse L→A→L avec action neutre, il vaut 1−M^(−T), avec le même vrai minimum entier M de G041. La minoration passe par le padding, la majoration construit une machine rationnelle ε-optimale commune avant toutes graines et préparations. Aucune atteinte rationnelle générale n’est affirmée ; aucune graine du testeur n’est accessible à l’encodeur ou au transducteur.

Le [certificat G043](experiments/lean_global_20261012/validation_043/verification.json) couvre **487 modules et 3137 théorèmes publics audités**, dont 71 nouveaux. Les 478 objets et 1986 entrées G042 sont préservés ; 9 modules fraîchement recompilés, 50 contrôles de génération, {len(r['source_sha256'])} entrées gelées et 4976 fichiers historiques protégés. Rejeu {r['elapsed_seconds']:.3f} s, contre-vérification indépendante avant registre. Registre : 262 affirmations et 45 jalons formels. Le manuscrit/PDF 0.18 certifié de 43 pages reste intact ; G042/G043 n’y sont pas encore incorporés.

**L’objectif intégral reste actif, avec un audit de clôture ciblé comme prochaine étape.** Les énoncés originaux FCL-073/075 doivent être confrontés aux résultats G034–G043 ; le raccord explicite des constantes D6/générales reste à isoler des identités de minima et des limites déjà compilées. Les représentations de mémoires privées mises à jour et les variantes T=0/1 spectrales, autres interfaces, observations non indexées par les labels ou absence d’action neutre sont des extensions distinctes, sans obstacle supposé au périmètre original m,T≥2 et 0<r<m. FCL-071 historique, NP53.2–6, hauteur, Presburger, corps minimal, exigences pondérées et antériorité primaire restent ouverts dans le labo général. Aucune minimalité de période ni égalité de constantes entre classes distinctes n’est annoncée. Claude Opus 5.5 High, Sol Max et Luna Max conservés ; la consultation Claude précédente est reconstruite indépendamment dans Lean. Tout local, sans commit, push ni publication ; nouveauté non établie.

"""


def integrate():
    assert not (HERE/"integration.json").exists()
    baseline,scope,inv,r=evidence()
    before=read(HERE/"registry_before.json")
    assert sha(REGISTRY)==baseline["registry_before"]["sha256"]
    data=copy.deepcopy(before)
    remaining=("FCL-073 et FCL-075 intégraux restent ouverts au registre dans l’attente d’un audit ciblé de clôture : "
        "confronter les énoncés originaux aux résultats G034–G043 et isoler le raccord explicite des constantes D6/générales "
        "à partir des identités de minima et des limites compilées. Les mémoires privées mises à jour, variantes T=0/1 et "
        "interfaces étendues sont distinctes du périmètre original m,T≥2 et 0<r<m ; elles ne sont pas supposées le bloquer. "
        "FCL-071 historique, NP53.2–6, hauteur, Presburger, corps minimal, exigences pondérées et antériorité primaire restent "
        "ouverts dans le labo général. G043 ferme la réduction des décisions contingentes à graine mesurable indépendante "
        "et le terminal conjoint budget≤m/rationalité dans sa portée explicite. Objectif intégral actif ; nouveauté non établie")
    for claim in data["claims"]:
        if claim["id"] not in {"FCL-073","FCL-075"}:
            continue
        old=[i for i,s in enumerate(claim["status"]) if s.startswith("FCL-073 et FCL-075 intégraux restent ouverts")]
        assert len(old)==1
        claim["status"][old[0]]=remaining
        claim["status"].extend([
            "G043 : factorisation des vraies lois causales et équivalence universelle des mélanges de tables/politiques comportementales dans les deux sens, avec une même politique avant M/i/ρ, histoires de poids nul incluses, aucun Nonempty O ajouté",
            "G043 : pushforward fini de toute graine de probabilité avec décisions contingentes mesurables, intégrales des vraies lois conditionnelles, intégrabilité et normalisation dérivées ; vrais sets de valeurs, sSup sur tous espaces Seed:Type u et sInf sur machines égaux aux objectifs comportementaux, formule et atteinte G041 compilées",
            "G043 : vrai infimum de l’union k≤m de machines rationnelles avec supremum mesurable ; minoration par padding et approximant rationnel ε-optimal commun avant toutes graines/préparations, valeur1−M^(−T), aucune atteinte rationnelle générale. Représentation des mémoires privées mises à jour encore séparée"])
        for path in [*inv["sources_sha256"],str(CERT.relative_to(REPO)),
                     str((HERE/"scope.json").relative_to(REPO)),str((HERE/"reviewed_inventory.json").relative_to(REPO)),
                     str((HERE/"reviews/root_research_review.md").relative_to(REPO)),str((HERE/"reviews/luna_final_research_review.md").relative_to(REPO))]:
            if path not in claim["evidence"]:claim["evidence"].append(path)
    data["formal_verifications"].append({"id":ENTRY,"date":"2026-10-14","status":STATUS,"language":"Lean 4",
        "lean":r["lean"],"mathlib_commit":r["dependencies"]["mathlib"],"base_commit":r["base_commit"],
        "verification":str(CERT.relative_to(REPO)),"verification_sha256":sha(CERT),"compiled_modules":487,
        "audited_declarations":3137,"new_audited_declarations":71,"new_compiled_non_theorem_declarations":36,
        "freshly_recompiled_modules":9,"preserved_compiled_modules":478,"previous_milestone_inputs_preserved":1986,
        "frozen_inputs":len(r["source_sha256"]),"generation_checks":50,"elapsed_seconds":r["elapsed_seconds"],
        "scope":scope,"goal_complete":False,"novelty_established":False,"external_publication":False})
    old_note="44 jalons formels (dernier G042)"
    assert data["note"].count(old_note)==1
    data["note"]=data["note"].replace(old_note,"45 jalons formels (dernier G043)")
    inserted=section(r);staged={};chain={}
    for relative in DOCUMENTS:
        path=REPO/relative;old=path.read_text()
        assert sha(path)==baseline["previous_final_integrity"]["state_documents_sha256"][relative]
        end=old.index("\n")+1
        new=old[:end]+"\n"+inserted+old[end:]
        staged[path]=new;chain[relative]={"before_sha256":sha(path),"after_sha256":hashlib.sha256(new.encode()).hexdigest()}
    assert len(data["claims"])==262 and len(data["formal_verifications"])==45
    backups=HERE/"integration_baseline"
    assert not backups.exists()
    for relative in (*DOCUMENTS,"manuscripts/degree_six/README.md"):
        target=backups/relative;target.parent.mkdir(parents=True,exist_ok=True)
        target.write_bytes((REPO/relative).read_bytes())
    REGISTRY.write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n")
    for path,content in staged.items():path.write_text(content)
    write(HERE/"integration.json",{"status":"PASS_G043_LOCAL_INTEGRATION","verification_sha256":sha(CERT),
        "registry_before_sha256":baseline["registry_before"]["sha256"],"registry_after_sha256":sha(REGISTRY),
        "documents":chain,"inserted_section":inserted,"goal_complete":False})
    print("PASS_G043_LOCAL_INTEGRATION")


def final_check():
    assert not (HERE/"final_integrity.json").exists()
    baseline,scope,inv,r=evidence(); integration=read(HERE/"integration.json")
    before=read(HERE/"registry_before.json");data=read(REGISTRY)
    assert sha(REGISTRY)==integration["registry_after_sha256"]
    assert integration["verification_sha256"]==sha(CERT)
    assert len(data["claims"])==262 and len(data["formal_verifications"])==45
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
    assert sha(REPO/"manuscripts/degree_six/README.md")==baseline["previous_final_integrity"]["state_documents_sha256"]["manuscripts/degree_six/README.md"]
    result={"status":"PASS_GENERAL_PRIVATE_TESTER_FINALIZATION","math_validation_sha256":sha(CERT),
        "previous_final_integrity_sha256":baseline["previous_final_integrity"]["sha256"],
        "independent_global_review_sha256":sha(HERE/"independent_global_review.json"),
        "independent_global_review_note_sha256":sha(HERE/"reviews/luna_global_review.md"),"compiled_modules":487,
        "audited_declarations":3137,"new_audited_declarations":71,"new_compiled_non_theorem_declarations":36,
        "freshly_recompiled_modules":9,"generation_checks":50,"frozen_inputs_preserved":len(r["source_sha256"]),
        "registry_claims":262,"registry_formal_verifications":45,"registry_sha256":sha(REGISTRY),
        "state_documents_sha256":{p:sha(REPO/p) for p in (*DOCUMENTS,"manuscripts/degree_six/README.md")},
        "session_notes":"experiments/lean_general_private_tester_20261014/notes/session.md",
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
