from synthplay.core import load_task, run_task
from pathlib import Path

def test_double():
    task=load_task(Path(__file__).resolve().parents[1]/'tasks/double.json')
    r=run_task(task,'double')
    assert r['ok'] and r['passed']==3
