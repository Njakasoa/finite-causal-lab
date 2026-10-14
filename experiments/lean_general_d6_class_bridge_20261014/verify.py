#!/usr/bin/env python3
"""Preserve G043 and replay only the independently accepted G044 modules.

--check is read-only and requires the pre-integration registry snapshot.
No registry, state, manuscript or predecessor artifact is modified here.
"""
from pathlib import Path
import hashlib
import importlib.util
import json
import os
import re
import shutil
import signal
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
FORMAL = REPO / "formal/degree_six"
GLOBAL = REPO / "experiments/lean_global_20261012"
BASE = HERE / "baseline.json"
BASE_SHA = "314dedbb7ba518f6ffe9b3f455e9d40fea4d25da8afd11357854a6c2dc3ae3e0"
REGISTRY_SHA = "89fbb942377bc012118f0e98eaf20c31c38d3babf71d5b1d74dcc899442c6c20"
STATUS = "PASS_LEAN_GENERAL_D6_CLASS_CONSTANT_BRIDGE"
SCOPE_KEY = "general_d6_class_constant_scope"
ALLOWED_AXIOMS = {"propext","Classical.choice","Quot.sound"}
FOLDER = GLOBAL / "validation_044"
POST_CERTIFICATE_EXCLUSIONS = {
    "scope.json", "notes/session.md", "independent_check.json", "independent_global_review.json",
    "reviews/luna_global_review.md", "integration.json", "final_integrity.json",
    "independent_requirements_math_review.json", "reviews/luna_requirements_math_review.md",
    "completion_audit.json", "goal_completion.json",
    "integration_baseline/",
}
ACTIVE_PROCESS = None
DEADLINE = None


def deadline_expired(_signal, _frame):
    if ACTIVE_PROCESS is not None:
        try:
            os.killpg(ACTIVE_PROCESS.pid, signal.SIGKILL)
        except ProcessLookupError:
            pass
    raise TimeoutError("The entire replay reached its 590-second deadline")


def bounded_run(command,env,folder,name):
    global ACTIVE_PROCESS
    remaining = DEADLINE-time.monotonic()-5
    assert remaining > 0, "Global replay deadline exhausted before starting a command"
    limit=min(540,remaining)
    log=folder/(name+".log"); start=time.monotonic()
    with log.open("w") as output:
        proc=subprocess.Popen(command,cwd=FORMAL,env=env,stdout=output,stderr=subprocess.STDOUT,start_new_session=True)
        ACTIVE_PROCESS=proc
        try:
            code=proc.wait(timeout=limit)
        except (subprocess.TimeoutExpired,TimeoutError):
            try:
                os.killpg(proc.pid,signal.SIGKILL)
            except ProcessLookupError:
                pass
            proc.wait(timeout=2)
            code=124
        finally:
            ACTIVE_PROCESS=None
    data={"command":command,"returncode":code,"elapsed_seconds":time.monotonic()-start,
          "timeout_seconds":limit,"log_sha256":sha(log)}
    write(folder/(name+".json"),data)
    assert code == 0, (name,code)
    return data


def checked_output(command,cwd,env=None):
    global ACTIVE_PROCESS
    limit=20 if DEADLINE is None else min(20,DEADLINE-time.monotonic()-5)
    assert limit>0, "Global deadline exhausted before a read-only subprocess"
    proc=subprocess.Popen(command,cwd=cwd,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,
                          text=True,start_new_session=True)
    ACTIVE_PROCESS=proc
    try:
        output,_=proc.communicate(timeout=limit)
    except (subprocess.TimeoutExpired,TimeoutError):
        try:
            os.killpg(proc.pid,signal.SIGKILL)
        except ProcessLookupError:
            pass
        proc.wait(timeout=2)
        raise
    finally:
        ACTIVE_PROCESS=None
    assert proc.returncode==0, (command,proc.returncode)
    return output.strip()


def sha(path):
    assert path.is_file(), path
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read(path):
    return json.loads(path.read_text())


