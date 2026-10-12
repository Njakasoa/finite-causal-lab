"""Send exactly the historical prompt68 after user request to revisit all missed Claude calls once, one hour."""
from hashlib import sha256
from pathlib import Path
import json
import os
import signal
import subprocess
import time

ROOT=Path(__file__).resolve().parents[2]
HERE=Path(__file__).resolve().parent
PROMPT=ROOT/'experiments/round68_claude/prompt_prepared.md'
EXPECTED='6b07cd10d892ca2ef4d34b25fdf1ae5396d2e4ab7c3eef726451172d2004b5ed'


def save(name,data):(HERE/name).write_text(json.dumps(data,indent=2)+'\n')


def main():
    assert not (HERE/'run.json').exists(),'No second launch on an observation timeout'
    prompt=PROMPT.read_bytes();assert sha256(prompt).hexdigest()==EXPECTED
    argv=['/home/njakasoa/.local/bin/claude','-p','--model','claude-opus-5-5',
          '--effort','high','--safe-mode','--tools','','--strict-mcp-config',
          '--no-session-persistence','--permission-mode','dontAsk','--output-format','json']
    env=dict(os.environ);env['CLAUDE_CODE_MAX_OUTPUT_TOKENS']='128000'
    save('command.json',dict(argv=argv,timeout_seconds=3600,max_output_tokens=128000,
       prompt_sha256=EXPECTED,transmitted_documents=[str(PROMPT.relative_to(ROOT))],
       cwd='/tmp',tools_enabled=False,
       authorization="Direct explicit user answer this turn to question call_a5da81bd79ab47ccb2b33350bd5ede91: Oui, autoriser cet envoi. Authorizes the sole prepared prompt68 with internal equations of cards54/55/114/115, Claude Opus5.5High via WSL, timeout one hour, no other file or repository access.",
       phase='Separate round79 missed-consultation follow-up; only original prompt68 bytes, no additional documents or repository access.'))
    start=time.monotonic();timed_out=False
    with (HERE/'result.json').open('wb') as out,(HERE/'stderr.log').open('wb') as err:
        process=subprocess.Popen(argv,stdin=subprocess.PIPE,stdout=out,stderr=err,
                                 cwd='/tmp',env=env,start_new_session=True)
        save('run.json',dict(status='RUNNING',pid=process.pid,timeout_seconds=3600,prompt_sha256=EXPECTED))
        print(json.dumps(dict(status='RUNNING',pid=process.pid,timeout_seconds=3600)),flush=True)
        try:process.communicate(input=prompt,timeout=3600)
        except subprocess.TimeoutExpired:
            timed_out=True;os.killpg(process.pid,signal.SIGTERM)
            try:process.communicate(timeout=15)
            except subprocess.TimeoutExpired:
                os.killpg(process.pid,signal.SIGKILL);process.communicate()
    result=dict(status='TERMINAL_TIMEOUT' if timed_out else 'TERMINAL',returncode=process.returncode,
       timed_out=timed_out,elapsed_seconds=time.monotonic()-start,timeout_seconds=3600,
       launched_once=True,prompt_sha256=EXPECTED,result_sha256=sha256((HERE/'result.json').read_bytes()).hexdigest())
    save('run.json',result);print(json.dumps(result),flush=True)


if __name__=='__main__':main()
