"""Check memory supply signals using the upstream public Gold projection."""

import argparse
import hashlib
import json
from datetime import date
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
from urllib.request import urlopen


GOLD_URL = (
    "https://kafka2306.github.io/semiconductor-earnings-model/"
    "api/v2/gold/orders-backlog/index.json"
)
DBT = (
    "uvx", "--python", "3.12", "--from", "dbt-core==1.10.15",
    "--with", "dbt-duckdb==1.10.0", "dbt",
)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--as-of", required=True, type=date.fromisoformat)
    parser.add_argument("--snapshot", type=Path, help="Replay a saved Gold API response")
    args = parser.parse_args()

    if args.snapshot:
        payload = args.snapshot.read_bytes()
    else:
        with urlopen(GOLD_URL, timeout=30) as response:
            payload = response.read()

    data = json.loads(payload)
    if (data.get("publication_tier") != "gold"
            or data.get("schema_version") != "canonical-orders-backlog.v1"
            or not isinstance(data.get("backlog"), list)):
        raise SystemExit("Unexpected upstream Gold publication contract")

    with TemporaryDirectory() as directory:
        path = Path(directory) / "gold.json"
        path.write_bytes(payload)
        result = subprocess.run(
            [*DBT, "--quiet", "show", "--profiles-dir", ".",
             "--select", "semiconductor_supply_check", "--output", "json",
             "--target-path", directory, "--log-path", directory,
             "--vars", json.dumps({
                 "semiconductor_snapshot": str(path),
                 "semiconductor_as_of": args.as_of.isoformat(),
             })],
            cwd=Path(__file__).resolve().parents[1],
            check=True,
            capture_output=True,
            text=True,
        )

    print(json.dumps({
        "as_of": args.as_of.isoformat(),
        "schema_version": data["schema_version"],
        "snapshot_sha256": hashlib.sha256(payload).hexdigest(),
        "source": GOLD_URL,
        "observations": json.loads(result.stdout)["show"],
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    try:
        main()
    except subprocess.CalledProcessError as error:
        raise SystemExit(error.stdout + error.stderr) from error
