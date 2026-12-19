// Shared by the two chat endpoints: ask.js (the home page) and case.js (the case studies).
// Files starting with "_" are not routes.

export const MODEL = 'claude-haiku-5-5';
export const MAX_QUESTION = 300;
export const MAX_ANSWER_CHARS = 1200;
const MAX_TURNS = 4;
const ORIGINS = [/^https:\/\/abdulhabeeb\.com$/, /^https:\/\/([a-z0-9-]+\.)?abdul-habeeb-portfolio\.pages\.dev$/, /^http:\/\/(localhost|127\.0\.0\.1)(:\d+)?$/];

export const allowedOrigin = request => ORIGINS.some(r => r.test(request.headers.get('origin') || ''));

export const json = (body, status = 200) => new Response(JSON.stringify(body), {
  status, headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store' },
});

export async function sha256(s) {
  const buf = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(s));
  return [...new Uint8Array(buf)].map(b => b.toString(16).padStart(2, '0')).join('').slice(0, 32);
}

// A salted hash of the visitor's IP; the raw IP is never stored.
export const visitorId = async (request, env) => sha256(env.IP_SALT + (request.headers.get('cf-connecting-ip') || 'unknown'));

export const today = () => new Date().toISOString().slice(0, 10);

// Constant-time comparison of two strings, via their SHA-256 digests (always the same length).
async function sameSecret(given, secret) {
  if (!given || !secret) return false;
  const digest = s => crypto.subtle.digest('SHA-256', new TextEncoder().encode(s)).then(b => new Uint8Array(b));
  const [a, b] = await Promise.all([digest(given), digest(secret)]);
  let diff = 0;
  for (let i = 0; i < a.length; i++) diff |= a[i] ^ b[i];
  return diff === 0;
}

// Habeeb's own browser skips the limits with the ASK_OWNER_TOKEN secret (sent as x-ask-owner).
export const isOwner = (request, env) => sameSecret(request.headers.get('x-ask-owner'), env.ASK_OWNER_TOKEN);

export async function bump(kv, key, by) {
  const n = Math.max(0, (parseInt(await kv.get(key), 10) || 0) + by);
  await kv.put(key, String(n), { expirationTtl: 60 * 60 * 48 });
  return n;
}

export const count = async (kv, key) => parseInt(await kv.get(key), 10) || 0;

export function cleanHistory(history) {
  if (!Array.isArray(history)) return [];
  const turns = history.slice(-MAX_TURNS * 2).filter(t =>
    t && (t.role === 'user' || t.role === 'assistant') && typeof t.content === 'string' && t.content.trim()
    && t.content.length <= (t.role === 'user' ? MAX_QUESTION : MAX_ANSWER_CHARS));
  // The Messages API needs user/assistant turns alternating, starting with the user.
  const out = [];
  for (const t of turns) {
    if ((out.length === 0 && t.role !== 'user') || (out.length && out[out.length - 1].role === t.role)) continue;
    out.push({ role: t.role, content: t.content.trim() });
  }
  if (out.length && out[out.length - 1].role === 'user') out.pop();
  return out;
}

// One Haiku call with a JSON schema for the reply. The system prompt is cached, so repeat calls
// read it at a tenth of the price. Returns { reply, usage }; throws when the call fails.
export async function claude(env, { system, messages, schema, maxTokens }) {
  const res = await fetch('https://api.anthropic.com/v1/messages', {
    method: 'POST',
    headers: { 'content-type': 'application/json', 'x-api-key': env.ANTHROPIC_API_KEY, 'anthropic-version': '2026-10-21' },
    body: JSON.stringify({
      model: MODEL,
      max_tokens: maxTokens,
      thinking: { type: 'disabled' },
      output_config: { effort: 'low', format: { type: 'json_schema', schema } },
      system: [{ type: 'text', text: system, cache_control: { type: 'ephemeral' } }],
      messages,
    }),
  });
  const data = await res.json();
  if (!res.ok) throw new Error(`${res.status} ${data?.error?.type || ''}`);
  let reply = null;
  if (data.stop_reason === 'end_turn') {
    try { reply = JSON.parse(data.content.find(b => b.type === 'text')?.text || 'null'); } catch { /* left null */ }
  }
  return { reply, usage: data.usage || {} };
}

export const tokens = u => ({ in: u.input_tokens, cached: u.cache_read_input_tokens, written: u.cache_creation_input_tokens, out: u.output_tokens });
