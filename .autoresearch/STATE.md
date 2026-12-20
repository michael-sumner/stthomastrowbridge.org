# Autoresearch State

## Current position
- **Option**: All 11 options built and deployed
- **Last codex verdict**: P1 (v4) → mockup/README.md stale references
- **Latest commit**: 10d85e3 (option 7 non-voting fix)
- **Branch**: autoresearch/wireframes-refine

## Deployed
- Wireframes: https://stthomastrowbridge-wireframes.michael-42d.workers.dev/
- Styleguide: https://stthomastrowbridge-styleguide.michael-42d.workers.dev

## P1s fixed (all cycles)
1. README.md: "eleven evidence-backed wireframe options" ✓
2. mockup/README.md: "eleven evidence-backed options" ✓
3. Board guide: "Eleven options", "Five separate questions", option 7 non-voting ✓
4. Styleguide Home.tsx: count clarification ✓
5. Styleguide Decisions.tsx: count clarification ✓
6. 06-tournament-evidence.md: "5,399 scored, 12 dropped, 5,387 competed" ✓
7. Option 11: score corrected to 7.5/10 ✓
8. Option 7: marked NOT FOR BOARD CONSIDERATION, non-voting counterexample ✓
9. WCAG 2.2 AA: 7/7 PASS on deployed option-2 ✓
10. Evidence base: full methods section ✓
11. mockup/index.html: "Eleven positions", "five separate questions" ✓

## Next steps
1. Fix mockup/README.md to match eleven-option site (last P1)
2. Verify both live URLs and option 2 accessibility
3. Run final codex eval → target: READY FOR BOARD
4. Create PR, auto-merge into feature/church-research-1796937136

## Codex workflow
- Prompt: `.autoresearch/prompt-ready-v5.md`
- Runner: `~/.claude/skills/gstack/bin/gstack-outside-voice run --runner codex-cli`
- Output: `.autoresearch/review-ready-v5.md`
- Timeout: 300000ms

## Key patterns
- 11 options (layout-1 through layout-11)
- 5 board questions (service times, CTA, children, menu length, photographs)
- 3 recommended focus options: 1 (times first), 2 (newcomer first), 11 (photographs lead)
- Corpus: 5,399 scored church websites (5,387 after excluding 12 non-church)
- Brand colors: #012a63, #f37c22, #dc661f

## Context optimization
- Use `/autocompact 150000` for this session
- Delegate codex evaluations to subagents
- Write state to STATE.md before compaction
- Use `/compact focus on wireframe refinement` at breakpoints
- Consider `/clear` after option-7 fix and before final eval