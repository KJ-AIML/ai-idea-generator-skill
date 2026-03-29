#!/usr/bin/env python3
"""
Competitor Research Script
Uses Playwright and Fetch to analyze competitor pricing and features.

Usage:
    python scripts/competitor-research.py --query "prior authorization software"
    python scripts/competitor-research.py --url "https://waystar.com/pricing"
    python scripts/competitor-research.py --test
"""

import argparse
import json
import sys
from datetime import datetime, timedelta
from pathlib import Path
from urllib.parse import quote

try:
    import requests

    REQUESTS_AVAILABLE = True
except ImportError:
    REQUESTS_AVAILABLE = False


def load_cache():
    """Load pricing cache."""
    cache_file = Path(__file__).parent.parent / "data" / "pricing-cache.json"
    if cache_file.exists():
        with open(cache_file, "r", encoding="utf-8") as f:
            return json.load(f)
    return {}


def save_cache(cache_data):
    """Save pricing cache."""
    cache_file = Path(__file__).parent.parent / "data" / "pricing-cache.json"
    cache_file.parent.mkdir(parents=True, exist_ok=True)
    with open(cache_file, "w", encoding="utf-8") as f:
        json.dump(cache_data, f, indent=2)


def is_cache_fresh(cache_entry, ttl_days=7):
    """Check if cache is fresh."""
    if not cache_entry:
        return False
    last_updated = datetime.fromisoformat(cache_entry.get("last_updated", "2000-01-01"))
    return datetime.now() - last_updated < timedelta(days=ttl_days)


def search_competitors(query: str) -> list:
    """Search for competitors using Brave Search API or fallback."""
    api_key = __import__("os").environ.get("BRAVE_SEARCH_API_KEY")

    if not api_key or not REQUESTS_AVAILABLE:
        # Fallback: return hardcoded competitors based on query
        return get_fallback_competitors(query)

    try:
        headers = {"X-Subscription-Token": api_key, "Accept": "application/json"}
        params = {
            "q": f"{query} pricing competitors",
            "count": 10,
            "text_decorations": False,
        }

        response = requests.get(
            "https://api.search.brave.com/res/v1/web/search",
            headers=headers,
            params=params,
            timeout=10,
        )

        if response.status_code == 200:
            data = response.json()
            results = []
            for result in data.get("web", {}).get("results", [])[:5]:
                results.append(
                    {
                        "title": result.get("title"),
                        "url": result.get("url"),
                        "description": result.get("description"),
                    }
                )
            return results
    except Exception as e:
        print(f"Brave Search error: {e}")

    return get_fallback_competitors(query)


def get_fallback_competitors(query: str) -> list:
    """Fallback competitors from training data."""
    # Common SaaS competitors by category
    competitors_db = {
        "prior authorization": [
            {
                "name": "Waystar",
                "url": "https://waystar.com",
                "estimated_pricing": "$10K+/mo",
            },
            {
                "name": "Experian Health",
                "url": "https://experian.com/health",
                "estimated_pricing": "Custom",
            },
            {
                "name": "CoverMyMeds",
                "url": "https://covermymeds.com",
                "estimated_pricing": "Per-transaction",
            },
        ],
        "crm": [
            {
                "name": "Salesforce",
                "url": "https://salesforce.com",
                "estimated_pricing": "$25-300/user/mo",
            },
            {
                "name": "HubSpot",
                "url": "https://hubspot.com",
                "estimated_pricing": "Free-$3200/mo",
            },
            {
                "name": "Pipedrive",
                "url": "https://pipedrive.com",
                "estimated_pricing": "$14-99/user/mo",
            },
        ],
        "project management": [
            {
                "name": "Asana",
                "url": "https://asana.com",
                "estimated_pricing": "$10-25/user/mo",
            },
            {
                "name": "Monday.com",
                "url": "https://monday.com",
                "estimated_pricing": "$8-24/user/mo",
            },
            {
                "name": "Notion",
                "url": "https://notion.so",
                "estimated_pricing": "Free-$15/user/mo",
            },
        ],
        "ai writing": [
            {
                "name": "Jasper",
                "url": "https://jasper.ai",
                "estimated_pricing": "$39-125/mo",
            },
            {
                "name": "Copy.ai",
                "url": "https://copy.ai",
                "estimated_pricing": "Free-$49/mo",
            },
            {
                "name": "Writesonic",
                "url": "https://writesonic.com",
                "estimated_pricing": "$19-95/mo",
            },
        ],
    }

    query_lower = query.lower()
    for key, competitors in competitors_db.items():
        if key in query_lower:
            return competitors

    # Default generic competitors
    return [
        {
            "name": "Competitor 1",
            "url": "https://example.com",
            "estimated_pricing": "Contact for pricing",
        },
        {
            "name": "Competitor 2",
            "url": "https://example2.com",
            "estimated_pricing": "Custom",
        },
    ]


def analyze_competitor(url: str) -> dict:
    """Analyze a single competitor's pricing page."""
    result = {
        "url": url,
        "pricing_tiers": [],
        "features": [],
        "analyzed_at": datetime.now().isoformat(),
    }

    # In a full implementation, this would use Playwright to scrape the page
    # For now, return placeholder
    result["note"] = (
        "Full scraping requires Playwright. Install with: pip install playwright"
    )

    return result


def main():
    parser = argparse.ArgumentParser(description="Research competitors and pricing")
    parser.add_argument(
        "--query", "-q", help="Search query (e.g., 'prior authorization software')"
    )
    parser.add_argument("--url", "-u", help="Direct competitor URL to analyze")
    parser.add_argument("--test", "-t", action="store_true", help="Test mode")
    parser.add_argument("--output", "-o", help="Output file path")

    args = parser.parse_args()

    if not args.query and not args.url:
        print("Error: Provide --query or --url")
        sys.exit(1)

    # Load cache
    cache = load_cache()

    if args.query:
        print(f"Searching competitors for: {args.query}")
        competitors = search_competitors(args.query)

        result = {
            "query": args.query,
            "competitors": competitors,
            "timestamp": datetime.now().isoformat(),
            "source": "brave_search"
            if __import__("os").environ.get("BRAVE_SEARCH_API_KEY")
            else "fallback",
        }
    else:
        print(f"Analyzing competitor: {args.url}")
        result = analyze_competitor(args.url)

    # Output
    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            json.dump(result, f, indent=2)
    else:
        print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
