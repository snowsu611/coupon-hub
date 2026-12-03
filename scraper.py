"""Multi-source live scraper for Taiwan chain restaurant coupons & promo codes."""

from __future__ import annotations

import concurrent.futures
import json
import re
import urllib.request
from datetime import date, datetime, timedelta
from typing import Any

from bs4 import BeautifulSoup

import database

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
    ),
    "Accept-Language": "zh-TW,zh;q=0.9,en;q=0.8",
}

DEALRADAR_SLUGS: dict[str, str] = {
    "burgerking": "burger-king",
    "dominos": "dominos",
    "mcdonalds": "mcdonalds",
    "21flavor": "21flavor",
    "starbucks": "starbucks",
    "85c": "85c",
}


def fetch_text(url: str, timeout: int = 18) -> str:
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read().decode("utf-8", errors="ignore")


def _clean_whitespace(text: str) -> str:
    return re.sub(r"\s+", " ", (text or "")).strip()


def _extract_price(text: str) -> int | None:
    patterns = [
        r"(?:優惠價|特價|只要|每份|套餐|雙人餐|獨享餐)[^\d$]{0,6}\$?\s*(\d{2,4})\s*元?",
        r"\$\s*(\d{2,4})\b",
        r"(\d{2,4})\s*元",
    ]
    for pat in patterns:
        m = re.search(pat, text)
        if m:
            val = int(m.group(1))
            if 10 <= val <= 5000:
                return val
    return None


def _extract_codes(text: str) -> list[str]:
    found: list[str] = []
    # Explicit keyword followed by code
    for m in re.finditer(
        r"(?:優惠代碼|折扣碼|優惠碼|輸入代碼|代碼)\s*[:：『「\"' ]*([A-Za-z0-9]{4,12})",
        text,
    ):
        cand = m.group(1).strip()
        if any(ch.isdigit() for ch in cand) and cand not in found:
            found.append(cand)
    # Burger King style P0540 / BK299
    for m in re.finditer(r"\b((?:BK|P|KFC|PH)\d{3,6})\b", text, re.I):
        cand = m.group(1).upper()
        if cand not in found:
            found.append(cand)
    return found


def scrape_kfc() -> list[dict[str, Any]]:
    raw = fetch_text(
        "https://raw.githubusercontent.com/Winedays/KCouper/master/public/coupon.js",
        timeout=25,
    )
    start = raw.find("{")
    end = raw.rfind("}")
    if start == -1 or end == -1:
        raise ValueError("KCouper JSON payload not found")
    data = json.loads(raw[start : end + 1])
    today_str = date.today().isoformat()

    raw_items = list(data.get("coupon_by_code", {}).values())
    results: list[dict[str, Any]] = []
    seen_codes: set[str] = set()

    for entry in raw_items:
        code = str(entry.get("coupon_code") or "").strip()
        if not code or code in seen_codes:
            continue
        end_date = str(entry.get("end_date") or "").strip()
        if end_date and end_date < today_str:
            continue

        seen_codes.add(code)
        raw_name = _clean_whitespace(str(entry.get("name") or ""))
        title = re.sub(rf"^{re.escape(code)}[-_\s：:]+", "", raw_name) or f"肯德基優惠組合 {code}"

        parts: list[str] = []
        for it in entry.get("items") or []:
            iname = _clean_whitespace(str(it.get("name") or ""))
            cnt = it.get("count", 1)
            if iname:
                parts.append(f"{iname}×{cnt}" if cnt and cnt != 1 else iname)
        desc = " ＋ ".join(parts) if parts else title

        price = entry.get("price")
        try:
            price = int(price) if price is not None else None
        except (TypeError, ValueError):
            price = None

        tags: list[str] = ["5碼優惠"]
        if price is not None:
            if price <= 100:
                tags.append("百元有找")
            elif price <= 200:
                tags.append("個人超值")
            elif price >= 350:
                tags.append("多人分享")
        if "蛋撻" in desc:
            tags.append("原味蛋撻")
        if "咔啦脆雞" in desc or "炸雞" in desc or "爆脆雞" in desc:
            tags.append("炸雞")
        if "漢堡" in desc or "雞腿堡" in desc:
            tags.append("漢堡")

        results.append(
            {
                "code": code,
                "title": title,
                "description": desc,
                "price": price,
                "valid_until": end_date or "依官網公告",
                "tags": tags[:4],
                "source_url": "https://www.kfcclub.com.tw/Coupon",
            }
        )

    # Sort by price ascending (put reasonably priced everyday combos first)
    results.sort(key=lambda x: (x["price"] is None, x["price"] or 99999, x["code"]))
    return results[:180]


