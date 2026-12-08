#!/bin/bash
# Usage (from the repo root): scripts/nptel/runall.sh <pdf-dir with NN.pdf> <out-dir> N [N …]
# Extracts and converts each lesson; check the result by eye before copying into ch-NN/.
set -e
S=$(cd "$(dirname "$0")" && pwd); PDF=$1; OUT=$2; shift 2
for n in "$@"; do nn=$(printf %02d $n); rm -rf "$OUT/$nn"
python3 -I "$S/extract.py" "$PDF/$nn.pdf" "$OUT/$nn" $n >/dev/null
python3 -I - "$S" "$OUT" $n <<'PY'
import json,subprocess,sys
S,OUT,n=sys.argv[1],sys.argv[2],int(sys.argv[3]); nn=f'{n:02d}'
s=json.load(open('content/class-hvac/general/rac-iitkgp/subject.json'))
T={c['number']:c['title'] for u in s['units'] for c in u['chapters']}
md=subprocess.run(['python3','-I',f'{S}/tomd.py',f'{OUT}/{nn}/draft.txt',str(n),T[n],f'content/class-hvac/general/rac-iitkgp/ch-{nn}'],capture_output=True,text=True)
open(f'{OUT}/{nn}/notes.md','w').write(md.stdout)
if md.stderr: print(nn, md.stderr[-300:])
subprocess.run(['python3','-I',f'{S}/post.py',f'{OUT}/{nn}/notes.md'])
t=md.stdout
print(nn,'words',len(t.split()),'figs',t.count('class="fig" id="fig'),'eqs',t.count('class="fig eq"'),'tables',t.count('\n|---'))
PY
done
