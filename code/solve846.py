import itertools, json, time
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy import sparse
def triples(m):
    pts=[(x,y) for x in range(m) for y in range(m)]
    return pts,[t for t in itertools.combinations(pts,3)
        if (t[1][0]-t[0][0])*(t[2][1]-t[0][1])==(t[1][1]-t[0][1])*(t[2][0]-t[0][0])]
def solve(m,k,tl=300):
    pts,tr=triples(m); idx={p:i for i,p in enumerate(pts)}; nv=m*m*k
    rows=[];lb=[];ub=[]
    for i in range(m*m):
        r=np.zeros(nv);r[i*k:(i+1)*k]=1;rows.append(r);lb.append(1);ub.append(1)
    for a,b,c in tr:
        for col in range(k):
            r=np.zeros(nv)
            for p in (a,b,c): r[idx[p]*k+col]=1
            rows.append(r);lb.append(0);ub.append(2)
    t0=time.time()
    res=milp(np.zeros(nv),integrality=np.ones(nv),bounds=Bounds(0,1),
        constraints=LinearConstraint(sparse.csr_matrix(np.array(rows)),np.array(lb),np.array(ub)),
        options={'time_limit':tl,'mip_rel_gap':0})
    grid=None
    if res.x is not None and res.status==0:
        col=[int(np.argmax(res.x[i*k:(i+1)*k])) for i in range(m*m)]
        grid=[col[x*m:(x+1)*m] for x in range(m)]  # grid[x][y]
    return {"m":m,"k":k,"status":int(res.status),"grid":grid,"seconds":round(time.time()-t0,2)}
out=[]
for m,k in [(4,2),(5,2),(5,3),(6,3),(6,4)]:
    d=solve(m,k); print(m,k,"status",d["status"],d["seconds"],"s",flush=True); out.append(d)
# heuristic witness k=4,m=7 found by local search 2026-12-26; verified in verify846.py
out.append({"m":7,"k":4,"status":"witness-heuristic","grid":[[0,1,3,0,2,1,2],[3,0,0,1,2,2,3],[2,2,1,3,1,0,3],[1,0,2,3,3,0,1],[2,3,1,0,1,2,0],[1,3,2,1,0,3,0],[0,1,3,2,0,1,2]]})
json.dump(out,open("data/table.json","w"),indent=1)
assert [d["status"] for d in out[:5]]==[0,2,0,2,0]
print("PASS")
