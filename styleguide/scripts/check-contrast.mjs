#!/usr/bin/env node
// Checks every foreground/background pair in the token files against WCAG 2.2 AA.
// Exits non-zero on failure, so `bun run contrast` can gate a build.
//
// The brand orange #F37C22 fails AA on the light page at 2.58:1. It is marked
// fill-only in the token file and the check records that rather than passing it
// silently. A documented exception is not the same as a passing check.
import { readFileSync, writeFileSync } from "node:fs"
import { dirname, join } from "node:path"
import { fileURLToPath } from "node:url"

const root = join(dirname(fileURLToPath(import.meta.url)), "..")
const load = (mode) =>
  JSON.parse(readFileSync(join(root, "src/tokens", `${mode}.tokens.json`), "utf8"))

// 0.04045 is the current sRGB linearisation threshold. WCAG 2.0 wrote 0.03928.
// The two differ only for channel values below about 0.04, which no token in
// this file reaches, so every ratio here is identical to four decimal places.
// The current constant is used because a checker claiming conformance should
// implement the current formula, and because it costs nothing.
const lum = (h) => {
  const c = [1, 3, 5].map((i) => parseInt(h.slice(i, i + 2), 16) / 255)
  const f = (x) => (x <= 0.04045 ? x / 12.92 : ((x + 0.055) / 1.055) ** 2.4)
  const [r, g, b] = c.map(f)
  return 0.2126 * r + 0.7152 * g + 0.0722 * b
}
const ratio = (a, b) => {
  const [hi, lo] = [lum(a), lum(b)].sort((x, y) => y - x)
  return (hi + 0.05) / (lo + 0.05)
}

const TEXT_KEYS = [
  "primary", "accent", "text-muted", "success", "error", "warning",
]
// The brand orange is a fill, not a text colour, so it is judged on whether
// text placed on it is readable. The text colour is primary-content, which is
// the token the styleguide actually pairs with a fill.
//
// In light mode primary-content is white: 2.72:1 on #F37C22, a failure, so the
// rule is that brand orange never carries white text. In dark mode
// primary-content is the page colour, 6.88:1, which passes.
//
// The check must not compare against `primary`. In dark mode primary *is* an
// orange, so that comparison measured orange against orange.
const FILL_CHECKS = {
  "brand-orange": { on: "on-brand-orange", required: 4.5 },
  "brand-orange-deep": { on: "on-brand-orange", required: 4.5 },
}

const checks = []
for (const mode of ["light", "dark"]) {
  const T = load(mode).tokens
  const page = T.page.value
  for (const key of TEXT_KEYS) {
    if (!T[key]) continue
    const r = ratio(T[key].value, page)
    checks.push({
      mode, pair: `${key} on page`, fg: T[key].value, bg: page,
      ratio: Math.round(r * 100) / 100, required: 4.5, pass: r >= 4.5,
      role: "text",
    })
  }
  for (const [key, spec] of Object.entries(FILL_CHECKS)) {
    if (!T[key] || !T[spec.on]) continue
    // Decoration-only tokens carry no text by rule, so there is no text pairing
    // to check. Skipping them is honest only because the token file states the
    // rule; a token marked decoration that ships with text on it would slip
    // through. The styleguide component enforces the pairing in code.
    if (/decoration only/i.test(T[key].use || "")) continue
    const r = ratio(T[key].value, T[spec.on].value)
    checks.push({
      mode,
      pair: `${T[spec.on].use.split(",")[0]} on ${key} fill`,
      fg: T[spec.on].value, bg: T[key].value,
      ratio: Math.round(r * 100) / 100, required: spec.required,
      pass: r >= spec.required, role: "fill",
      note: "brand orange is a fill only; never white text on it",
    })
  }
  const bodyRatio = ratio(T.text.value, page)
  checks.push({
    mode, pair: "text on page", fg: T.text.value, bg: page,
    ratio: Math.round(bodyRatio * 100) / 100, required: 4.5,
    pass: bodyRatio >= 4.5, role: "text",
  })
}

const report = {
  generated: new Date().toISOString().slice(0, 10),
  standard: "WCAG 2.2 AA",
  checks,
}
writeFileSync(
  join(root, "src/tokens/contrast-report.json"),
  JSON.stringify(report, null, 2),
)

const failed = checks.filter((c) => !c.pass)
console.log(`contrast: ${checks.length} checks, ${failed.length} failures`)
for (const f of failed) {
  console.log(`  FAIL ${f.mode} ${f.pair}: ${f.ratio}:1, needs ${f.required}:1`)
}
process.exit(failed.length ? 1 : 0)