const SCALE = [
  { token: "--text-xs", size: 12, use: "Labels, captions, table headers" },
  { token: "--text-sm", size: 14, use: "Secondary text, nav" },
  { token: "--text-base", size: 16, use: "Body copy. Never smaller." },
  { token: "--text-lg", size: 18, use: "Lead paragraphs" },
  { token: "--text-xl", size: 20, use: "Card headings" },
  { token: "--text-2xl", size: 24, use: "Section subheadings" },
  { token: "--text-3xl", size: 30, use: "Page sections" },
  { token: "--text-4xl", size: 38, use: "Page titles" },
]

export function Typography() {
  return (
    <>
      <h1>Typography</h1>
      <p>
        Headings are set in a serif and body copy in a sans. The 16px body floor
        is not optional: church websites are read by people whose eyesight is
        not what it was, and the 2017 survey came largely from an older
        congregation.
      </p>

      <h2>Scale</h2>
      {SCALE.map((row) => (
        <div className="type-row" key={row.token}>
          <span className="token">
            {row.token}
            <br />
            {row.size}px
          </span>
          <span style={{ fontSize: row.size }}>
            The quick brown fox jumps over the lazy dog
          </span>
        </div>
      ))}
      <p>
        <small>{SCALE.map((r) => r.use).join(" · ")}</small>
      </p>

      <h2>In use</h2>
      <h1>A page title at 38 pixels</h1>
      <h2>A section heading at 30 pixels</h2>
      <h3>A subheading at 24 pixels</h3>
      <p>
        Body copy sits at 16 pixels with a line height of 1.6. That spacing
        matters more than the size: dense paragraphs discourage reading on a
        phone, which is where most parish visitors arrive.
      </p>

      <h2>What the evidence says</h2>
      <div className="notice">
        <strong>JUDGEMENT, not measured.</strong> There is no study of church
        website typography in this repository. The 16px floor and the 1.6 line
        height are my judgement, informed by general accessibility practice and
        by the age profile of the one survey the parish has run.
      </div>
    </>
  )
}