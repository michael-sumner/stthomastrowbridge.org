# Autoresearch Workflow with Context Optimization

## Before starting
1. Run `/usage` to check current token usage
2. Set auto-compact: `/autocompact 150000`
3. Create `.autoresearch/STATE.md` with current position
4. Plan `/clear` points between major phases

## During autoresearch loop

### Phase boundaries (use `/clear` between these)
- After baseline established
- After each major option group (1-5, 6-10, 11)
- Before final codex evaluation

### Codex evaluations (delegate to subagent)
```bash
# Run in background to keep main context clean
~/.claude/skills/gstack/bin/gstack-outside-voice run \
  --runner codex-cli \
  --prompt .autoresearch/prompt-ready-v8.md \
  --out .autoresearch/review-ready-v8.md \
  --timeout-ms 300000 \
  > .autoresearch/run.log 2>&1 &
```

### State persistence (before any compaction)
Update `.autoresearch/STATE.md` with:
- Current option being refined
- Last codex verdict
- P1s fixed
- Next steps

### Compaction focus
```bash
/compact focus on wireframe refinement, current option, and codex verdict
```

## After autoresearch loop
1. Update `.autoresearch/STATE.md` with final state
2. Commit and push changes
3. Create PR with summary
4. Merge PR
5. Clean up: `git stash drop` if stashed

## Monitoring
- Check `/usage` before long evaluation runs
- Watch for "context window nearly full" warnings
- If context fills unexpectedly, run `/compact` immediately
- Use `/rewind` to summarize from a specific point if needed

## Research findings
- Cost-optimal compaction: 110-150k tokens (ContextPilot paper)
- Compacting at 92% of window costs 28% more than optimal
- Compaction is lossy: 2/24 runs lost critical facts
- Subagents support auto-compact (v2.1.296+)
- `/clear` is single most effective lever for quality and cost