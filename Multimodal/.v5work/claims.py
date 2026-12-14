import json,sys
R,S=json.load(open('claims.json',encoding='utf8'))
def view(a,b):
 for i in range(a,b):
  rows=[r for r in R if r[0]==i];print(i,rows[0][1]);print(' '.join(str(n+1)+r[3] for n,r in enumerate(rows)))
  ids=list(dict.fromkeys(r[4][j] for j in [0,3,1] for r in rows))
  for x in ids:print(x,S[x][1][:165])
if __name__=='__main__':view(*map(int,sys.argv[1:]))
