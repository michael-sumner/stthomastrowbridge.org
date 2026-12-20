Step 1 of 1 — fix two board-facing claims before board review.

1. **Previous P1s:** Most listed wording fixes appear in local files, including eleven options, five questions, option 7 marked non-voting, the tournament count, and option 11’s 7.5/10 score. I could not verify either deployed site: DNS and browser access failed.

2. **[P1] Board guide misstates which options put families in top menu.** It says only option 3 does; local pages show families in options 1, 2, 3, 6, 8, and 9. It also says options 1 and 6 avoid taking a position on families. That makes the five-question voting map unreliable. See [board guide](</Users/michael/Documents/GitHub/stthomastrowbridge.org/redesign/07-boardroom-decision.md:19>) and [wireframe index](</Users/michael/Documents/GitHub/stthomastrowbridge.org/mockup/index.html:309>).

3. **[P1] WCAG claim remains too broad.** Styleguide says “WCAG 2.2 AA: verified,” then lists seven checks and admits screen-reader behavior and real browser zoom were not tested; styleguide pages were not audited either. Call these “7 scoped checks passed,” not full AA verification. See [accessibility status](</Users/michael/Documents/GitHub/stthomastrowbridge.org/styleguide/src/pages/Decisions.tsx:154>).

4. **Board focus:** options **1** (service times first), **2** (newcomer first), **11** (photographs lead). This matches board guide recommendation and gives three distinct homepage directions. Option 7 stays out of the vote.

Recommendation: Fix the family-option map and narrow the WCAG claim because both currently mislead board readers.

VERDICT: FINDINGS