def write(path,data):
    assert not path.exists(), path
    path.write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n")


def file(relative):
    assert isinstance(relative,str) and not Path(relative).is_absolute(), relative
    path=(REPO/relative).resolve()
    assert path.is_relative_to(REPO.resolve()), relative
    return path


def hashes(mapping):
    assert isinstance(mapping,dict)
    for path,digest in mapping.items():
        assert sha(file(path)) == digest, path


def preservation(check_registry=True):
    assert sha(BASE)==BASE_SHA
    base=read(BASE); g=base["g043"]
    assert base["status"]=="PASS_D6_CLASS_BRIDGE_BASELINE_READY"
    prior_path=file(g["verification_path"]); prior=read(prior_path)
    assert sha(prior_path)==g["verification_sha256"]=="f5325d9193a055f2aae879ae0ab45268dea98044f88cd6e46c447c21fe6633c9"
    final_path=file(base["previous_final_integrity"]["path"]); final=read(final_path)
    assert sha(final_path)==base["previous_final_integrity"]["sha256"]=="b794efda4795f649709a5aae9107a049350a96fb301f43f476581794ebc0e24e"
    assert prior["status"]==g["status"]=="PASS_LEAN_GENERAL_PRIVATE_TESTER_REDUCTION"
    assert len(prior["builds"])==g["compiled_modules"]==487
    assert prior["audited_declarations"]==g["audited_declarations"]==3137
    assert len(prior["source_sha256"])==g["frozen_source_inputs"]==2117
    assert len(prior["generation"])==g["generation_checks"]==50
    assert len(prior["preserved_prior_scopes"])==34
    assert prior["dependencies"]==g["pinned_dependencies"] and len(prior["dependencies"])==9
    assert final["status"]==base["previous_final_integrity"]["status"]=="PASS_GENERAL_PRIVATE_TESTER_FINALIZATION"
    assert final["math_validation_sha256"]==sha(prior_path)
    assert sha(HERE/"compile.py")==base["compile_script"]["sha256"]
    assert sha(file(base["compile_script"]["source"]))==base["compile_script"]["sha256"]
    old_verify=REPO/"experiments/lean_general_private_tester_20261014/verify.py"
    assert sha(old_verify)==prior["source_sha256"][str(old_verify.relative_to(REPO))]
    spec=importlib.util.spec_from_file_location("preserved_g043_validation_helpers",old_verify)
    helper=importlib.util.module_from_spec(spec);spec.loader.exec_module(helper)
    # Only the pinned predecessor preservation helper is used. Its strict
    # --check would require a registry from before G043 integration.
    helper.preservation(check_registry=False)
    hashes(prior["source_sha256"])
    hashes(final["post_validation_artifacts_sha256"])
    assert len(final["post_validation_artifacts_sha256"])==106
    hashes(final["integration_baseline_sha256"])
    assert sha(file(final["session_notes"]))==final["session_notes_sha256"]
    assert sha(REPO/"experiments/lean_general_private_tester_20261014/independent_global_review.json")==final["independent_global_review_sha256"]
    assert sha(REPO/"experiments/lean_general_private_tester_20261014/reviews/luna_global_review.md")==final["independent_global_review_note_sha256"]
    assert sha(HERE/"registry_before.json")==REGISTRY_SHA==base["registry_before"]["sha256"]==final["registry_sha256"]
    before=read(HERE/"registry_before.json")
    assert len(before["claims"])==base["registry_before"]["claims"]==262
    assert len(before["formal_verifications"])==base["registry_before"]["formal_verifications"]==45
    assert final["registry_claims"]==262 and final["registry_formal_verifications"]==45
    if check_registry:
        assert sha(REPO/"reports/claims.json")==REGISTRY_SHA
        assert final["state_documents_sha256"]==base["previous_final_integrity"]["state_documents_sha256"]
        hashes(final["state_documents_sha256"])
    for relative,digest in prior["source_sha256"].items():
        assert sha(prior_path.parent/"sources"/relative)==digest
    for module,data in prior["builds"].items():
        rel=module.replace(".","/")+".olean"
        assert sha(FORMAL/".lake/build/lib/lean"/rel)==data["olean_sha256"]
        assert sha(prior_path.parent/"compiled"/rel)==data["olean_sha256"]
        assert sha(prior_path.parent/(module.replace(".","_")+".log"))==data["log_sha256"]
    for key,data in prior["generation"].items():
        assert sha(prior_path.parent/(key+".log"))==data["log_sha256"]
    physical=base["physical_preservation"]
    assert physical=={"current_and_archived_oleans":487,"archived_sources":2117,
        "generation_logs":50,"state_documents":5,"post_validation_artifacts":106,
        "historical_chain_checked":True,"preserved_prior_scopes":34}
    for package in read(FORMAL/"lake-manifest.json")["packages"]:
        rev=checked_output(["git","-C",str(FORMAL/".lake/packages"/package["name"]),"rev-parse","HEAD"],FORMAL)
        assert rev==package["rev"]==prior["dependencies"][package["name"]]
    assert checked_output(["git","rev-parse","HEAD"],REPO)==base["base_commit"]==prior["base_commit"]
    return base,prior,prior_path


