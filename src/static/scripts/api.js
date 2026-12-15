// api.js — thin fetch wrapper.
// Reads the API base URL from <meta name="api-base" content="...">.
// If the tag is absent or empty, apiConfigured() returns false and callers
// fall back to a client-side demo behaviour (Draft 0 mode).

function getBase() {
  const meta = document.querySelector('meta[name="api-base"]');
  return (meta?.content || '').trim();
}

export function apiConfigured() {
  return getBase().length > 0;
}

export async function apiPost(path, body) {
  const base = getBase();
  if (!base) return { ok: false, offline: true };

  try {
    const res = await fetch(base.replace(/\/$/, '') + path, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(body),
    });

    if (!res.ok) {
      let detail = '';
      try { detail = await res.text(); } catch (_) {}
      return { ok: false, status: res.status, error: detail };
    }

    return { ok: true, data: await res.json() };
  } catch (err) {
    return { ok: false, network: true, error: err.message };
  }
}
