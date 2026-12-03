"""SQLite persistence layer for Chain Restaurant Coupon Hub."""

from __future__ import annotations

import json
import os
import sqlite3
from datetime import datetime
from pathlib import Path
from typing import Any

DATA_DIR = Path(__file__).resolve().parent / "data"
DB_PATH = DATA_DIR / "coupons.db"

DEFAULT_RESTAURANTS: list[dict[str, Any]] = [
    {
        "id": "kfc",
        "name": "肯德基 KFC",
        "short_name": "KFC",
        "category": "fastfood",
        "category_label": "速食炸雞",
        "brand_color": "#E4002B",
        "accent_color": "#FFF0F2",
        "order_url": "https://www.kfcclub.com.tw/Coupon",
        "source_label": "KCouper 即時同步",
        "sort_order": 1,
    },
    {
        "id": "pizzahut",
        "name": "必勝客 Pizza Hut",
        "short_name": "Pizza Hut",
        "category": "pizza",
        "category_label": "披薩",
        "brand_color": "#C8102E",
        "accent_color": "#FFF1F2",
        "order_url": "https://www.pizzahut.com.tw/",
        "source_label": "HutDeals 即時同步",
        "sort_order": 2,
    },
    {
        "id": "burgerking",
        "name": "漢堡王 Burger King",
        "short_name": "Burger King",
        "category": "fastfood",
        "category_label": "速食炸雞",
        "brand_color": "#D62300",
        "accent_color": "#FFF5EB",
        "order_url": "https://www.burgerking.com.tw/coupon",
        "source_label": "DealRadar + 官網同步",
        "sort_order": 3,
    },
    {
        "id": "dominos",
        "name": "達美樂 Domino's",
        "short_name": "Domino's",
        "category": "pizza",
        "category_label": "披薩",
        "brand_color": "#006491",
        "accent_color": "#EEF8FC",
        "order_url": "https://www.dominos.com.tw/",
        "source_label": "DealRadar 即時同步",
        "sort_order": 4,
    },
    {
        "id": "mcdonalds",
        "name": "麥當勞 McDonald's",
        "short_name": "McDonald's",
        "category": "fastfood",
        "category_label": "速食炸雞",
        "brand_color": "#DA291C",
        "accent_color": "#FFF9E6",
        "order_url": "https://www.mcdonalds.com/tw/zh-tw.html",
        "source_label": "DealRadar + 活動統整",
        "sort_order": 5,
    },
    {
        "id": "mos",
        "name": "摩斯漢堡 MOS",
        "short_name": "MOS",
        "category": "fastfood",
        "category_label": "速食炸雞",
        "brand_color": "#008542",
        "accent_color": "#ECFDF3",
        "order_url": "https://www.mos.com.tw/",
        "source_label": "官方當月活動統整",
        "sort_order": 6,
    },
    {
        "id": "napoli",
        "name": "拿坡里 Napoli",
        "short_name": "Napoli",
        "category": "pizza",
        "category_label": "披薩",
        "brand_color": "#D9381E",
        "accent_color": "#FFF2EE",
        "order_url": "https://www.0800076666.com.tw/",
        "source_label": "當月優惠統整",
        "sort_order": 7,
    },
    {
        "id": "tkk",
        "name": "頂呱呱 TKK",
        "short_name": "TKK",
        "category": "fastfood",
        "category_label": "速食炸雞",
        "brand_color": "#F37021",
        "accent_color": "#FFF6ED",
        "order_url": "https://www.tkkinc.com.tw/",
        "source_label": "當月優惠統整",
        "sort_order": 8,
    },
    {
        "id": "21flavor",
        "name": "21風味館 21Plus",
        "short_name": "21Plus",
        "category": "fastfood",
        "category_label": "速食炸雞",
        "brand_color": "#E35205",
        "accent_color": "#FFF5EE",
        "order_url": "https://www.pec21c.com.tw/",
        "source_label": "DealRadar 即時同步",
        "sort_order": 9,
    },
    {
        "id": "starbucks",
        "name": "星巴克 Starbucks",
        "short_name": "Starbucks",
        "category": "cafe",
        "category_label": "咖啡飲品",
        "brand_color": "#00704A",
        "accent_color": "#ECFDF5",
        "order_url": "https://www.starbucks.com.tw/",
        "source_label": "DealRadar 即時同步",
        "sort_order": 10,
    },
    {
        "id": "85c",
        "name": "85度C",
        "short_name": "85°C",
        "category": "cafe",
        "category_label": "咖啡飲品",
        "brand_color": "#9B1B30",
        "accent_color": "#FFF1F3",
        "order_url": "https://www.85cafe.com/",
        "source_label": "DealRadar 即時同步",
        "sort_order": 11,
    },
    {
        "id": "delivery",
        "name": "外送優惠碼",
        "short_name": "UE / FP",
        "category": "delivery",
        "category_label": "外送平台",
        "brand_color": "#D70F64",
        "accent_color": "#FFF0F6",
        "order_url": "https://www.foodpanda.com.tw/",
        "source_label": "Tasty-Coupon 即時同步",
        "sort_order": 12,
    },
]