def scrape_pizzahut() -> list[dict[str, Any]]:
    raw = fetch_text(
        "https://raw.githubusercontent.com/happk/HutDeals/main/public/coupons.js",
        timeout=25,
    )
    start = raw.find("{")
    end = raw.rfind("}")
    if start == -1 or end == -1:
        raise ValueError("HutDeals JSON payload not found")
    data = json.loads(raw[start : end + 1])

    cutoff = (date.today() - timedelta(days=90)).isoformat()
    results: list[dict[str, Any]] = []
    seen_codes: set[str] = set()

    for entry in data.get("coupon_list") or []:
        code = str(entry.get("code") or entry.get("key") or "").strip()
        if not code or code in seen_codes:
            continue
        last_seen = str(entry.get("lastSeen") or "").strip()
        if last_seen and last_seen < cutoff:
            continue

        seen_codes.add(code)
        raw_name = _clean_whitespace(str(entry.get("name") or ""))
        title = re.sub(rf"^{re.escape(code)}[-_\s：:]+", "", raw_name) or f"必勝客優惠 {code}"

        desc = _clean_whitespace(str(entry.get("description") or ""))
        if not desc:
            item_texts = [
                _clean_whitespace(str(it.get("text") or ""))
                for it in (entry.get("items") or [])
                if it.get("text")
            ]
            desc = " ＋ ".join(item_texts[:6]) if item_texts else title

        price = entry.get("price")
        try:
            price = int(price) if price is not None else _extract_price(desc)
        except (TypeError, ValueError):
            price = _extract_price(desc)

        tags = [str(t).strip() for t in (entry.get("tags") or []) if str(t).strip()]
        cat = str(entry.get("category") or "").strip()
        if cat and cat not in tags:
            tags.insert(0, cat)
        if not tags:
            tags = ["官方優惠碼"]

        valid_until = f"更新 {last_seen}" if last_seen else "依官網公告"
        results.append(
            {
                "code": code,
                "title": title,
                "description": desc,
                "price": price,
                "valid_until": valid_until,
                "tags": tags[:4],
                "source_url": str(entry.get("orderUrl") or "https://www.pizzahut.com.tw/"),
            }
        )

    results.sort(key=lambda x: (x["price"] is None, x["price"] or 99999, x["code"]))
    return results[:180]


