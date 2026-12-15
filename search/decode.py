import sys,json
# decode.py out.cnf solver_output out.json note
cnf,so,out=sys.argv[1],sys.argv[2],sys.argv[3]
vals=set()
for line in open(so):
    if line.startswith('v '): vals|=set(int(x) for x in line.split()[1:] if int(x)>0)
L=open(cnf+'.map').read().split('\n'); n=int(L[0]); M=[[-1]*n for _ in range(n)]
for ln in L[1:]:
    if not ln.strip(): continue
    a=list(map(int,ln.split())); i,j,r=a[:3]; sg=a[3:]
    cr=[c for c in range(6) if r*6+c+1 in vals][0]; M[i][j]=M[j][i]=sg[cr]
json.dump({"r":6,"n":n,"matrix":M,"note":sys.argv[4] if len(sys.argv)>4 else ""},open(out,"w"))
