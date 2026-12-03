(() => {
  "use strict";

  // Bespoke crisp vector icons for each Taiwan chain brand
  const BRAND_ICONS = {
    kfc: `
      <svg viewBox="0 0 48 48" fill="none">
        <path d="M12 19h24l-3 20a3 3 0 0 1-3 2.5H18a3 3 0 0 1-3-2.5L12 19Z" fill="#fff"/>
        <path d="M17.5 19v22.5M24 19v22.5M30.5 19v22.5" stroke="#E4002B" stroke-width="3.2"/>
        <rect x="10" y="15" width="28" height="5" rx="2.5" fill="#fff"/>
        <path d="M16 15c0-4 3.5-7 8-7s8 3 8 7" fill="#FFE4B5"/>
        <circle cx="19" cy="11.5" r="2.6" fill="#FBBF24"/>
        <circle cx="29" cy="12" r="2.6" fill="#F59E0B"/>
        <circle cx="24" cy="10" r="3" fill="#F59E0B"/>
      </svg>`,
    pizzahut: `
      <svg viewBox="0 0 48 48" fill="none">
        <path d="M8 24 24 11l16 13H8Z" fill="#fff"/>
        <path d="M5 25.5c6-2 12-3 19-3s13 1 19 3c-1.5 2-4 3-7 3H12c-3 0-5.5-1-7-3Z" fill="#FDE68A"/>
        <path d="M17 31h14l-7 10-7-10Z" fill="#fff"/>
        <circle cx="24" cy="34.5" r="1.7" fill="#C8102E"/>
        <circle cx="21.5" cy="32.5" r="1.2" fill="#C8102E"/>
        <circle cx="26.5" cy="32.8" r="1.2" fill="#C8102E"/>
      </svg>`,
    burgerking: `
      <svg viewBox="0 0 48 48" fill="none">
        <path d="M10 21c0-6.5 6.3-11 14-11s14 4.5 14 11H10Z" fill="#FDBA74"/>
        <rect x="8.5" y="23" width="31" height="4.5" rx="2.2" fill="#fff"/>
        <rect x="9.5" y="29" width="29" height="3.5" rx="1.7" fill="#FDE047"/>
        <path d="M10 34h28v2a5 5 0 0 1-5 5H15a5 5 0 0 1-5-5v-2Z" fill="#FDBA74"/>
        <path d="M18 14l2.5 3.5L24 13l3.5 4.5L30 14l-1 5H19l-1-5Z" fill="#fff"/>
      </svg>`,
    dominos: `
      <svg viewBox="0 0 48 48" fill="none">
        <g transform="rotate(-45 24 24)">
          <rect x="14" y="6" width="20" height="17" rx="3.5" fill="#E31837" stroke="#fff" stroke-width="2.2"/>
          <rect x="14" y="25" width="20" height="17" rx="3.5" fill="#006491" stroke="#fff" stroke-width="2.2"/>
          <circle cx="24" cy="14.5" r="2.6" fill="#fff"/>
          <circle cx="20" cy="30.5" r="2.3" fill="#fff"/>
          <circle cx="28" cy="36.5" r="2.3" fill="#fff"/>
        </g>
      </svg>`,
    mcdonalds: `
      <svg viewBox="0 0 48 48" fill="none">
        <path d="M10 37c0-15 3.8-25 7.2-25 3.5 0 6.8 9.2 6.8 20.5C24 21.2 27.3 12 30.8 12 34.2 12 38 22 38 37" stroke="#FFC72C" stroke-width="4.8" stroke-linecap="round" stroke-linejoin="round"/>
      </svg>`,
    mos: `
      <svg viewBox="0 0 48 48" fill="none">
        <circle cx="24" cy="24" r="16" stroke="#fff" stroke-width="2.4" fill="rgba(255,255,255,0.12)"/>
        <path d="M14 31V17l5.5 8.5L24 18l4.5 7.5L34 17v14" stroke="#fff" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/>
      </svg>`,
    napoli: `
      <svg viewBox="0 0 48 48" fill="none">
        <path d="M24 9 39 36H9L24 9Z" fill="#FEF08A" stroke="#fff" stroke-width="2.2" stroke-linejoin="round"/>
        <path d="M11.5 33.5h25" stroke="#fff" stroke-width="3" stroke-linecap="round"/>
        <circle cx="24" cy="22" r="2.5" fill="#D9381E"/>
        <circle cx="19.5" cy="28.5" r="2.2" fill="#D9381E"/>
        <circle cx="28.5" cy="28.5" r="2.2" fill="#16A34A"/>
      </svg>`,
    tkk: `
      <svg viewBox="0 0 48 48" fill="none">
        <path d="M29 11c5.5 0 9.5 4.2 9.5 9.5 0 5.8-4.8 10-10.5 10.2l-6.5 5.8a3.2 3.2 0 1 1-4.5-4.5l5.8-6.5C23 19.8 23.2 11 29 11Z" fill="#fff"/>
        <circle cx="13.5" cy="34.5" r="3" fill="#FEF3C7"/>
        <circle cx="16.5" cy="37.5" r="3" fill="#FEF3C7"/>
        <path d="M27 16.5c2.5-.4 5 1 5.8 3.5" stroke="#F37021" stroke-width="2.2" stroke-linecap="round"/>
      </svg>`,
    "21flavor": `
      <svg viewBox="0 0 48 48" fill="none">
        <rect x="8" y="10" width="32" height="28" rx="9" fill="rgba(255,255,255,0.18)" stroke="#fff" stroke-width="2.2"/>
        <text x="24" y="30" text-anchor="middle" fill="#fff" font-family="Inter, sans-serif" font-weight="800" font-size="18">21</text>
        <path d="M35 12v6M32 15h6" stroke="#FEF08A" stroke-width="2.4" stroke-linecap="round"/>
      </svg>`,
    starbucks: `
      <svg viewBox="0 0 48 48" fill="none">
        <path d="M14 17h20l-2.4 21a2.5 2.5 0 0 1-2.5 2.2H18.9a2.5 2.5 0 0 1-2.5-2.2L14 17Z" fill="#fff"/>
        <rect x="12" y="13" width="24" height="4" rx="2" fill="#D1FAE5"/>
        <path d="M20 13V9.5a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2V13" stroke="#fff" stroke-width="2.2"/>
        <circle cx="24" cy="27.5" r="5.2" fill="#00704A"/>
        <path d="M24 24.4 25 26.6l2.4.2-1.8 1.5.6 2.3L24 29.3l-2.2 1.3.6-2.3-1.8-1.5 2.4-.2 1-2.2Z" fill="#fff"/>
      </svg>`,
    "85c": `
      <svg viewBox="0 0 48 48" fill="none">
        <circle cx="24" cy="25" r="15" fill="rgba(255,255,255,0.16)" stroke="#fff" stroke-width="2.2"/>
        <text x="24" y="30.5" text-anchor="middle" fill="#fff" font-family="Inter, sans-serif" font-weight="800" font-size="14">85°C</text>
        <path d="M19 10c0-2 2-2 2-4M24 9c0-2 2-2 2-4M29 10c0-2 2-2 2-4" stroke="#FDE68A" stroke-width="2" stroke-linecap="round"/>
      </svg>`,
    delivery: `
      <svg viewBox="0 0 48 48" fill="none">
        <rect x="12" y="16" width="24" height="22" rx="5" fill="#fff"/>
        <path d="M18 16v-2.5a6 6 0 0 1 12 0V16" stroke="#fff" stroke-width="2.8" stroke-linecap="round"/>
        <path d="M18.5 27.5h11M24 22v11" stroke="#D70F64" stroke-width="2.8" stroke-linecap="round"/>
      </svg>`,
  };

  // Concise labels for one-tap jump Toast action button (Option B)
  const BRAND_JUMP_LABELS = {
    kfc: "去肯德基點餐 ↗",
    pizzahut: "去必勝客點餐 ↗",
    burgerking: "去漢堡王點餐 ↗",
    dominos: "去達美樂點餐 ↗",
    mcdonalds: "去麥當勞官網 ↗",
    mos: "去摩斯官網 ↗",
    napoli: "去拿坡里點餐 ↗",
    tkk: "去頂呱呱官網 ↗",
    "21flavor": "去 21Plus ↗",
    starbucks: "去星巴克官網 ↗",
    "85c": "去 85°C 官網 ↗",
    delivery: "去外送平台 ↗",
  };

  // LocalStorage keys for static PWA mode (device-local favorites, custom coupons & theme)
  const STORAGE_KEYS = {
    FAVORITES: "coupon_hub_favorites_v1",
    CUSTOM: "coupon_hub_custom_v1",
    THEME: "coupon_hub_theme_v1",
  };

  const THEME_CONFIG = {
    orange: { label: "橘白經典", metaColor: "#ff5a36" },
    dark: { label: "黑夜風", metaColor: "#0b0f17" },
    tiffany: { label: "Tiffany 綠", metaColor: "#0abab5" },
    gray: { label: "簡約灰白", metaColor: "#3f3f46" },
  };

  // App State
  const state = {
    mode: "static", // "local_api" | "static"
    staticPayload: null,
    restaurants: [],
    meta: {},
    activeCategory: "all",
    activeRestaurantId: null,
    activeCoupons: [],
    renderedCouponsMap: new Map(), // String(id) -> coupon object for accurate Toast jump lookup
    modalFilter: "all",
    modalQuery: "",
    globalQuery: "",
    isRefreshing: false,
    deferredInstallPrompt: null,
  };

  // DOM References
  const $ = (id) => document.getElementById(id);
  const elGrid = $("restaurantGrid");
  const elStageHint = $("stageHint");
  const elGlobalInput = $("globalSearchInput");
  const elGlobalSection = $("globalResultsSection");
  const elGlobalTitle = $("globalResultsTitle");
  const elGlobalList = $("globalResultsList");
  const elFavTotalBadge = $("favTotalBadge");
  const elScheduleText = $("scheduleText");
  const elSchedulePill = $("schedulePill");
  const elPulseDot = elSchedulePill ? elSchedulePill.querySelector(".pulse-dot") : null;
  const elFooterMeta = $("footerMeta");
  const elBtnRefreshAll = $("btnRefreshAll");
  const elRefreshBtnLabel = $("refreshBtnLabel");
  const elBtnInstallApp = $("btnInstallApp");
  const elThemeSwitcher = $("themeSwitcher");
  const elToast = $("toast");

  // Modals
  const elRestModal = $("restaurantModal");
  const elModalIcon = $("modalBrandIcon");
  const elModalName = $("modalBrandName");
  const elModalSource = $("modalSourceTag");
  const elModalSub = $("modalBrandSub");
  const elModalOrderLink = $("modalOrderLink");
  const elModalSearch = $("modalSearchInput");
  const elModalList = $("modalCouponList");
  const elModalRefreshBtn = $("modalRefreshBrandBtn");

  const elFavModal = $("favoritesModal");
  const elFavList = $("favoritesCouponList");

  const elAddModal = $("addCouponModal");
  const elAddForm = $("addCouponForm");
  const elFormRestaurant = $("formRestaurant");

  let toastTimer = null;
  let globalSearchTimer = null;

  // --- Utilities ---
  function escapeHtml(str) {
    return String(str ?? "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;")
      .replace(/'/g, "&#39;");
  }

  function showToast(msg, action = null, durationMs = null) {
    clearTimeout(toastTimer);
    elToast.classList.remove("has-action");

    if (action && action.url && action.label) {
      elToast.innerHTML = `
        <span class="toast-text">${escapeHtml(msg)}</span>
        <a class="toast-action" href="${escapeHtml(action.url)}" target="_blank" rel="noopener noreferrer">${escapeHtml(action.label)}</a>
      `;
      elToast.classList.add("has-action");
      const link = elToast.querySelector(".toast-action");
      if (link) {
        link.addEventListener(
          "click",
          () => {
            clearTimeout(toastTimer);
            elToast.classList.remove("show");
          },
          { once: true }
        );
      }
    } else {
      elToast.innerHTML = `<span class="toast-text">${escapeHtml(msg)}</span>`;
    }

    elToast.classList.add("show");
    const timeout = durationMs ?? (action ? 4800 : 2300);
    toastTimer = setTimeout(() => {
      elToast.classList.remove("show");
      elToast.classList.remove("has-action");
    }, timeout);
  }

  function resolveJumpTarget(coupon) {
    if (!coupon) return null;
    const rid = coupon.restaurant_id;
    const brand = state.restaurants.find((r) => r.id === rid);

    // Smartly distinguish Uber Eats vs foodpanda inside delivery coupons
    if (rid === "delivery") {
      const hay = `${coupon.title || ""} ${coupon.description || ""} ${(coupon.tags || []).join(" ")}`.toLowerCase();
      if (hay.includes("uber") || hay.includes("優食")) {
        return { url: "https://www.ubereats.com/tw", label: "去 Uber Eats ↗" };
      }
      if (hay.includes("foodpanda") || hay.includes("熊貓") || hay.includes("胖達")) {
        return { url: "https://www.foodpanda.com.tw/", label: "去 foodpanda ↗" };
      }
    }

    const url = coupon.restaurant_order_url || (brand && brand.order_url) || coupon.source_url || "";
    if (!url || url === "#") return null;

    const label =
      BRAND_JUMP_LABELS[rid] ||
      (brand ? `去${brand.short_name || brand.name} ↗` : "前往點餐 ↗");
    return { url, label };
  }

  async function api(url, options = {}) {
    const res = await fetch(url, {
      headers: { "Content-Type": "application/json" },
      ...options,
    });
    const data = await res.json();
    if (!res.ok) {
      throw new Error(data.error || "請求失敗");
    }
    return data;
  }

  // --- Static PWA LocalStorage Persistence ---
  function readJsonStorage(key, fallback) {
    try {
      const raw = localStorage.getItem(key);
      return raw ? JSON.parse(raw) : fallback;
    } catch {
      return fallback;
    }
  }

  function writeJsonStorage(key, value) {
    try {
      localStorage.setItem(key, JSON.stringify(value));
    } catch {
      // Ignore storage quota / private mode issues
    }
  }

  function getStoredFavSet() {
    const arr = readJsonStorage(STORAGE_KEYS.FAVORITES, []);
    return new Set(Array.isArray(arr) ? arr : []);
  }

  function saveStoredFavSet(favSet) {
    writeJsonStorage(STORAGE_KEYS.FAVORITES, Array.from(favSet));
  }

  function getCouponFavKeys(c) {
    const rid = String(c.restaurant_id || "").trim();
    const code = String(c.code || "").trim().toUpperCase();
    const title = String(c.title || "").trim();
    const keys = [`${rid}|${code}|${title}`];
    if (code) {
      keys.push(`${rid}|CODE:${code}`);
    }
    return keys;
  }

  function isCouponFavoritedLocal(c, favSet) {
    if (c.is_custom) {
      return Boolean(c.is_favorite);
    }
    return getCouponFavKeys(c).some((k) => favSet.has(k));
  }

  function getStoredCustomCoupons() {
    const arr = readJsonStorage(STORAGE_KEYS.CUSTOM, []);
    return Array.isArray(arr) ? arr : [];
  }

  function saveStoredCustomCoupons(items) {
    writeJsonStorage(STORAGE_KEYS.CUSTOM, items);
  }

  function buildStaticDataView() {
    const payload = state.staticPayload || { restaurants: [], coupons: [], meta: {} };
    const favSet = getStoredFavSet();
    const customList = getStoredCustomCoupons();
    const brandMap = new Map((payload.restaurants || []).map((r) => [r.id, r]));

    const scrapedNormalized = (payload.coupons || []).map((c) => {
      const brand = brandMap.get(c.restaurant_id) || {};
      return {
        ...c,
        is_custom: false,
        is_favorite: isCouponFavoritedLocal(c, favSet),
        restaurant_name: c.restaurant_name || brand.name || c.restaurant_id,
        restaurant_short_name: c.restaurant_short_name || brand.short_name || c.restaurant_id,
        restaurant_color: c.restaurant_color || brand.brand_color || "#111827",
        restaurant_order_url: c.restaurant_order_url || brand.order_url || "",
      };
    });

    const customNormalized = customList.map((c) => {
      const brand = brandMap.get(c.restaurant_id) || {};
      return {
        ...c,
        is_custom: true,
        is_favorite: Boolean(c.is_favorite),
        tags: Array.isArray(c.tags) && c.tags.length ? c.tags : ["自訂優惠"],
        restaurant_name: brand.name || c.restaurant_name || c.restaurant_id,
        restaurant_short_name: brand.short_name || c.restaurant_short_name || c.restaurant_id,
        restaurant_color: brand.brand_color || c.restaurant_color || "#111827",
        restaurant_order_url: brand.order_url || c.restaurant_order_url || "",
      };
    });

    const allCoupons = [...customNormalized, ...scrapedNormalized];

    // Sort identically to database.py
    allCoupons.sort((a, b) => {
      if (Number(b.is_favorite) !== Number(a.is_favorite)) {
        return Number(b.is_favorite) - Number(a.is_favorite);
      }
      if (Number(b.is_custom) !== Number(a.is_custom)) {
        return Number(b.is_custom) - Number(a.is_custom);
      }
      const aHasCode = a.code ? 0 : 1;
      const bHasCode = b.code ? 0 : 1;
      if (aHasCode !== bHasCode) return aHasCode - bHasCode;

      const aPrice = a.price === null || a.price === undefined ? 999999 : Number(a.price);
      const bPrice = b.price === null || b.price === undefined ? 999999 : Number(b.price);
      if (aPrice !== bPrice) return aPrice - bPrice;

      return String(a.id).localeCompare(String(b.id));
    });

    const statsMap = new Map();
    for (const c of allCoupons) {
      let s = statsMap.get(c.restaurant_id);
      if (!s) {
        s = { coupon_count: 0, code_count: 0, favorite_count: 0, custom_count: 0 };
        statsMap.set(c.restaurant_id, s);
      }
      s.coupon_count += 1;
      if (c.code) s.code_count += 1;
      if (c.is_favorite) s.favorite_count += 1;
      if (c.is_custom) s.custom_count += 1;
    }

    const restaurants = (payload.restaurants || []).map((r) => {
      const s = statsMap.get(r.id) || {
        coupon_count: 0,
        code_count: 0,
        favorite_count: 0,
        custom_count: 0,
      };
      return { ...r, ...s };
    });

    const totalFavorites = allCoupons.filter((c) => c.is_favorite).length;
    const meta = {
      ...(payload.meta || {}),
      total_coupons: allCoupons.length,
      total_favorites: totalFavorites,
      is_scraping: false,
    };

    return { restaurants, allCoupons, meta };
  }

  async function detectRuntimeMode() {
    const isLocalHost =
      location.hostname === "127.0.0.1" ||
      location.hostname === "localhost" ||
      location.hostname === "[::1]";

    if (!isLocalHost) {
      state.mode = "static";
      return;
    }

    // Probe local Python backend quickly; fall back to static PWA mode if running a static server
    const controller = new AbortController();
    const timer = setTimeout(() => controller.abort(), 1400);
    try {
      const res = await fetch("/api/status", { signal: controller.signal, cache: "no-store" });
      if (res.ok) {
        const data = await res.json();
        if (data && typeof data.is_scraping === "boolean") {
          state.mode = "local_api";
          return;
        }
      }
    } catch {
      // Static server or offline
    } finally {
      clearTimeout(timer);
    }
    state.mode = "static";
  }

  async function fetchStaticJson({ forceNetwork = false } = {}) {
    const url = forceNetwork ? `./data/coupons.json?t=${Date.now()}` : "./data/coupons.json";
    const res = await fetch(url, { cache: forceNetwork ? "no-store" : "default" });
    if (!res.ok) {
      throw new Error(`無法載入優惠資料 (${res.status})`);
    }
    state.staticPayload = await res.json();
  }

  // --- Copy Code + Option B One-Tap Toast Jump ---
  async function copyCodeToClipboard(code, btnEl, couponObj = null) {
    try {
      if (navigator.clipboard && navigator.clipboard.writeText) {
        await navigator.clipboard.writeText(code);
      } else {
        throw new Error("fallback");
      }
    } catch {
      const ta = document.createElement("textarea");
      ta.value = code;
      ta.style.position = "fixed";
      ta.style.opacity = "0";
      document.body.appendChild(ta);
      ta.select();
      document.execCommand("copy");
      document.body.removeChild(ta);
    }

    // Subtle Android tactile confirmation
    if (navigator.vibrate) {
      try {
        navigator.vibrate(22);
      } catch {
        // Ignore
      }
    }

    if (btnEl) {
      const originalHtml = btnEl.dataset.origHtml || btnEl.innerHTML;
      btnEl.dataset.origHtml = originalHtml;
      btnEl.classList.add("copied");
      btnEl.innerHTML = `<span>✓ ${escapeHtml(code)}</span><span class="copy-hint">已複製</span>`;
      clearTimeout(btnEl._resetTimer);
      btnEl._resetTimer = setTimeout(() => {
        btnEl.classList.remove("copied");
        btnEl.innerHTML = originalHtml;
      }, 1500);
    }

    const jumpTarget = resolveJumpTarget(couponObj);
    if (jumpTarget) {
      showToast(`✓ 已複製 ${code}`, jumpTarget, 4800);
    } else {
      showToast(`已複製優惠代碼：${code}`);
    }
  }

  // --- Load Restaurants & Meta ---
  function applyModeUI() {
    if (state.mode === "static") {
      if (elModalRefreshBtn) elModalRefreshBtn.classList.add("hidden");
      if (elRefreshBtnLabel && !state.isRefreshing) {
        elRefreshBtnLabel.textContent = "檢查更新";
      }
      if (elBtnRefreshAll) {
        elBtnRefreshAll.title = "向雲端檢查最新一期優惠資料";
      }
    }
  }

  function updateOnlineBadge() {
    if (!elPulseDot) return;
    const isOffline = !navigator.onLine;
    elPulseDot.classList.toggle("offline", isOffline);
    if (isOffline && state.meta.last_completed_at) {
      elScheduleText.textContent = "離線模式 · 使用本機快取";
    } else if (state.meta.last_completed_at) {
      const nextRun = state.meta.next_monthly_run || "每月 1 號";
      elScheduleText.textContent = `每月 1 號自動更新 · 下次 ${nextRun.slice(0, 10)}`;
    }
  }

  async function loadRestaurants({ forceNetwork = false } = {}) {
    applyModeUI();

    if (state.mode === "local_api") {
      const data = await api("/api/restaurants");
      state.restaurants = data.restaurants || [];
      state.meta = data.meta || {};
    } else {
      if (!state.staticPayload || forceNetwork) {
        await fetchStaticJson({ forceNetwork });
      }
      const view = buildStaticDataView();
      state.restaurants = view.restaurants;
      state.meta = view.meta;
    }

    elFavTotalBadge.textContent = String(state.meta.total_favorites ?? 0);

    const nextRun = state.meta.next_monthly_run || "每月 1 號 08:10";
    const lastAt = state.meta.last_completed_at;
    elScheduleText.textContent = lastAt
      ? `每月 1 號自動更新 · 下次 ${nextRun.slice(0, 10)}`
      : `每月 1 號自動更新`;
    elSchedulePill.title = `上次更新：${lastAt || "尚未執行"}\n下次排程自動更新：${nextRun}`;
    updateOnlineBadge();

    elFooterMeta.textContent = `已統整 ${state.restaurants.length} 大連鎖品牌 · 共 ${state.meta.total_coupons || 0} 筆優惠 · 上次更新：${lastAt || "同步中..."}`;

    renderRestaurantGrid();
    populateRestaurantSelect();

    if (state.mode === "local_api" && state.meta.is_scraping && !state.isRefreshing) {
      setRefreshingUI(true);
      pollUntilScrapeDone();
    }
  }

  function populateRestaurantSelect() {
    const currentVal = elFormRestaurant.value;
    elFormRestaurant.innerHTML = state.restaurants
      .map((r) => `<option value="${escapeHtml(r.id)}">${escapeHtml(r.name)}</option>`)
      .join("");
    if (currentVal && state.restaurants.some((r) => r.id === currentVal)) {
      elFormRestaurant.value = currentVal;
    }
  }

  function renderRestaurantGrid() {
    const filtered =
      state.activeCategory === "all"
        ? state.restaurants
        : state.restaurants.filter((r) => r.category === state.activeCategory);

    elGrid.innerHTML = filtered
      .map((r) => {
        const iconSvg = BRAND_ICONS[r.id] || BRAND_ICONS.delivery;
        const metaText =
          r.code_count > 0
            ? `${r.coupon_count} 筆 · ${r.code_count} 組代碼`
            : `${r.coupon_count} 筆優惠`;
        const favDot =
          r.favorite_count > 0
            ? `<span class="brand-fav-dot" title="已收藏 ${r.favorite_count} 筆">★ ${r.favorite_count}</span>`
            : "";

        return `
          <button
            class="brand-tile"
            type="button"
            data-id="${escapeHtml(r.id)}"
            style="--brand-border: ${escapeHtml(r.brand_color)}44; --brand-shadow: ${escapeHtml(r.brand_color)}55;"
            aria-label="查看 ${escapeHtml(r.name)} 優惠代碼"
          >
            ${favDot}
            <div class="brand-icon-wrap" style="background: ${escapeHtml(r.brand_color)};">
              ${iconSvg}
            </div>
            <h3 class="brand-tile-name">${escapeHtml(r.name)}</h3>
            <span class="brand-tile-meta">${escapeHtml(metaText)}</span>
          </button>
        `;
      })
      .join("");
  }

  function renderCouponCard(c, { showBrand = false } = {}) {
    state.renderedCouponsMap.set(String(c.id), c);

    const priceHtml =
      c.price !== null && c.price !== undefined
        ? `<span class="price-badge">$${escapeHtml(c.price)}</span>`
        : "";

    const brandHtml = showBrand
      ? `<span class="coupon-brand-badge" style="background:${escapeHtml(c.restaurant_color || "#111827")}">${escapeHtml(c.restaurant_short_name || c.restaurant_name)}</span>`
      : "";

    const tagsHtml = (c.tags || [])
      .slice(0, 4)
      .map(
        (t) =>
          `<span class="tag-pill ${c.is_custom ? "custom-tag" : ""}">${escapeHtml(t)}</span>`
      )
      .join("");

    const validHtml = c.valid_until
      ? `<span class="valid-text">效期：${escapeHtml(c.valid_until)}</span>`
      : "";

    const codeActionHtml = c.code
      ? `<button class="code-copy-btn" type="button" data-copy="${escapeHtml(c.code)}" data-coupon-id="${escapeHtml(c.id)}" title="點擊立即複製代碼">
           <span>${escapeHtml(c.code)}</span>
           <span class="copy-hint">點我複製</span>
         </button>`
      : `<a class="no-code-pill" href="${escapeHtml(c.source_url || c.restaurant_order_url || "#")}" target="_blank" rel="noopener noreferrer">免代碼・看詳情 ↗</a>`;

    const delBtnHtml = c.is_custom
      ? `<button class="mini-action-btn del-btn" type="button" data-delete-id="${escapeHtml(c.id)}" title="刪除此自訂優惠碼">刪除</button>`
      : "";

    return `
      <article class="coupon-card" data-coupon-id="${escapeHtml(c.id)}">
        <div class="coupon-main">
          <div class="coupon-head">
            ${brandHtml}
            <h3 class="coupon-title">${escapeHtml(c.title)}</h3>
            ${priceHtml}
          </div>
          ${c.description ? `<p class="coupon-desc">${escapeHtml(c.description)}</p>` : ""}
          <div class="coupon-meta">
            ${c.is_custom ? `<span class="tag-pill custom-tag">自訂</span>` : ""}
            ${tagsHtml}
            ${validHtml}
          </div>
        </div>
        <div class="coupon-side">
          ${codeActionHtml}
          <div class="coupon-card-actions">
            <button
              class="mini-action-btn ${c.is_favorite ? "fav-active" : ""}"
              type="button"
              data-fav-id="${escapeHtml(c.id)}"
              title="${c.is_favorite ? "取消收藏" : "加入收藏"}"
            >
              ${c.is_favorite ? "★ 已收藏" : "☆ 收藏"}
            </button>
            ${delBtnHtml}
          </div>
        </div>
      </article>
    `;
  }

  // --- Data Queries (Dual Mode) ---
  async function queryCoupons({ restaurantId = null, favoritesOnly = false, query = "" } = {}) {
    if (state.mode === "local_api") {
      const params = new URLSearchParams();
      if (restaurantId) params.set("restaurant_id", restaurantId);
      if (favoritesOnly) params.set("favorites", "1");
      if (query) params.set("q", query);
      const data = await api(`/api/coupons?${params.toString()}`);
      return data.coupons || [];
    }

    const { allCoupons } = buildStaticDataView();
    let list = allCoupons;
    if (restaurantId) {
      list = list.filter((c) => c.restaurant_id === restaurantId);
    }
    if (favoritesOnly) {
      list = list.filter((c) => c.is_favorite);
    }
    if (query) {
      const q = query.trim().toLowerCase();
      list = list.filter((c) => {
        const hay = `${c.code} ${c.title} ${c.description} ${(c.tags || []).join(" ")} ${c.restaurant_name} ${c.restaurant_short_name}`.toLowerCase();
        return hay.includes(q);
      });
    }
    return list;
  }

  async function toggleFavoriteById(cid) {
    if (state.mode === "local_api") {
      return api(`/api/coupons/${Number(cid)}/favorite`, { method: "POST" });
    }

    const coupon = state.renderedCouponsMap.get(String(cid));
    if (!coupon) throw new Error("找不到該筆優惠");

    if (coupon.is_custom) {
      const customList = getStoredCustomCoupons();
      const idx = customList.findIndex((x) => String(x.id) === String(cid));
      if (idx === -1) throw new Error("找不到該筆自訂優惠");
      const nextVal = !customList[idx].is_favorite;
      customList[idx].is_favorite = nextVal;
      saveStoredCustomCoupons(customList);
      return { id: cid, is_favorite: nextVal };
    }

    const favSet = getStoredFavSet();
    const keys = getCouponFavKeys(coupon);
    const currentlyFav = keys.some((k) => favSet.has(k));
    if (currentlyFav) {
      keys.forEach((k) => favSet.delete(k));
    } else {
      keys.forEach((k) => favSet.add(k));
    }
    saveStoredFavSet(favSet);
    return { id: cid, is_favorite: !currentlyFav };
  }

  async function createCustomCouponItem(payload) {
    if (state.mode === "local_api") {
      return api("/api/coupons", { method: "POST", body: JSON.stringify(payload) });
    }

    const customList = getStoredCustomCoupons();
    const priceNum =
      payload.price !== null && payload.price !== "" && !Number.isNaN(Number(payload.price))
        ? Number(payload.price)
        : null;
    const nowStr = new Date().toISOString();
    const created = {
      id: `custom_${Date.now()}_${Math.random().toString(36).slice(2, 6)}`,
      restaurant_id: payload.restaurant_id,
      code: payload.code || "",
      title: payload.title,
      description: payload.description || "",
      price: priceNum,
      price_note: "",
      tags: ["自訂優惠"],
      valid_until: payload.valid_until || "",
      source_url: "",
      is_custom: true,
      is_favorite: Boolean(payload.is_favorite),
      created_at: nowStr,
      updated_at: nowStr,
    };
    customList.unshift(created);
    saveStoredCustomCoupons(customList);
    return { coupon: created };
  }

  async function deleteCustomCouponById(cid) {
    if (state.mode === "local_api") {
      return api(`/api/coupons/${Number(cid)}`, { method: "DELETE" });
    }

    const customList = getStoredCustomCoupons();
    const nextList = customList.filter((x) => String(x.id) !== String(cid));
    if (nextList.length === customList.length) {
      throw new Error("僅能刪除自訂新增的優惠碼");
    }
    saveStoredCustomCoupons(nextList);
    return { deleted: true, id: cid };
  }

  // --- Restaurant Popup Modal ---
  async function openRestaurantModal(restaurantId) {
    const brand = state.restaurants.find((r) => r.id === restaurantId);
    if (!brand) return;

    state.activeRestaurantId = restaurantId;
    state.modalFilter = "all";
    state.modalQuery = "";
    elModalSearch.value = "";
    document.querySelectorAll("#modalFilterChips .chip").forEach((ch) => {
      ch.classList.toggle("active", ch.dataset.filter === "all");
    });

    elModalIcon.style.background = brand.brand_color;
    elModalIcon.innerHTML = BRAND_ICONS[brand.id] || BRAND_ICONS.delivery;
    elModalName.textContent = brand.name;
    elModalSource.textContent = brand.source_label || "即時同步";
    elModalOrderLink.href = brand.order_url || "#";
    elModalSub.textContent = "載入優惠內容中...";
    elModalList.innerHTML = `<div class="empty-state"><strong>載入中...</strong></div>`;

    elRestModal.classList.remove("hidden");
    document.body.style.overflow = "hidden";

    await fetchAndRenderModalCoupons();
  }

  async function fetchAndRenderModalCoupons() {
    if (!state.activeRestaurantId) return;
    state.activeCoupons = await queryCoupons({ restaurantId: state.activeRestaurantId });
    renderFilteredModalCoupons();
  }

  function renderFilteredModalCoupons() {
    const q = state.modalQuery.trim().toLowerCase();
    let list = state.activeCoupons.slice();

    if (state.modalFilter === "has_code") {
      list = list.filter((c) => Boolean(c.code));
    } else if (state.modalFilter === "under100") {
      list = list.filter((c) => c.price !== null && c.price !== undefined && c.price <= 100);
    } else if (state.modalFilter === "favorites") {
      list = list.filter((c) => c.is_favorite);
    } else if (state.modalFilter === "custom") {
      list = list.filter((c) => c.is_custom);
    }

    if (q) {
      list = list.filter((c) => {
        const hay = `${c.code} ${c.title} ${c.description} ${(c.tags || []).join(" ")}`.toLowerCase();
        return hay.includes(q);
      });
    }

    const withCodes = list.filter((c) => c.code).length;
    elModalSub.textContent = `顯示 ${list.length} 筆優惠（含 ${withCodes} 組可複製代碼）· 複製後可一鍵前往點餐`;

    if (list.length === 0) {
      elModalList.innerHTML = `
        <div class="empty-state">
          <strong>沒有符合條件的優惠</strong>
          <span>試試清除搜尋關鍵字，或點右上角「＋ 新增此店代碼」自行補充。</span>
        </div>`;
      return;
    }

    elModalList.innerHTML = list.map((c) => renderCouponCard(c)).join("");
  }

  function closeAllModals() {
    elRestModal.classList.add("hidden");
    elFavModal.classList.add("hidden");
    elAddModal.classList.add("hidden");
    document.body.style.overflow = "";
    state.activeRestaurantId = null;
  }

  // --- Favorites Modal ---
  async function openFavoritesModal() {
    elFavModal.classList.remove("hidden");
    document.body.style.overflow = "hidden";
    elFavList.innerHTML = `<div class="empty-state"><strong>載入收藏清單中...</strong></div>`;
    const list = await queryCoupons({ favoritesOnly: true });
    if (list.length === 0) {
      elFavList.innerHTML = `
        <div class="empty-state">
          <strong>目前還沒有收藏任何優惠代碼</strong>
          <span>點開餐廳圖示，按下優惠卡片上的「☆ 收藏」，就能集中整理在這邊！</span>
        </div>`;
      return;
    }
    elFavList.innerHTML = list.map((c) => renderCouponCard(c, { showBrand: true })).join("");
  }

  // --- Add Custom Coupon Modal ---
  function openAddModal(preselectBrandId = null) {
    elAddForm.reset();
    $("formFav").checked = true;
    populateRestaurantSelect();
    if (preselectBrandId) {
      elFormRestaurant.value = preselectBrandId;
    }
    elAddModal.classList.remove("hidden");
    document.body.style.overflow = "hidden";
    setTimeout(() => $("formCode").focus(), 60);
  }

  // --- Global Search ---
  async function runGlobalSearch(q) {
    const trimmed = q.trim();
    state.globalQuery = trimmed;
    if (!trimmed) {
      elGlobalSection.classList.add("hidden");
      elGrid.classList.remove("hidden");
      elStageHint.classList.remove("hidden");
      return;
    }

    elGrid.classList.add("hidden");
    elStageHint.classList.add("hidden");
    elGlobalSection.classList.remove("hidden");
    elGlobalTitle.textContent = `搜尋「${trimmed}」中...`;

    const list = await queryCoupons({ query: trimmed });
    elGlobalTitle.textContent = `「${trimmed}」共找到 ${list.length} 筆跨品牌優惠`;

    if (list.length === 0) {
      elGlobalList.innerHTML = `
        <div class="empty-state">
          <strong>找不到相關優惠</strong>
          <span>可以試試搜尋「蛋撻」、「買一送一」、「披薩」、「華堡」或「$100」等關鍵字。</span>
        </div>`;
      return;
    }
    elGlobalList.innerHTML = list.slice(0, 80).map((c) => renderCouponCard(c, { showBrand: true })).join("");
  }

  // --- Refresh / Sync Controls ---
  function setRefreshingUI(busy) {
    state.isRefreshing = busy;
    elBtnRefreshAll.disabled = busy;
    elBtnRefreshAll.classList.toggle("spinning", busy);
    if (state.mode === "static") {
      elRefreshBtnLabel.textContent = busy ? "同步中..." : "檢查更新";
    } else {
      elRefreshBtnLabel.textContent = busy ? "更新中..." : "立即更新";
    }
  }

  async function pollUntilScrapeDone() {
    for (let i = 0; i < 40; i++) {
      await new Promise((r) => setTimeout(r, 1500));
      const st = await api("/api/status");
      if (!st.is_scraping) {
        setRefreshingUI(false);
        await loadRestaurants();
        showToast(`優惠已更新完成！共 ${st.total_coupons} 筆最新優惠`);
        return;
      }
    }
    setRefreshingUI(false);
  }

  async function triggerFullRefresh() {
    if (state.isRefreshing) return;

    if (state.mode === "static") {
      if (!navigator.onLine) {
        showToast("目前離線中，顯示本機快取優惠");
        return;
      }
      setRefreshingUI(true);
      showToast("正在向雲端檢查最新優惠資料...");
      try {
        await loadRestaurants({ forceNetwork: true });
        if (state.activeRestaurantId) {
          await fetchAndRenderModalCoupons();
        }
        if (state.globalQuery) {
          await runGlobalSearch(state.globalQuery);
        }
        showToast(`已是最新雲端資料！共 ${state.meta.total_coupons || 0} 筆優惠`);
      } catch (err) {
        showToast(`無法連線雲端，維持本機快取`);
      } finally {
        setRefreshingUI(false);
      }
      return;
    }

    setRefreshingUI(true);
    showToast("正在從網路同步各大連鎖餐廳最新優惠...");
    try {
      const res = await api("/api/scrape", { method: "POST", body: JSON.stringify({}) });
      await loadRestaurants();
      if (state.activeRestaurantId) {
        await fetchAndRenderModalCoupons();
      }
      if (res.already_running) {
        pollUntilScrapeDone();
        return;
      }
      showToast(`同步完成！已更新 ${res.total_coupons || 0} 筆優惠`);
    } catch (err) {
      showToast(`更新失敗：${err.message}`);
    } finally {
      setRefreshingUI(false);
    }
  }

  async function triggerBrandRefresh() {
    if (state.mode !== "local_api" || !state.activeRestaurantId) return;
    elModalRefreshBtn.classList.add("spinning");
    showToast("正在重新抓取此餐廳最新優惠...");
    try {
      const res = await api("/api/scrape", {
        method: "POST",
        body: JSON.stringify({ restaurant_id: state.activeRestaurantId }),
      });
      await loadRestaurants();
      await fetchAndRenderModalCoupons();
      showToast(`更新完成！目前共 ${res.count ?? state.activeCoupons.length} 筆優惠`);
    } catch (err) {
      showToast(`更新失敗：${err.message}`);
    } finally {
      elModalRefreshBtn.classList.remove("spinning");
    }
  }

  // --- Delegated Coupon Card Interactions (Copy / Favorite / Delete) ---
  async function handleCouponContainerClick(e) {
    const copyBtn = e.target.closest("[data-copy]");
    if (copyBtn) {
      const cid = copyBtn.dataset.couponId;
      const couponObj = cid ? state.renderedCouponsMap.get(String(cid)) : null;
      await copyCodeToClipboard(copyBtn.dataset.copy, copyBtn, couponObj);
      return;
    }

    const favBtn = e.target.closest("[data-fav-id]");
    if (favBtn) {
      const cid = favBtn.dataset.favId;
      try {
        const res = await toggleFavoriteById(cid);
        const item = state.activeCoupons.find((x) => String(x.id) === String(cid));
        if (item) item.is_favorite = res.is_favorite;

        favBtn.classList.toggle("fav-active", res.is_favorite);
        favBtn.textContent = res.is_favorite ? "★ 已收藏" : "☆ 收藏";
        showToast(res.is_favorite ? "已加入我的收藏 ★" : "已從收藏移除");

        await loadRestaurants();
        if (!elFavModal.classList.contains("hidden")) {
          await openFavoritesModal();
        } else if (state.modalFilter === "favorites") {
          renderFilteredModalCoupons();
        }
      } catch (err) {
        showToast(err.message);
      }
      return;
    }

    const delBtn = e.target.closest("[data-delete-id]");
    if (delBtn) {
      const cid = delBtn.dataset.deleteId;
      if (!confirm("確定要刪除這筆自訂優惠碼嗎？")) return;
      try {
        await deleteCustomCouponById(cid);
        state.activeCoupons = state.activeCoupons.filter((x) => String(x.id) !== String(cid));
        showToast("已刪除自訂優惠碼");
        await loadRestaurants();
        if (state.activeRestaurantId) {
          renderFilteredModalCoupons();
        }
        if (!elFavModal.classList.contains("hidden")) {
          await openFavoritesModal();
        }
        if (state.globalQuery) {
          await runGlobalSearch(state.globalQuery);
        }
      } catch (err) {
        showToast(err.message);
      }
    }
  }

  // --- Theme Switcher (4 direct dots) ---
  function applyTheme(themeKey, { announce = false } = {}) {
    const key = THEME_CONFIG[themeKey] ? themeKey : "orange";
    const cfg = THEME_CONFIG[key];
    document.documentElement.setAttribute("data-theme", key);

    const metaTheme = document.querySelector('meta[name="theme-color"]');
    if (metaTheme) {
      metaTheme.setAttribute("content", cfg.metaColor);
    }

    if (elThemeSwitcher) {
      elThemeSwitcher.querySelectorAll(".theme-dot").forEach((dot) => {
        const isActive = dot.dataset.theme === key;
        dot.classList.toggle("active", isActive);
        dot.setAttribute("aria-checked", isActive ? "true" : "false");
      });
    }

    try {
      localStorage.setItem(STORAGE_KEYS.THEME, key);
    } catch {
      // Ignore storage restrictions
    }

    if (announce) {
      if (navigator.vibrate) {
        try {
          navigator.vibrate(12);
        } catch {
          // Ignore
        }
      }
      showToast(`已切換為「${cfg.label}」配色`);
    }
  }

  function initThemeSwitcher() {
    let saved = "orange";
    try {
      const stored = localStorage.getItem(STORAGE_KEYS.THEME);
      if (stored && THEME_CONFIG[stored]) saved = stored;
    } catch {
      // Ignore
    }
    applyTheme(saved, { announce: false });

    if (elThemeSwitcher) {
      elThemeSwitcher.addEventListener("click", (e) => {
        const dot = e.target.closest(".theme-dot");
        if (!dot || !dot.dataset.theme) return;
        applyTheme(dot.dataset.theme, { announce: true });
      });
    }
  }

  // --- PWA Registration & Android Install Prompt ---
  function initPwaFeatures() {
    if ("serviceWorker" in navigator && (location.protocol === "https:" || location.hostname === "localhost" || location.hostname === "127.0.0.1")) {
      window.addEventListener("load", () => {
        navigator.serviceWorker.register("./sw.js").catch(() => {
          // Ignore SW errors in restricted environments
        });
      });
    }

    window.addEventListener("beforeinstallprompt", (e) => {
      e.preventDefault();
      state.deferredInstallPrompt = e;
      if (elBtnInstallApp) {
        elBtnInstallApp.classList.remove("hidden");
      }
    });

    if (elBtnInstallApp) {
      elBtnInstallApp.addEventListener("click", async () => {
        if (!state.deferredInstallPrompt) return;
        state.deferredInstallPrompt.prompt();
        const choice = await state.deferredInstallPrompt.userChoice;
        if (choice && choice.outcome === "accepted") {
          elBtnInstallApp.classList.add("hidden");
        }
        state.deferredInstallPrompt = null;
      });
    }

    window.addEventListener("appinstalled", () => {
      state.deferredInstallPrompt = null;
      if (elBtnInstallApp) elBtnInstallApp.classList.add("hidden");
      showToast("已安裝到主畫面！下次可從桌面直接開啟");
    });

    window.addEventListener("online", () => {
      updateOnlineBadge();
      showToast("已恢復網路連線");
    });

    window.addEventListener("offline", () => {
      updateOnlineBadge();
      showToast("目前為離線模式，仍可查詢已快取的優惠代碼");
    });
  }

  // --- Bind Events ---
  function bindEvents() {
    // Category tabs
    $("categoryTabs").addEventListener("click", (e) => {
      const btn = e.target.closest(".tab-pill");
      if (!btn) return;
      state.activeCategory = btn.dataset.category;
      document.querySelectorAll("#categoryTabs .tab-pill").forEach((t) => {
        t.classList.toggle("active", t === btn);
      });
      renderRestaurantGrid();
    });

    // Click restaurant icon tile -> Open popup modal
    elGrid.addEventListener("click", (e) => {
      const tile = e.target.closest(".brand-tile");
      if (!tile) return;
      openRestaurantModal(tile.dataset.id);
    });

    // Global search
    elGlobalInput.addEventListener("input", () => {
      clearTimeout(globalSearchTimer);
      globalSearchTimer = setTimeout(() => runGlobalSearch(elGlobalInput.value), 180);
    });

    $("btnClearGlobalSearch").addEventListener("click", () => {
      elGlobalInput.value = "";
      runGlobalSearch("");
    });

    // Header buttons
    elBtnRefreshAll.addEventListener("click", triggerFullRefresh);
    $("btnOpenFavorites").addEventListener("click", openFavoritesModal);
    $("btnOpenAdd").addEventListener("click", () => openAddModal());

    // Restaurant modal controls
    $("closeRestaurantModal").addEventListener("click", closeAllModals);
    elModalRefreshBtn.addEventListener("click", triggerBrandRefresh);
    $("modalAddForBrandBtn").addEventListener("click", () => {
      const bid = state.activeRestaurantId;
      elRestModal.classList.add("hidden");
      openAddModal(bid);
    });

    elModalSearch.addEventListener("input", () => {
      state.modalQuery = elModalSearch.value;
      renderFilteredModalCoupons();
    });

    $("modalFilterChips").addEventListener("click", (e) => {
      const chip = e.target.closest(".chip");
      if (!chip) return;
      state.modalFilter = chip.dataset.filter;
      document.querySelectorAll("#modalFilterChips .chip").forEach((c) => {
        c.classList.toggle("active", c === chip);
      });
      renderFilteredModalCoupons();
    });

    // Favorites & Add modals close buttons
    $("closeFavoritesModal").addEventListener("click", closeAllModals);
    $("closeAddModal").addEventListener("click", closeAllModals);
    $("btnCancelAdd").addEventListener("click", closeAllModals);

    // Click backdrop to close
    [elRestModal, elFavModal, elAddModal].forEach((backdrop) => {
      backdrop.addEventListener("click", (e) => {
        if (e.target === backdrop) closeAllModals();
      });
    });

    // Escape key to close modals
    document.addEventListener("keydown", (e) => {
      if (e.key === "Escape") closeAllModals();
    });

    // Coupon actions across all 3 lists
    elModalList.addEventListener("click", handleCouponContainerClick);
    elFavList.addEventListener("click", handleCouponContainerClick);
    elGlobalList.addEventListener("click", handleCouponContainerClick);

    // Submit custom coupon
    elAddForm.addEventListener("submit", async (e) => {
      e.preventDefault();
      const payload = {
        restaurant_id: elFormRestaurant.value,
        code: $("formCode").value.trim(),
        title: $("formTitle").value.trim(),
        price: $("formPrice").value.trim() || null,
        description: $("formDesc").value.trim(),
        valid_until: $("formValid").value.trim(),
        is_favorite: $("formFav").checked,
      };

      if (!payload.restaurant_id || !payload.title) {
        showToast("請填寫餐廳與優惠標題");
        return;
      }

      try {
        await createCustomCouponItem(payload);
        elAddModal.classList.add("hidden");
        document.body.style.overflow = "";
        showToast("已成功新增自訂優惠碼！");
        await loadRestaurants();
        await openRestaurantModal(payload.restaurant_id);
      } catch (err) {
        showToast(`新增失敗：${err.message}`);
      }
    });
  }

  // --- Bootstrap ---
  async function init() {
    initThemeSwitcher();
    initPwaFeatures();
    bindEvents();
    await detectRuntimeMode();
    await loadRestaurants();
  }

  init().catch((err) => {
    elFooterMeta.textContent = `載入失敗：${err.message}`;
    showToast("無法載入優惠資料，請確認網路連線");
  });
})();
