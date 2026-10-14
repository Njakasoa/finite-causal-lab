#!/usr/bin/env python3
"""Prepared G041 state synchronization; no writes while preparing/reviewing."""
import hashlib
from verify_final import (
    HERE, REPO, CERT, REGISTRY, STATE_DOCUMENTS, MANUSCRIPT_PENDING_TEXT,
    check_math, check_script_review, read, require, sha, write_json,
)

HEADING = "## Lean : minimax causal général et limites opérationnelles — 14 octobre 2026"


def section(r):
    a = r["development_attempts"]
    return f'''{HEADING}

**Le vrai minimax causal général est compilé.** Pour m>0, T≥2 et n=mq+r>0, avec une action neutre, le succès constant optimisé vaut s=M^(−T) et le vrai minimax TV vaut ε=1−M^(−T). M est le vrai minimum entier sur tous les tenseurs naturels de masse n. Une seule machine atteignante, d’état Fin m, sert toutes les préparations et toutes les politiques comportementales adaptatives randomisées. L’action précède l’observation ; l’horloge est externe et l’état porte toute la mémoire persistante. Aucun succès ni optimalité n’est postulé.

**Les calendriers relient les vrais objectifs.** La purification, la redirection, le pruning et la borne spectrale respectent le même budget d’états. Le mot constant est relié à la vraie loi des transcripts. La réalisation contrôlée domine ponctuellement le transcript idéal pour toute politique comportementale, avec une machine commune. Le vrai supremum sur toutes les lois de préparation est défini et égale le supremum ponctuel ; les deux vrais minimax et leur atteinte sont identifiés. Les cellules nulles et blocs vides sont inclus.

**Les limites G040 sont désormais opérationnelles avec les mêmes données.** Pour m,T≥2 et 0<r<m fixés, un seul terminal choisit les mêmes D, famille finie, période suffisante P>0 et constantes C_s avant toutes les classes et toutes les suites q_n→∞ finalement congrues. Les deux déficits opérationnels scalés q_n⁴[1−s_qn/λ_qn^(−T)] et q_n^(T+4)[λ_qn^(−T)−s_qn] tendent vers T C_s. Les valeurs finies atteintes, classes nulles/strictement positives, supports singuliers et exception matricielle de G040 sont préservés. Les bornes éventuelles O(q⁻⁴) et O(q^(−T−4)) sont compilées sans restriction de classe.

**Les identifications D6/général sont exactes.** À T=3, les modèles causaux sont en bijection et leurs erreurs, supremums et infimums s’accordent pour tout q naturel. Une bijection des cellules identifie les domaines indépendants l3, les normes et les deux vrais minima entier/relaxé D6/général, sans hypothèse de profil ni seuil ajouté. La référence scalaire historique conserve son seuil q≥6 ; sa pente et la normalisation gamma sont raccordées.

**FCL-073 et FCL-075 intégraux restent ouverts.** L’identité spectrale et l’atteinte terminales pour T=0/1, budgets d’au plus m états et padding, variantes d’interface, minimax au-delà d’observations indexées par les labels ou sans action neutre, rationalisation causale et approximants rationnels, graines générales et correspondances historiques encore distinctes ne sont pas clos. Le modèle est déjà défini pour tout T, et la domination contrôlée couvre les autres types finis d’observation. FCL-071 historique, NP53.2–6, hauteur, Presburger, corps minimal, exigences pondérées et l’audit précis d’antériorité restent ouverts. Aucune égalité entre constantes de classes distinctes, minimalité de période ou limite sans restriction de classe n’est affirmée. L’objectif intégral demeure actif ; nouveauté et portée majeure externe non établies.

Le [certificat G041](experiments/lean_global_20261012/validation_041/verification.json) couvre **{len(r['builds'])} modules et {r['audited_declarations']} déclarations publiques auditées**, dont {r['new_audited_declarations']} nouvelles. Les {r['preserved_compiled_modules']} objets et {r['previous_milestone_inputs_preserved']} entrées G040 sont conservés ; {r['freshly_recompiled_modules']} modules fraîchement recompilés, {len(r['generation'])} contrôles de génération, {len(r['dependencies'])} dépendances épinglées, {len(r['source_sha256'])} entrées gelées et {r['historical_files_preserved']} fichiers historiques protégés. Rejeu hors ligne {r['elapsed_seconds']:.3f} s ; aucun avertissement, sorry, admit, native_decide ou nouvel axiome mathématique. Les {a['attempts']} essais, dont {a['failed_or_timed_out_attempts']} échecs ou arrêts, conservent {a['files']} traces exactes. Registre : 262 affirmations et 43 jalons formels. {MANUSCRIPT_PENDING_TEXT}

Orchestration Claude Opus 5.5 High / Sol Max / Luna Max conservée. Les consultations archivées ne remplacent pas les preuves indépendamment compilées. CLI WSL, plafond modèle de 128000 tokens par tour, un tour et 45 minutes strictes, sans continuation ni relance automatique. Aucun nouvel audit primaire extérieur. Tout local, sans commit, push ni publication.

'''


def main():
    require(not (HERE / "state_integration.json").exists(), "State integration record already exists")
    check_script_review()
    base, _before, r, _scope = check_math()
    integration = read(HERE / "registry_integration.json")
    require(integration["verification_sha256"] == sha(CERT) and integration["registry_after_sha256"] == sha(REGISTRY), "Registry must be integrated first")
    registry = read(REGISTRY)
    require(len(registry["claims"]) == 262 and len(registry["formal_verifications"]) == 43, "Registry stage differs")
    previous = read(REPO / base["previous_final_integrity"])
    text, staged, records = section(r), [], {}
    for relative in STATE_DOCUMENTS:
        path, old = REPO / relative, (REPO / relative).read_text()
        require(sha(path) == previous["state_documents_sha256"][relative], f"G040 state document changed: {relative}")
        require(HEADING not in old and "\n" in old, f"G041 state section already present or malformed: {relative}")
        end = old.index("\n") + 1
        new = old[:end] + "\n" + text + old[end:]
        staged.append((path, new))
        records[relative] = {"before_sha256": sha(path), "after_sha256": hashlib.sha256(new.encode()).hexdigest()}
    for path, content in staged:
        path.write_text(content)
    write_json(HERE / "state_integration.json", {
        "status": "PASS_G041_LOCAL_STATE_SYNC", "verification_sha256": sha(CERT), "registry_sha256": sha(REGISTRY),
        "heading": HEADING, "inserted_section": text, "documents": records, "goal_complete": False,
    }, new=True)
    print('{"status":"PASS_G041_LOCAL_STATE_SYNC","goal_complete":false}')


if __name__ == "__main__":
    main()