def get_conn() -> sqlite3.Connection:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(DB_PATH), check_same_thread=False)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn


def init_db() -> None:
    with get_conn() as conn:
        conn.executescript(
            """
            CREATE TABLE IF NOT EXISTS restaurants (
                id TEXT PRIMARY KEY,
                name TEXT NOT NULL,
                short_name TEXT NOT NULL,
                category TEXT NOT NULL,
                category_label TEXT NOT NULL,
                brand_color TEXT NOT NULL,
                accent_color TEXT NOT NULL,
                order_url TEXT NOT NULL,
                source_label TEXT NOT NULL,
                sort_order INTEGER NOT NULL DEFAULT 100,
                last_scraped_at TEXT,
                last_status TEXT DEFAULT 'pending'
            );

            CREATE TABLE IF NOT EXISTS coupons (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                restaurant_id TEXT NOT NULL,
                code TEXT NOT NULL DEFAULT '',
                title TEXT NOT NULL,
                description TEXT NOT NULL DEFAULT '',
                price INTEGER,
                price_note TEXT DEFAULT '',
                tags TEXT NOT NULL DEFAULT '[]',
                valid_until TEXT DEFAULT '',
                source_url TEXT DEFAULT '',
                is_custom INTEGER NOT NULL DEFAULT 0,
                is_favorite INTEGER NOT NULL DEFAULT 0,
                created_at TEXT NOT NULL,
                updated_at TEXT NOT NULL,
                FOREIGN KEY (restaurant_id) REFERENCES restaurants(id) ON DELETE CASCADE
            );

            CREATE INDEX IF NOT EXISTS idx_coupons_restaurant ON coupons(restaurant_id);
            CREATE INDEX IF NOT EXISTS idx_coupons_favorite ON coupons(is_favorite);
            CREATE INDEX IF NOT EXISTS idx_coupons_code ON coupons(code);

            CREATE TABLE IF NOT EXISTS scrape_logs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                trigger_type TEXT NOT NULL,
                target_month TEXT NOT NULL,
                started_at TEXT NOT NULL,
                finished_at TEXT,
                total_coupons INTEGER DEFAULT 0,
                status TEXT NOT NULL DEFAULT 'running',
                summary TEXT DEFAULT '{}'
            );
            """
        )

        for r in DEFAULT_RESTAURANTS:
            conn.execute(
                """
                INSERT INTO restaurants (
                    id, name, short_name, category, category_label,
                    brand_color, accent_color, order_url, source_label, sort_order
                )
                VALUES (:id, :name, :short_name, :category, :category_label,
                        :brand_color, :accent_color, :order_url, :source_label, :sort_order)
                ON CONFLICT(id) DO UPDATE SET
                    name=excluded.name,
                    short_name=excluded.short_name,
                    category=excluded.category,
                    category_label=excluded.category_label,
                    brand_color=excluded.brand_color,
                    accent_color=excluded.accent_color,
                    order_url=excluded.order_url,
                    source_label=excluded.source_label,
                    sort_order=excluded.sort_order
                """,
                r,
            )


