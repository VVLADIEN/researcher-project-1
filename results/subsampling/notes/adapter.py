"""Вызов адаптера ResearcherOS: python adapter.py <операция> <файл args.json | ->"""
import json, subprocess, sys
S = r"C:\Program Files\ResearcherOS\resources\server"
RUN = "run-fa62b774e9f849c4a5a6d0529b1951dc"
def call(op, **args):
    r = subprocess.run([S + r"\researchos-server.exe", "--research-tools"], cwd=S + r"\_internal",
                       input=json.dumps(dict(run_id=RUN, operation=op, args=args)).encode(), capture_output=True)
    out = r.stdout.decode("utf-8", "replace")
    if r.returncode:
        raise RuntimeError(out + r.stderr.decode("utf-8", "replace"))
    return json.loads(out)
