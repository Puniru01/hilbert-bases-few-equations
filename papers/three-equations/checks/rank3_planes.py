"""Independent rank-three enumeration, see ../61. Use Python 3.10+.
--run EXECUTABLE --out NEW.jsonl [--d 9 --first 20 --stop 32]
--check paths.jsonl ...                  (require complete D=3..9, or all 3..10 with --through 10)
"""
import argparse
import ast
import functools
from itertools import permutations,product
import json
from pathlib import Path
import re
import subprocess
import time

root=Path(__file__).resolve().parent
def check(ok,msg):
    if not ok:
        raise ValueError(msg)

@functools.cache
def groups(d):
    # All order-d subgroups of (Z/d)^3, by adjoining one element at a time.
    e=list(product(range(d),repeat=3))
    m={u:[tuple(i*t%d for t in u) for i in range(1,d+1)] for u in e}
    found={frozenset([(0,0,0)])}
    pending=list(found)
    while pending:
        H=pending.pop()
        for u in e:
            if u in H: continue
            q=next(i for i,v in enumerate(m[u],1) if v in H)
            if d%(len(H)*q): continue
            H1=frozenset(((x+a)%d,(y+b)%d,(z+c)%d)
                   for x,y,z in H for a,b,c in m[u][:q])
            check(len(H1)==q*len(H),("bad subgroup",d,H,u))
            if H1 not in found:
                found.add(H1)
                if len(H1)<d: pending.append(H1)
    return sorted({min(tuple(sorted((u[a],u[b],u[c]) for u in H))
                   for a,b,c in permutations(range(3))) for H in found if len(H)==d})

def rows(d,H):
    def dot(u,v): return sum(a*b for a,b in zip(u,v))
    def cross(u,v):
        x,y,z=u
        a,b,c=v
        return y*c-z*b,z*a-x*c,x*b-y*a
    pool=[u for u in product(range(-d,d+1),repeat=3)
          if u>(0,0,0) and sum(map(abs,u))<=d and all(dot(u,v)%d==0 for v in H)]
    pool.sort(key=lambda u:(sum(map(abs,u)),u))
    a=pool[0]
    b=next(u for u in pool if any(cross(a,u)))
    c=next(u for u in pool if dot(cross(a,b),u))
    return a,b,c

def colcount(d,H):
    # 3 options for a zero residue coordinate and 2 otherwise. Drop zero and -basis.
    return sum(2**(3-u.count(0))*3**u.count(0) for u in H)-4

def previous():
    old={}
    for name in ["rank3verify_D3_D7.log","rank3verify_D8.log","rank3fast2_D9.log"]:
        for line in (root/name).read_text(encoding="utf-8").splitlines():
            if line.startswith("D "):
                d=int(line.split()[1])
                continue
            m=re.fullmatch(r"(\d+) (\(\(.*\)\)) \((\d+), Counter\(([^)]*)\), \((\d+), (\d+), (\d+)\)\) [\d.]+",line)
            check(m is not None,line)
            i=int(m[1])
            tag=ast.literal_eval(m[4] or "{}")
            check(set(tag)<={0,1} and (d,i) not in old and ast.literal_eval(m[2])==groups(d)[i],line)
            old[d,i]=[tag.get(0,0),tag.get(1,0),int(m[6]),int(m[7])]
    check(set(old)=={(d,i) for d in range(3,10) for i in range(20 if d==9 else len(groups(d)))},
          "unexpected coverage of original logs")
    return old

def validate(o,old):
    d,i=o["d"],o["i"]
    H=groups(d)[i]
    check(tuple(map(tuple,o["H"]))==H and tuple(map(tuple,o["rows"]))==rows(d,H),o)
    z=o["result"]
    check(len(z)==8 and all(isinstance(x,int) and x>=0 for x in z),o)
    check(z[:2]==[d,colcount(d,H)] and z[2]>0 and 3<=z[5]<120,o)
    if (d,i) in old: check(z[3:5]+z[6:8]==old[d,i],("different terminal totals",o,old[d,i]))

def run(args):
    old=previous()
    with Path(args.out).open("x",encoding="utf-8") as out:
        for d in args.d or range(3,10):
            for i,H in enumerate(groups(d)):
                if i<args.first or (args.stop is not None and i>=args.stop):continue
                basis=rows(d,H)
                cmd=[str(Path(args.run).resolve()),str(d)]+[str(t) for u in basis+H for t in u]
                start=time.perf_counter()
                p=subprocess.run(cmd,stdout=subprocess.PIPE,text=True)
                check(p.returncode==0,(d,i,p.returncode,p.stdout))
                o=dict(d=d,i=i,H=H,rows=basis,result=list(map(int,p.stdout.split())))
                validate(o,old)
                print(json.dumps(o,separators=(",",":")),file=out,flush=True)
                print("ok",d,i,o["result"],round(time.perf_counter()-start,3),flush=True)

def verify(paths,through=9):
    old=previous()
    actual={}
    for file in paths:
        for line in Path(file).read_text(encoding="utf-8").splitlines():
            o=json.loads(line)
            validate(o,old)
            key=o["d"],o["i"]
            check(key not in actual,("duplicate",key))
            actual[key]=o["result"]
    target={(d,i) for d in range(3,through+1) for i in range(len(groups(d)))}
    check(set(actual)==target,("wrong set of orbits",sorted(target.symmetric_difference(actual))))
    for d in range(3,through+1):
        z=[v for k,v in actual.items() if k[0]==d]
        print(d,len(z),*[sum(row[j] for row in z) for j in (2,3,4)],
              *[max(row[j] for row in z) for j in (5,6,7)])
    print(len(actual),"orbits,",len(old),"also checked against Python terminal counts and maxima")

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    mode=parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--run")
    mode.add_argument("--check",nargs="+")
    parser.add_argument("--out")
    parser.add_argument("--d",type=int,nargs="+",choices=range(3,11))
    parser.add_argument("--first",type=int,default=0)
    parser.add_argument("--stop",type=int)
    parser.add_argument("--through",type=int,choices=[9,10],default=9,
                        help="largest determinant required with --check")
    args=parser.parse_args()
    if args.check:verify(args.check,args.through)
    else:run(args)
