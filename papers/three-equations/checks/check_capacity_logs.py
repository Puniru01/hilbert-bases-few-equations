"""Validate stored logs and compare common terminals. Does not re-run the C searches.
Optionally also pass files from a full replay of the capacity search over D = 3,...,10."""
from pathlib import Path
import sys
import json
from rank3_planes import groups, previous, validate, verify, check
from rank3verify import hnf_orbits

root = Path(__file__).resolve().parent
def load_logs(paths):
    result = {}
    old = previous()
    for name in paths:
        for line in Path(name).read_text(encoding="utf-8").splitlines():
            o = json.loads(line)
            validate(o,old)
            key = o["d"],o["i"]
            check(key not in result, ("duplicate",key))
            result[key] = o["result"]
    return result

if __name__ == "__main__":
    for d in range(3,11):
        check(groups(d) == sorted(hnf_orbits(d)),("HNF",d))
    print("HNF and subgroup checks OK")
    planes = [root/("planes_"+s+".jsonl") for s in
              ("D3_D8","D9_head","D9_tail","D10_head","D10_tail")]
    caps = [root/("capacity_"+s+".jsonl") for s in ("D3_D9","D10_start","D10_end")]
    verify(planes[:3]+caps[1:],10)
    verify(caps,10)
    a,b = load_logs(planes),load_logs(caps)
    check(set(a)=={key for key in b if key < (10,39)},"unexpected planes coverage")
    for key,u in a.items():
        v = b[key]
        check(u[:2]+u[3:5]+u[6:]==v[:2]+v[3:5]+v[6:],(key,u,v))
    trial=load_logs([root/"capacity_trial3.jsonl"])
    check(trial=={(10,3):b[10,3]},"trial differs")
    print(len(a),"matching planes/capacity orbit results;",len(b),"capacity orbits")
    print("total capacity nodes and label counts:",*[sum(u[j] for u in b.values()) for j in (2,3,4)])
    if len(sys.argv)>1:
        check(load_logs(sys.argv[1:])==b,"replay differs from archived results")
        print("all fresh capacity replay results including node counts match")