def cumulative_prior_scopes(prior):
    assert len(prior["preserved_prior_scopes"])==34
    result=dict(prior["preserved_prior_scopes"])
    current={key:value for key,value in prior.items() if key.endswith("_scope")}
    assert set(current)=={"general_private_tester_scope"}
    for key,value in current.items():
        assert key not in result or result[key]==value, ("Conflicting historical scope",key)
        result[key]=value
    assert len(result)==35
    return result


def is_post_certificate_evidence(relative):
    return relative in POST_CERTIFICATE_EXCLUSIONS or any(
        p.endswith("/") and relative.startswith(p) for p in POST_CERTIFICATE_EXCLUSIONS)


def scope_inputs():
    scope=read(HERE/"scope.json"); inv=read(HERE/"reviewed_inventory.json")
    assert scope["status"] == STATUS and scope["scope_key"] == SCOPE_KEY
    assert scope["validation"] == "validation_044" and scope["audit_module"] == "GeneralD6ClassAudit"
    assert inv["status"] == "ROOT_ACCEPTED_COMPILED_G044_INVENTORY"
    assert inv["proof_modules"] == ["GeneralD6ClassConstant"]
    assert type(inv["public_declarations"]) is int and inv["public_declarations"] > 0
    assert type(inv["compiled_non_theorem_declarations"]) is int and inv["compiled_non_theorem_declarations"] >= 0
    assert set(inv["counts"]) == set(inv["proof_modules"])
    assert sum(inv["counts"].values()) == inv["public_declarations"]
    assert set(inv["non_theorem_counts_by_module"]) == set(inv["proof_modules"])
    assert sum(inv["non_theorem_counts_by_module"].values()) == inv["compiled_non_theorem_declarations"]
    assert scope["compiled_non_theorem_declarations"] == inv["compiled_non_theorem_declarations"]
    assert set(inv["clean_compile_records"]) == set(inv["proof_modules"])
    assert set(inv["sources_sha256"]) == {
        str((FORMAL/"DegreeSix"/(m+".lean")).relative_to(REPO)) for m in inv["proof_modules"]}
    assert scope["proof_modules"] == inv["proof_modules"]
    assert scope["declarations"] == inv["declarations"]
    assert scope["public_declarations"] == inv["public_declarations"] == len(inv["declarations"])
    hashes(inv["sources_sha256"]); hashes(scope["inputs_sha256"])
    required = dict(inv["sources_sha256"])
    required_paths = [HERE/"reviewed_inventory.json", HERE/"generate_audit.py", HERE/"verify.py",
        HERE/"compile.py", HERE/"integrate.py", HERE/"prepare_scope.py", HERE/"independent_research_review.json", HERE/"independent_workflow_review.json",
        HERE/"reviews/luna_final_research_review.md", HERE/"reviews/luna_workflow_review.md",
        HERE/"reviews/root_research_review.md", HERE/"development_attempt_manifest.json",
        HERE/"goal_checkpoint.json", HERE/"next_goal_plan.md"]
    # The exclusions name only the scope itself and evidence finalized
    # after certification. All other existing local evidence is frozen.
    assert scope["post_certificate_evidence_exclusions"] == sorted(POST_CERTIFICATE_EXCLUSIONS)
    required_paths.extend(p for p in HERE.rglob("*")
        if p.is_file() and "__pycache__" not in p.parts and p.suffix != ".pyc"
        and not is_post_certificate_evidence(str(p.relative_to(HERE))))
    for record in inv["clean_compile_records"].values():
        report=file(record["path"]); data=read(report)
        required_paths.extend([report, report.with_suffix(".log"), file(data["source_snapshot"])])
    for path in required_paths:
        required[str(path.relative_to(REPO))] = sha(path)
    assert all(scope["inputs_sha256"].get(p)==h for p,h in required.items()), "Required evidence not frozen"
    manifest=read(HERE/"development_attempt_manifest.json")
    hashes(manifest["files_sha256"])
    actual_attempt_files={str(p.relative_to(REPO)) for suffix in ("json","log","lean")
        for p in HERE.glob("*_attempt_[0-9]*."+suffix)}
    assert set(manifest["files_sha256"]) == actual_attempt_files, "An actual development attempt was omitted"
    attempts=[read(p) for p in HERE.glob("*_attempt_[0-9]*.json")]
    assert manifest["counts"] == {"attempts":len(attempts),"successes":sum(d["returncode"]==0 for d in attempts),
        "failed_or_timed_out_attempts":sum(d["returncode"]!=0 for d in attempts),"files":len(actual_attempt_files)}
    assert len(actual_attempt_files)==3*len(attempts)
    assert all(d["timeout_seconds"]==540 and d["lean_threads"]==2 and d["source_unchanged_during_compilation"] is True for d in attempts)
    assert all(scope["inputs_sha256"].get(p)==h for p,h in manifest["files_sha256"].items()), "Attempt evidence not frozen"
    assert scope["inputs_sha256"].get(str((HERE/"reviewed_inventory.json").relative_to(REPO))) == sha(HERE/"reviewed_inventory.json")
    for record in inv["clean_compile_records"].values():
        report=file(record["path"]); data=read(report)
        assert sha(report) == record["sha256"] and data["returncode"] == 0
        assert data["source_unchanged_during_compilation"] is True
        assert sha(file(data["source_snapshot"])) == data["source_sha256"]
        assert sha(report.with_suffix(".log")) == data["log_sha256"]
        assert report.with_suffix(".log").read_text() == ""
        source=FORMAL/(data["module"].replace(".","/")+".lean")
        assert sha(source) == data["source_sha256"]
    for key in ("goal_complete","fcl073_full_claim_closed","fcl075_full_claim_closed",
                "novelty_established","external_publication"):
        assert scope["claims"][key] is False, key
    assert scope["remaining_obligations"]
    assert scope["claims"]["d6_class_constant_identification_formalized"] is True
    assert scope["claims"]["actual_general_variational_constant_identification_formalized"] is True
    review=read(HERE/"independent_research_review.json")
    assert review["status"] == "PASS_G044_INDEPENDENT_RESEARCH_REVIEW" and review["independent"] is True
    assert "luna" in review["reviewer"].lower() and review["blocking_findings"] == []
    assert review["source_count"] == len(inv["proof_modules"]) == 1
    assert review["theorem_declarations_count"] == inv["public_declarations"]
    assert review["sources_sha256"] == inv["sources_sha256"]
    assert review["review_sha256"] == sha(HERE/"reviews/luna_final_research_review.md")
    scripts=read(HERE/"independent_workflow_review.json")
    assert scripts["status"] == "PASS_G044_INDEPENDENT_WORKFLOW_REVIEW" and scripts["independent"] is True
    assert scripts["blocking_findings"] == []
    hashes(scripts["scripts_sha256"])
    assert scripts["scripts_sha256"].get(str(Path(__file__).relative_to(REPO))) == sha(Path(__file__))
    assert scripts["scripts_sha256"].get(str((HERE/"generate_audit.py").relative_to(REPO))) == sha(HERE/"generate_audit.py")
    assert scripts["scripts_sha256"].get(str((HERE/"integrate.py").relative_to(REPO))) == sha(HERE/"integrate.py")
    assert scripts["review_sha256"] == sha(HERE/"reviews/luna_workflow_review.md")
    return scope,inv


