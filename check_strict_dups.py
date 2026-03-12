from pathlib import Path
import unicodedata, re
from collections import defaultdict
p = Path(r"c:\Users\felip\OneDrive\Desktop\Python_Scripts\hangman\soccer_players.txt")
lines = p.read_text(encoding='utf-8').splitlines()

def norm_name(name):
    name = name.strip().lower()
    name = unicodedata.normalize('NFKD', name)
    name = ''.join(ch for ch in name if not unicodedata.combining(ch))
    name = re.sub(r'[^a-z0-9]', '', name)
    return name

m = defaultdict(list)
for i,line in enumerate(lines, start=1):
    key = norm_name(line.split(',')[0]) if line.strip() else ''
    m[key].append((i,line))
dups = {k:v for k,v in m.items() if len(v)>1}
print('Total lines:', len(lines))
print('Duplicate-name groups:', len(dups))
for k,entries in sorted(dups.items(), key=lambda x:-len(x[1]))[:50]:
    print(k, '->', [e[0] for e in entries])
