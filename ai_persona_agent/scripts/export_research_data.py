#!/usr/bin/env python3
"""CLI utility to generate research-grade data exports with provenance."""

import argparse
import sys
from pathlib import Path

# Add project root to path
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from app.exports import DataExporter, ExportProfile


def main():
    parser = argparse.ArgumentParser(description="Export classroom research session data.")
    parser.add_argument(
        "--profile",
        choices=[p.value for p in ExportProfile],
        default=ExportProfile.RESEARCH_ANALYSIS.value,
        help="Export profile filter tier",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=PROJECT_ROOT / "exports",
        help="Destination directory for exported files",
    )
    args = parser.parse_args()

    profile = ExportProfile(args.profile)
    exporter = DataExporter(profile=profile, output_dir=args.output_dir)
    print(f"Exporting session data using profile '{profile.value}' to {args.output_dir}...")
    manifest = exporter.export_all()
    print("Export complete!")
    print(f"- Total Sessions: {manifest['summary_counts']['total_sessions']}")
    print(f"- Total Messages: {manifest['summary_counts']['total_messages']}")
    print(f"- Total Incidents: {manifest['summary_counts']['total_incidents']}")
    print(f"- Manifest: {args.output_dir / 'config_manifest.json'}")
    print(f"- Checksums: {args.output_dir / 'checksums.sha256'}")


if __name__ == "__main__":
    main()
