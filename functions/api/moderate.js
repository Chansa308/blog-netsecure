// /api/moderate  (reserve a l'administrateur, protege par un jeton secret)
//   En-tete requis :  Authorization: Bearer <MOD_TOKEN>
//   GET                      -> liste les commentaires en attente
//   POST {id, action}        -> action = "approve" | "reject"
import { json } from "./_utils.js";

function authorized(request, env) {
  const h = request.headers.get("authorization") || "";
  const token = h.replace(/^Bearer\s+/i, "");
  return env.MOD_TOKEN && token && token === env.MOD_TOKEN;
}

export async function onRequestGet({ request, env }) {
  if (!authorized(request, env)) return json({ error: "non autorise" }, 401);
  if (!env.DB) return json({ pending: [] });
  const { results } = await env.DB.prepare(
    `SELECT id, slug, name, body, created_at FROM comments
     WHERE approved = 0 ORDER BY created_at ASC LIMIT 500`
  ).all();
  return json({ pending: results || [] });
}

export async function onRequestPost({ request, env }) {
  if (!authorized(request, env)) return json({ error: "non autorise" }, 401);
  if (!env.DB) return json({ error: "indisponible" }, 503);

  let data;
  try { data = await request.json(); } catch { return json({ error: "json" }, 400); }
  const id = parseInt(data.id, 10);
  if (!id) return json({ error: "id" }, 400);

  if (data.action === "approve") {
    await env.DB.prepare(`UPDATE comments SET approved = 1 WHERE id = ?1`).bind(id).run();
    return json({ ok: true });
  }
  if (data.action === "reject") {
    await env.DB.prepare(`DELETE FROM comments WHERE id = ?1`).bind(id).run();
    return json({ ok: true });
  }
  return json({ error: "action" }, 400);
}
