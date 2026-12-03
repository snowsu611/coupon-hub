"""Export scraped restaurant coupons from SQLite into static JSON for Android PWA / GitHub Pages."""

from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any

import database
import scraper

BASE_DIR = Path(__file__).resolve().parent
STATIC_DATA_DIR = BASE_DIR / "static" / "data"
OUTPUT_JSON_PATH = STATIC_DATA_DIR / "coupons.json"

TAIPEI_TZ = timezone(timedelta(hours=8))


def now_taipei() -> datetime:
    return datetime.now(TAIPEI_TZ)


def get_next_monthly_run_taipei(ref: datetime | None = None) -> str:
    now = ref or now_taipei()
    if now.month == 12:
        return f"{now.year + 1}-01-01 08:10"
    return f"{now.year}-{now.month + 1:02d}-01 08:10"


def build_export_payload() -> dict[str, Any]:
    now = now_taipei()
    info = database.get_latest_scrape_info()
    restaurants_raw = database.list_restaurants()
    coupons_raw = database.list_coupons()

    # Keep only scraped coupons (personal custom coupons live in each user's localStorage in PWA mode)
    scraped_coupons: list[dict[str, Any]] = []
    for c in coupons_raw:
        if c.get("is_custom"):
            continue
        scraped_coupons.append(
            {
                "id": c["id"],
                "restaurant_id": c["restaurant_id"],
                "code": c.get("code") or "",
                "title": c.get("title") or "",
                "description": c.get("description") or "",
                "price": c.get("price"),
                "price_note": c.get("price_note") or "",
                "tags": c.get("tags") or [],
                "valid_until": c.get("valid_until") or "",
                "source_url": c.get("source_url") or "",
                "restaurant_name": c.get("restaurant_name") or "",
                "restaurant_short_name": c.get("restaurant_short_name") or "",
                "restaurant_color": c.get("restaurant_color") or "#111827",
                "restaurant_order_url": c.get("restaurant_order_url") or "",
            }
        )

    restaurants_clean: list[dict[str, Any]] = []
    for r in restaurants_raw:
        restaurants_clean.append(
            {
                "id": r["id"],
                "name": r["name"],
                "short_name": r["short_name"],
                "category": r["category"],
                "category_label": r["category_label"],
                "brand_color": r["brand_color"],
                "accent_color": r["accent_color"],
                "order_url": r["order_url"],
                "source_label": r["source_label"],
                "sort_order": r["sort_order"],
                "last_scraped_at": r.get("last_scraped_at"),
                "last_status": r.get("last_status") or "ok",
            }
        )

    generated_at = now.strftime("%Y-%m-%d %H:%M:%S")
    last_completed_at = info.get("last_completed_at") or generated_at
    last_completed_month = info.get("last_completed_month") or now.strftime("%Y-%m")

    return {
        "schema_version": 1,
        "generated_at": generated_at,
        "timezone": "Asia/Taipei",
        "meta": {
            "total_coupons": len(scraped_coupons),
            "last_completed_at": last_completed_at,
            "last_completed_month": last_completed_month,
            "next_monthly_run": get_next_monthly_run_taipei(now),
        },
        "restaurants": restaurants_clean,
        "coupons": scraped_coupons,
    }


def export_static_json(
    run_scrape: bool = False,
    trigger_type: str = "static_export",
    output_path: Path = OUTPUT_JSON_PATH,
) -> dict[str, Any]:
    database.init_db()

    info = database.get_latest_scrape_info()
    if run_scrape or info["total_coupons"] == 0:
        print(f"[export_static] Running scraper ({trigger_type})...")
        scrape_res = scraper.scrape_all(trigger_type=trigger_type)
        print(f"[export_static] Scrape finished: {scrape_res.get('total_coupons', 0)} total coupons")

    payload = build_export_payload()

    # Safety guard: if an existing static JSON has coupons and a fresh scrape yielded 0, don't overwrite with empty data
    if payload["meta"]["total_coupons"] == 0 and output_path.is_file():
        print("[export_static] WARNING: 0 coupons produced; keeping existing JSON file.", file=sys.stderr)
        return payload

    output_path.parent.mkdir(parents=True, exist_ok=True)
    tmp_path = output_path.with_suffix(".json.tmp")
    tmp_path.write_text(json.dumps(payload, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    tmp_path.replace(output_path)

    size_kb = output_path.stat().st_size / 1024
    print(
        f"[export_static] Exported {payload['meta']['total_coupons']} coupons across "
        f"{len(payload['restaurants'])} brands -> {output_path} ({size_kb:.1f} KB)"
    )
    return payload


def main() -> None:
    parser = argparse.ArgumentParser(description="Export coupons to static JSON for PWA hosting.")
    parser.add_argument(
        "--scrape",
        action="store_true",
        help="Run live scraper before exporting static JSON.",
    )
    parser.add_argument(
        "--trigger",
        default="monthly_auto",
        help="Trigger type recorded in scrape_logs when --scrape is enabled.",
    )
    parser.add_argument(
        "--output",
        default=str(OUTPUT_JSON_PATH),
        help="Output JSON file path (default: static/data/coupons.json).",
    )
    args = parser.parse_args()
    export_static_json(
        run_scrape=args.scrape,
        trigger_type=args.trigger,
        output_path=Path(args.output),
    )


if __name__ == "__main__":
    main()
