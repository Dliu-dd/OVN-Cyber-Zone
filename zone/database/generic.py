import os

import lmdb

from zone.utils import misc


db_env = lmdb.open(os.path.join(misc.ZONE_BASE_PATH, 'database/zone.db'))