def now_iso() -> str:
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def replace_scraped_coupons(restaurant_id: str, items: list[dict[str, Any]], status: str = "ok") -> int:
    """Replace auto-scraped coupons for one restaurant while preserving favorites & custom coupons."""
    ts = now_iso()
    with get_conn() as conn:
        # Remember which (code, title) pairs were favorited so favorites survive re-scraping
        fav_rows = conn.execute(
            "SELECT code, title FROM coupons WHERE restaurant_id = ? AND is_custom = 0 AND is_favorite = 1",
            (restaurant_id,),
        ).fetchall()
        fav_keys = {(row["code"].strip(), row["title"].strip()) for row in fav_rows}
        fav_codes = {row["code"].strip() for row in fav_rows if row["code"].strip()}

        # Only clear old scraped entries if we have new items (keep cache on scrape failure!)
        if items:
            conn.execute(
                "DELETE FROM coupons WHERE restaurant_id = ? AND is_custom = 0",
                (restaurant_id,),
            )
            for item in items:
                code = str(item.get("code") or "").strip()
                title = str(item.get("title") or "").strip()
                if not title:
                    continue
                is_fav = 1 if ((code, title) in fav_keys or (code and code in fav_codes)) else 0
                tags = item.get("tags") or []
                if isinstance(tags, str):
                    tags_json = tags
                else:
                    tags_json = json.dumps(tags, ensure_ascii=False)
                conn.execute(
                    """
                    INSERT INTO coupons (
                        restaurant_id, code, title, description, price, price_note,
                        tags, valid_until, source_url, is_custom, is_favorite,
                        created_at, updated_at
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, 0, ?, ?, ?)
                    """,
                    (
                        restaurant_id,
                        code,
                        title,
                        str(item.get("description") or "").strip(),
                        item.get("price"),
                        str(item.get("price_note") or "").strip(),
                        tags_json,
                        str(item.get("valid_until") or "").strip(),
                        str(item.get("source_url") or "").strip(),
                        is_fav,
                        ts,
                        ts,
                    ),
                )

        conn.execute(
            "UPDATE restaurants SET last_scraped_at = ?, last_status = ? WHERE id = ?",
            (ts, status, restaurant_id),
        )
    return len(items)


def list_restaurants() -> list[dict[str, Any]]:
    with get_conn() as conn:
        rows = conn.execute(
            """
            SELECT
                r.*,
                COUNT(c.id) AS coupon_count,
                SUM(CASE WHEN c.code != '' THEN 1 ELSE 0 END) AS code_count,
                SUM(CASE WHEN c.is_favorite = 1 THEN 1 ELSE 0 END) AS favorite_count,
                SUM(CASE WHEN c.is_custom = 1 THEN 1 ELSE 0 END) AS custom_count
            FROM restaurants r
            LEFT JOIN coupons c ON c.restaurant_id = r.id
            GROUP BY r.id
            ORDER BY r.sort_order ASC
            """
        ).fetchall()
        result = []
        for row in rows:
            d = dict(row)
            d["coupon_count"] = d["coupon_count"] or 0
            d["code_count"] = d["code_count"] or 0
            d["favorite_count"] = d["favorite_count"] or 0
            d["custom_count"] = d["custom_count"] or 0
            result.append(d)
        return result


def list_coupons(
    restaurant_id: str | None = None,
    favorites_only: bool = False,
    query: str = "",
) -> list[dict[str, Any]]:
    sql = """
        SELECT c.*, r.name AS restaurant_name, r.short_name AS restaurant_short_name,
               r.brand_color AS restaurant_color, r.order_url AS restaurant_order_url
        FROM coupons c
        JOIN restaurants r ON r.id = c.restaurant_id
        WHERE 1=1
    """
    params: list[Any] = []
    if restaurant_id:
        sql += " AND c.restaurant_id = ?"
        params.append(restaurant_id)
    if favorites_only:
        sql += " AND c.is_favorite = 1"
    if query:
        like = f"%{query.strip()}%"
        sql += " AND (c.code LIKE ? OR c.title LIKE ? OR c.description LIKE ? OR c.tags LIKE ? OR r.name LIKE ?)"
        params.extend([like, like, like, like, like])

    sql += """
        ORDER BY
            c.is_favorite DESC,
            c.is_custom DESC,
            CASE WHEN c.code != '' THEN 0 ELSE 1 END ASC,
            CASE WHEN c.price IS NULL THEN 999999 ELSE c.price END ASC,
            c.id ASC
    """
    with get_conn() as conn:
        rows = conn.execute(sql, params).fetchall()
        out = []
        for row in rows:
            d = dict(row)
            try:
                d["tags"] = json.loads(d.get("tags") or "[]")
            except Exception:
                d["tags"] = []
            d["is_custom"] = bool(d["is_custom"])
            d["is_favorite"] = bool(d["is_favorite"])
            out.append(d)
        return out


