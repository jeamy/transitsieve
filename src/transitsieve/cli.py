"""`transitsieve <command>`: one command per stage of the pipeline.

So far `env`; `fetch`, `analyse`, `controls`, `dossiers`, `evaluate`, `rank-a`, `rank-b`, `batch run|resume|status`
and `replay` come with their milestones (implementation plan T1 to T8).
"""

from __future__ import annotations

import argparse
import json
import sys

from .env import environment


def _env(_: argparse.Namespace) -> int:
    json.dump(environment(), sys.stdout, indent=2, sort_keys=True)
    sys.stdout.write("\n")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="transitsieve", description="A calibrated exoplanet transit search.")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("env", help="print the pinned environment as JSON (it goes into every manifest)").set_defaults(run=_env)
    args = parser.parse_args(argv)
    return args.run(args)


if __name__ == "__main__":
    raise SystemExit(main())
