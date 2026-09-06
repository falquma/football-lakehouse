import requests
from pathlib import Path

def download_match_csv(league_code: str, season: str, dest_dir: Path) -> Path:
    """
    Downloads one football-data.co.uk match CSV and saves it unmodified.
    """
    url = f"https://www.football-data.co.uk/mmz4281/{season}/{league_code}.csv"

    response = requests.get(url)
    response.raise_for_status()

    dest_dir.mkdir(parents=True, exist_ok=True)
    dest_path = dest_dir / f"{league_code}_{season}.csv"
    dest_path.write_bytes(response.content)

    return dest_path


if __name__ == "__main__":
    path = download_match_csv("E0", "2324", Path("data/raw"))
    print(f"Saved to {path}")
