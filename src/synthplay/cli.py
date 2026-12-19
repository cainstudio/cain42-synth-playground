from __future__ import annotations
import argparse, json
from .core import load_task, run_task, SOLVERS

def main(argv=None):
    p=argparse.ArgumentParser(prog='synthplay', description='CAIN-42 Program Synthesis Playground')
    sub=p.add_subparsers(dest='cmd',required=True)
    r=sub.add_parser('run'); r.add_argument('--task',required=True); r.add_argument('--solver',required=True)
    l=sub.add_parser('list-solvers')
    a=p.parse_args(argv)
    if a.cmd=='list-solvers':
        print(json.dumps(sorted(SOLVERS.keys()))); return 0
    task=load_task(a.task); res=run_task(task,a.solver); print(json.dumps(res,indent=2,ensure_ascii=False))
    return 0 if res['ok'] else 2
if __name__=='__main__': raise SystemExit(main())
