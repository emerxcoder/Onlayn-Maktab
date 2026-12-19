/* Online Maktab — Mustaqil Administrator API va sessiya yordamchisi (om_admin_session HttpOnly cookie) */

const OMAdmin = (() => {
  async function api(path, options = {}) {
    const headers = Object.assign({ "Accept": "application/json" }, options.headers || {});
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

  async function requireAdmin() {
    try {
      const res = await api("/api/admin/me");
      if (!res || !res.user || res.user.role !== "admin") {
        window.location.replace("/admin/login");
        return null;
      }
      return res;
    } catch (_) {
      window.location.replace("/admin/login");
      return null;
    }
  }

  async function logout() {
    try {
      await api("/api/admin/logout", { method: "POST" });
    } catch (_) {
      // ignore
    }
    window.location.href = "/admin/login";
  }

  function escapeHtml(str) {
    return String(str ?? "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;")
      .replace(/'/g, "&#39;");
  }

  return {
    api,
    requireAdmin,
    logout,
    escapeHtml,
  };
})();
