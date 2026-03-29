#!/usr/bin/env python3
"""
Cache Manager Script
Manages research cache (community sizes, pricing, market data).

Usage:
    python scripts/cache-manager.py --init
    python scripts/cache-manager.py --status
    python scripts/cache-manager.py --refresh
    python scripts/cache-manager.py --clear
"""

import argparse
import json
from datetime import datetime, timedelta
from pathlib import Path


DATA_DIR = Path(__file__).parent.parent / "data"

CACHE_FILES = {
    "community": DATA_DIR / "community-cache.json",
    "pricing": DATA_DIR / "pricing-cache.json",
    "market": DATA_DIR / "market-cache.json",
}

TTL_DAYS = {"community": 30, "pricing": 7, "market": 90}


def init_cache():
    """Initialize cache directories and files."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    for cache_type, cache_file in CACHE_FILES.items():
        if not cache_file.exists():
            with open(cache_file, "w", encoding="utf-8") as f:
                json.dump({}, f, indent=2)
            print(f"Created: {cache_file}")
        else:
            print(f"Exists: {cache_file}")

    print("Cache initialization complete!")


def load_cache(cache_type: str = None) -> dict:
    """Load cache file(s)."""
    if cache_type:
        cache_file = CACHE_FILES.get(cache_type)
        if cache_file and cache_file.exists():
            with open(cache_file, "r", encoding="utf-8") as f:
                return json.load(f)
        return {}

    # Load all
    all_cache = {}
    for cache_type, cache_file in CACHE_FILES.items():
        if cache_file.exists():
            with open(cache_file, "r", encoding="utf-8") as f:
                all_cache[cache_type] = json.load(f)
    return all_cache


def get_cache_status() -> dict:
    """Get status of all cache files."""
    status = {}

    for cache_type, cache_file in CACHE_FILES.items():
        if cache_file.exists():
            with open(cache_file, "r", encoding="utf-8") as f:
                data = json.load(f)

            # Count entries and check freshness
            total = len(data)
            fresh = 0
            stale = 0

            ttl = TTL_DAYS[cache_type]
            for key, entry in data.items():
                last_updated = datetime.fromisoformat(
                    entry.get("last_updated", "2000-01-01")
                )
                if datetime.now() - last_updated < timedelta(days=ttl):
                    fresh += 1
                else:
                    stale += 1

            status[cache_type] = {
                "file": str(cache_file),
                "total_entries": total,
                "fresh": fresh,
                "stale": stale,
                "ttl_days": ttl,
            }
        else:
            status[cache_type] = {
                "file": str(cache_file),
                "exists": False,
                "note": "Run --init to create",
            }

    return status


def refresh_cache(cache_type: str = None):
    """Remove stale entries from cache."""
    for ct, cache_file in CACHE_FILES.items():
        if cache_type and ct != cache_type:
            continue

        if not cache_file.exists():
            continue

        with open(cache_file, "r", encoding="utf-8") as f:
            data = json.load(f)

        ttl = TTL_DAYS[ct]
        original_count = len(data)

        # Remove stale entries
        data = {
            k: v
            for k, v in data.items()
            if datetime.now()
            - datetime.fromisoformat(v.get("last_updated", "2000-01-01"))
            < timedelta(days=ttl)
        }

        removed = original_count - len(data)

        with open(cache_file, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

        if removed > 0:
            print(f"{cache_type}: Removed {removed} stale entries")


def clear_cache(cache_type: str = None):
    """Clear all cache entries."""
    for ct, cache_file in CACHE_FILES.items():
        if cache_type and ct != cache_type:
            continue

        if cache_file.exists():
            with open(cache_file, "w", encoding="utf-8") as f:
                json.dump({}, f, indent=2)
            print(f"Cleared: {cache_file}")


def main():
    parser = argparse.ArgumentParser(description="Manage research cache")
    parser.add_argument("--init", "-i", action="store_true", help="Initialize cache")
    parser.add_argument("--status", "-s", action="store_true", help="Show cache status")
    parser.add_argument(
        "--refresh", "-r", action="store_true", help="Refresh stale entries"
    )
    parser.add_argument("--clear", "-c", action="store_true", help="Clear all cache")
    parser.add_argument(
        "--type", "-t", choices=["community", "pricing", "market"], help="Cache type"
    )

    args = parser.parse_args()

    if args.init:
        init_cache()
    elif args.status:
        status = get_cache_status()
        print(json.dumps(status, indent=2))
    elif args.refresh:
        refresh_cache(args.type)
        print("Cache refresh complete!")
    elif args.clear:
        clear_cache(args.type)
        print("Cache cleared!")
    else:
        parser.print_help()
        print("\nExamples:")
        print("  python scripts/cache-manager.py --init")
        print("  python scripts/cache-manager.py --status")
        print("  python scripts/cache-manager.py --refresh")


if __name__ == "__main__":
    main()
