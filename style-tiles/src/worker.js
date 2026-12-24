// Receives the "Record your choice" form and stores it in D1.
// There is deliberately no way to read answers over the web: see results.sh.
import { TILES, PARTS } from "./options.js"

const MAX_BODY = 20_000
const UUID = /^[0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$/

const reply = (message, status) =>
  new Response(message, {
    status,
    headers: { "content-type": "text/plain; charset=utf-8", "cache-control": "no-store", "x-robots-tag": "noindex, nofollow" },
  })

export default {
  async fetch(request, env) {
    const url = new URL(request.url)
    if (url.pathname !== "/api/choice") return reply("Page not found.", 404)
    if (request.method !== "POST") return reply("Not allowed.", 405)
    if (request.headers.get("origin") !== url.origin) return reply("Not allowed.", 403)
    if (!(Number(request.headers.get("content-length")) <= MAX_BODY)) return reply("That answer is too long.", 413)

    const { success } = await env.LIMIT.limit({ key: request.headers.get("cf-connecting-ip") ?? "none" })
    if (!success) return reply("Too many answers at once. Wait a minute and try again.", 429)

    let form
    try {
      form = await request.formData()
    } catch {
      return reply("That answer could not be read.", 400)
    }

    // Control characters are dropped so an answer cannot alter the results screen.
    const text = (key, max) => String(form.get(key) ?? "").replace(/[\p{Cc}\p{Cf}]+/gu, " ").trim().slice(0, max)
    const scale = (key) => (/^[1-5]$/.test(form.get(key) ?? "") ? Number(form.get(key)) : null)

    // A box people cannot see. Only bots fill it in.
    if (text("leave_blank", 10)) return reply("Your choice has been sent. Thank you.", 200)

    const base = text("base", 40)
    if (!TILES.includes(base)) return reply("Choose a tile first.", 400)
    const borrow = text("borrow", 60)
    const [part, from] = borrow.split(", from ")
    if (borrow && !(PARTS.includes(part) && TILES.includes(from) && from !== base)) return reply("Choose a part from a different tile.", 400)
    const id = UUID.test(form.get("id") ?? "") ? form.get("id") : crypto.randomUUID()

    try {
      // Same id means the same person changed their answer, so keep only the latest.
      await env.DB.prepare(
        "INSERT OR REPLACE INTO choices (id, sent_at, name, base, borrow, modern, lively, informal, decorative, works, avoid) VALUES (?,?,?,?,?,?,?,?,?,?,?)",
      )
        .bind(id, new Date().toISOString(), text("name", 100), base, borrow, scale("s0"), scale("s1"), scale("s2"), scale("s3"), text("works", 2000), text("avoid", 2000))
        .run()
    } catch (error) {
      console.error("could not store a choice:", error.message)
      return reply("Your choice was not sent. Try again in a minute.", 500)
    }
    return reply("Your choice has been sent. Thank you.", 200)
  },
}
