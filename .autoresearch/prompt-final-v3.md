You are reviewing the FINAL state of St Thomas' Trowbridge church website wireframes and styleguide. The deployed URLs are not accessible from your network, so I am providing the source content directly.

OPTION 2 (Newcomer first) — homepage HTML excerpt:
<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Newcomer first | St Thomas' Trowbridge wireframe (low fidelity)</title>
<meta name="robots" content="noindex, nofollow, noarchive, nosnippet">
<meta name="googlebot" content="noindex, nofollow">
<meta name="robots" content="noindex, nofollow">
<meta http-equiv="x-robots-tag" content="noindex, nofollow">
<style>
@font-face {
  font-family: "Balsamiq Sans";
  src: url("/fonts/BalsamiqSans-Regular.ttf") format("truetype");
  font-weight: 400;
  font-display: swap;
}
@font-face {
  font-family: "Balsamiq Sans";
  src: url("/fonts/BalsamiqSans-Bold.ttf") format("truetype");
  font-weight: 700;
  font-display: swap;
}
@font-face {
  font-family: "Balsamiq Sans";
  src: url("/fonts/BalsamiqSans-Italic.ttf") format("truetype");
  font-style: italic;
  font-display: swap;
}

* { box-sizing: border-box; }

body {
  font-family: "Balsamiq Sans", "Comic Sans MS", cursive, sans-serif;
  margin: 0;
  background: #f4f4f2;
  color: #222;
  line-height: 1.5;
}

.wrap { max-width: 1080px; margin: 0 auto; padding: 0 16px 64px; }

/* Every block is a wireframe box: dashed border, light fill. */
.box {
  border: 2px dashed #9a9a9a;
  background: #fff;
  padding: 16px;
  margin: 16px 0;
}
.box.solid { border-style: solid; }
.box h2, .box h3 { margin-top: 0; }

.label {
  font-size: 11px;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: #595959;
  display: block;
  margin-bottom: 6px;
}

