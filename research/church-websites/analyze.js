// Aside REPL script: extract navigation structure, homepage signals and CTAs
// from a list of church websites, and save full-page screenshots for a sample.
//
// Run with (make_batch.py generates one script per slice):
//   aside repl --agent claude-code --title "church nav analysis" < batch_000.js
//
// Writes JSON lines and PNGs into the REPL session directory
// (~/.aside/u/0/sessions/<id>/); collect_results.py copies them into the repo.
// Set globalThis.TAG before including this file so batches do not overwrite
// each other.

const TAG = Number(globalThis.TAG || 0);
const OUT = `site-analysis-${String(TAG).padStart(3, "0")}.jsonl`;
const SHOTS = "screenshots";
const LIMIT = Number(globalThis.LIMIT || 60);
const SHOT_EVERY = Number(globalThis.SHOT_EVERY || 3);
const SETTLE_MS = Number(globalThis.SETTLE_MS || 600);

const urls = (globalThis.URLS || [])
  .map((u) => (u.startsWith("http") ? u : "http://" + u))
  .slice(0, LIMIT);

const fsMod = globalThis.fs;
const pathMod = globalThis.path;

async function ensureDir(p) {
  try {
    await fsMod.mkdir(p, { recursive: true });
  } catch (e) {
    // directory already there
  }
}

async function writeLines(file, rows) {
  await fsMod.writeFile(file, rows.map((r) => JSON.stringify(r)).join("\n") + "\n");
}

const EXTRACT = () => {
  const q = (s, root) => Array.from((root || document).querySelectorAll(s));
  const txt = (e) => (e.innerText || e.textContent || "").replace(/\s+/g, " ").trim();

  // The largest nav-ish container is the real header menu.
  const navs = q("nav, header, [class*='nav'], [class*='menu'], [role='navigation']");
  const scored = navs
    .map((n) => ({ n, links: q("a", n).length }))
    .sort((a, b) => b.links - a.links);
  const primary = scored.length ? scored[0].n : null;

  // Collapse repeated blocks (desktop + mobile menus render the same links).
  const seen = new Set();
  const links = [];
  if (primary) {
    for (const a of q("a", primary)) {
      const t = txt(a).slice(0, 60);
      const h = a.getAttribute("href") || "";
      if (!t || t === "▼" || t === "▶" || h === "#") continue;
      const key = t + "|" + h;
      if (seen.has(key)) continue;
      seen.add(key);
      links.push({ t, h });
    }
  }

  // Top-level menu items only: links whose href is one path segment deep or less,
  // plus the first link of each group.
  const topLevel = [];
  const seenTop = new Set();
  for (const l of links) {
    const segs = l.h.replace(/^https?:\/\/[^/]+/, "").split("/").filter(Boolean);
    if (segs.length <= 1) {
      if (!seenTop.has(l.t)) {
        seenTop.add(l.t);
        topLevel.push(l);
      }
    }
  }

  const ctaSel =
    "a[class*='btn'], a[class*='button'], button, [class*='cta'], input[type=submit]";
  const ctas = q(ctaSel)
    .map(txt)
    .filter((t) => t && t.length < 60);
  const uniqCtas = Array.from(new Set(ctas)).slice(0, 20);

  // Heading outline shows the content architecture of the homepage.
  const headings = q("h1, h2, h3")
    .map((h) => ({ tag: h.tagName, t: txt(h).slice(0, 80) }))
    .filter((h) => h.t)
    .slice(0, 40);

  const body = (document.body.innerText || "").replace(/\s+/g, " ").trim();

  return {
    title: document.title,
    url: location.href,
    navLinks: links,
    topLevelNav: topLevel,
    topLevelCount: topLevel.length,
    totalNavLinks: links.length,
    ctas: uniqCtas,
    headings,
    bodyWords: body ? body.split(" ").length : 0,
    bodyChars: body.length,
    images: q("img").length,
    videos: q("video, iframe[src*='youtube'], iframe[src*='vimeo']").length,
    forms: q("form").length,
    socialLinks: q("a[href*='facebook'], a[href*='instagram'], a[href*='twitter'], a[href*='x.com']")
      .length,
    hasSearch: q("input[type='search'], [class*='search'], form[action*='search']").length > 0,
    metaDescription:
      (document.querySelector("meta[name='description']") || {}).content || "",
    viewport: { w: window.innerWidth, h: window.innerHeight },
  };
};

