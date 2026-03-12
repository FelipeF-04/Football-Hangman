from pathlib import Path
from collections import defaultdict
import datetime
import unicodedata
import re

# use absolute path to avoid cwd issues
p = Path(r"c:\Users\felip\OneDrive\Desktop\Python_Scripts\hangman\soccer_players.txt")
text = p.read_text(encoding="utf-8")
lines = text.splitlines()

# Map normalized name -> list of (index, line)
def norm_name(name):
    name = name.strip().lower()
    name = unicodedata.normalize('NFKD', name)
    name = ''.join(ch for ch in name if not unicodedata.combining(ch))
    name = re.sub(r'[^a-z0-9]', '', name)
    return name

name_map = defaultdict(list)
for i, line in enumerate(lines, start=1):
    if not line.strip():
        key = ""
    else:
        key = norm_name(line.split(',')[0])
    name_map[key].append((i, line))

dups = {k:v for k,v in name_map.items() if len(v) > 1}
print(f"Total lines: {len(lines)}")
print(f"Names with >1 occurrence: {len(dups)}")
if dups:
    print("\nSample duplicate names (name -> occurrences -> example lines):")
    for i, (name, entries) in enumerate(sorted(dups.items(), key=lambda x: -len(x[1]))):
        if i >= 30:
            break
        idxs = [str(idx) for idx,_ in entries[:10]]
        example = entries[0][1]
        print(f"{name!r} -> {len(entries)} occurrences -> lines {', '.join(idxs)} -> example: {example}")

# Backup and dedupe keeping first occurrence of each normalized name
if dups:
    ts = datetime.datetime.now().strftime('%Y%m%d%H%M%S')
    backup = p.with_name(p.name + f".bak.{ts}")
    backup.write_text(text, encoding='utf-8')
    print(f"\nBackup created: {backup}")

    seen = set()
    out = []
    for line in lines:
        key = norm_name(line.split(',')[0]) if line.strip() else ""
        if key not in seen:
            seen.add(key)
            out.append(line)

    p.write_text("\n".join(out) + ("\n" if out else ""), encoding='utf-8')
    removed = len(lines) - len(out)
    print(f"Removed {removed} lines; new total: {len(out)}")
else:
    print("No duplicate names found; no changes made.")
