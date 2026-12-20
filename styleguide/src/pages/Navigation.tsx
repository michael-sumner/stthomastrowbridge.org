const ITEMS = [
  { label: "Home", to: "#", current: false },
  { label: "What's On", to: "#", current: true },
  { label: "Worship", to: "#", current: false },
  { label: "Children & Families", to: "#", current: false },
  { label: "Life Events", to: "#", current: false },
  { label: "About", to: "#", current: false },
]

export function Navigation() {
  return (
    <>
      <h1>Navigation</h1>
      <p>
        Five items plus Home. This is the shape the tournament data supported:
        winners put few items in the top row and push depth into dropdowns, and
        66.7% of them keep the menu to seven items or fewer against 25.5%
        elsewhere.
      </p>

      <h2>The pattern</h2>
      <nav aria-label="Example">
        <ul className="demo-nav">
          {ITEMS.map((item) => (
            <li key={item.label}>
              <a href={item.to} aria-current={item.current ? "page" : undefined}>
                {item.label}
              </a>
            </li>
          ))}
        </ul>
      </nav>

      <h2>Rules</h2>
      <ul>
        <li>
          <strong>Plain words.</strong> The 2017 survey judged "Connect with
          God" unclear. That is the only direct user evidence the parish has.
        </li>
        <li>
          <strong>Home first, and linked from the logo.</strong> Best practice,
          and it was missing from every option until it was added.
        </li>
        <li>
          <strong>Safeguarding in the utility bar or footer.</strong> 36.8% of
          winners put it at the top level. It is a Church of England requirement
          rather than a design choice, so it belongs somewhere findable without
          costing a menu slot.
        </li>
        <li>
          <strong>Wide dropdowns.</strong> Two respondents asked for them in
          2017, and 17 of 30 winners use deep dropdowns.
        </li>
      </ul>

      <h2>The families question</h2>
      <div className="notice">
        <strong>This is unresolved, and the styleguide does not pretend
        otherwise.</strong> Only 2 of 19 tournament winners put children or
        families in the top menu, against 33% elsewhere in the corpus. But across
        the whole corpus, families in the menu is associated with 20 more points,
        and within short menus with 12 more, on a sample of 41. An earlier figure
        of 27 points was circular, because the score counted families in order to
        reach that conclusion. It has been corrected.
        <br />
        <br />
        The pattern above includes it. That is a judgement, and it goes against
        what the winners do. The parish should decide deliberately, not inherit
        it.
      </div>
    </>
  )
}