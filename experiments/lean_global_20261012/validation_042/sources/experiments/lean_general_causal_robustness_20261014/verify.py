#!/usr/bin/env python3
"""Preserve G041 and replay only the independently accepted G042 modules.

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
BASE_SHA = "c0190ba3e80598193d72674fe0f0d2c9d73c1eb6f2cd403149a9fbfe4bb953cd"
REGISTRY_SHA = "b8ae554bbbfdef0256acbd4a29b593f4e522c5a60ef119926fb6e20252548e31"
STATUS = "PASS_LEAN_GENERAL_CAUSAL_ROBUSTNESS"
SCOPE_KEY = "general_causal_robustness_scope"
ALLOWED_AXIOMS = {"propext","Classical.choice","Quot.sound"}
FOLDER = GLOBAL / "validation_042"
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
    assert sha(BASE) == BASE_SHA
    b=read(BASE); g=b["g041"]
    p=file(g["validation_path"]); prior=read(p)
    assert sha(p) == g["validation_sha256"]
    assert sha(file(g["final_integrity_path"])) == g["final_integrity_sha256"]
    assert prior["status"] == g["validation_status"] == "PASS_LEAN_GENERAL_CAUSAL_HORIZON_MINIMAX"
    assert len(prior["builds"]) == 470 and prior["audited_declarations"] == 2996
    assert len(prior["source_sha256"]) == 1881 and len(prior["generation"]) == 48
    assert prior["source_sha256"] == g["source_sha256"] and prior["builds"] == g["compiled_builds"]
    assert prior["generation"] == g["generation"] and prior["dependencies"] == g["dependencies"]
    assert sha(HERE/"registry_before.json") == REGISTRY_SHA == b["registry_before"]["sha256"]
    before=read(HERE/"registry_before.json")
    assert len(before["claims"]) == 262 and len(before["formal_verifications"]) == 43
    if check_registry:
        assert sha(REPO/"reports/claims.json") == REGISTRY_SHA
    for key in ("source_sha256","complete_archive_inventory_sha256",
                "historical_files_preserved_sha256","notes_and_reviews_to_preserve_sha256",
                "finalization_scripts_sha256","finalization_artifacts_sha256","pb_snapshot_artifacts_sha256"):
        hashes(g[key])
    assert len(g["complete_archive_inventory_sha256"]) == 3201
    assert len(g["historical_files_preserved_sha256"]) == 4976
    for relative,digest in prior["source_sha256"].items():
        assert sha(p.parent/"sources"/relative) == digest
    for module,data in prior["builds"].items():
        rel=module.replace(".","/")+".olean"
        assert sha(FORMAL/".lake/build/lib/lean"/rel) == data["olean_sha256"]
        assert sha(p.parent/"compiled"/rel) == data["olean_sha256"]
        assert sha(p.parent/(module.replace(".","_")+".log")) == data["log_sha256"]
    assert sha(FORMAL/"lake-manifest.json") == g["lake_manifest_sha256"]
    packages=read(FORMAL/"lake-manifest.json")["packages"]
    for package in packages:
        rev=checked_output(["git","-C",str(FORMAL/".lake/packages"/package["name"]),"rev-parse","HEAD"],FORMAL)
        assert rev == package["rev"] == prior["dependencies"][package["name"]]
    assert checked_output(["git","rev-parse","HEAD"],REPO) == b["base_commit"] == prior["base_commit"]
    return b,prior,p


def scope_inputs():
    scope=read(HERE/"scope.json"); inv=read(HERE/"reviewed_inventory.json")
    assert scope["status"] == STATUS and scope["scope_key"] == SCOPE_KEY
    assert inv["status"] == "ROOT_ACCEPTED_COMPILED_G042_INVENTORY"
    assert scope["proof_modules"] == inv["proof_modules"]
    assert scope["declarations"] == inv["declarations"]
    assert scope["public_declarations"] == inv["public_declarations"] == len(inv["declarations"])
    hashes(inv["sources_sha256"]); hashes(scope["inputs_sha256"])
    required = dict(inv["sources_sha256"])
    required_paths = [HERE/"reviewed_inventory.json", HERE/"generate_audit.py", HERE/"verify.py",
        HERE/"compile.py", HERE/"integrate.py", HERE/"independent_research_review.json", HERE/"independent_workflow_review.json",
        HERE/"reviews/luna_final_research_review.md", HERE/"reviews/luna_workflow_review.md",
        HERE/"reviews/root_research_review.md", HERE/"development_attempt_manifest.json",
        HERE/"goal_checkpoint.json", HERE/"next_goal_plan.md"]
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
                "novelty_established","external_publication","general_private_seed_reduction_closed"):
        assert scope["claims"][key] is False, key
    assert scope["remaining_obligations"]
    assert scope["claims"]["state_budget_padding_formalized"] is True
    assert scope["claims"]["general_kernel_rationalization_closed"] is True
    assert scope["claims"]["finite_initial_private_seed_minimax_formalized"] is True
    review=read(HERE/"independent_research_review.json")
    assert review["status"] == "PASS_G042_INDEPENDENT_RESEARCH_REVIEW" and review["independent"] is True
    assert "luna" in review["reviewer"].lower() and review["blocking_findings"] == []
    assert review["sources_sha256"] == inv["sources_sha256"]
    assert review["review_sha256"] == sha(HERE/"reviews/luna_final_research_review.md")
    scripts=read(HERE/"independent_workflow_review.json")
    assert scripts["status"] == "PASS_G042_INDEPENDENT_WORKFLOW_REVIEW" and scripts["independent"] is True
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
                 FORMAL/"DegreeSix/GeneralCausalRobustnessAudit.lean"):
        frozen[str(path.relative_to(REPO))]=sha(path)
    return frozen


def check_artifacts(folder,r,prior,scope,inv):
    assert r["status"] == STATUS and r[SCOPE_KEY] == scope
    assert r["reviewed_new_claims"] == scope["claims"]
    assert r["remaining_obligations"] == scope["remaining_obligations"]
    assert all(r[key] is value for key,value in scope["claims"].items())
    expected_commands={name:data["command"] for name,data in prior["generation"].items()}
    expected_commands["general_causal_robustness_generate_audit"]=["python3","-B",str(HERE/"generate_audit.py"),"--check"]
    assert {name:data["command"] for name,data in r["generation"].items()} == expected_commands
    assert r["new_audited_declarations"] == inv["public_declarations"]
    assert r["audited_declarations"] == 2996+inv["public_declarations"]
    assert len(r["builds"]) == 470+len(inv["proof_modules"])+1
    assert len(r["generation"]) == 49 and r["freshly_recompiled_modules"] == len(inv["proof_modules"])+1
    assert set(r["builds"]) == set(prior["builds"]) | {"DegreeSix."+m for m in inv["proof_modules"]+["GeneralCausalRobustnessAudit"]}
    assert r["dependencies"] == prior["dependencies"]
    assert r["new_proof_modules"] == len(inv["proof_modules"])
    assert r["development_attempts"] == read(HERE/"development_attempt_manifest.json")["counts"]
    assert r["prior_validation_sha256"] == sha(file(read(BASE)["g041"]["validation_path"]))
    assert r["source_sha256"] == expected_inputs(scope,prior), "Frozen input union differs"
    hashes(r["source_sha256"])
    for relative,digest in r["source_sha256"].items():
        assert sha(folder/"sources"/relative) == digest
    reconstructed={}
    for module,data in r["builds"].items():
        rel=module.replace(".","/")+".olean"
        assert data["returncode"] == 0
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
    for module,data in prior["builds"].items():
        assert r["builds"][module] == dict(data,preserved_from=read(BASE)["g041"]["validation_path"],preserved_report_sha256=r["prior_validation_sha256"])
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
    assert "GeneralCausalRobustnessAudit" not in inv["proof_modules"]
    assert "DegreeSix.GeneralCausalRobustnessAudit" not in prior["builds"]
    expected_sources={FORMAL/(m.replace(".","/")+".lean") for m in prior["builds"]}
    expected_sources |= {FORMAL/"DegreeSix"/(m+".lean") for m in inv["proof_modules"]+["GeneralCausalRobustnessAudit"]}
    actual=set((FORMAL/"DegreeSix").glob("*.lean")) | {FORMAL/"DegreeSix.lean"}
    assert actual == expected_sources, (actual-expected_sources,expected_sources-actual)
    frozen=expected_inputs(scope,prior)
    env=os.environ.copy(); env["PATH"]=str(FORMAL/".tools/lean-4.34.1-linux/bin")+":"+env["PATH"]
    env["LEAN_NUM_THREADS"]="2"
    version=checked_output(["lean","--version"],FORMAL,env)
    assert version == prior["lean"]
    folder=GLOBAL/("validation_042_attempt_"+str(time.time_ns())); folder.mkdir()
    for relative,digest in frozen.items():
        target=folder/"sources"/relative;target.parent.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(file(relative),target);assert sha(target)==digest
    commands={name:data["command"] for name,data in prior["generation"].items()}
    commands["general_causal_robustness_generate_audit"]=["python3","-B",str(HERE/"generate_audit.py"),"--check"]
    generation={name:bounded_run(command,env,folder,name) for name,command in commands.items()}
    builds={}
    for module,data in prior["builds"].items():
        builds[module]=dict(data,preserved_from=str(prior_path.relative_to(REPO)),preserved_report_sha256=sha(prior_path))
        shutil.copyfile(prior_path.parent/(module.replace(".","_")+".log"),folder/(module.replace(".","_")+".log"))
    fresh=["DegreeSix."+m for m in inv["proof_modules"]+["GeneralCausalRobustnessAudit"]]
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
    previous_scopes={key:report.pop(key) for key in list(report) if key.endswith("_scope")}
    report["preserved_prior_scopes"]=previous_scopes
    report.update(status=STATUS,source_sha256=frozen,generation=generation,builds=builds,axiom_audit=found,
      audited_declarations=len(found),new_audited_declarations=inv["public_declarations"],
      new_proof_modules=len(inv["proof_modules"]),freshly_recompiled_modules=len(fresh),
      preserved_compiled_modules=470,previous_milestone_inputs_preserved=1881,
      prior_validation=str(prior_path.relative_to(REPO)),prior_validation_sha256=sha(prior_path),
      previous_final_integrity=b["g041"]["final_integrity_path"],previous_final_integrity_sha256=b["g041"]["final_integrity_sha256"],
      registry_before_sha256=REGISTRY_SHA,elapsed_seconds=elapsed,reviewed_new_claims=scope["claims"],
      remaining_obligations=scope["remaining_obligations"],verification_kind="PRESERVED_G041_AND_FRESH_CAUSAL_ROBUSTNESS",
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
        print("PASS_G042_INDEPENDENT_OFFLINE_CHECK")
    else:
        replay()


if __name__ == "__main__":
    main()
