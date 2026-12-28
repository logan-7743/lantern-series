"""Part B: one Chinese and one English sentence, each said ten ways, quietest to loudest. Only the tag changes."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
RUNGS = [('whispering', '[whispers]'), ('scared', '[scared, small voice]'), ('sad', '[sad]'), ('tired', '[tired, exhausted]'), ('flat', '[flat, deadpan]'),
         ('amused', '[amused]'), ('cocky', '[cocky] [smug]'), ('annoyed', '[annoyed]'), ('angry', '[angry]'), ('shouting', '[shouting]')]
SENT = {'zh': '我们有麻烦了。', 'en': 'I knew that one.'}
lname = lambda lang, i, mood: f'lad_{lang}_{i + 1:02d}_{mood}'
if __name__ == '__main__':
    from el3 import gen, balance, ledger
    print('balance before', balance(), 'ledger', ledger())
    for lang, s in SENT.items():
        for i, (mood, tag) in enumerate(RUNGS): gen(lname(lang, i, mood), f'{tag} {s}', stability=0.5)
    print('balance after', balance(), 'ledger', ledger())
