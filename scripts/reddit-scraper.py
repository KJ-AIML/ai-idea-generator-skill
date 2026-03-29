#!/usr/bin/env python3
"""
Reddit Community Research Script
Uses Playwright to get real-time community sizes and pain points from Reddit.

Usage:
    python scripts/reddit-scraper.py --subreddit r/healthcare
    python scripts/reddit-scraper.py --subreddit r/healthcare --search "ISO tool"
    python scripts/reddit-scraper.py --test

Outputs:
    JSON with member count, active users, and pain point posts
"""

import argparse
import json
import sys
from datetime import datetime, timedelta
from pathlib import Path

# Try to import playwright, handle if not installed
try:
    from playwright.sync_api import sync_playwright, TimeoutError as PlaywrightTimeout

    PLAYWRIGHT_AVAILABLE = True
except ImportError:
    PLAYWRIGHT_AVAILABLE = False
    print("Warning: Playwright not installed. Install with: pip install playwright")


def load_cache():
    """Load community cache from data directory."""
    cache_file = Path(__file__).parent.parent / "data" / "community-cache.json"
    if cache_file.exists():
        with open(cache_file, "r", encoding="utf-8") as f:
            return json.load(f)
    return {}


def save_cache(cache_data):
    """Save community cache to data directory."""
    cache_file = Path(__file__).parent.parent / "data" / "community-cache.json"
    cache_file.parent.mkdir(parents=True, exist_ok=True)
    with open(cache_file, "w", encoding="utf-8") as f:
        json.dump(cache_data, f, indent=2)


def is_cache_fresh(cache_entry, ttl_days=30):
    """Check if cache entry is still fresh."""
    if not cache_entry:
        return False
    last_updated = datetime.fromisoformat(cache_entry.get("last_updated", "2000-01-01"))
    return datetime.now() - last_updated < timedelta(days=ttl_days)


def scrape_subreddit(subreddit: str, search_terms: list = None) -> dict:
    """
    Scrape subreddit for member count and pain points.

    Args:
        subreddit: Subreddit name (with or without r/)
        search_terms: Optional list of terms to search for

    Returns:
        Dictionary with members, active_users, pain_points, timestamp
    """
    # Clean subreddit name
    subreddit = subreddit.replace("r/", "").strip()

    if not PLAYWRIGHT_AVAILABLE:
        return {
            "subreddit": f"r/{subreddit}",
            "members": "N/A (Playwright not installed)",
            "source": "error",
            "error": "Playwright not installed. Install with: pip install playwright",
        }

    result = {
        "subreddit": f"r/{subreddit}",
        "members": 0,
        "active_users": 0,
        "pain_points": [],
        "timestamp": datetime.now().isoformat(),
        "source": "playwright",
    }

    try:
        with sync_playwright() as p:
            # Launch browser
            browser = p.chromium.launch(headless=True)
            page = browser.new_page()

            # Navigate to subreddit
            url = f"https://www.reddit.com/r/{subreddit}/"
            page.goto(url, timeout=30000)

            # Wait for and extract member count
            try:
                # Try multiple selectors for member count
                member_selectors = [
                    '[data-testid="subreddit-membership-count"]',
                    ".subreddit-membership-count",
                    '[class*="members"]',
                ]

                for selector in member_selectors:
                    try:
                        member_el = page.query_selector(selector)
                        if member_el:
                            member_text = member_el.inner_text()
                            # Parse number (handle k, M suffixes)
                            member_count = parse_number(member_text)
                            if member_count:
                                result["members"] = member_count
                                break
                    except:
                        continue

                # Fallback: look for any number with "members" or "k members" nearby
                if result["members"] == 0:
                    content = page.content()
                    # Simple regex-like search in HTML
                    import re

                    matches = re.findall(
                        r"(\d+(?:\.\d+)?[kKMMB]?)\s*(?:members|Members)", content
                    )
                    if matches:
                        result["members"] = parse_number(matches[0])

            except Exception as e:
                result["error"] = f"Failed to get member count: {str(e)}"

            # Search for pain points if search terms provided
            if search_terms:
                for term in search_terms:
                    try:
                        search_url = f"https://www.reddit.com/r/{subreddit}/search/?q={term.replace(' ', '+')}&sort=top&t=all"
                        page.goto(search_url, timeout=30000)

                        # Extract top posts
                        posts = page.query_selector_all(
                            '[data-testid="post-container"]'
                        )[:5]

                        for post in posts:
                            try:
                                title_el = post.query_selector(
                                    '[data-testid="post-title"]'
                                )
                                if title_el:
                                    result["pain_points"].append(
                                        {
                                            "title": title_el.inner_text(),
                                            "url": post.query_selector(
                                                'a[href*="/comments/"]'
                                            ).get_attribute("href")
                                            if post.query_selector(
                                                'a[href*="/comments/"]'
                                            )
                                            else "",
                                        }
                                    )
                            except:
                                continue
                    except:
                        continue

            browser.close()

    except Exception as e:
        result["error"] = str(e)
        result["source"] = "error"

    return result


def parse_number(text: str) -> int:
    """Parse number with k/M/B suffixes to integer."""
    if not text:
        return 0

    text = text.strip().upper()
    multipliers = {"K": 1000, "M": 1000000, "B": 1000000000}

    for suffix, mult in multipliers.items():
        if suffix in text:
            try:
                num = float(text.replace(suffix, "").replace(",", ""))
                return int(num * mult)
            except:
                pass

    # Try plain number
    try:
        return int(text.replace(",", "").replace(".", ""))
    except:
        return 0


def main():
    parser = argparse.ArgumentParser(
        description="Scrape Reddit for community sizes and pain points"
    )
    parser.add_argument(
        "--subreddit", "-s", required=True, help="Subreddit name (e.g., healthcare)"
    )
    parser.add_argument(
        "--search", "-q", nargs="+", default=[], help="Search terms for pain points"
    )
    parser.add_argument(
        "--test", "-t", action="store_true", help="Test mode (use cache if available)"
    )
    parser.add_argument(
        "--force", "-f", action="store_true", help="Force refresh (ignore cache)"
    )
    parser.add_argument("--output", "-o", help="Output file path")

    args = parser.parse_args()

    # Load cache
    cache = load_cache()
    cache_key = f"r/{args.subreddit.replace('r/', '')}"

    # Check cache
    if not args.force and is_cache_fresh(cache.get(cache_key)) and args.test:
        print(f"Using cached data for {cache_key}")
        print(json.dumps(cache[cache_key], indent=2))
        return

    # Scrape
    print(f"Scraping {cache_key}...")
    result = scrape_subreddit(args.subreddit, args.search)

    # Save to cache
    cache[cache_key] = result
    save_cache(cache)

    # Output
    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            json.dump(result, f, indent=2)
    else:
        print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
