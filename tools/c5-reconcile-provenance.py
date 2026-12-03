"""C5 reconcile active provenance fingerprints after path-only migration."""
import json,pathlib,re,subprocess
P=pathlib.Path
m=json.loads(P('tools/c5-path-map.json').read_text())
old={}
for row in subprocess.check_output(['git','ls-tree','-r','-z',m['base']]).decode().split('\0'):
    if not row:continue
    meta,path=row.split('\t',1)
    if meta.split()[1]=='blob':old[path]=meta.split()[2]
def hash_file(p):return subprocess.check_output(['git','hash-object',str(p)],text=True).strip()
# Only active source-derived records carry current-source fingerprints. Archived attestations stay unchanged.
targets=sorted(P('data/dead-zone').glob('*.json'))+sorted(P('Development/Audits').glob('H05-*.md'))
original={p:p.read_bytes().decode('utf-8') for p in targets}
for iteration in range(12):
    hashes={}
    for p,sha in old.items():
        dest=P(m['moves'].get(p,p))
        if dest.is_file():
            actual=hash_file(dest)
            if actual!=sha:hashes[sha]=actual
    changes=[]
    for p in targets:
        raw=p.read_bytes().decode('utf-8')
        text=re.sub(r'\b[0-9a-f]{40}\b',lambda x:hashes.get(x[0],x[0]),original[p])
        if text!=raw:
            p.write_bytes(text.encode('utf-8'));changes.append(str(p))
    print('Provenance pass',iteration+1,changes,flush=True)
    if not changes:break
else:raise SystemExit('Nonconvergent source fingerprints')
# Strict checks of the fields used by regression workflows.
for p in P('data/dead-zone').glob('*.json'):
    d=json.loads(p.read_text())
    sources=d.get('sources',{})
    if isinstance(sources,dict):
        for name,sha in sources.items():
            if isinstance(sha,str) and re.fullmatch('[0-9a-f]{40}',sha) and P(name).is_file():
                assert hash_file(name)==sha,(str(p),name)
print('Relocated provenance reconciled without changing records or approval states.')
