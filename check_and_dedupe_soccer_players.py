from pathlib import Path
from collections import Counter, defaultdict
import datetime

p = Path("hangman/soccer_players.txt")
text = p.read_text(encoding="utf-8")
lines = text.splitlines()

# Exact duplicates
exact_counts = Counter(lines)
exact_dups = {line:cnt for line,cnt in exact_counts.items() if cnt>1}

# Normalized duplicates (strip + lower)
norm_map = defaultdict(list)
for i,line in enumerate(lines, start=1):
    key = line.strip().lower()
    norm_map[key].append(i)
norm_dups = {k:v for k,v in norm_map.items() if len(v)>1}

print(f"Total lines: {len(lines)}")
print(f"Exact duplicate entries: {len(exact_dups)}")
print(f"Normalized duplicate entries: {len(norm_dups)}")

if exact_dups:
    print("\nSample exact duplicates (line text -> count):")
    for i,(line,cnt) in enumerate(sorted(exact_dups.items(), key=lambda x:-x[1])):
        if i>=20: break
        print(f"{cnt}x -> {line}")

if norm_dups:
    print("\nSample normalized duplicates (normalized -> line numbers):")
    for i,(k,idxs) in enumerate(sorted(norm_dups.items(), key=lambda x: -len(x[1]))):
        if i>=20: break
        print(f"{len(idxs)}x -> lines {idxs[:10]}{'...' if len(idxs)>10 else ''} -> example: {lines[idxs[0]-1]}")

# If normalized duplicates found, make a timestamped backup and dedupe using normalized key
if norm_dups:
    ts = datetime.datetime.now().strftime('%Y%m%d%H%M%S')
    backup = p.with_name(p.name + f".bak.{ts}")
    backup.write_text(text, encoding='utf-8')
    print(f"\nBackup created at: {backup}")

    seen = set()
    out = []
    for line in lines:
        key = line.strip().lower()
        if key not in seen:
            seen.add(key)
            out.append(line)

    p.write_text("\n".join(out) + ("\n" if out else ""), encoding='utf-8')
    removed = len(lines) - len(out)
    print(f"Removed {removed} duplicate lines (normalized). New total: {len(out)}")
else:
    print("No normalized duplicates found; no changes made.")
