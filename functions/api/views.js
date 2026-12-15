// /api/views?slug=...  -> incremente et renvoie le nombre de vues
import { json, validSlug } from "./_utils.js";

export async function onRequestGet({ request, env }) {
  const slug = new URL(request.url).searchParams.get("slug");
  if (!validSlug(slug)) return json({ error: "slug invalide" }, 400);
  if (!env.DB) return json({ count: null });

  try {
    const row = await env.DB.prepare(
      `INSERT INTO views (slug, count) VALUES (?1, 1)
       ON CONFLICT(slug) DO UPDATE SET count = count + 1
       RETURNING count`
    ).bind(slug).first();
    return json({ slug, count: row ? row.count : 1 });
  } catch (e) {
    return json({ error: "db", detail: String(e) }, 500);
  }
}
