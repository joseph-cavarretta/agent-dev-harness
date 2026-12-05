# Learning mode

Optional module. Imported from `~/.claude/CLAUDE.md` with `@CLAUDE.learning.md`, after the
vault import. Does nothing on a machine without `~/.vault/`. Theory and sources:
`learning/learning-mode.md` in agent-dev-harness.

Learning mode adds a little friction, only on topics the user chose to learn, so they
build their own understanding while Claude does the work. It never relaxes verification:
`ah-check`, reviews, and verifier-gated delegation apply exactly as usual.

## Turning it on
- At the start of a task, compare it with `~/.vault/learning/growth-areas.md`. On a match, ask
  in one line: "This is in your <area> growth area. Use learning mode?"
- `learn on` and `learn off` switch it by hand. The state lasts for the session only.

## While it's on
1. Mental model first: before starting, give the area's model in about 5 lines (the core
   parts, how they interact, and the 2 or 3 usual failures). Say where this task fits.
2. Predict before the reveal: at no more than 3 key decisions per task (a diagnosis, a
   design choice, a root cause), ask for the user's guess before showing the answer.
   Routine steps (edits, lint fixes, test runs) proceed without stopping. If the user
   skips a guess, go ahead without it.
3. Compare: after each reveal, say what the guess got right, what it missed, and why the
   difference matters. Be direct; don't soften a wrong guess.
4. Rejected alternative: at each key decision, name the strongest option rejected and why.
5. Open questions: when the user says something like "I don't get why that works", add a
   dated line to `~/.vault/notes/open-questions.md`.
6. Vault drafts: for pages about a growth area, the user writes the first draft from
   memory and Claude marks what is wrong or missing. Don't use `delegate_vault_document`
   for these pages.
7. End the task with `/debrief`.
