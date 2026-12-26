import itertools, json
data=json.load(open("data/table.json"))
def mono(grid,m):
    pts=[(x,y) for x in range(m) for y in range(m)]; bad=0
    for a,b,c in itertools.combinations(pts,3):
        if (b[0]-a[0])*(c[1]-a[1])==(b[1]-a[1])*(c[0]-a[0]):
            if grid[a[0]][a[1]]==grid[b[0]][b[1]]==grid[c[0]][c[1]]: bad+=1
    return bad
for d in data:
    if d["grid"] is not None:
        assert mono(d["grid"],d["m"])==0,d
        print(f"witness m={d['m']} k={d['k']} mono triples=0 OK")
# negative controls
g=[row[:] for row in data[-1]["grid"]]; g[0][0]=g[0][1]=g[0][2]=0
assert mono(g,7)>0
assert mono([[0]*4 for _ in range(4)],4)>0
print("negative controls OK"); print("PASS")
