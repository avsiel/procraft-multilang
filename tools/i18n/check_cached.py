"""Flag top-level `val`s whose initializer calls tr() and so cannot follow a language toggle."""
import re
import sys
from pathlib import Path

root = Path('procraft/android/app/src/main/java')
decl = re.compile(r'^(?:private |internal |public )?val\s+\w+')
stop = re.compile(r'^\s*(?:@|private |internal |public |fun |class |object |enum |data class |sealed |/\*|//)')
bad = []
for f in sorted(root.rglob('*.kt')):
    lines = f.read_text(encoding='utf-8').splitlines()
    i = 0
    while i < len(lines):
        if not decl.match(lines[i]) or 'get()' in lines[i] or 'by lazy' in lines[i] and 'tr(' not in lines[i]:
            i += 1
            continue
        start = i + 1
        j = i
        while j < len(lines):
            if j > i and (not lines[j].strip() or stop.match(lines[j])):
                break
            j += 1
        chunk = '\n'.join(lines[i:j])
        if 'tr(' in chunk:
            bad.append(f'{f.relative_to(root)}:{start}: {lines[i].strip()}')
        i = j
if bad:
    print('\n'.join(bad))
    sys.exit(1)
print('No cached top-level translations.')
