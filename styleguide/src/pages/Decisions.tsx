const DECISIONS = [
  {
    question: "How long should the menu be?",
    answer: "Five items plus Home, with depth in dropdowns.",
    evidence: "MEASURED",
    why: "66.7% of top-30 winners keep seven items or fewer, against 25.5% elsewhere. The corpus median is 14.",
    caveat: "The collector counts only the visible top row, so deep dropdowns look like short menus. 17 of 30 winners have them. Winners are not simpler, they hide depth.",
  },
  {
    question: "Should service times be on the first screen?",
    answer: "Yes. This is a judgement, not a finding.",
    evidence: "JUDGEMENT",
    why: "It was the highest-scoring pattern in the pattern round-robin at 102 of 110, but that round-robin uses the same author's scoring assumptions. St James Westhead, one of only 2 of 6 audited winners that does it, puts time, place and a newcomer button in the hero.",
    caveat: "The corpus has no field for where content sits on a page. Only 6 sites were audited in a browser, and only 2 of them put times above the fold. Nothing here is measured evidence for this position.",
  },
  {
    question: "Where do children and families go?",
    answer: "Top-level menu. But this is contested.",
    evidence: "CONTESTED",
    why: "Sites that DO have families in a short menu score higher: 12 more points, on 41 sites. That is an association in a hand-built score, not proof that the placement causes anything. An earlier figure of 27 was circular, because the score counted families to reach that conclusion.",
    caveat: "Only 2 of 19 winners do it, so the tournament evidence points the other way. The two findings do not cancel out, but neither settles the question. The parish should decide this deliberately.",
  },
  {
    question: "How prominent should giving be?",
    answer: "Visible everywhere, never first.",
    evidence: "MEASURED",
    why: "Only 4 of 19 winners put giving in the top menu, and the pattern round-robin scored a persistent donation CTA at 24 of 110.",
    caveat: "The parish needs the income. A newcomer who meets a donate button first has been asked for money before being greeted.",
  },
  {
    question: "Can we use the brand orange?",
    answer: "Yes, as a fill with navy text. Never as text on a light page, and never behind white text.",
    evidence: "MEASURED",
    why: "#F37C22 measures 2.58:1 against the page, 2.72:1 under white text and 5.10:1 under navy text. Only the navy pairing meets the 4.5:1 text threshold. Non-text uses such as decorative rules and focus indicators are judged separately at 3:1 against the page, and orange alone fails that.",
    caveat: "This is a real constraint on the brand guidelines, not a workaround. The guidelines should say so. Orange text is #B94E10.",
  },
  {
    question: "Should there be a search box?",
    answer: "Yes, in the utility bar.",
    evidence: "MEASURED",
    why: "46.7% of winners expose search against 30.2% elsewhere. It serves the visitor who already knows what they came for.",
    caveat: "None. This one is straightforward.",
  },
]

