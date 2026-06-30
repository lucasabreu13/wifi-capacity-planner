from __future__ import annotations

import argparse
import json
from pathlib import Path

from .planner import build_plan


def main() -> None:
    parser = argparse.ArgumentParser(description="Build Wi-Fi capacity plan")
    parser.add_argument("--input", required=True)
    parser.add_argument("--output", default="wifi-capacity-report.json")
    args = parser.parse_args()

    payload = json.loads(Path(args.input).read_text(encoding="utf-8"))
    report = build_plan(payload)
    Path(args.output).write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(f"High risk APs: {report['summary']['high_risk']}")


if __name__ == "__main__":
    main()
