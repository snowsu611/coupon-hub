"""Local web server + Monthly-1st Auto-Updater for Chain Restaurant Coupon Hub."""

from __future__ import annotations

import json
import mimetypes
import os
import re
import threading
from datetime import datetime
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any
from urllib.parse import parse_qs, urlparse

from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.triggers.cron import CronTrigger

import database
import scraper

BASE_DIR = Path(__file__).resolve().parent
STATIC_DIR = BASE_DIR / "static"
PORT = int(os.environ.get("COUPON_HUB_PORT", "8765"))

_scrape_lock = threading.Lock()
_is_scraping = False
_scheduler: BackgroundScheduler | None = None


def get_next_monthly_run() -> str:
    if _scheduler:
        job = _scheduler.get_job("monthly_first_refresh")
        if job and job.next_run_time:
            return job.next_run_time.strftime("%Y-%m-%d %H:%M")
    now = datetime.now()
    if now.month == 12:
        return f"{now.year + 1}-01-01 00:05"
    return f"{now.year}-{now.month + 1:02d}-01 00:05"


def run_scrape_guarded(trigger_type: str = "manual", restaurant_id: str | None = None) -> dict[str, Any]:
    global _is_scraping
    if not _scrape_lock.acquire(blocking=False):
        return {"already_running": True, "message": "目前正在更新優惠資料中，請稍候..."}
    _is_scraping = True
    try:
        if restaurant_id:
            bid, cnt, st = scraper.scrape_brand(restaurant_id)
            return {
                "already_running": False,
                "restaurant_id": bid,
                "count": cnt,
                "status": st,
                "finished_at": database.now_iso(),
            }
        return {"already_running": False, **scraper.scrape_all(trigger_type=trigger_type)}
    finally:
        _is_scraping = False
        _scrape_lock.release()


def monthly_scheduled_job() -> None:
    print(f"[{database.now_iso()}] Running scheduled monthly 1st auto-update...")
    res = run_scrape_guarded(trigger_type="monthly_auto")
    print(f"[{database.now_iso()}] Monthly update finished: {res.get('total_coupons', 0)} coupons")


def startup_catchup_check() -> None:
    """If DB is empty or hasn't been updated in the current month (e.g. PC was off on the 1st), refresh now."""
    info = database.get_latest_scrape_info()
    current_month = datetime.now().strftime("%Y-%m")
    needs_refresh = info["total_coupons"] == 0 or info["last_completed_month"] != current_month
    if needs_refresh:
        trigger = "startup_init" if info["total_coupons"] == 0 else "monthly_catchup"
        print(f"[{database.now_iso()}] Triggering automatic background refresh ({trigger})...")
        threading.Thread(
            target=run_scrape_guarded,
            kwargs={"trigger_type": trigger},
            daemon=True,
        ).start()


def start_scheduler() -> None:
    global _scheduler
    _scheduler = BackgroundScheduler()
    # Runs on the 1st day of every month at 00:05
    _scheduler.add_job(
        monthly_scheduled_job,
        trigger=CronTrigger(day=1, hour=0, minute=5),
        id="monthly_first_refresh",
        replace_existing=True,
    )
    _scheduler.start()
    print(f"[{database.now_iso()}] Monthly scheduler active. Next auto-update: {get_next_monthly_run()}")