def axiom_map(text):
    items=re.findall(r"'([^']+)' depends on axioms: \[([^\]]*)\]",text)
    items += [(name,"") for name in re.findall(r"'([^']+)' does not depend on any axioms",text)]
    assert len(items)==len({name for name,_ in items}), "Duplicate axiom records inside a log"
    return {name:sorted(a.strip() for a in used.split(",") if a.strip()) for name,used in items}


def expected_inputs(scope,prior):
    frozen=dict(prior["source_sha256"])
    for path,digest in scope["inputs_sha256"].items():
        assert path not in frozen or frozen[path]==digest, ("An old input was overwritten",path)
        frozen[path]=digest
    for path in (BASE,HERE/"scope.json",HERE/"independent_workflow_review.json",HERE/"independent_research_review.json",
                 FORMAL/"DegreeSix/GeneralD6ClassAudit.lean"):
        frozen[str(path.relative_to(REPO))]=sha(path)
    return frozen


def check_artifacts(folder,r,prior,scope,inv):
    assert r["status"] == STATUS and r[SCOPE_KEY] == scope
    assert r["reviewed_new_claims"] == scope["claims"]
    assert r["remaining_obligations"] == scope["remaining_obligations"]
    assert all(r[key] is value for key,value in scope["claims"].items())
    assert r["preserved_prior_scopes"]==cumulative_prior_scopes(prior)
    expected_commands={name:data["command"] for name,data in prior["generation"].items()}
    expected_commands["general_d6_class_constant_generate_audit"]=["python3","-B",str(HERE/"generate_audit.py"),"--check"]
    assert {name:data["command"] for name,data in r["generation"].items()} == expected_commands
    assert r["new_audited_declarations"] == inv["public_declarations"]
    assert r["new_compiled_non_theorem_declarations"] == inv["compiled_non_theorem_declarations"]
    assert r["audited_declarations"] == 3137+inv["public_declarations"]
    assert len(r["builds"]) == 487+len(inv["proof_modules"])+1 == 489
    assert len(r["generation"]) == 51 and r["freshly_recompiled_modules"] == len(inv["proof_modules"])+1 == 2
    assert set(r["builds"]) == set(prior["builds"]) | {"DegreeSix."+m for m in inv["proof_modules"]+["GeneralD6ClassAudit"]}
    assert r["dependencies"] == prior["dependencies"]
    assert r["preserved_compiled_modules"] == 487 and r["previous_milestone_inputs_preserved"] == 2117
    assert r["maximum_simultaneous_lean_processes"] == 1 and r["lean_threads"] == 2
    assert r["per_command_timeout_seconds"] == 540 and 0 <= r["elapsed_seconds"] < 590
    assert r["new_proof_modules"] == len(inv["proof_modules"])
    assert r["development_attempts"] == read(HERE/"development_attempt_manifest.json")["counts"]
    assert r["prior_validation_sha256"] == sha(file(read(BASE)["g043"]["verification_path"]))
    assert r["source_sha256"] == expected_inputs(scope,prior), "Frozen input union differs"
    hashes(r["source_sha256"])
    for relative,digest in r["source_sha256"].items():
        assert sha(folder/"sources"/relative) == digest
    reconstructed={}
    for module,data in r["builds"].items():
        rel=module.replace(".","/")+".olean"
        assert data["returncode"] == 0
        if module not in prior["builds"]:
            source=FORMAL/(module.replace(".","/")+".lean")
            output=FORMAL/".lake/build/lib/lean"/rel
            assert data["command"] == ["lake","env","lean","-j2","-T4000000","-o",str(output),str(source)]
            assert 0 < data["timeout_seconds"] <= 540 and 0 <= data["elapsed_seconds"] < 590
            assert data == dict(read(folder/(module.replace(".","_")+".json")),olean_sha256=data["olean_sha256"])
        assert sha(FORMAL/".lake/build/lib/lean"/rel) == data["olean_sha256"]
        assert sha(folder/"compiled"/rel) == data["olean_sha256"]
        log=folder/(module.replace(".","_")+".log")
        assert sha(log) == data["log_sha256"] and "warning:" not in log.read_text() and "error:" not in log.read_text()
        for name,used in axiom_map(log.read_text()).items():
            assert name not in reconstructed, ("Duplicate axiom record",name)
            reconstructed[name]=used
    assert reconstructed == r["axiom_audit"], "Stored axiom audit differs from actual logs"
    for key,data in r["generation"].items():
        assert data["returncode"] == 0 and sha(folder/(key+".log")) == data["log_sha256"]
        assert data == read(folder/(key+".json"))
        assert 0 < data["timeout_seconds"] <= 540 and 0 <= data["elapsed_seconds"] < 590
    for module,data in prior["builds"].items():
        assert r["builds"][module] == dict(data,preserved_from=read(BASE)["g043"]["verification_path"],preserved_report_sha256=r["prior_validation_sha256"])
    assert set(r["axiom_audit"]) == set(prior["axiom_audit"]) | set(inv["declarations"])
    assert all(set(a) <= ALLOWED_AXIOMS for a in r["axiom_audit"].values())
    assert all(r["axiom_audit"][n] == a for n,a in prior["axiom_audit"].items())
    assert all(r["source_sha256"].get(p) == h for p,h in prior["source_sha256"].items())
    assert r["goal_complete"] is False and r["novelty_established"] is False and r["external_publication"] is False


