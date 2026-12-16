from pathlib import Path
import urllib.request
import zipfile

DATA_DIR = Path(__file__).parent / "data"
DATA_DIR.mkdir(exist_ok=True)
archive = DATA_DIR / "wine+quality.zip"
url = "https://archive.ics.uci.edu/static/public/186/wine+quality.zip"
if not archive.exists():
    print("Downloading official UCI Wine Quality dataset...")
    urllib.request.urlretrieve(url, archive)
with zipfile.ZipFile(archive) as z:
    z.extractall(DATA_DIR)
print("Dataset ready:", DATA_DIR)