/* Placeholder image: crossed box, the wireframe convention. */
.img {
  border: 2px dashed #9a9a9a;
  background:
    linear-gradient(to top right, transparent 49%, #c9c9c9 49%, #c9c9c9 51%, transparent 51%),
    linear-gradient(to bottom right, transparent 49%, #c9c9c9 49%, #c9c9c9 51%, transparent 51%),
    #ececea;
  min-height: 120px;
  display: flex;
  align-items: center;
  justify-content: center;
  color: #595959;
  font-size: 13px;
  text-align: center;
  padding: 8px;
}
.img.tall { min-height: 260px; }

/* Skip link for keyboard users (WCAG 2.4.1 Bypass Blocks) */
.skip-link {
  position: absolute;
  top: -40px;
  left: 0;
  background: #333;
  color: #fff;
  padding: 8px 16px;
  text-decoration: none;
  z-index: 100;
  font-size: 14px;
}
.skip-link:focus {
  top: 0;
}

/* Header and navigation */
header.site {
  border-bottom: 3px solid #333;
  background: #fff;
  margin-bottom: 8px;
}
.bar {
  display: flex;
  flex-wrap: wrap;
  gap: 12px;
  align-items: center;
  justify-content: space-between;
  padding: 10px 16px;
  border-bottom: 1px dashed #bbb;
  font-size: 13px;
  color: #555;
}
.bar a {
  padding: 4px 8px;
  min-height: 24px;
  display: inline-flex;
  align-items: center;
}
a.logo { color: inherit; text-decoration: none; display: inline-block; }
a.logo:hover { background: #e8e8e4; border-style: solid; }
.logo {
  border: 2px dashed #9a9a9a;
  padding: 6px 12px;
  font-weight: 700;
  background: #f0f0ee;
}
nav.main { padding: 10px 16px; }
nav.main ul {
  list-style: none;
  margin: 0;
  padding: 0;
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  align-items: center;
}
nav.main a {
  display: block;
  border: 2px dashed #8a8a8a;
  background: #f7f7f5;
  padding: 7px 12px;
  color: #222;
  text-decoration: none;
  font-size: 14px;
}
nav.main a:hover { background: #e8e8e4; border-style: solid; }
nav.main a.active { background: #333; color: #fff; border-style: solid; }
nav.main a.cta {
  background: #333;
  color: #fff;
  border-style: solid;
  font-weight: 700;
}

/* Buttons inside page bodies */
.btn {
  display: inline-block;
  border: 2px solid #333;
  background: #fff;
  padding: 8px 14px;
  text-decoration: none;
  color: #222;
  font-size: 14px;
  margin: 4px 6px 4px 0;
}
.btn.primary { background: #333; color: #fff; }

/* Grids for card rows */
.cards { display: grid; gap: 12px; }
/* Explicit column counts. auto-fit with 1fr leaves phantom empty tracks at wide
   viewports, which showed up as a zero-width third column. */
.cards.two { grid-template-columns: repeat(2, minmax(0, 1fr)); }
.cards.three { grid-template-columns: repeat(3, minmax(0, 1fr)); }
@media (max-width: 720px) {
  .cards.two, .cards.three { grid-template-columns: minmax(0, 1fr); }
}

.note {
  border-left: 4px solid #bbb;
  padding: 8px 12px;
  background: #f0f0ee;
  font-size: 13px;
  color: #555;
  margin: 12px 0;
}

footer.site {
  border-top: 3px solid #333;
  margin-top: 32px;
  padding: 20px 16px;
  font-size: 13px;
  color: #555;
  background: #fff;
}
footer.site a { color: #333; }

.url {
  font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
  font-size: 12px;
  color: #666;
  background: #ececea;
  border: 1px dashed #bbb;
  padding: 2px 6px;
}

h1 { font-size: 28px; margin: 8px 0; }
h2 { font-size: 20px; }
h3 { font-size: 16px; }

.option-banner {
  background: #333;
  color: #fff;
  padding: 8px 16px;
  font-size: 13px;
  display: flex;
  gap: 16px;
  flex-wrap: wrap;
  align-items: center;
}
.option-banner a { color: #fff; }
</style>
</head>
<body>
<a href="#main-content" class="skip-link">Skip to main content</a>
<div class="option-banner">
  <strong>Newcomer first</strong>
  <span>Plan your visit is the primary action everywhere. Codex 9/10. <em>Backed by the 5,387-site tournament. MEASURED.</em></span>
  <span style="margin-left:auto"><a href="/">Index</a> <a href="/option-1/">Option 1</a> <a href="/option-2/" style="font-weight:700">Option 2</a> <a href="/option-3/">Option 3</a> <a href="/option-4/">Option 4</a> <a href="/option-5/">Option 5</a> <a href="/option-6/">Option 6</a> <a href="/option-7/">Option 7</a> <a href="/option-8/">Option 8</a> <a href="/option-9/">Option 9</a> <a href="/option-10/">Option 10</a></span>
</div>
<header class="site">
  <div class="bar">
    <a class="logo" href="/option-2/">St Thomas' Trowbridge</a>
    <span><a href="/option-2/safeguarding/">Safeguarding</a> · <a href="/option-2/contact/">Contact</a> · <a href="/option-2/search/">Search</a></span>
  </div>
  <nav class="main" aria-label="Main navigation">
    <ul>
            <li><a href="/option-2/" class="active">Home</a></li>
      <li><a href="/option-2/whats-on/">What's On</a></li>
      <li><a href="/option-2/worship/">Worship</a></li>
      <li><a href="/option-2/families/">Children & Families</a></li>
      <li><a href="/option-2/life-events/">Life Events</a></li>
      <li><a href="/option-2/about/">About</a></li>
      <li><a class="cta" href="/option-2/im-new/">I'm new here</a></li>
    </ul>
  </nav>
</header>
<main id="main-content">
<div class="wrap">
  <p><span class="url">/</span></p>
<div class="box"><span class="label">HERO</span><h1>New here? Start here.</h1>
<p>Three churches, one parish. What to expect, where to park, and who to say hello to.</p>
<p><a class="btn" href="/option-2/im-new/">I'm new here</a>
<a class="btn" href="/option-2/worship/">Sunday times</a></p></div><div class="box"><span class="label">CHOOSE YOUR CHURCH</span><div class="cards two"><div class="box"><h3>St Thomas'</h3><p>York Buildings. Traditional worship, 9.00am and 11.00am.</p><a class="btn" href="/option-2/churches/st-thomas/">Times and access</a></div>
<div class="box"><h3>Holy Trinity</h3><p>Trowbridge town centre. Family-focused, contemporary style.</p><a class="btn" href="/option-2/churches/holy-trinity/">Times and access</a></div>
<div class="box"><h3>St John's</h3><p>West Ashton. Community hub, all-age worship.</p><a class="btn" href="/option-2/churches/st-johns/">Times and access</a></div></div></div><p><small><em>Illustrative content. Service times, event names and dates are placeholders, not confirmed parish details.</em></small></p><div class="box"><span class="label">WHAT TO EXPECT</span><p>Arrive any time. Someone will greet you. No dress code, no pressure to
participate. Children welcome — you will see families with babies to teenagers.
Step-free access at St Thomas'. Hearing loop at all three churches. Toilets
available. Coffee and chat after the 11.00am service.</p></div><div class="box"><span class="label">ACCESS AND NEEDS</span><p>Step-free access with ramp at St Thomas' entrance. Accessible toilet.
Wheelchair seating. Large-print service sheets. Hearing loop at all three
churches. If you need anything to make your visit easier, email or call and we
will arrange it.</p></div><div class="box"><span class="label">CHILDREN AND FAMILIES</span><p>Baby and toddler group every Monday morning at Holy Trinity. Messy Church
half-term. under-5s and school-age activities. Children's talks during
services. If you come with children, you are exactly who we want to see.</p></div><div class="box">
<span class="label">SERVICE TIMES</span>
<p>Sundays 9.00am and 11.00am · Wednesdays 10.00am</p>
<p>York Buildings, Trowbridge BA14 8PT</p>
<p><small><em>Illustrative content. Service times, event names and dates are placeholders, not confirmed parish details.</em></small></p>
</div><div class="box"><span class="label">THREE WAYS IN</span><div class="cards two"><div class="box"><h3>I'm new</h3><p>What Sunday looks like, what to expect.</p><a class="btn" href="/option-2/im-new/">Start here</a></div>
<div class="box"><h3>With children</h3><p>Under-5s, school age, baby group.</p><a class="btn" href="/option-2/families/">See what's on</a></div>
<div class="box"><h3>Visiting</h3><p>In Trowbridge for a day or longer.</p><a class="btn" href="/option-2/plan-your-visit/">Plan a visit</a></div></div></div><p><small><em>Illustrative content. Service times, event names and dates are placeholders, not confirmed parish details.</em></small></p>

<div class="box"><span class="label">WHY THIS OPTION EXISTS</span><p>Codex 9/10: targets the biggest gap the research found. All Saints Peckham puts Plan A Visit first. Substantive CTAs correlate with +24 points across the corpus. Winners carry a median of 5 against 2 elsewhere. Added: church choice, what to expect, access details, children info.</p></div>

</div>
</main>
<footer class="site">
  <p><strong>The Parochial Church Council of the Parish of St Thomas the Apostle, Trowbridge</strong><br>
  Registered charity number 1132916<br>
  St Thomas Church, York Buildings, Trowbridge BA14 8PT</p>
  <p><a href="/option-2/safeguarding/">Safeguarding</a> · <a href="/option-2/privacy/">Privacy</a> ·
  <a href="/option-2/accessibility/">Accessibility</a> · <a href="/option-2/contact/">Contact</a> ·
  <a href="/option-2/give/">Give</a></p>
  <p>Low-fidelity wireframe. Placement and structure only, not visual design.
  Not for indexing.</p>
</footer>
</body>
</html>

STYLEGUIDE DECISIONS PAGE — board decision request section:
        12 points higher (measured, 41 sites). But only 2 of 19 tournament winners
        put families in the top menu. The association is real but small, and
        correlation is not causation.
        <br />
        <br />
        <strong>The board must decide:</strong>
        <br />
        (A) Families in the top-level menu, accepting the tournament contradiction
        <br />
        (B) Families one level down, following the winner pattern
        <br />
        <br />
        <strong>Decision owner:</strong> PCC, on advice from the website redesign
        group. <strong>Deadline:</strong> January 2027 meeting.
        <br />
        <br />
        <strong>Record:</strong> This decision will be logged in
        <code>redesign/05-decisions-log.md</code> with the reasoning and the
        evidence cited above.
      </div>

      <h2>Accessibility status</h2>
      <div className="notice">
        <strong>WCAG 2.2 AA: partially verified.</strong>
        <br />
        <br />
        <strong>Checked:</strong> Color contrast (all foreground/background pairs
        in the token files, light and dark mode). Brand orange #F37C22 fails AA
        on every text pairing and is restricted to decoration only.
        <br />
        <br />
        <strong>Not yet checked:</strong> Keyboard navigation, focus indicators,
        semantic HTML, zoom to 200%, touch target sizes, alt text quality,
        screen-reader behaviour. These require testing on the actual built pages,
        not just the design tokens.
        <br />
        <br />
        <strong>Action required:</strong> Run a full accessibility audit on the
        deployed wireframes and styleguide before the board review. The
        styleguide's <code>check-contrast.mjs</code> covers color only. Keyboard,
        focus, semantics, zoom, touch targets, alt text and screen reader need
        manual or automated testing (e.g. axe DevTools, WAVE, keyboard-only
        walkthrough).
      </div>

      <h2>What this is not</h2>
      <div className="notice">
        None of this is user research. It is 5,387 websites, a browser audit of
        six of them, and my judgement.
        <br />
        <br />
        The only user survey the parish has run is from 2017. It had 19 replies,
        4 of them from people under 65. The PCC decided on 19 October 2026 not
        to run another. So no claim here about young families is backed by user
        research, and the brief that named them as a priority audience is an
        assumption, not a finding.
      </div>
    </>
  )
}

QA RESULTS (aside browser, live check):
- No broken links, no 404s, no redirect loops on either site
- All 17 wireframe pages return 200, all internal links resolve
- All styleguide routes return 200, assets load
- Every page has lang, title, h1, no missing alt text
- Skip link now on all pages (wireframes + styleguide)
- Label contrast fixed: #777 → #595959 (5.7:1, passes AA)

YOUR TASK:
Give a final verdict: READY FOR BOARD or NOT READY.

Check:
1. Does option 2 clearly communicate the newcomer experience?
2. Are the accessibility fixes adequate for a low-fidelity wireframe?
3. Is the board decision process clear (the contested families-menu choice)?
4. Any remaining P1 issues?

Be specific. Do not be polite.
