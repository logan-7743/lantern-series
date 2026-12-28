"""Part C: three lines of different moods, three takes each, under several settings."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from el3 import gen, balance
L = {'calm': "[calm, low voice, strained] 认输？[quiet satisfaction] 这次我听懂了。",
     'shout': "[angry] [shouting] 下面？现在不是吃面的时候！",
     'quiet': "[quiet, beaten] 灯坏了。[sighs] 我们……完蛋了。"}
which = sys.argv[1:]
print('balance before', balance())
for k, t in L.items():
    for i in (1, 2, 3):
        if 'base' in which: gen(f'con_{k}_base_{i}', t, stability=0.5)
        if 'robust' in which: gen(f'con_{k}_robust_{i}', t, stability=1.0)
        if 'seed' in which and i < 3: gen(f'con_{k}_seed_{i}', t, stability=0.5, seed=7)
        if 'ctx' in which and i == 1: gen(f'con_{k}_ctx_{i}', t, stability=0.5, previous_text="No lamp. No glasses. Okay. Just wrestling, then.")
if 'joined' in which:
    for i in (1, 2, 3): gen(f'con_joined_{i}', '\n\n'.join(L[k] for k in ('calm', 'shout', 'quiet')), stability=0.5)
print('balance after', balance())
