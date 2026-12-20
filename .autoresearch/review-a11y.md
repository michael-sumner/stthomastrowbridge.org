Step 3 of 3: Review complete from local source; deployed pages could not load.

**Scope:** Both deployed URLs returned inaccessible errors in browser tool. I reviewed local wireframe and styleguide source instead. Live keyboard, zoom, and screen-reader checks remain unverified.

1. **Perceivable**
   - **1.1.1 Non-text Content — UNVERIFIED.** Wireframe shows placeholder image boxes; final image alternatives need review.
   - **1.4.3 Contrast — FAIL [P2].** Wireframe labels use `#777` on white, about 4.48:1, below 4.5:1 for small text. Placeholder text uses `#888` on light gray and also needs contrast correction. Orange restriction is recorded; styleguide contrast report says orange is used as a fill with dark text.
   - **1.4.4 Resize Text — UNVERIFIED.** No 200% browser zoom check.
   - **1.4.12 Text Spacing — UNVERIFIED.** No override test for spacing changes.

2. **Operable**
   - **2.1.1 Keyboard — UNVERIFIED.** No live keyboard test.
   - **2.1.2 No Keyboard Trap — UNVERIFIED.** No live keyboard test.
   - **2.4.1 Bypass Blocks — FAIL [P2].** Wireframe pages repeat header navigation but have no skip link or `<main>` landmark. Example: [layout-3 home](/Users/michael/Documents/GitHub/stthomastrowbridge.org/mockup/layout-3/index.html:206).
   - **2.4.7 Focus Visible — UNVERIFIED.** Styleguide defines focus styling for `.btn`; wireframe and all link focus states need browser testing.
   - **2.4.11 Focus Not Obscured — UNVERIFIED.** Needs keyboard testing.
   - **2.5.8 Target Size — FAIL [P2].** Wireframe utility links are 13px text with no padding, giving targets under 24px high.

3. **Understandable**
   - **3.1.1 Language of Page — PASS.** Both source pages declare `lang="en-GB"`.
   - **3.1.2 Language of Parts — UNVERIFIED.** Needs page content review.
   - **3.2.3 Consistent Navigation — PASS.** Wireframe pages share the same header navigation.
   - **3.3.1 Error Identification / input assistance — UNVERIFIED.** Form behavior and error help need live review.

4. **Robust**
   - **4.1.1 Parsing / valid HTML — UNVERIFIED.** No deployed markup validation.
   - **4.1.2 Name, Role, Value — PASS in inspected examples.** Native links, buttons, select, and `aria-current` appear in styleguide source.
   - **4.1.3 Status Messages — UNVERIFIED.** Dynamic announcements need screen-reader testing.

[P2] findings are confirmed in local source; other unverified criteria could reveal further failures. Current evidence does not support WCAG 2.2 AA compliance.

Recommendation: Raise wireframe label contrast and add a main landmark or skip link because current source shows contrast below 4.5:1 and no bypass for repeated navigation.

VERDICT: FINDINGS