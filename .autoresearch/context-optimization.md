# Autoresearch Context Optimization

## Problem
Long-running autoresearch loops hit context limits, requiring manual `/compact` and losing work state.

## Solutions Applied

### 1. Auto-compact tuning
- **Set lower trigger point**: `/autocompact 150000` (research shows 110-150k is cost-optimal)
- **Enable idle compaction**: `idleCompaction: true` in settings
- **Subagent auto-compact**: Set `autoCompactWindow: 100000` for evaluation subagents

### 2. Subagent isolation
- **Codex evaluations** → run via `gstack-outside-voice` (already external, good)
- **File reads/searches** → delegate to subagents to keep main context clean
- **Test runs** → isolate in subagents

### 3. Session hygiene
- **Progress file**: Write state to `.autoresearch/STATE.md` before compaction
- **Periodic `/clear`**: Between wireframe options or major phases
- **Focus compaction**: `/compact focus on current option being refined`

### 4. Memory persistence
- **CLAUDE.md**: Store stable patterns (11 options, 5 questions, codex workflow)
- **STATE.md**: Track current position, last codex verdict, next steps
- **Decisions log**: `.autoresearch/decisions.md` for key choices

### 5. Monitoring
- **Status line**: Show context usage continuously
- **`/usage`**: Check before long evaluation runs

## Implementation

### For autoresearch skill
Add to Phase 2 (Branch & Baseline):
1. Create `.autoresearch/STATE.md` with current state
2. Set up compaction focus instructions
3. Plan `/clear` points for multi-option work

### For this repo
- Wireframes: 11 options, clear boundaries between them
- Styleguide: Separate React app, can be evaluated independently
- Codex: Already external, good pattern

## Research findings
- Cost-optimal compaction: 110-150k tokens of history (ContextPilot paper)
- Compacting at 92% of window costs 28% more than optimal point
- Compaction is lossy: 2/24 runs lost critical facts
- Subagents support auto-compact (v2.1.296+)
- `/clear` is single most effective lever for quality and cost