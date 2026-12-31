const SITE = "https://www.chansangonga.com";
const vSlug = (s) => typeof s === "string" && /^[a-z0-9-]{1,80}$/.test(s);
const clean = (s, m) => (typeof s === "string" ? s : "").replace(/[\u0000-\u001F\u007F]/g, " ").replace(/</g, "‹").replace(/>/g, "›").trim().slice(0, m);
const J = (d, st = 200) => new Response(JSON.stringify(d), { status: st, headers: { "content-type": "application/json; charset=utf-8", "cache-control": "no-store", "access-control-allow-origin": SITE, "access-control-allow-methods": "GET,POST,OPTIONS", "access-control-allow-headers": "content-type,authorization" } });

export default {
  async fetch(req, env) {
    const url = new URL(req.url);
    const p = url.pathname.replace(/\/+$/, "");
    if (req.method === "OPTIONS") return J({});
    try {
      if (p === "/api/stats" && req.method === "GET") {
        const { results } = await env.DB.prepare("SELECT slug,count FROM views").all();
        const views = {};
        for (const r of (results || [])) views[r.slug] = r.count;
        return J({ views });
      }
      if (p === "/api/views" && req.method === "GET") {
        const slug = url.searchParams.get("slug");
        if (!vSlug(slug)) return J({ error: "slug" }, 400);
        const row = await env.DB.prepare("INSERT INTO views (slug,count) VALUES (?1,1) ON CONFLICT(slug) DO UPDATE SET count=count+1 RETURNING count").bind(slug).first();
        return J({ slug, count: row ? row.count : 1 });
      }
      if (p === "/api/comments" && req.method === "GET") {
        const slug = url.searchParams.get("slug");
        if (!vSlug(slug)) return J({ error: "slug" }, 400);
        const { results } = await env.DB.prepare("SELECT name,body,created_at,reply,reply_at FROM comments WHERE slug=?1 AND approved=1 ORDER BY created_at ASC LIMIT 500").bind(slug).all();
        return J({ slug, comments: results || [] });
      }
      if (p === "/api/comments" && req.method === "POST") {
        const d = await req.json().catch(() => ({}));
        if (d.website) return J({ ok: true, pending: true });
        const slug = d.slug, name = clean(d.name, 60), body = clean(d.body, 2000);
        if (!vSlug(slug)) return J({ error: "slug" }, 400);
        if (name.length < 2) return J({ error: "Nom trop court" }, 400);
        if (body.length < 2) return J({ error: "Message trop court" }, 400);
        await env.DB.prepare("INSERT INTO comments (slug,name,body,approved) VALUES (?1,?2,?3,0)").bind(slug, name, body).run();
        return J({ ok: true, pending: true });
      }
      const auth = (req.headers.get("authorization") || "").replace(/^Bearer\s+/i, "");
      const ok = env.MOD_TOKEN && auth === env.MOD_TOKEN;
      if (p === "/api/admin/comments" && req.method === "GET") {
        if (!ok) return J({ error: "non autorise" }, 401);
        const { results } = await env.DB.prepare("SELECT id,slug,name,body,created_at,approved,reply,reply_at FROM comments ORDER BY created_at DESC LIMIT 2000").all();
        return J({ comments: results || [] });
      }
      if (p === "/api/moderate" && req.method === "GET") {
        if (!ok) return J({ error: "non autorise" }, 401);
        const { results } = await env.DB.prepare("SELECT id,slug,name,body,created_at FROM comments WHERE approved=0 ORDER BY created_at ASC LIMIT 500").all();
        return J({ pending: results || [] });
      }
      if (p === "/api/moderate" && req.method === "POST") {
        if (!ok) return J({ error: "non autorise" }, 401);
        const d = await req.json().catch(() => ({}));
        const id = parseInt(d.id, 10);
        if (!id) return J({ error: "id" }, 400);
        if (d.action === "approve") { await env.DB.prepare("UPDATE comments SET approved=1 WHERE id=?1").bind(id).run(); return J({ ok: true }); }
        if (d.action === "reject") { await env.DB.prepare("DELETE FROM comments WHERE id=?1").bind(id).run(); return J({ ok: true }); }
        if (d.action === "unpublish") { await env.DB.prepare("UPDATE comments SET approved=0 WHERE id=?1").bind(id).run(); return J({ ok: true }); }
        if (d.action === "reply") {
          const reply = clean(d.reply, 2000);
          if (reply.length) await env.DB.prepare("UPDATE comments SET reply=?2, reply_at=datetime('now') WHERE id=?1").bind(id, reply).run();
          else await env.DB.prepare("UPDATE comments SET reply=NULL, reply_at=NULL WHERE id=?1").bind(id).run();
          return J({ ok: true });
        }
        if (d.action === "edit") {
          const name = clean(d.name, 60), body = clean(d.body, 2000);
          if (name.length < 2) return J({ error: "Nom trop court" }, 400);
          if (body.length < 2) return J({ error: "Message trop court" }, 400);
          await env.DB.prepare("UPDATE comments SET name=?2, body=?3 WHERE id=?1").bind(id, name, body).run();
          return J({ ok: true });
        }
        return J({ error: "action" }, 400);
      }
      return J({ error: "not found" }, 404);
    } catch (e) {
      return J({ error: "server", detail: String(e) }, 500);
    }
  }
};
