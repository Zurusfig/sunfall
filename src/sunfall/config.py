import os
from pathlib import Path

# Where SunFall's data lives. Set SUNFALL_DATA per machine; falls back to Colab's Drive path.
DATA = Path(os.environ.get("SUNFALL_DATA", "/content/drive/MyDrive/sunfall"))
RAW = DATA / "raw"
PROCESSED = DATA / "processed"