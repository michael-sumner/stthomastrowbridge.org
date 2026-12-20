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
    answer: "Yes.",
    evidence: "MEASURED (browser audit)",
    why: "Only 2 of 6 audited winners do it, but it was the highest-scoring pattern in the pattern round-robin at 102 of 110. St James Westhead puts time, place and a newcomer button in the hero.",
    caveat: "The corpus has no field for where content sits on a page, so this rests on browsing six sites, not on 5,387.",
  },
  {
    question: "Where do children and families go?",
    answer: "Top-level menu. But this is contested.",
    evidence: "CONTESTED",
    why: "Within short menus, families in the menu is associated with 12 more points, on 41 sites. An earlier figure of 27 was circular, because the score counted families to reach that conclusion.",
    caveat: "Only 2 of 19 winners do it. The tournament evidence points the other way. The parish should decide this deliberately.",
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
    answer: "For decoration only in light mode.",
    evidence: "MEASURED",
    why: "#F37C22 measures 2.58:1 against the page, 2.72:1 under white text and 3.52:1 under navy. None of those meets the 4.5:1 text threshold, so it cannot carry text in light mode. Non-text uses such as decorative rules and focus indicators are judged separately at 3:1, and this fails that too.",
    caveat: "This is a real constraint on the brand guidelines, not a workaround. The guidelines should say so. All functional orange is #B94E10.",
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
        read off 5,387 church websites or observed in a browser.{" "}
        <strong>JUDGEMENT</strong> means my scoring with no data behind it.
        <strong> CONTESTED</strong> means the evidence points both ways.
      </p>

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