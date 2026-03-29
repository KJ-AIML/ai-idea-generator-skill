#!/usr/bin/env python3
"""
Idea Validation Script
Quality checks for generated ideas.

Usage:
    python scripts/validate-idea.py --input ideas.json
    python scripts/validate-idea.py --input ideas.json --strict
"""

import argparse
import json
import sys
from pathlib import Path


def load_json(filepath: str) -> list:
    """Load JSON file."""
    with open(filepath, "r", encoding="utf-8") as f:
        data = json.load(f)
    return data if isinstance(data, list) else [data]


def validate_idea(idea: dict, strict: bool = False) -> dict:
    """Validate a single idea against quality criteria."""
    checks = {
        "has_idea_name": False,
        "has_tagline": False,
        "has_problem": False,
        "has_solution": False,
        "has_3_community_sizes": False,
        "has_pricing_model": False,
        "has_distribution_channels": False,
        "has_proof_points": False,
        "has_mvp_metrics": False,
        "has_risks": False,
    }

    issues = []

    # Basic fields
    if idea.get("idea_name"):
        checks["has_idea_name"] = True
    else:
        issues.append("Missing idea_name")

    if idea.get("tagline"):
        checks["has_tagline"] = True
    else:
        issues.append("Missing tagline")

    if idea.get("problem") and len(idea.get("problem", "")) > 50:
        checks["has_problem"] = True
    else:
        issues.append("Problem description too short or missing")

    if idea.get("solution") and len(idea.get("solution", "")) > 50:
        checks["has_solution"] = True
    else:
        issues.append("Solution description too short or missing")

    # Market validation
    mv = idea.get("market_validation", {})
    communities = mv.get("communities", [])
    if len(communities) >= 3:
        # Check if they have actual numbers
        has_numbers = all(
            isinstance(c.get("members"), (int, float)) for c in communities[:3]
        )
        if has_numbers:
            checks["has_3_community_sizes"] = True
        else:
            issues.append("Community sizes should be numbers, not ranges")
    else:
        issues.append(f"Need at least 3 communities, found {len(communities)}")

    # Pricing
    pricing = idea.get("pricing", {})
    tiers = pricing.get("tiers", [])
    if len(tiers) >= 2:
        has_prices = all(isinstance(t.get("price"), (int, float)) for t in tiers[:2])
        if has_prices:
            checks["has_pricing_model"] = True
        else:
            issues.append("Pricing tiers should have numeric prices")
    else:
        issues.append(f"Need at least 2 pricing tiers, found {len(tiers)}")

    # Distribution
    dist = idea.get("distribution", {})
    channels = dist.get("channels", [])
    if len(channels) >= 3:
        checks["has_distribution_channels"] = True
    else:
        issues.append(f"Need at least 3 distribution channels, found {len(channels)}")

    # Proof points
    proof_points = idea.get("proof_points", [])
    if len(proof_points) >= 3:
        checks["has_proof_points"] = True
    else:
        issues.append(f"Need at least 3 proof points, found {len(proof_points)}")

    # MVP metrics
    mvp = idea.get("mvp", {})
    metrics = mvp.get("validation_metrics", [])
    if len(metrics) >= 3:
        checks["has_mvp_metrics"] = True
    else:
        issues.append(f"Need at least 3 MVP metrics, found {len(metrics)}")

    # Risks (optional in strict mode)
    risks = idea.get("risks", [])
    if strict:
        if len(risks) >= 2:
            checks["has_risks"] = True
        else:
            issues.append("Need at least 2 risks in strict mode")
    else:
        checks["has_risks"] = True  # Pass in non-strict mode

    # Calculate score
    passed_checks = sum(checks.values())
    total_checks = len(checks)
    score = passed_checks / total_checks

    return {
        "idea_name": idea.get("idea_name", "Unknown"),
        "passed": score >= 0.8,
        "score": round(score, 2),
        "checks": checks,
        "issues": issues,
        "passed_checks": passed_checks,
        "total_checks": total_checks,
    }


def validate_all(data: list, strict: bool = False) -> dict:
    """Validate all ideas and return summary."""
    results = []

    for idea in data:
        results.append(validate_idea(idea, strict))

    # Summary
    total_ideas = len(results)
    passed_ideas = sum(1 for r in results if r["passed"])
    avg_score = sum(r["score"] for r in results) / total_ideas if total_ideas > 0 else 0

    return {
        "summary": {
            "total_ideas": total_ideas,
            "passed_ideas": passed_ideas,
            "failed_ideas": total_ideas - passed_ideas,
            "average_score": round(avg_score, 2),
            "pass_rate": round(passed_ideas / total_ideas, 2) if total_ideas > 0 else 0,
        },
        "results": results,
    }


def main():
    parser = argparse.ArgumentParser(description="Validate idea quality")
    parser.add_argument("--input", "-i", required=True, help="Input JSON file")
    parser.add_argument(
        "--strict", "-s", action="store_true", help="Strict mode (require risks)"
    )
    parser.add_argument(
        "--min-score", "-m", type=float, default=0.8, help="Minimum passing score"
    )

    args = parser.parse_args()

    # Load data
    try:
        data = load_json(args.input)
    except Exception as e:
        print(f"Error loading JSON: {e}")
        sys.exit(1)

    # Validate
    validation = validate_all(data, args.strict)

    # Output
    print("Idea Validation Results")
    print("=" * 50)
    print(f"Total Ideas: {validation['summary']['total_ideas']}")
    print(f"Passed: {validation['summary']['passed_ideas']}")
    print(f"Failed: {validation['summary']['failed_ideas']}")
    print(f"Average Score: {validation['summary']['average_score']}")
    print(f"Pass Rate: {validation['summary']['pass_rate']:.0%}")
    print("=" * 50)

    for result in validation["results"]:
        status = "✅ PASS" if result["passed"] else "❌ FAIL"
        print(f"\n{status} - {result['idea_name']}")
        print(
            f"  Score: {result['score']} ({result['passed_checks']}/{result['total_checks']})"
        )

        if result["issues"]:
            print("  Issues:")
            for issue in result["issues"][:5]:  # Show first 5
                print(f"    - {issue}")

    # Exit code based on pass rate
    if validation["summary"]["pass_rate"] < 0.8:
        print("\n⚠️  Overall validation failed (pass rate < 80%)")
        sys.exit(1)
    else:
        print("\n✅ All ideas passed validation!")
        sys.exit(0)


if __name__ == "__main__":
    main()
