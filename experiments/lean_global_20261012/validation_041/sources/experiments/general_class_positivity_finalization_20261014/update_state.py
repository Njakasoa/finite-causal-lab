#!/usr/bin/env python3
"""Prepared G040 state synchronization; no execution during preparation."""
import hashlib
from verify_final import (
    HERE, REPO, CERT, REGISTRY, STATE_DOCUMENTS, MANUSCRIPT_PENDING_TEXT,
    check_math, check_script_review, read, require, sha, write_json,
)

HEADING = "## Lean : noyau complet, positivité des classes et déficits — 14 octobre 2026"


def section(r):
    a = r["development_attempts"]
    return f'''{HEADING}

**Le noyau complet et la pseudo-inverse IG sont compilés.** Sur le véritable espace des potentiels centrés séparément par mode, l’incidence pondérée construit le Laplacien de tout tenseur non négatif. Le noyau est caractérisé par toutes les contraintes de son support. Pour le profil centré et la pente physique positive, l’énergie étendue est finie exactement lorsque le profil annihile ce noyau entier ; sinon elle vaut +∞. La solution normale est construite. La pseudo-inverse de Moore–Penrose satisfait les quatre équations de Penrose, avec produits de projection et adjoints prouvés ; sa formule donne l’énergie finie et tous les maximiseurs modulo le noyau. Cellules nulles et supports déconnectés sont admis, sans inversibilité postulée.

**Les classes nulles et strictement positives sont caractérisées.** Pour m,T≥2 et 0<r<m fixés, une même borne D≥0 et famille finie de profils, puis une période commune P>0, sont construites avant toutes les classes s<P. Dans chacune, la constante réelle C_s est finie, non négative et atteinte par un couplage IG possédant une vraie graine naturelle. C_s=0 équivaut à l’existence d’une taille q≥2mT de la classe satisfaisant les deux divisibilités GH G032, donc M_q=λ_q à une telle taille ; C_s>0 équivaut à l’absence de toute telle taille. La non-vacuité et une fibre faisable sont dérivées, sans profil ni graine minimisante postulés. La période commune est suffisante et sa minimalité n’est pas affirmée.

**La classe nulle donne une égalité entière exacte éventuelle.** Pour le même P, C_s=0 si et seulement si M_q=λ_q pour TOUT q assez grand congru à s modulo P. Une vraie graine de profil exactement nul est récupérée vers une référence canonique rationnelle transportée ; le certificat GH et la comparaison relaxation≤minimum entier≤candidat donnent l’égalité. Le raffinement de période conserve exactement la valeur limite G039. L’exception matricielle à reste nul est incluse.

**Un seul terminal relie les trois limites aux mêmes D, P et C_s.** Pour TOUTE suite naturelle q_n→∞ finalement dans la classe, q_n³(M_qn−λ_qn)→C_s. Les déficits tensoriels q_n⁴[1−(λ_qn/M_qn)^T] et q_n^(T+4)[1/λ_qn^T−1/M_qn^T] tendent tous deux vers T C_s. Les vrais minima et leurs rapports de premier ordre fournissent les dénominateurs positifs, déjà strictement positifs dès q≥1 ; C_s=0 est permis. Ces conséquences portent sur les tenseurs.

**FCL-073 causal, FCL-075 intégral et le raccord D6 opérationnel restent ouverts.** Les identifications complètes générales/causales/opérationnelles, FCL-071 historique, NP53.2–6, hauteur, Presburger, corps minimal, exigences pondérées et l’audit précis d’antériorité ne sont pas clos. Une récupération directe des cibles irrationnelles peut rester une formalisation séparée. Aucune égalité des constantes de classes distinctes ni limite sans restriction de classe n’est affirmée. Le goal intégral demeure actif ; nouveauté et portée majeure externe non établies.

Le [certificat G040](experiments/lean_global_20261012/validation_040/verification.json) couvre **{len(r['builds'])} modules et {r['audited_declarations']} déclarations publiques auditées**, dont {r['new_audited_declarations']} nouvelles. Les {r['preserved_compiled_modules']} objets et {r['previous_milestone_inputs_preserved']} entrées G039 sont conservés ; {r['freshly_recompiled_modules']} modules fraîchement recompilés, {len(r['generation'])} contrôles de génération, {len(r['dependencies'])} dépendances épinglées, {len(r['source_sha256'])} entrées gelées et {r['historical_files_preserved']} fichiers historiques protégés. Rejeu hors ligne {r['elapsed_seconds']:.3f} s ; aucun avertissement, sorry, admit, native_decide ou nouvel axiome mathématique. Les {a['attempts']} essais, dont {a['failed_or_timed_out_attempts']} échecs ou arrêts, conservent {a['files']} traces exactes. Registre : 262 affirmations et 42 jalons formels. {MANUSCRIPT_PENDING_TEXT}

Orchestration Claude Opus 5.5 High / Sol Max / Luna Max conservée. Les consultations archivées ne remplacent pas les preuves indépendamment compilées. CLI WSL, plafond modèle de 128000 tokens par tour, un tour et 45 minutes strictes, sans continuation ni relance automatique. Aucun nouvel audit primaire extérieur, nouveauté non établie. Tout local, sans commit, push ni publication.

'''


def main():
    require(not (HERE / "state_integration.json").exists(), "State integration record already exists")
    check_script_review()
    base, _before, r, _scope = check_math()
    integration = read(HERE / "registry_integration.json")
    require(integration["verification_sha256"] == sha(CERT) and integration["registry_after_sha256"] == sha(REGISTRY), "Registry must be integrated first")
    registry = read(REGISTRY)
    require(len(registry["claims"]) == 262 and len(registry["formal_verifications"]) == 42, "Registry stage differs")
    previous = read(REPO / base["previous_final_integrity"])
    text = section(r)
    staged, records = [], {}
    for relative in STATE_DOCUMENTS:
        path = REPO / relative
        old = path.read_text()
        require(sha(path) == previous["state_documents_sha256"][relative], f"G039 state document changed: {relative}")
        require(HEADING not in old and "\n" in old, f"G040 state section already present or malformed: {relative}")
        end = old.index("\n") + 1
        new = old[:end] + "\n" + text + old[end:]
        staged.append((path, new))
        records[relative] = {"before_sha256": sha(path), "after_sha256": hashlib.sha256(new.encode()).hexdigest()}
    for path, content in staged:
        path.write_text(content)
    write_json(HERE / "state_integration.json", {
        "status": "PASS_G040_LOCAL_STATE_SYNC", "verification_sha256": sha(CERT),
        "registry_sha256": sha(REGISTRY), "heading": HEADING, "inserted_section": text,
        "documents": records, "goal_complete": False,
    }, new=True)
    print('{"status":"PASS_G040_LOCAL_STATE_SYNC","goal_complete":false}')


if __name__ == "__main__":
    main()
