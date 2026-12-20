export function Components() {
  return (
    <>
      <h1>Components</h1>
      <p>
        Four buttons and one card. Kept deliberately small: a styleguide grows
        faster than the site that uses it, and every component here maps to a
        pattern the tournament data supported.
      </p>

      <h2>Buttons</h2>
      <p style={{ display: "flex", gap: "12px", flexWrap: "wrap" }}>
        <button className="btn btn-primary" type="button">
          Plan your visit
        </button>
        <button className="btn btn-accent" type="button">
          See what's on
        </button>
        <button className="btn btn-outline" type="button">
          Sunday times
        </button>
        <button className="btn btn-orange" type="button">
          Give
        </button>
      </p>
      <p>
        The orange button carries navy text, never white. White on #F37C22 is
        2.72:1 and fails. Navy on it is 5.1:1.
      </p>

      <h3>Focus</h3>
      <p>
        <button className="btn btn-outline" type="button" id="focus-demo">
          Tab to me, or click here to see the ring
        </button>
      </p>
      <p>
        The focus ring is 3 pixels in the accessible orange, offset by 2. It is
        never removed. Keyboard users are a real part of a church congregation,
        not an edge case.
      </p>

      <h2>Card</h2>
      <div className="card">
        <h3>Messy Church</h3>
        <p>
          Half-term, 4.00pm to 6.00pm. No booking needed, and there is food.
        </p>
        <button className="btn btn-primary" type="button">
          See the session
        </button>
      </div>

      <h2>Why these and not more</h2>
      <div className="notice">
        <strong>MEASURED.</strong> Winners carry a median of 5 substantive calls
        to action against 2 elsewhere, and 83.3% carry two or more against 54.1%.
        The site needs several clear actions, but they are buttons on a page, not
        a component library.
      </div>
    </>
  )
}