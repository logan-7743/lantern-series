import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + '/../../v3-episode/tools')
from el4 import gen, balance, ledger
from episode import LINES, name
print('before', balance(), ledger())
which = sys.argv[1]
if which == 'test': gen('s1r07', LINES[1][4])
elif which == 'all':
    for s, r, lang, spoken, text, mood in LINES:
        if gen(name(s, r), text) is False and False: break
print('after', balance(), ledger())
