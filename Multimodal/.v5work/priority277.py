from audited import *
def occ(k,t):
 p=r'[\s+_‐‑–—-]*'.join(re.escape(x) for x in re.split('[ -]',k.lower()))
 return bool(re.search('(?<![a-z0-9])'+p+'(?![a-z0-9])',t.lower()))
basis={}
for k in flat:
 a=[k]+[p for p in D[k][0].split(' · ')[1:] if len(p)>3]
 texts=[tag for tag,s in S[2442:] if any(occ(p,s) for p in a)]
 rev=any(v==14 for v,n in D[k][-1]) or any(t.startswith(('T15 ','V15 ','P15 ')) for t in tags[k]+texts)
 tr=any(t.startswith(('T','V')) for t in tags[k])
 repeated=len({t for t in texts if not t.startswith('P15 ')})>=2
 basis[k]=(rev,tr,repeated,any(t.startswith('P15 ') for t in texts+tags[k]))
priority={k for k,(rev,tr,rep,explicit) in basis.items() if explicit or (rev and (tr or rep))}
if __name__=='__main__':print(len(priority),' / '.join(k for k in flat if k in priority))


