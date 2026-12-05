---
name: debrief
description: Quiz the user from memory on the work just finished, grade the answers, and save a record of what they missed to the vault. Use when the user types /debrief or asks to be debriefed or quizzed on a task, and at the end of every task done in learning mode.
---

# Debrief

A short retrieval test on the work just finished. The user answers from memory; answering,
not rereading, is what makes the knowledge stick. Keep the whole debrief to about 5 minutes.

## Steps

1. Pick 3 to 5 questions from the session's real decisions, not general trivia. Mix the kinds:
   - Why: "Why did the fix go in X rather than Y?"
   - What breaks: "What happens if Z is removed or set wrong?"
   - Debug: "If this fails next month, where do you look first?"
   - Limits: "When would this approach be the wrong choice?"
   Favor the decisions the user had least part in: those are the ones most likely
   understood only from reading.
2. Ask one question at a time and wait for the answer. Remind the user once, at the start,
   to answer without looking anything up. "I don't know" is a fine answer.
3. After each answer, grade it as **right**, **partial**, or **missed**, then give the
   correct answer in 2 or 3 lines. Be direct; a generous grade defeats the purpose.
   Ask no follow-up questions unless the user asks for them.
4. Write the record to `~/.vault/learning/debriefs/YYYY-MM-DD-<topic>.md`:

   ```markdown
   # Debrief: <task>
   **Date:** YYYY-MM-DD
   **Area:** <growth area, or "none">
   **Score:** <n right> / <n partial> / <n missed>

   ## Questions
   ### 1. <question>
   **Answer:** <the user's answer, condensed>
   **Grade:** right | partial | missed
   **Correct answer:** <2 or 3 lines>

   ## To review
   - <one line per partial or missed question: the fact or idea to relearn>
   ```

5. Add a line to `~/.vault/wiki/log.md`:
   `YYYY-MM-DD | CREATED | learning/debriefs/<file> | Debrief: <task>, <score>`
6. Close with the score and the "To review" list. Nothing else.

If `~/.vault/` doesn't exist, run the quiz and skip steps 4 and 5.
