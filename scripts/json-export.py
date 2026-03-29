#!/usr/bin/env python3
"""
JSON Export Script
Format and validate idea outputs.

Usage:
    python scripts/json-export.py --input ideas.json --format csv
    python scripts/json-export.py --input ideas.json --format excel
    python scripts/json-export.py --input ideas.json --validate
"""

import argparse
import json
import sys
from pathlib import Path

try:
    import pandas as pd

    PANDAS_AVAILABLE = True
except ImportError:
    PANDAS_AVAILABLE = False


def load_json(filepath: str) -> list:
    """Load JSON file."""
    with open(filepath, "r", encoding="utf-8") as f:
        return json.load(f)


def validate_schema(data: list) -> dict:
    """Validate ideas against schema."""
    required_fields = [
        "idea_name",
        "tagline",
        "problem",
        "solution",
        "market_validation",
        "target_customers",
        "pricing",
        "mvp",
        "distribution",
        "expansion",
        "proof_points",
    ]

    results = {"valid": True, "ideas_checked": len(data), "issues": []}

    for i, idea in enumerate(data):
        missing = [f for f in required_fields if f not in idea]
        if missing:
            results["valid"] = False
            results["issues"].append(
                {
                    "idea_index": i,
                    "idea_name": idea.get("idea_name", f"Idea {i + 1}"),
                    "missing_fields": missing,
                }
            )

    return results


def export_to_csv(data: list, output_path: str):
    """Export ideas to CSV."""
    if not PANDAS_AVAILABLE:
        print("Error: pandas not installed. Install with: pip install pandas")
        return False

    # Flatten nested structures
    rows = []
    for idea in data:
        row = {
            "idea_name": idea.get("idea_name"),
            "tagline": idea.get("tagline"),
            "problem": idea.get("problem", "")[:500],  # Truncate for CSV
            "solution": idea.get("solution", "")[:500],
        }

        # Add pricing info
        pricing = idea.get("pricing", {})
        tiers = pricing.get("tiers", [])
        if tiers:
            row["entry_price"] = tiers[0].get("price")
            row["pricing_model"] = pricing.get("model", "")

        # Add market validation
        mv = idea.get("market_validation", {})
        communities = mv.get("communities", [])
        if communities:
            row["top_community"] = communities[0].get("name")
            row["community_size"] = communities[0].get("members")

        rows.append(row)

    df = pd.DataFrame(rows)
    df.to_csv(output_path, index=False)
    print(f"Exported to: {output_path}")
    return True


def export_to_excel(data: list, output_path: str):
    """Export ideas to Excel with multiple sheets."""
    if not PANDAS_AVAILABLE:
        print("Error: pandas not installed. Install with: pip install pandas")
        return False

    with pd.ExcelWriter(output_path, engine="openpyxl") as writer:
        # Sheet 1: Summary
        summary_data = []
        for idea in data:
            summary_data.append(
                {
                    "Idea Name": idea.get("idea_name"),
                    "Tagline": idea.get("tagline"),
                    "Problem": idea.get("problem", ""),
                    "Solution": idea.get("solution", ""),
                }
            )
        pd.DataFrame(summary_data).to_excel(writer, sheet_name="Summary", index=False)

        # Sheet 2: Pricing
        pricing_data = []
        for idea in data:
            pricing = idea.get("pricing", {})
            for tier in pricing.get("tiers", []):
                pricing_data.append(
                    {
                        "Idea": idea.get("idea_name"),
                        "Tier": tier.get("name"),
                        "Price": tier.get("price"),
                        "Period": tier.get("period"),
                        "Details": tier.get("details", ""),
                    }
                )
        if pricing_data:
            pd.DataFrame(pricing_data).to_excel(
                writer, sheet_name="Pricing", index=False
            )

        # Sheet 3: Communities
        community_data = []
        for idea in data:
            mv = idea.get("market_validation", {})
            for comm in mv.get("communities", []):
                community_data.append(
                    {
                        "Idea": idea.get("idea_name"),
                        "Community": comm.get("name"),
                        "Members": comm.get("members"),
                        "Platform": "Reddit"
                        if "reddit" in comm.get("url", "").lower()
                        else "Other",
                    }
                )
        if community_data:
            pd.DataFrame(community_data).to_excel(
                writer, sheet_name="Communities", index=False
            )

    print(f"Exported to: {output_path}")
    return True


def main():
    parser = argparse.ArgumentParser(description="Export and validate idea JSON")
    parser.add_argument("--input", "-i", required=True, help="Input JSON file")
    parser.add_argument(
        "--format", "-f", choices=["csv", "excel", "json"], help="Output format"
    )
    parser.add_argument("--output", "-o", help="Output file path")
    parser.add_argument("--validate", "-v", action="store_true", help="Validate schema")

    args = parser.parse_args()

    # Load data
    try:
        data = load_json(args.input)
        if not isinstance(data, list):
            data = [data]
    except Exception as e:
        print(f"Error loading JSON: {e}")
        sys.exit(1)

    # Validate if requested
    if args.validate:
        validation = validate_schema(data)
        print("Validation Results:")
        print(json.dumps(validation, indent=2))
        if not validation["valid"]:
            sys.exit(1)

    # Export
    if args.format:
        if not args.output:
            args.output = f"output.{args.format}"

        if args.format == "csv":
            export_to_csv(data, args.output)
        elif args.format == "excel":
            export_to_excel(data, args.output)
        elif args.format == "json":
            with open(args.output, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=2)
            print(f"Exported to: {args.output}")
    else:
        # Just print
        print(json.dumps(data, indent=2))


if __name__ == "__main__":
    main()