def scrape_dealradar_brand(restaurant_id: str, slug: str) -> list[dict[str, Any]]:
    url = f"https://dealradar.tw/brands/{slug}"
    html = fetch_text(url, timeout=18)
    soup = BeautifulSoup(html, "html.parser")

    cards = [a for a in soup.select('a[href^="/deals/"]') if len(a.get("href", "")) > 8]
    results: list[dict[str, Any]] = []
    seen_titles: set[str] = set()

    for card in cards:
        href = card.get("href", "")
        full_url = f"https://dealradar.tw{href}" if href.startswith("/") else href
        tokens = [_clean_whitespace(t) for t in card.stripped_strings if _clean_whitespace(t)]
        if not tokens:
            continue

        # Filter out Material icon ligatures
        icon_words = {
            "local_offer",
            "schedule",
            "favorite_border",
            "favorite",
            "storefront",
            "chevron_right",
            "open_in_new",
        }
        clean_tokens = [t for t in tokens if t not in icon_words]
        if not clean_tokens:
            continue

        # Find main deal text (the longest token or one starting with [Brand])
        main_text = max(clean_tokens, key=len)
        main_text = re.sub(r"^\[[^\]]+\]\s*", "", main_text).strip()
        if not main_text or len(main_text) < 4:
            continue

        # Extract validity & tags from shorter tokens
        valid_until = "依官方公告"
        tags: list[str] = []
        for tok in clean_tokens:
            if tok == max(clean_tokens, key=len) or len(tok) > 18:
                continue
            if "剩" in tok or "長期優惠" in tok or "至" in tok or "/" in tok:
                valid_until = tok
            elif tok not in tags:
                tags.append(tok)

        codes = _extract_codes(main_text)
        price = _extract_price(main_text)

        # Split headline vs full description
        if "：" in main_text:
            head, rest = main_text.split("：", 1)
            title = head.strip() if 3 <= len(head.strip()) <= 38 else main_text[:42]
            desc = main_text
        else:
            title = main_text[:46] + ("..." if len(main_text) > 46 else "")
            desc = main_text

        if codes:
            # If multiple distinct promo codes appear in one card (e.g. BK299 & BK399), create one row per code
            for code in codes:
                dedup_key = f"{code}|{title}"
                if dedup_key in seen_titles:
                    continue
                seen_titles.add(dedup_key)
                results.append(
                    {
                        "code": code,
                        "title": title,
                        "description": desc,
                        "price": price,
                        "valid_until": valid_until,
                        "tags": (["優惠代碼"] + tags)[:4],
                        "source_url": full_url,
                    }
                )
        else:
            if title in seen_titles:
                continue
            seen_titles.add(title)
            results.append(
                {
                    "code": "",
                    "title": title,
                    "description": desc,
                    "price": price,
                    "valid_until": valid_until,
                    "tags": (tags or ["官方活動"])[:4],
                    "source_url": full_url,
                }
            )

    # Supplement with curated verified promo codes for brands whose codes live in coupon images
    extras = CURATED_SUPPLEMENT.get(restaurant_id, [])
    existing_codes = {r["code"].upper() for r in results if r["code"]}
    for ex in extras:
        if ex["code"] and ex["code"].upper() in existing_codes:
            continue
        results.append(dict(ex))

    return results


def scrape_delivery() -> list[dict[str, Any]]:
    sources = [
        (
            "Uber Eats",
            "https://raw.githubusercontent.com/ridemountainpig/tasty-coupon/main/coupon-json/ubereats-coupon.json",
            "https://www.ubereats.com/tw",
        ),
        (
            "Foodpanda",
            "https://raw.githubusercontent.com/ridemountainpig/tasty-coupon/main/coupon-json/foodpanda-coupon.json",
            "https://www.foodpanda.com.tw/",
        ),
    ]
    results: list[dict[str, Any]] = []
    seen: set[tuple[str, str]] = set()

    for platform, url, order_url in sources:
        try:
            data = json.loads(fetch_text(url, timeout=18))
        except Exception:
            continue
        if not isinstance(data, dict) or not data:
            continue
        # Pick the first / latest month section
        month_key = next(iter(data.keys()))
        sections = data.get(month_key) or {}
        if not isinstance(sections, dict):
            continue
        for section_name, rows in sections.items():
            if not isinstance(rows, list):
                continue
            sec_clean = _clean_whitespace(section_name)
            for row in rows:
                if not isinstance(row, dict):
                    continue
                raw_code = _clean_whitespace(str(row.get("col_0") or ""))
                code = re.sub(r"複製優惠碼.*$", "", raw_code).strip()
                if not code or len(code) > 28:
                    continue
                if (platform, code) in seen:
                    continue
                seen.add((platform, code))

                col1 = _clean_whitespace(str(row.get("col_1") or ""))
                col2 = _clean_whitespace(str(row.get("col_2") or ""))
                col3 = _clean_whitespace(str(row.get("col_3") or ""))
                desc_parts = [p for p in [sec_clean, col2, col3] if p]
                description = "｜".join(desc_parts) if desc_parts else f"{platform} 專屬外送優惠碼"

                results.append(
                    {
                        "code": code,
                        "title": f"[{platform}] {sec_clean[:32]}",
                        "description": description,
                        "price": None,
                        "valid_until": col1 or month_key,
                        "tags": [platform, month_key.replace(" ", "")],
                        "source_url": order_url,
                    }
                )
    return results


