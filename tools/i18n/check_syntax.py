"""Cheap structural check of the wrapped Kotlin sources: balanced brackets and literals.

A real Kotlin compiler is the authoritative check; this catches botched automatic wrapping
without needing the Android SDK. String templates (`${...}`) and nested quotes in them are
parsed as code, so valid Kotlin like "${x ?: "fallback"}" does not look broken.
"""
import sys
from pathlib import Path

root = Path('procraft/android/app/src/main/java')
pairs = {')': '(', ']': '[', '}': '{'}


def check_file(f):
    s = f.read_text(encoding='utf-8')
    stack = []
    problem = []

    def line_at(i):
        return s.count('\n', 0, i) + 1

    def scan_string(i, quote):
        """i points at the opening quote; return the index just past the closing one."""
        i += 1
        while i < len(s):
            if s[i] == '\\':
                i += 2
                continue
            if s[i] == quote:
                return i + 1
            if s[i] == '$' and i + 1 < len(s) and s[i + 1] == '{':
                stack.append(('@', line_at(i)))
                i = scan_code(i + 2)
                continue
            i += 1
        problem.append((line_at(i), 'unterminated literal'))
        return len(s)

    def scan_code(i):
        """Scan Kotlin code; '@' on the stack marks an open `${...}` interpolation."""
        while i < len(s):
            c = s[i]
            if c == '/' and i + 1 < len(s) and s[i + 1] == '/':
                j = s.find('\n', i)
                i = len(s) if j < 0 else j + 1
                continue
            if c == '/' and i + 1 < len(s) and s[i + 1] == '*':
                j = s.find('*/', i + 2)
                i = len(s) if j < 0 else j + 2
                continue
            if s.startswith('"""', i):
                j = s.find('"""', i + 3)
                i = len(s) if j < 0 else j + 3
                continue
            if c in ('"', "'", '`'):
                i = scan_string(i, c)
                continue
            if c in '([{':
                stack.append((c, line_at(i)))
            elif c == '}' and stack and stack[-1][0] == '@':
                stack.pop()
                return i + 1
            elif c in ')]}':
                if not stack or stack[-1][0] != pairs[c]:
                    problem.append((line_at(i), f'unexpected {c}; open {stack[-5:]}'))
                    return len(s)
                stack.pop()
            i += 1
        return i

    scan_code(0)
    if not problem and stack:
        problem.append((stack[-1][1], f'unclosed {stack[-1][0]}'))
    return [(f, line, why) for line, why in problem]


bad = []
for f in sorted(root.rglob('*.kt')):
    bad.extend(check_file(f))

if bad:
    for f, line, why in bad:
        print(f'{f.relative_to(root)}:{line}: {why}')
    sys.exit(1)
print('All Kotlin files: brackets and literals balanced.')