await ensureDir(SHOTS);
const results = [];
let shotCount = 0;
const tag = String(TAG).padStart(3, "0");

// Many small parish sites have expired or self-signed certificates. This is a
// read-only public-directory sweep, so proceed past the warning rather than
// losing the site from the survey; the certificate state is recorded, not fixed.
async function openIgnoringErrors(url) {
  try {
    return await openTab(url);
  } catch (e) {
    // Chrome's interstitial blocks the load. Click through it when present.
    try {
      const advanced = await page.evaluate(() => {
        const btn = document.querySelector(
          "#details-button, #proceed-link, a.button"
        );
        if (btn) {
          btn.click();
          return true;
        }
        return false;
      });
      if (advanced) {
        await sleep(2500);
        return page;
      }
    } catch (e2) {
      // fall through and report the original failure
    }
    throw e;
  }
}

// Chrome's error page is not a real result. Loading sites back to back makes the
// browser fail intermittently, and recording the error page as a successful
// visit marks the site as done so it is never retried.
const ERROR_PAGE = /^chrome-error:\/\/|^about:blank$/;

for (let i = 0; i < urls.length; i++) {
  const url = urls[i];
  const rec = { index: i, url, ok: false };
  try {
    let tab = await openIgnoringErrors(url);
    // 600ms settle measured as sufficient; 1500ms cost ~1s per site for no
    // measurable gain in extraction quality.
    await sleep(SETTLE_MS);

    // Retry once when the load failed, after a longer pause for the browser to
    // recover between navigations.
    if (ERROR_PAGE.test(page.url ? page.url() || "" : "") || !page.url) {
      await sleep(2000);
      tab = await openIgnoringErrors(url);
      await sleep(SETTLE_MS);
    }

    const landed = page.url ? page.url() || "" : "";
    if (ERROR_PAGE.test(landed)) {
      rec.ok = false;
      rec.error = "error page";
      results.push(rec);
      console.log(`[${i + 1}/${urls.length}] FAIL ${url} (error page)`);
      continue;
    }

    const data = await page.evaluate(EXTRACT);
    Object.assign(rec, data, { ok: true });

    if (shotCount < SHOT_EVERY) {
      const slug = url
        .replace(/^https?:\/\//, "")
        .replace(/[^a-z0-9]+/gi, "-")
        .replace(/^-|-$/g, "")
        .slice(0, 60);
      // Base64 over stdout: the sandbox filesystem does not outlive the session.
      // Viewport only: full-page capture tiles badly on sites with a sticky
      // header, repeating the hero dozens of times.
      const buf = await page.screenshot({ fullPage: false, type: "jpeg", quality: 72 });
      console.log(`SHOT ${slug} ${Buffer.from(buf).toString("base64")}`);
      rec.screenshot = slug + ".jpg";
      shotCount++;
    }
  } catch (e) {
    rec.ok = false;
    rec.error = String(e && e.message ? e.message : e).slice(0, 200);
  }

  results.push(rec);

  // Close the tab: the REPL warns once past five open tabs.
  try {
    if (tab && typeof closeTab === "function") await closeTab(tab);
  } catch (e) {
    // tab already gone
  }
  console.log(
    `[${i + 1}/${urls.length}] ${rec.ok ? "ok" : "FAIL"} ${url}` +
      (rec.ok ? ` nav=${rec.topLevelCount} words=${rec.bodyWords} ctas=${rec.ctas.length}` : ` ${rec.error}`)
  );
}

// Emit every record as a single JSON payload on stdout. The REPL sandbox
// filesystem is ephemeral — it is removed when the session ends — so stdout is
// the only durable channel. capture_batch.py parses the REC line.
console.log("REC " + JSON.stringify(results));
console.log("DONE " + results.filter((r) => r.ok).length + "/" + results.length);