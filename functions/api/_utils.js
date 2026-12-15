// Utilitaires partages par les fonctions de l'API (fichier non routable : prefixe _)

export const json = (data, status = 200) =>
  new Response(JSON.stringify(data), {
    status,
    headers: {
      "content-type": "application/json; charset=utf-8",
      "cache-control": "no-store",
    },
  });

// Slug valide : lettres minuscules, chiffres et tirets, 1 a 80 caracteres
export const validSlug = (s) =>
  typeof s === "string" && /^[a-z0-9-]{1,80}$/.test(s);

// Nettoie une chaine utilisateur (supprime les balises, limite la longueur)
export const clean = (s, max) =>
  (typeof s === "string" ? s : "")
    .replace(/[\u0000-\u001F\u007F]/g, " ")
    .replace(/</g, "‹")
    .replace(/>/g, "›")
    .trim()
    .slice(0, max);
