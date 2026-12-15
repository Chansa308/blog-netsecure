// /api/comments
//   GET  ?slug=...   -> liste des commentaires approuves
//   POST {slug,name,body,website} -> depose un commentaire (en attente de validation)
import { json, validSlug, clean } from "./_utils.js";

export async function onRequestGet({ request, env }) {
  const slug = new URL(request.url).searchParams.get("slug");
  if (!validSlug(slug)) return json({ error: "slug invalide" }, 400);
  if (!env.DB) return json({ comments: [] });

  const { results } = await env.DB.prepare(
    `SELECT name, body, created_at FROM comments
     WHERE slug = ?1 AND approved = 1
     ORDER BY created_at ASC LIMIT 500`
  ).bind(slug).all();
  return json({ slug, comments: results || [] });
}

export async function onRequestPost({ request, env }) {
  if (!env.DB) return json({ error: "indisponible" }, 503);

  let data;
  try { data = await request.json(); } catch { return json({ error: "json" }, 400); }

  // piege anti-robot : si ce champ cache est rempli, on ignore silencieusement
  if (data.website) return json({ ok: true, pending: true });

  const slug = data.slug;
  const name = clean(data.name, 60);
  const body = clean(data.body, 2000);
  if (!validSlug(slug)) return json({ error: "slug invalide" }, 400);
  if (name.length < 2) return json({ error: "Nom trop court" }, 400);
  if (body.length < 2) return json({ error: "Message trop court" }, 400);

  await env.DB.prepare(
    `INSERT INTO comments (slug, name, body, approved) VALUES (?1, ?2, ?3, 0)`
  ).bind(slug, name, body).run();

  return json({ ok: true, pending: true });
}