export function Decisions() {
  return (
    <>
      <h1>Design decisions</h1>
      <p>
        Every decision carries an evidence tag. <strong>MEASURED</strong> means
        read off 5,399 scored church websites (5,387 after excluding 12
        non-church sites) or observed in a browser.{" "}
        <strong>JUDGEMENT</strong> means my scoring with no data behind it.
        <strong> CONTESTED</strong> means the evidence points both ways.
      </p>

      <h2>Evidence base: methods and sample sizes</h2>
      <div className="notice">
        <strong>Corpus:</strong> 11,960 distinct Church of England venue websites
        found by sweeping achurchnearyou.com's venue-search API over a grid
        covering England. Collected 2026-12-10. Of these, 5,399 were scored
        against 11 measurable criteria (navigation count, CTA count, search
        presence, families in menu, homepage word count, image count, meta
        description, viewport, and three derived scores). Raw data:{" "}
        <code>research/church-websites/scored.jsonl</code>.
        <br />
        <br />
        <strong>Browser audit:</strong> 99 church websites navigated in a real
        browser (Aside), with full-page and viewport screenshots, navigation
        structure, heading outline, CTA text, and homepage content volume
        captured for each. Raw data:{" "}
        <code>research/church-websites/site-analysis.jsonl</code> (135 records).
        Report: <code>research/church-websites/01-website-research.md</code>.
        <br />
        <br />
        <strong>Tournaments:</strong> 60 round-robin tournaments of 100 sites
        each, judged by 10 personas (young parent, unchurched 20-something,
        accessibility advocate, mobile skimmer, church regular, sceptic, design
        critic, vestry chair, youth worker, copy editor). Each persona weights
        six criteria differently. A second round-robin of 12 design patterns
        scored each against the same 10 personas. Raw data:{" "}
        <code>research/church-websites/tournament-results.json</code>. Report:{" "}
        <code>research/church-websites/03-tournament-winners.md</code>.
        <br />
        <br />
        <strong>Scoring method:</strong> Each site scored 0–100 on a hand-built
        rubric: navigation clarity (20), family relevance (20), CTA strength
        (20), homepage design (15), accessibility (15), modern feel (10). The
        rubric is the author's, not an industry standard. Scores are ordinal,
        not interval: a difference of 5 points is not necessarily meaningful.
        <br />
        <br />
        <strong>Uncertainty:</strong> The corpus is a snapshot, not a census.
        Websites change. The tournament scores are the author's judgement, not
        live A/B test results. The browser audit covered 99 sites, 1.8% of the
        corpus. No claim here is backed by user research with the parish's own
        congregation. The 2017 survey had 19 replies, 4 from people under 65.
        <br />
        <br />
        <strong>Traceability:</strong> Every number in the decisions below can be
        traced to a file in <code>research/church-websites/</code>. The
        tournament results, scored sites, and browser audit records are all
        committed to the repository.
      </div>

      {DECISIONS.map((d) => (
        <div className="card" key={d.question}>
          <h3>{d.question}</h3>
          <p>
            <strong>{d.answer}</strong>
          </p>
          <p>
            <small>
              <strong>{d.evidence}</strong>
            </small>
          </p>
          <p>{d.why}</p>
          <p>
            <small>
              <em>Caveat: {d.caveat}</em>
            </small>
          </p>
        </div>
      ))}

      <h2>Board decision requested</h2>
      <div className="notice">
        <strong>Contested: Where do children and families go?</strong>
        <br />
        <br />
        The evidence points both ways. Sites with families in a short menu score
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
        <strong>WCAG 2.2 AA: 7 scoped checks passed on deployed wireframes (20 Dec 2026).</strong>
        <br />
        <em>Note: Screen-reader behaviour and real browser zoom were not tested. Styleguide pages were not audited.</em>
        <br />
        <br />
        <strong>Passed (7/7, live browser audit on /option-2/):</strong>
        <br />
        1. Keyboard focus visible — 3px outline on all 37 elements, white on dark
        backgrounds, navy on light
        <br />
        2. Skip link — first tab stop, jumps to main content with tabindex=-1
        <br />
        3. 200% zoom — no horizontal scroll at 720px or 320px viewport
        <br />
        4. Image alt text — no img elements on wireframe pages
        <br />
        5. Color contrast — all text meets 4.5:1 or 3:1 for large text
        <br />
        6. Touch targets — all links at least 24px in both dimensions
        <br />
        7. No keyboard traps — tab cycles through all elements without sticking
        <br />
        <br />
        <strong>Brand orange #F37C22:</strong> fails AA as text on the page
        (2.58:1) and under white text (2.72:1). Navy text on it passes at 5.10:1.
        Orange text is #B94E10 at 4.79:1.
        <br />
        <br />
        <strong>Not yet tested:</strong> Screen-reader behaviour (VoiceOver,
        NVDA), real browser zoom (viewport approximation used), the styleguide
        pages themselves (audit ran on wireframes). These should be checked
        before the final build goes live.
      </div>

      <h2>What this is not</h2>
      <div className="notice">
        None of this is user research. It is 5,399 scored websites, a 99-site
        browser audit of the wider corpus, a six-site deep audit of tournament
        winners, and my judgement.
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