class CouponHandler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def log_message(self, format: str, *args: Any) -> None:
        # Keep console output tidy
        pass

    def _send_json(self, data: Any, status: int = HTTPStatus.OK) -> None:
        body = json.dumps(data, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def _read_json_body(self) -> dict[str, Any]:
        length = int(self.headers.get("Content-Length", "0") or "0")
        if length <= 0:
            return {}
        raw = self.rfile.read(length).decode("utf-8", errors="ignore")
        return json.loads(raw) if raw.strip() else {}

    def _serve_static(self, req_path: str) -> None:
        clean = req_path.lstrip("/") or "index.html"
        target = (STATIC_DIR / clean).resolve()
        if not str(target).startswith(str(STATIC_DIR.resolve())) or not target.is_file():
            target = STATIC_DIR / "index.html"
        if not target.is_file():
            self.send_error(HTTPStatus.NOT_FOUND, "Static file not found")
            return
        mime, _ = mimetypes.guess_type(str(target))
        if target.suffix == ".js":
            mime = "application/javascript; charset=utf-8"
        elif target.suffix == ".css":
            mime = "text/css; charset=utf-8"
        elif target.suffix == ".html":
            mime = "text/html; charset=utf-8"
        elif target.suffix == ".webmanifest":
            mime = "application/manifest+json; charset=utf-8"
        elif target.suffix == ".json":
            mime = "application/json; charset=utf-8"
        elif target.suffix == ".svg":
            mime = "image/svg+xml"
        data = target.read_bytes()
        self.send_response(HTTPStatus.OK)
        self.send_header("Content-Type", mime or "application/octet-stream")
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-cache")
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self) -> None:
        parsed = urlparse(self.path)
        path = parsed.path
        qs = parse_qs(parsed.query)

        if path == "/api/restaurants":
            info = database.get_latest_scrape_info()
            self._send_json(
                {
                    "restaurants": database.list_restaurants(),
                    "meta": {
                        "total_coupons": info["total_coupons"],
                        "total_favorites": info["total_favorites"],
                        "last_completed_at": info["last_completed_at"],
                        "last_completed_month": info["last_completed_month"],
                        "next_monthly_run": get_next_monthly_run(),
                        "is_scraping": _is_scraping,
                    },
                }
            )
            return

        if path == "/api/coupons":
            rid = (qs.get("restaurant_id") or [None])[0]
            fav = (qs.get("favorites") or ["0"])[0] in ("1", "true", "yes")
            q = (qs.get("q") or [""])[0]
            items = database.list_coupons(restaurant_id=rid, favorites_only=fav, query=q)
            self._send_json({"coupons": items, "count": len(items)})
            return

        if path == "/api/status":
            info = database.get_latest_scrape_info()
            self._send_json(
                {
                    "is_scraping": _is_scraping,
                    "total_coupons": info["total_coupons"],
                    "total_favorites": info["total_favorites"],
                    "last_completed_at": info["last_completed_at"],
                    "next_monthly_run": get_next_monthly_run(),
                }
            )
            return

        self._serve_static(path)

    def do_POST(self) -> None:
        parsed = urlparse(self.path)
        path = parsed.path

        if path == "/api/coupons":
            try:
                payload = self._read_json_body()
            except Exception:
                self._send_json({"error": "JSON 格式錯誤"}, HTTPStatus.BAD_REQUEST)
                return
            if not payload.get("restaurant_id") or not str(payload.get("title") or "").strip():
                self._send_json({"error": "請選擇餐廳並填寫優惠標題"}, HTTPStatus.BAD_REQUEST)
                return
            created = database.create_custom_coupon(payload)
            self._send_json({"coupon": created}, HTTPStatus.CREATED)
            return

        m_fav = re.fullmatch(r"/api/coupons/(\d+)/favorite", path)
        if m_fav:
            cid = int(m_fav.group(1))
            updated = database.toggle_favorite(cid)
            if not updated:
                self._send_json({"error": "找不到該筆優惠"}, HTTPStatus.NOT_FOUND)
                return
            self._send_json(updated)
            return

        if path == "/api/scrape":
            payload = {}
            try:
                payload = self._read_json_body()
            except Exception:
                pass
            rid = payload.get("restaurant_id") or None
            result = run_scrape_guarded(trigger_type="manual", restaurant_id=rid)
            self._send_json(result)
            return

        self._send_json({"error": "Not found"}, HTTPStatus.NOT_FOUND)

    def do_DELETE(self) -> None:
        parsed = urlparse(self.path)
        m_del = re.fullmatch(r"/api/coupons/(\d+)", parsed.path)
        if m_del:
            cid = int(m_del.group(1))
            ok = database.delete_coupon(cid)
            if not ok:
                self._send_json({"error": "僅能刪除自訂新增的優惠碼"}, HTTPStatus.BAD_REQUEST)
                return
            self._send_json({"deleted": True, "id": cid})
            return
        self._send_json({"error": "Not found"}, HTTPStatus.NOT_FOUND)


def main() -> None:
    database.init_db()
    start_scheduler()
    startup_catchup_check()

    server = ThreadingHTTPServer(("127.0.0.1", PORT), CouponHandler)
    print(f"Coupon Hub running at http://127.0.0.1:{PORT}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        if _scheduler:
            _scheduler.shutdown(wait=False)
        server.server_close()


if __name__ == "__main__":
    main()
