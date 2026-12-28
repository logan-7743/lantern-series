"""Priority 2-4: repeat takes, pronunciation aid, request stitching. Each name is generated once only."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + '/../../v3-episode/tools')
from el4 import gen, balance, ledger, _load, RQ
from episode import LINES, name
TX = {name(s, r): t for s, r, _, _, t, _ in LINES}
rid = lambda n: _load(RQ)[n]['request_id']
print('before', balance(), ledger())
step = sys.argv[1]
if step == 'repeat':
    gen('con_shout_2', TX['s3r12']); gen('con_shout_3', TX['s3r12']); gen('con_quiet_2', TX['s5r15'])
if step == 'ipa':   # Mandarin IPA with Chao tone letters in forward slashes, in place of the character
    gen('ipa_s3r08', '[panicked] /joʊ˥˩/……/joʊ˥˩/是哪边？！'); gen('ipa_s5r13', '[quiet, defeated] 丝雨……[sad] /tɤŋ˥/……死了。')
if step == 'stitch':
    gen('st_text_s3r08', TX['s3r08'], previous_text=TX['s3r04'], next_text=TX['s3r12'])
    if gen('st_ids_s3r08', TX['s3r08'], previous_request_ids=[rid('s3r04')]):
        gen('st_ids_s3r12', TX['s3r12'], previous_request_ids=[rid('s3r04'), rid('st_ids_s3r08')])
    if gen('st_ids_s5r15', TX['s5r15'], previous_request_ids=[rid('s5r13')]):
        gen('st_ids_s5r19', TX['s5r19'], previous_request_ids=[rid('s5r13'), rid('st_ids_s5r15')])
print('after', balance(), ledger())
