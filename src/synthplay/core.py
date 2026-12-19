from __future__ import annotations
import json
from pathlib import Path
from typing import Any, Callable

def load_task(path): return json.loads(Path(path).read_text())

def evaluate_program(func:Callable, task:dict) -> dict:
    passed=0; total=0; failures=[]
    for ex in task.get('examples',[]):
        total+=1
        inp=ex['input']
        expected=ex['output']
        try:
            if isinstance(inp, list): got=func(*inp)
            else: got=func(inp)
        except Exception as e:
            failures.append({'input':inp,'expected':expected,'error':str(e)}); continue
        if got==expected: passed+=1
        else: failures.append({'input':inp,'expected':expected,'got':got})
    return {'task':task.get('name'),'passed':passed,'total':total,'ok':passed==total,'failures':failures[:5]}

# tiny baseline solvers
def solve_double(x): return x*2
def solve_increment(x): return x+1
def solve_sum(a,b): return a+b
def solve_reverse(s): return s[::-1]

SOLVERS={'double':solve_double,'increment':solve_increment,'sum':solve_sum,'reverse':solve_reverse}

def run_task(task:dict, solver_name:str):
    fn=SOLVERS.get(solver_name)
    if not fn: raise KeyError(f'unknown solver {solver_name}')
    return evaluate_program(fn, task)
