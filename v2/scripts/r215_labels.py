import re, sys

t = open(sys.argv[1], encoding='utf-8').read()
labels = set(re.findall(r'\\label\{([^}]+)\}', t))
refs = re.findall(r'\\(?:ref|eqref|cref|Cref|autoref)\{([^}]+)\}', t)
print('labels', len(labels), 'refs', len(refs))
print('MISSING:', sorted({r for r in refs if r not in labels}))
lines = t.split('\n')
for i, l in enumerate(lines[8599:], start=8600):
    for r in re.findall(r'\\(?:ref|eqref|cref|Cref)\{([^}]+)\}', l):
        if r not in labels:
            print('line', i, r)
for name in sys.argv[2:]:
    hits = [i + 1 for i, l in enumerate(lines) if ('\\label{' + name + '}') in l]
    print(name, hits, [lines[h - 2][:50] for h in hits])