# Verified baseline / curated monthly deals for chains whose official promos are image-only or app-only
CURATED_SUPPLEMENT: dict[str, list[dict[str, Any]]] = {
    "burgerking": [
        {
            "code": "P0540",
            "title": "中杯飲料 買一送一",
            "description": "門市臨櫃出示或自助點餐機／官網輸入代碼 P0540，享中杯飲料買一送一特價 $38。",
            "price": 38,
            "valid_until": "當期優惠券",
            "tags": ["買一送一", "點心飲料"],
            "source_url": "https://www.burgerking.com.tw/coupon",
        },
        {
            "code": "P0566",
            "title": "黃金QQ球(3入) 買一送一",
            "description": "輸入代碼 P0566，享黃金QQ球(3入) 買一送一優惠價 $39。",
            "price": 39,
            "valid_until": "當期優惠券",
            "tags": ["買一送一", "點心"],
            "source_url": "https://www.burgerking.com.tw/coupon",
        },
        {
            "code": "P0438",
            "title": "小份洋蔥圈 買一送一",
            "description": "輸入代碼 P0438，享小份洋蔥圈買一送一優惠價 $49。",
            "price": 49,
            "valid_until": "當期優惠券",
            "tags": ["買一送一", "炸物"],
            "source_url": "https://www.burgerking.com.tw/coupon",
        },
        {
            "code": "P0517",
            "title": "小份薯條 買一送一",
            "description": "輸入代碼 P0517，享小份薯條買一送一優惠價 $49。",
            "price": 49,
            "valid_until": "當期優惠券",
            "tags": ["買一送一", "炸物"],
            "source_url": "https://www.burgerking.com.tw/coupon",
        },
        {
            "code": "P0465",
            "title": "辣薯球 買一送一",
            "description": "輸入代碼 P0465，享小份辣薯球買一送一優惠價 $49。",
            "price": 49,
            "valid_until": "當期優惠券",
            "tags": ["買一送一", "炸物"],
            "source_url": "https://www.burgerking.com.tw/coupon",
        },
        {
            "code": "P0700",
            "title": "1+1 自由配 $49",
            "description": "4塊雞塊／小辣薯球／小薯／小洋蔥圈（4選1）搭配 小杯飲料或熱紅茶，特價 $49。",
            "price": 49,
            "valid_until": "當期優惠券",
            "tags": ["1+1自由配", "百元有找"],
            "source_url": "https://www.burgerking.com.tw/coupon",
        },
        {
            "code": "P0701",
            "title": "1+1 自由配漢堡組 $69",
            "description": "BBQ培根牛肉堡／經典脆雞堡／華鱈魚堡等6選1，搭配指定點心或飲料，特價 $69。",
            "price": 69,
            "valid_until": "當期優惠券",
            "tags": ["1+1自由配", "漢堡"],
            "source_url": "https://www.burgerking.com.tw/coupon",
        },
        {
            "code": "P0702",
            "title": "1+1 自由配小華堡組 $89",
            "description": "小華堡（原味／辣味）／雙起士培根牛肉堡／花生培根牛肉堡（3選1）搭配 中飲或小薯，特價 $89。",
            "price": 89,
            "valid_until": "當期優惠券",
            "tags": ["1+1自由配", "華堡"],
            "source_url": "https://www.burgerking.com.tw/coupon",
        },
    ],
    "mcdonalds": [
        {
            "code": "",
            "title": "1+1 星級點 紅區+白區 $50起",
            "description": "麥當勞常態超值搭配！紅區主餐/點心（麥香雞、吉事漢堡、4塊麥克雞塊、勁辣香雞翅等）搭白區飲品，只要 $50 或 $69。",
            "price": 50,
            "valid_until": "常態優惠",
            "tags": ["1+1星級點", "百元有找"],
            "source_url": "https://www.mcdonalds.com/tw/zh-tw.html",
        },
        {
            "code": "",
            "title": "甜心卡 買A區送B區",
            "description": "出示麥當勞甜心卡，購買 A 區指定商品（大薯、麥克雞塊、冰炫風、特調咖啡等）免費贈送 B 區飲品或小薯。",
            "price": 55,
            "valid_until": "年度甜心卡",
            "tags": ["買A送B", "甜心卡"],
            "source_url": "https://www.mcdonalds.com/tw/zh-tw.html",
        },
        {
            "code": "",
            "title": "麥當勞 APP 全球版 週週抽優惠券",
            "description": "開啟麥當勞 APP 每日簽到與每週專屬任務，可領取買一送一、套餐折價、M Point 兌換免費餐點等限時優惠券。",
            "price": None,
            "valid_until": "每週更新",
            "tags": ["APP專屬", "會員點數"],
            "source_url": "https://www.mcdonalds.com/tw/zh-tw.html",
        },
    ],
    "mos": [
        {
            "code": "122504",
            "title": "大杯摩斯冰可可／中杯熱可可 2杯 $80",
            "description": "透過 MOS Order APP 或門市自助點餐機輸入代碼 122504，大杯摩斯冰可可／中杯熱可可任選 2 杯只要 $80。",
            "price": 80,
            "valid_until": "12/04–12/06",
            "tags": ["倒數月曆", "飲品優惠"],
            "source_url": "https://www.mos.com.tw/",
        },
        {
            "code": "122509",
            "title": "經典早餐蛋堡＋方塊薯餅＋大杯冰紅茶 $79",
            "description": "於 MOS Order APP 或自助點餐機輸入代碼 122509，早餐經典蛋堡三選一 ＋ 方塊薯餅 ＋ 大杯冰紅茶特價 $79。",
            "price": 79,
            "valid_until": "12/09–12/13",
            "tags": ["早餐優惠", "百元有找"],
            "source_url": "https://www.mos.com.tw/",
        },
        {
            "code": "122514",
            "title": "珍珠米派／抹茶紅豆米派＋中杯摩斯咖啡 $79",
            "description": "於 MOS Order APP 或自助點餐機輸入代碼 122514，焙茶金萱珍珠米派／抹茶紅豆米派 搭中杯摩斯咖啡 $79。",
            "price": 79,
            "valid_until": "12/14–12/20",
            "tags": ["午茶點心", "咖啡"],
            "source_url": "https://www.mos.com.tw/",
        },
        {
            "code": "122523",
            "title": "聖誕雙人歡聚餐 $359",
            "description": "輸入代碼 122523：海洋珍珠堡 ＋ 鱈魚堡 ＋ 6塊雞塊 ＋ 月亮薯條 ＋ 米派 ＋ 熱可可×2，雙人同享特價 $359。",
            "price": 359,
            "valid_until": "12/23–12/27",
            "tags": ["雙人餐", "期間限定"],
            "source_url": "https://www.mos.com.tw/",
        },
        {
            "code": "",
            "title": "康普蒟蒻冰茶 買一送一 $75",
            "description": "摩斯漢堡歲末歡聚活動，康普蒟蒻冰茶買一送一（兩杯 $75）；MOS 熱狗第二件半價（兩份 $75）。",
            "price": 75,
            "valid_until": "依門市公告",
            "tags": ["買一送一", "限時優惠"],
            "source_url": "https://www.mos.com.tw/",
        },
    ],
    "napoli": [
        {
            "code": "",
            "title": "外帶／內用 大披薩特價 $199",
            "description": "拿坡里經典超值大披薩外帶／內用特價 $199（全口味任選，依當月門市檔期公告為主）。",
            "price": 199,
            "valid_until": "當月檔期",
            "tags": ["招牌必吃", "大披薩"],
            "source_url": "https://www.0800076666.com.tw/",
        },
        {
            "code": "",
            "title": "6塊義式炸雞桶 特價 $209",
            "description": "拿坡里人氣炸雞 6 塊組（可選原味／辣味，部分品項可換烤雞），超值特惠 $209。",
            "price": 209,
            "valid_until": "當月檔期",
            "tags": ["炸雞桶", "人氣推薦"],
            "source_url": "https://www.0800076666.com.tw/",
        },
        {
            "code": "",
            "title": "檸檬果漾蛋塔 6入盒裝 $229",
            "description": "拿坡里期間限定檸檬果漾蛋塔 6 入禮盒組特價 $229；搭配三商 i 美食 APP 還可領會員專屬買一送一券。",
            "price": 229,
            "valid_until": "期間限定",
            "tags": ["甜點", "三商i美食"],
            "source_url": "https://www.0800076666.com.tw/",
        },
    ],
    "tkk": [
        {
            "code": "",
            "title": "人氣招牌 呱呱包 買一送一 $75",
            "description": "頂呱呱經典靈魂商品「呱呱包」限時買一送一，兩顆特價 $75（原價 $150，部分機場/特殊店除外）。",
            "price": 75,
            "valid_until": "當期活動",
            "tags": ["買一送一", "招牌必點"],
            "source_url": "https://www.tkkinc.com.tw/",
        },
        {
            "code": "",
            "title": "平日限定「呱呱午茶時間」$79起",
            "description": "週一至週五 13:00–17:00：原味炸雞1塊＋可樂(M) $79｜波浪薯條＋可樂(M) $79｜呱呱包1顆＋可樂(M) $85。",
            "price": 79,
            "valid_until": "平日 13:00–17:00",
            "tags": ["下午茶", "百元有找"],
            "source_url": "https://www.tkkinc.com.tw/",
        },
        {
            "code": "",
            "title": "經典「一斤雞」$299 ＋ $99加購點心盒",
            "description": "頂呱呱經典一斤炸雞只要 $299，加價 $99 即可再享點心盒（含雞脖子＋地瓜薯條）。",
            "price": 299,
            "valid_until": "當期活動",
            "tags": ["多人分享", "炸雞"],
            "source_url": "https://www.tkkinc.com.tw/",
        },
    ],
}


