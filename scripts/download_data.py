"""Download raw mwTab dataset for Metabolomics Workbench study ST003390."""

from pathlib import Path
import requests

STUDY_ID = "ST003390"
MWTAB_URL = f"https://www.metabolomicsworkbench.org/rest/study/study_id/{STUDY_ID}/mwtab/txt"
OUT_PATH = Path(__file__).resolve().parent.parent / "data" / f"{STUDY_ID}_mwtab.txt"


def download_mwtab(url: str = MWTAB_URL, out_path: Path = OUT_PATH) -> Path:
    """Download the raw mwTab text file without modifying its contents."""
    out_path.parent.mkdir(parents=True, exist_ok=True)
    response = requests.get(url, timeout=120)
    response.raise_for_status()
    out_path.write_bytes(response.content)
    print(f"Saved {len(response.content):,} bytes to {out_path}")
    return out_path


if __name__ == "__main__":
    download_mwtab()
