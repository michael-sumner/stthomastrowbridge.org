import { useEffect, useState } from "react"
import { NavLink, Outlet } from "react-router"

const GROUPS: { label: string; items: { to: string; label: string }[] }[] = [
  {
    label: "Foundations",
    items: [
      { to: "/colours", label: "Colour" },
      { to: "/typography", label: "Typography" },
    ],
  },
  {
    label: "Patterns",
    items: [
      { to: "/components", label: "Components" },
      { to: "/navigation", label: "Navigation" },
    ],
  },
  {
    label: "Evidence",
    items: [{ to: "/decisions", label: "Design decisions" }],
  },
]

export function Layout() {
  const [mode, setMode] = useState<"light" | "dark">("light")

  // The mode lives on <html>, so <body> and every element inside it are in
  // token scope. An inner wrapper left <body> outside it and dark mode broke.
  useEffect(() => {
    document.documentElement.dataset.mode = mode
    document.documentElement.style.colorScheme = mode
  }, [mode])

  return (
    <div data-mode={mode}>
      <a href="#main-content" className="skip-link">Skip to main content</a>
      <div className="topbar">
        <strong>St Thomas' Trowbridge</strong>
        <span className="grow" />
        <label>
          {" "}
          Mode{" "}
          <select
            value={mode}
            onChange={(e) => setMode(e.target.value as "light" | "dark")}
          >
            <option value="light">Light</option>
            <option value="dark">Dark</option>
          </select>
        </label>
      </div>
      <div className="shell">
        <aside className="sidebar">
          <div className="sidebar-label">Design system</div>
          <nav>
            <NavLink to="/" end>
              Overview
            </NavLink>
            {GROUPS.map((group) => (
              <div key={group.label}>
                <div className="group">{group.label}</div>
                {group.items.map((item) => (
                  <NavLink key={item.to} to={item.to}>
                    {item.label}
                  </NavLink>
                ))}
              </div>
            ))}
          </nav>
        </aside>
        <main className="main" id="main-content">
          <Outlet />
        </main>
      </div>
    </div>
  )
}