def replay():
    global DEADLINE
    start=time.monotonic(); DEADLINE=start+585
    signal.signal(signal.SIGALRM,deadline_expired); signal.alarm(590)
    b,prior,prior_path=preservation(); scope,inv=scope_inputs()
    assert not FOLDER.exists()
    assert {"DegreeSix."+m for m in inv["proof_modules"]}.isdisjoint(prior["builds"])
    assert "GeneralD6ClassAudit" not in inv["proof_modules"]
    assert "DegreeSix.GeneralD6ClassAudit" not in prior["builds"]
    expected_sources={FORMAL/(m.replace(".","/")+".lean") for m in prior["builds"]}
    expected_sources |= {FORMAL/"DegreeSix"/(m+".lean") for m in inv["proof_modules"]+["GeneralD6ClassAudit"]}
    actual=set((FORMAL/"DegreeSix").glob("*.lean")) | {FORMAL/"DegreeSix.lean"}
    assert actual == expected_sources, (actual-expected_sources,expected_sources-actual)
    frozen=expected_inputs(scope,prior)
    env=os.environ.copy(); env["PATH"]=str(FORMAL/".tools/lean-4.34.1-linux/bin")+":"+env["PATH"]
    env["LEAN_NUM_THREADS"]="2"
    version=checked_output(["lean","--version"],FORMAL,env)
    assert version == prior["lean"]
    folder=GLOBAL/("validation_044_attempt_"+str(time.time_ns())); folder.mkdir()
    for relative,digest in frozen.items():
        target=folder/"sources"/relative;target.parent.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(file(relative),target);assert sha(target)==digest
    commands={name:data["command"] for name,data in prior["generation"].items()}
    commands["general_d6_class_constant_generate_audit"]=["python3","-B",str(HERE/"generate_audit.py"),"--check"]
    generation={name:bounded_run(command,env,folder,name) for name,command in commands.items()}
    builds={}
    for module,data in prior["builds"].items():
        builds[module]=dict(data,preserved_from=str(prior_path.relative_to(REPO)),preserved_report_sha256=sha(prior_path))
        shutil.copyfile(prior_path.parent/(module.replace(".","_")+".log"),folder/(module.replace(".","_")+".log"))
    fresh=["DegreeSix."+m for m in inv["proof_modules"]+["GeneralD6ClassAudit"]]
    for module in fresh:
        source=FORMAL/(module.replace(".","/")+".lean")
        output=FORMAL/".lake/build/lib/lean"/(module.replace(".","/")+".olean")
        data=bounded_run(["lake","env","lean","-j2","-T4000000","-o",str(output),str(source)],env,folder,module.replace(".","_"))
        data["olean_sha256"]=sha(output);builds[module]=data
    found={}
    for module,data in builds.items():
        rel=module.replace(".","/")+".olean"; target=folder/"compiled"/rel
        target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(FORMAL/".lake/build/lib/lean"/rel,target)
        for name,used in axiom_map((folder/(module.replace(".","_")+".log")).read_text()).items():
            assert name not in found, ("Duplicate axiom record",name)
            found[name]=used
    preservation(); assert all(sha(file(p))==h for p,h in frozen.items())
    elapsed=time.monotonic()-start; assert elapsed<590,elapsed
    report=dict(prior)
    for key in list(report):
        if key.endswith("_scope"):
            report.pop(key)
    report["preserved_prior_scopes"]=cumulative_prior_scopes(prior)
    report.update(status=STATUS,source_sha256=frozen,generation=generation,builds=builds,axiom_audit=found,
      audited_declarations=len(found),new_audited_declarations=inv["public_declarations"],
      new_compiled_non_theorem_declarations=inv["compiled_non_theorem_declarations"],
      new_proof_modules=len(inv["proof_modules"]),freshly_recompiled_modules=len(fresh),
      preserved_compiled_modules=487,previous_milestone_inputs_preserved=2117,
      prior_validation=str(prior_path.relative_to(REPO)),prior_validation_sha256=sha(prior_path),
      previous_final_integrity=b["previous_final_integrity"]["path"],previous_final_integrity_sha256=b["previous_final_integrity"]["sha256"],
      registry_before_sha256=REGISTRY_SHA,elapsed_seconds=elapsed,reviewed_new_claims=scope["claims"],
      remaining_obligations=scope["remaining_obligations"],verification_kind="PRESERVED_G043_AND_FRESH_D6_CLASS_CONSTANT_BRIDGE",
      maximum_simultaneous_lean_processes=1,lean_threads=2,
      development_attempts=read(HERE/"development_attempt_manifest.json")["counts"],
      replay_batches=[{"modules":len(fresh),"elapsed_seconds":elapsed}],
      preserved_baseline_replay_batches=prior["replay_batches"],
      manuscript_versions_0_2_through_0_18_preserved=True,
      **{SCOPE_KEY:scope},**scope["claims"])
    check_artifacts(folder,report,prior,scope,inv)
    write(folder/"verification.json",report)
    folder.rename(FOLDER)
    signal.alarm(0)
    print(json.dumps({"status":STATUS,"modules":len(builds),"audited_declarations":len(found),
        "new_theorems":inv["public_declarations"],"sha256":sha(FOLDER/"verification.json")},ensure_ascii=False))


def main():
    assert sys.argv[1:] in ([],["--check"])
    if sys.argv[1:]:
        _,prior,_=preservation();scope,inv=scope_inputs()
        check_artifacts(FOLDER,read(FOLDER/"verification.json"),prior,scope,inv)
        print("PASS_G044_INDEPENDENT_OFFLINE_CHECK")
    else:
        replay()


if __name__ == "__main__":
    main()
