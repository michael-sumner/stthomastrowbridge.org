export function Home() {
  return (
    <>
      <h1>St Thomas' Trowbridge design system</h1>
      <p>
        Foundations, components and the evidence behind each decision. Built for
        the PCC to review the website redesign.
      </p>

      <div className="notice">
        <strong>Not for indexing.</strong> Every page carries{" "}
        <code>noindex, nofollow</code> in its meta tags. The newer Cloudflare
        Pages API does not apply a <code>_headers</code> file, so the meta tags
        are what carry it.
      </div>

      <h2>How to read this</h2>
      <p>
        Every claim carries an evidence tag. <strong>MEASURED</strong> means read
        off 5,399 scored church websites (5,387 after excluding 12 non-church
        sites) or observed in a real browser.{" "}
        <strong>JUDGEMENT</strong> means my scoring with no data behind it.
        <strong> CONTESTED</strong> means the evidence points both ways and the
        parish should decide.
      </p>

      <h2>Where this came from</h2>
      <ul>
        <li>
          <strong>5,399 scored church websites</strong> (5,387 after excluding
          12 non-church sites) against 11 measurable criteria, from{" "}
          <code>research/church-websites/scored.jsonl</code>.
        </li>
        <li>
          <strong>60 tournaments</strong> of 100 sites and 10 judge personas,
          then a round-robin of the winning patterns.
        </li>
        <li>
          <strong>A 99-site browser audit</strong> of the wider corpus, plus a
          six-site deep audit of tournament winners, which found three things the
          corpus could not see.
        </li>
        <li>
          <strong>One user survey</strong>, from 2017, 19 replies, 4 under 65.
        </li>
      </ul>

      <h2>The honest limit</h2>
      <div className="notice">
        The tournament scores are my judgement applied to measured inputs, not
        live data. They narrow the field and expose weak candidates. They do not
        prove what works.
        <br />
        <br />
        The parish has no recent user research. Nothing here should be presented
        to the board as though it were.
      </div>
    </>
  )
}