/* Online Maktab — Umumiy API, autentifikatsiya, navigatsiya va UI yordamchi funksiyalari */

const OM = (() => {
  const TOKEN_KEY = "om_token";

  function getToken() {
    return localStorage.getItem(TOKEN_KEY) || "";
  }

  function setToken(token) {
    if (token) {
      localStorage.setItem(TOKEN_KEY, token);
    } else {
      localStorage.removeItem(TOKEN_KEY);
    }
  }

  async function api(path, options = {}) {
    const headers = Object.assign({ "Accept": "application/json" }, options.headers || {});
    const token = getToken();
    if (token) {
      headers["Authorization"] = `Bearer ${token}`;
    }
    if (options.body && !(options.body instanceof FormData)) {
      headers["Content-Type"] = "application/json";
    }

    const resp = await fetch(path, {
      method: options.method || "GET",
      headers,
      credentials: "same-origin",
      body: options.body
        ? (typeof options.body === "string" ? options.body : JSON.stringify(options.body))
        : undefined,
    });

    let data = null;
    const contentType = resp.headers.get("content-type") || "";
    if (contentType.includes("application/json")) {
      data = await resp.json();
    }

    if (!resp.ok) {
      const msg = (data && data.detail) ? data.detail : `So‘rovda xatolik yuz berdi (${resp.status}).`;
      const err = new Error(msg);
      err.status = resp.status;
      err.payload = data;
      throw err;
    }
    return data;
  }

  async function requireAuth({ requireOnboarded = true } = {}) {
    try {
      const res = await api("/api/auth/me");
      const user = res.user;
      if (requireOnboarded && !user.is_onboarded) {
        window.location.replace("/onboarding");
        return null;
      }
      return res;
    } catch (err) {
      setToken("");
      window.location.replace("/login");
      return null;
    }
  }

  async function logout(redirectTo = "/login") {
    try {
      await api("/api/auth/logout", { method: "POST" });
    } catch (_) {
      // ignore
    }
    setToken("");
    const target = typeof redirectTo === "string" && redirectTo ? redirectTo : "/login";
    window.location.href = target;
  }

  function escapeHtml(str) {
    return String(str ?? "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;")
      .replace(/'/g, "&#39;");
  }

  function iconSvg(name) {
    const icons = {
      "book-open": '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M2 4h6a4 4 0 0 1 4 4v12a3 3 0 0 0-3-3H2z"/><path d="M22 4h-6a4 4 0 0 0-4 4v12a3 3 0 0 1 3-3h7z"/></svg>',
      "calculator": '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="4" y="2" width="16" height="20" rx="2"/><line x1="8" y1="6" x2="16" y2="6"/><line x1="8" y1="11" x2="10" y2="11"/><line x1="14" y1="11" x2="16" y2="11"/><line x1="8" y1="15" x2="10" y2="15"/><line x1="14" y1="15" x2="16" y2="15"/></svg>',
      "pen-tool": '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 19l7-7 3 3-7 7-3-3z"/><path d="M18 13l-1.5-7.5L2 2l3.5 14.5L13 18l5-5z"/><path d="M2 2l7.5 7.5"/></svg>',
      "heart": '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M20.8 4.6a5.5 5.5 0 0 0-7.8 0L12 5.6l-1-1a5.5 5.5 0 0 0-7.8 7.8l1 1L12 21l7.8-7.6 1-1a5.5 5.5 0 0 0 0-7.8z"/></svg>',
      "leaf": '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M11 20A7 7 0 0 1 4 13C4 6 11 3 20 3c0 9-3 17-9 17z"/><path d="M4 20l7-7"/></svg>',
      "cpu": '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="4" y="4" width="16" height="16" rx="2"/><rect x="9" y="9" width="6" height="6"/><line x1="9" y1="1" x2="9" y2="4"/><line x1="15" y1="1" x2="15" y2="4"/><line x1="9" y1="20" x2="9" y2="23"/><line x1="15" y1="20" x2="15" y2="23"/></svg>',
      "lock": '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="11" width="18" height="11" rx="2"/><path d="M7 11V7a5 5 0 0 1 10 0v4"/></svg>',
      "globe": '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"/><line x1="2" y1="12" x2="22" y2="12"/><path d="M12 2a15 15 0 0 1 0 20 15 15 0 0 1 0-20z"/></svg>',
    };
    return icons[name] || icons["book-open"];
  }

  function renderNavbar(activeKey, user) {
    const navEl = document.getElementById("app-navbar");
    if (!navEl) return;

    const fullName = user && user.profile ? escapeHtml(user.profile.full_name) : (user ? escapeHtml(user.username) : "");
    const gradeLabel = user && user.profile ? `${user.profile.grade_number}-sinf` : "";

    navEl.innerHTML = `
      <header class="topbar">
        <div class="container topbar-inner">
          <a href="/dashboard" class="brand">
            <span class="brand-mark">OM</span>
            <span>Online Maktab</span>
          </a>
          <nav class="nav-links">
            <a href="/dashboard" class="nav-link ${activeKey === "dashboard" ? "active" : ""}">Kabinet</a>
            <a href="/results" class="nav-link ${activeKey === "results" ? "active" : ""}">Natijalarim</a>
            <a href="/profile" class="nav-link ${activeKey === "profile" ? "active" : ""}">
              Profil ${gradeLabel ? `(${escapeHtml(gradeLabel)})` : ""}
            </a>
            <button type="button" class="btn btn-outline btn-sm" id="logout-btn" title="${fullName}">
              Chiqish
            </button>
          </nav>
        </div>
      </header>
    `;

    const btn = document.getElementById("logout-btn");
    if (btn) {
      btn.addEventListener("click", () => logout("/login"));
    }
  }

  function renderCircleProgress(percent, darkBg = true) {
    const p = Math.max(0, Math.min(100, Number(percent) || 0));
    const r = 46;
    const c = 2 * Math.PI * r;
    const offset = c - (p / 100) * c;
    return `
      <div class="circle-progress">
        <svg viewBox="0 0 112 112">
          <circle class="${darkBg ? "circle-bg" : "circle-bg-light"}" cx="56" cy="56" r="${r}"></circle>
          <circle class="circle-fg" cx="56" cy="56" r="${r}"
            stroke-dasharray="${c.toFixed(2)}"
            stroke-dashoffset="${offset.toFixed(2)}"></circle>
        </svg>
        <div class="circle-label">
          <span>${p}%</span>
          <span class="circle-sub">o‘zlashtirish</span>
        </div>
      </div>
    `;
  }

  function formatDuration(seconds) {
    const s = Math.max(0, Math.floor(Number(seconds) || 0));
    const mins = Math.floor(s / 60);
    const secs = s % 60;
    return `${String(mins).padStart(2, "0")}:${String(secs).padStart(2, "0")}`;
  }

  function showComingSoonModal(gradeNum, subjectName, description) {
    let modal = document.getElementById("om-coming-soon-modal");
    if (!modal) {
      modal = document.createElement("div");
      modal.id = "om-coming-soon-modal";
      modal.className = "modal-backdrop";
      document.body.appendChild(modal);
    }
    modal.innerHTML = `
      <div class="modal-box" style="max-width:460px; text-align:center;">
        <div style="width:56px;height:56px;border-radius:16px;background:#f1f5f9;color:#475569;display:inline-flex;align-items:center;justify-content:center;margin-bottom:12px;">
          ${iconSvg("lock")}
        </div>
        <div style="margin-bottom:8px;"><span class="badge badge-neutral">Tez orada</span></div>
        <h3 style="margin:6px 0 8px;">${escapeHtml(gradeNum + "-sinf")} — «${escapeHtml(subjectName)}»</h3>
        <p style="color:var(--text-secondary);font-size:0.95rem;margin:0 0 12px;">
          Ushbu fan darsliklari, mavzulashtirilgan mashg‘ulotlar va nazorat testlari hozirda metodistlar tomonidan tayyorlanmoqda va tez orada platformaga qo‘shiladi.
        </p>
        ${description ? `<p style="color:var(--text-muted);font-size:0.86rem;margin:0 0 18px;">${escapeHtml(description)}</p>` : ""}
        <button type="button" class="btn btn-primary btn-block" id="close-cs-modal-btn">Tushunarli</button>
      </div>
    `;
    modal.classList.add("open");
    modal.onclick = (e) => {
      if (e.target === modal || e.target.id === "close-cs-modal-btn") {
        modal.classList.remove("open");
      }
    };
  }

  return {
    api,
    getToken,
    setToken,
    requireAuth,
    logout,
    escapeHtml,
    iconSvg,
    renderNavbar,
    renderCircleProgress,
    formatDuration,
    showComingSoonModal,
  };
})();
