import { StrictMode } from "react"
import { createRoot } from "react-dom/client"
import { BrowserRouter, Route, Routes } from "react-router"

import { Layout } from "./components/Layout"
import { Colours } from "./pages/Colours"
import { Typography } from "./pages/Typography"
import { Components } from "./pages/Components"
import { Navigation } from "./pages/Navigation"
import { Decisions } from "./pages/Decisions"
import { Home } from "./pages/Home"

import "./styles/app.css"

createRoot(document.getElementById("root")!).render(
  <StrictMode>
    <BrowserRouter>
      <Routes>
        <Route element={<Layout />}>
          <Route index element={<Home />} />
          <Route path="colours" element={<Colours />} />
          <Route path="typography" element={<Typography />} />
          <Route path="components" element={<Components />} />
          <Route path="navigation" element={<Navigation />} />
          <Route path="decisions" element={<Decisions />} />
        </Route>
      </Routes>
    </BrowserRouter>
  </StrictMode>,
)