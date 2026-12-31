# Where things are, without a home folder in any file. ROOT is found from this file (…/ep08/ref/scripts/), or set LANTERN_ROOT.
# The keys file is ../lantern-hsk/.env.local beside the project, or set LANTERN_ENV. It is read, never printed.
import os
from pathlib import Path
ROOT = Path(os.environ.get('LANTERN_ROOT') or Path(__file__).resolve().parents[3])
R = str(ROOT) + '/'; E8 = R + 'ep08/'; REF = E8 + 'ref/'; CAND = E8 + 'cand/'
ENV = os.environ.get('LANTERN_ENV') or str(ROOT.parent / 'lantern-hsk' / '.env.local')
