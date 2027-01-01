# Where things are, without a home folder in any file. ROOT is found from this file (…/ep09/ref/scripts/), or set LANTERN_ROOT.
# The keys file is ../lantern-hsk/.env.local beside the project, or set LANTERN_ENV. It is read, never printed.
import os
from pathlib import Path
ROOT = Path(os.environ.get('LANTERN_ROOT') or Path(__file__).resolve().parents[3])
R = str(ROOT) + '/'; E9 = R + 'ep09/'; REF = E9 + 'ref/'; CAND = E9 + 'cand/'
ENV = os.environ.get('LANTERN_ENV') or str(ROOT.parent / 'lantern-hsk' / '.env.local')