def create_custom_coupon(payload: dict[str, Any]) -> dict[str, Any]:
    ts = now_iso()
    restaurant_id = str(payload.get("restaurant_id") or "").strip()
    code = str(payload.get("code") or "").strip()
    title = str(payload.get("title") or "").strip()
    description = str(payload.get("description") or "").strip()
    valid_until = str(payload.get("valid_until") or "").strip()
    price_raw = payload.get("price")
    price: int | None = None
    if price_raw not in (None, ""):
        try:
            price = int(price_raw)
        except (TypeError, ValueError):
            price = None
    tags = payload.get("tags") or ["自訂優惠"]
    if isinstance(tags, str):
        tags = [t.strip() for t in tags.split(",") if t.strip()] or ["自訂優惠"]
    is_favorite = 1 if payload.get("is_favorite", True) else 0

    with get_conn() as conn:
        cur = conn.execute(
            """
            INSERT INTO coupons (
                restaurant_id, code, title, description, price, price_note,
                tags, valid_until, source_url, is_custom, is_favorite,
                created_at, updated_at
            ) VALUES (?, ?, ?, ?, ?, '', ?, ?, '', 1, ?, ?, ?)
            """,
            (
                restaurant_id,
                code,
                title,
                description,
                price,
                json.dumps(tags, ensure_ascii=False),
                valid_until,
                is_favorite,
                ts,
                ts,
            ),
        )
        new_id = cur.lastrowid
        row = conn.execute(
            """
            SELECT c.*, r.name AS restaurant_name, r.short_name AS restaurant_short_name,
                   r.brand_color AS restaurant_color, r.order_url AS restaurant_order_url
            FROM coupons c
            JOIN restaurants r ON r.id = c.restaurant_id
            WHERE c.id = ?
            """,
            (new_id,),
        ).fetchone()
        d = dict(row)
        d["tags"] = json.loads(d.get("tags") or "[]")
        d["is_custom"] = bool(d["is_custom"])
        d["is_favorite"] = bool(d["is_favorite"])
        return d


def toggle_favorite(coupon_id: int) -> dict[str, Any] | None:
    with get_conn() as conn:
        row = conn.execute("SELECT is_favorite FROM coupons WHERE id = ?", (coupon_id,)).fetchone()
        if not row:
            return None
        new_val = 0 if row["is_favorite"] else 1
        conn.execute(
            "UPDATE coupons SET is_favorite = ?, updated_at = ? WHERE id = ?",
            (new_val, now_iso(), coupon_id),
        )
        return {"id": coupon_id, "is_favorite": bool(new_val)}


def delete_coupon(coupon_id: int) -> bool:
    with get_conn() as conn:
        cur = conn.execute("DELETE FROM coupons WHERE id = ? AND is_custom = 1", (coupon_id,))
        return cur.rowcount > 0


def start_scrape_log(trigger_type: str) -> int:
    now = datetime.now()
    with get_conn() as conn:
        cur = conn.execute(
            """
            INSERT INTO scrape_logs (trigger_type, target_month, started_at, status)
            VALUES (?, ?, ?, 'running')
            """,
            (trigger_type, now.strftime("%Y-%m"), now.strftime("%Y-%m-%d %H:%M:%S")),
        )
        return int(cur.lastrowid)


def finish_scrape_log(log_id: int, total_coupons: int, summary: dict[str, Any], status: str = "completed") -> None:
    with get_conn() as conn:
        conn.execute(
            """
            UPDATE scrape_logs
            SET finished_at = ?, total_coupons = ?, status = ?, summary = ?
            WHERE id = ?
            """,
            (now_iso(), total_coupons, status, json.dumps(summary, ensure_ascii=False), log_id),
        )


def get_latest_scrape_info() -> dict[str, Any]:
    with get_conn() as conn:
        row = conn.execute(
            "SELECT * FROM scrape_logs ORDER BY id DESC LIMIT 1"
        ).fetchone()
        total_row = conn.execute("SELECT COUNT(*) AS cnt FROM coupons").fetchone()
        fav_row = conn.execute("SELECT COUNT(*) AS cnt FROM coupons WHERE is_favorite = 1").fetchone()
        last_completed = conn.execute(
            "SELECT * FROM scrape_logs WHERE status = 'completed' ORDER BY id DESC LIMIT 1"
        ).fetchone()
        return {
            "total_coupons": total_row["cnt"] if total_row else 0,
            "total_favorites": fav_row["cnt"] if fav_row else 0,
            "latest_log": dict(row) if row else None,
            "last_completed_month": last_completed["target_month"] if last_completed else None,
            "last_completed_at": last_completed["finished_at"] if last_completed else None,
        }
