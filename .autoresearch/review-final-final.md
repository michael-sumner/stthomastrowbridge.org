Step 1 of 3: fix evidence contradictions before board review; about 30 minutes.

1. **[P1] Previous documentation finding remains open.** New methods section helps, but the page contradicts itself: it says **5,399 scored sites and 99 browser-audited sites**, then elsewhere says **5,387 sites and six browser audits**. Board pages repeat the older counts. It also points to `research/church-websites/tournament-results.json`; that file was not present in the local file listing. So traceability claim is not complete. See [Decisions.tsx](/Users/michael/Documents/GitHub/stthomastrowbridge.org/styleguide/src/pages/Decisions.tsx:52), [mockup/index.html](/Users/michael/Documents/GitHub/stthomastrowbridge.org/mockup/index.html:299), and [07-boardroom-decision.md](/Users/michael/Documents/GitHub/stthomastrowbridge.org/redesign/07-boardroom-decision.md:76).

2. **Board focus: Options 2, 5, and 11.** Option 2 makes newcomer help the main action and has strongest stated score, 9/10. Option 5 tests plain labels, tied to the small 2017 survey. Option 11 tests real congregation photos and consent handling, but its 6.5/10 is judgement, not evidence. Keep Option 7 excluded as marked. Decide the underlying questions, not a beauty contest between pages.

3. **[P2] Deployment not verified.** Both supplied deployed URLs failed to open in review tooling. Local source shows Option 7 exclusion and Option 11, but I cannot confirm those changes are live or confirm deployed QA claims.

**Verdict: NOT READY FOR BOARD.**

Recommendation: reconcile site counts, browser-audit counts, and tournament file path across decision pages because [P1] leaves evidence traceability contradictory.

Next action: update stale counts and point to committed tournament data, then redeploy.

VERDICT: FINDINGS