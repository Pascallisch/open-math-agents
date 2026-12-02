"""Independently replay the two-outer-prime theorem in libz3 integer arithmetic."""
from ctypes import CDLL, c_char_p, c_void_p
from ctypes.util import find_library
from itertools import product

M = 815634435
S = 2*M-6
HOLES = (2,M-8,M-5,M-4,M-3,M-2,M-1,M+2,S-2)


def check():
    path = find_library('z3')
    if not path:
        raise RuntimeError('This optional independent replay requires libz3')
    library = CDLL(path)

    def bind(name, result, *arguments):
        symbol = getattr(library,name)
        symbol.restype = result
        symbol.argtypes = list(arguments)
        return symbol

    config = bind('Z3_mk_config',c_void_p)()
    context = bind('Z3_mk_context',c_void_p,c_void_p)(config)
    evaluate = bind('Z3_eval_smtlib2_string',c_char_p,c_void_p,c_char_p)

    def run(query):
        return evaluate(context,query.encode()).decode().strip()

    clauses = ['(>= x 815634431)', '(<= x 1359390724)', '(>= y 815634461)',
               '(<= y 1631268841)', '(> y x)', '(>= e 1631269518)',
               '(< e (+ (* 10 y) (* 3 x)))', '(or (= (mod e 36) 6) (= (mod e 36) 30))']
    for var in ('x','y'):
        clauses += [f'(not (= (mod {var} {p}) 0))' for p in (2,3)]
    digits = [0,1,*range(3,26)]
    shifts = sorted(((b,c) for b,c in product(digits,repeat=2) if b+c<=25),key=lambda bc:(sum(bc),bc))
    for b,c in shifts:
        residue = f'(- e (* {b} x) (* {c} y))'
        misses = [f'(< {residue} 0)', f'(> {residue} {S})']
        misses += [f'(= {residue} {h})' for h in HOLES]
        clauses.append('(or '+ ' '.join(misses)+')')
    declarations = [f'(declare-const {v} Int)' for v in ('x','y','e')]
    run('\n'.join(declarations+[f'(assert {c})' for c in clauses]))
    families = [f'(and (= (- y x) {d}) (= (- e x) {M+j}))'
                for d,j in ((4,-4),(2,-2),(6,-2),(4,2),(6,2),(10,2))]
    families += [f'(= (- e x y) {M+j})' for j in (-5,-3,-1)]
    tests = [('E >= 3x', '(>= e (* 3 x))'),
             ('E < 3x outside the nine families','(and (< e (* 3 x)) (not (or '+' '.join(families)+')))')]
    for name,condition in tests:
        run(f'(push) (assert {condition})')
        outcome = run('(check-sat)')
        print(name, outcome, flush=True)
        assert outcome == 'unsat'
        run('(pop)')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    check()