def scrape_brand(restaurant_id: str) -> tuple[str, int, str]:
    """Scrape a single restaurant and save to SQLite. Returns (id, count, status_msg)."""
    try:
        if restaurant_id == "kfc":
            items = scrape_kfc()
        elif restaurant_id == "pizzahut":
            items = scrape_pizzahut()
        elif restaurant_id == "delivery":
            items = scrape_delivery()
        elif restaurant_id in DEALRADAR_SLUGS:
            items = scrape_dealradar_brand(restaurant_id, DEALRADAR_SLUGS[restaurant_id])
        elif restaurant_id in CURATED_SUPPLEMENT:
            items = [dict(x) for x in CURATED_SUPPLEMENT[restaurant_id]]
        else:
            return restaurant_id, 0, "unknown_brand"

        if not items and restaurant_id in CURATED_SUPPLEMENT:
            items = [dict(x) for x in CURATED_SUPPLEMENT[restaurant_id]]

        count = database.replace_scraped_coupons(restaurant_id, items, status="ok")
        return restaurant_id, count, "ok"
    except Exception as exc:
        # Fallback to curated baseline only if DB has 0 coupons for this brand
        fallback = CURATED_SUPPLEMENT.get(restaurant_id)
        existing = database.list_coupons(restaurant_id=restaurant_id)
        if fallback and not existing:
            count = database.replace_scraped_coupons(
                restaurant_id, [dict(x) for x in fallback], status="fallback"
            )
            return restaurant_id, count, f"fallback ({exc})"
        database.replace_scraped_coupons(restaurant_id, [], status=f"error: {str(exc)[:80]}")
        return restaurant_id, len(existing), f"cached ({str(exc)[:80]})"


def scrape_all(trigger_type: str = "manual") -> dict[str, Any]:
    """Run all restaurant scrapers concurrently and log the result."""
    log_id = database.start_scrape_log(trigger_type)
    brand_ids = [r["id"] for r in database.DEFAULT_RESTAURANTS]
    summary: dict[str, Any] = {}
    total = 0

    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:
        futures = {pool.submit(scrape_brand, bid): bid for bid in brand_ids}
        for fut in concurrent.futures.as_completed(futures):
            bid, cnt, st = fut.result()
            summary[bid] = {"count": cnt, "status": st}
            total += cnt

    database.finish_scrape_log(log_id, total, summary, status="completed")
    return {
        "log_id": log_id,
        "trigger_type": trigger_type,
        "total_coupons": total,
        "summary": summary,
        "finished_at": database.now_iso(),
    }


if __name__ == "__main__":
    database.init_db()
    print("Running full scrape...")
    res = scrape_all(trigger_type="cli")
    print(json.dumps(res, ensure_ascii=False, indent=2))
