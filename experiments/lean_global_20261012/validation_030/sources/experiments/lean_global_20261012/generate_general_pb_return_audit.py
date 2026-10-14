#!/usr/bin/env python3
"""Audit every theorem of the local extension beyond the frozen validation026."""
from pathlib import Path
import json
import re
import sys

SESSION = Path(__file__).resolve().parent
ROOT = SESSION.parents[1] / 'formal/degree_six'
PRIOR = json.loads((SESSION / 'validation_026/verification.json').read_text())
AUDIT = 'GeneralPBReturnAudit'


def ordered_modules():
    old = {m.removeprefix('DegreeSix.') for m in PRIOR['builds']}
    pending = {p.stem for p in (ROOT / 'DegreeSix').glob('*.lean')} - old - {AUDIT}
    result = []
    while pending:
        ready = [m for m in sorted(pending) if not
                 (set(re.findall(r'^import DegreeSix\.(\w+)',
                  (ROOT / 'DegreeSix' / (m + '.lean')).read_text(), re.M)) & pending)]
        assert ready, 'Cyclic imports in PB canonical-return extension'
        result.extend(ready)
        pending.difference_update(ready)
    return result


MODULES = ordered_modules()


def names():
    result = []
    for module in MODULES:
        stack = []
        for line in (ROOT / 'DegreeSix' / (module + '.lean')).read_text().splitlines():
            ns = re.fullmatch(r'namespace (\S+)', line)
            if ns:
                stack.append(ns[1])
            elif line.startswith('end '):
                assert stack and stack[-1] == line[4:], (module, line, stack)
                stack.pop()
            decl = re.match(r'theorem (\w+)', line)
            if decl:
                assert stack, (module, line)
                result.append('.'.join(stack + [decl[1]]))
        assert not stack, module
    assert len(result) == len(set(result)) and MODULES and result
    return result


def main():
    declarations = names()
    text = '\n'.join('import DegreeSix.' + m for m in MODULES)
    text += '\n\nset_option autoImplicit false\n\n'
    text += '\n'.join('#check @' + n + '\n#print axioms ' + n for n in declarations) + '\n'
    path = ROOT / 'DegreeSix' / (AUDIT + '.lean')
    if sys.argv[1:] == ['--check']:
        assert path.read_text() == text
    else:
        assert not sys.argv[1:]
        path.write_text(text)
    print(f'PASS: {len(MODULES)} proof modules, {len(declarations)} theorem signatures/axioms')


if __name__ == '__main__':
    main()
