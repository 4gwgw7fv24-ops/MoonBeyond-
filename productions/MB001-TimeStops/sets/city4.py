"""MB001 V4 street: same buildings as city.py, better shop names. Geometry is unchanged, so the ground and glass plates still line up."""
import os; exec(compile(open('productions/MB001-TimeStops/sets/city.py').read(), 'city.py', 'exec'))
NAMES4 = {'TOYS': 'TICK TOYS', 'BOOKS': 'LONG STORY SHORT', 'COFFEE': 'DÉJÀ BREW', 'BAKERY': 'PIE R SQUARED', 'BIKES': 'TWO TIRED', 'RECORDS': 'VINYL COUNTDOWN', 'FLOWERS': 'THYME STOPS'}
B = [(*b[:5], NAMES4.get(b[5], b[5]), *b[6:]) for b in B]
def facade4(P): return facade(P)
