"""Point the app at a throwaway database before any app module is imported.

The app reads NOTES_DB_PATH at import time, so we set it here (conftest is
imported before test modules) to keep the real notes.db untouched.
"""

import os
import tempfile

_TMP_DB = os.path.join(tempfile.gettempdir(), "truva_notes_test.db")
if os.path.exists(_TMP_DB):
    os.remove(_TMP_DB)
os.environ["NOTES_DB_PATH"] = _TMP_DB
