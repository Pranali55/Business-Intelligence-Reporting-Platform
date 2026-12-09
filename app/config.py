import os
from pathlib import Path
BASE=Path(__file__).resolve().parent.parent
DATABASE_URL=os.getenv("DATABASE_URL",f"sqlite:///{BASE/'bi_reporting.db'}")
MAX_UPLOAD_BYTES=int(os.getenv("MAX_UPLOAD_BYTES","5000000"))
