# Learning mode

Learning mode is an optional module that keeps your own understanding growing at the
pace of AI-assisted work. It adds a few minutes of deliberate friction to tasks in topics
you choose to learn, and none to anything else.

## The problem

With an agent doing most of the work, you can ship correct solutions in areas you don't
yet understand well. A verified workflow makes sure the *work* is right. Nothing in it
makes sure *you* learned anything: you read a finished answer, it makes sense, and you
move on. A week later you couldn't rebuild it yourself.

## Why reading the answer isn't enough

Deslauriers et al. (2019) taught Harvard introductory physics students the same material
two ways. In one, a highly rated instructor gave polished lectures. In the other, students
worked through problems in small groups, got stuck, and then got guidance. Students
*felt* they learned more from the lectures. They *scored* higher after active learning.
The struggle that felt like failing was the learning; the smoothness that felt like
understanding was not.

Reading an agent's clean, correct output is the polished lecture. It produces the feeling
of understanding without the effort that builds it. Learning mode puts that effort back,
in small doses, where it pays most.

## The research behind each rule

| Finding | Source | What it means here |
|---|---|---|
| The feeling of learning is a poor guide to actual learning | Deslauriers et al. 2019 | Don't trust "that made sense" after reading agent output |
| You remember what you produce better than what you read | Slamecka & Graf 1978 | Write your own guess or draft before seeing the answer |
| A wrong guess before the answer still improves learning | Kornell, Hays & Bjork 2009 | Prediction stops pay off even when you guess wrong |
| Recalling from memory beats rereading | Roediger & Karpicke 2006 | `/debrief` asks; it doesn't summarize |
| Reviews spread over time beat one long session | Cepeda et al. 2006 | Debrief misses become later review material |
| Prior knowledge decides how much new material you take in | Recht & Leslie 1988 | Give the mental model before the details |
| Improvement needs practice with clear feedback | Ericsson, Krampe & Tesch-Römer 1993 | Grade guesses and answers directly, without softening |
| Explaining to others exposes gaps and improves memory | Fiorella & Mayer 2013 | You write growth-area vault pages and Claude checks them |
| Some difficulty during learning improves long-term memory | Bjork 1994 | Accept a little friction instead of removing it all |
| Specific "when X, I do Y" plans beat good intentions | Gollwitzer & Sheeran 2006 | The debrief runs at a fixed point: the end of every learning-mode task |

## Own or borrow

You can't digest everything at the speed you deliver it, so don't try. Keep a short list
of growth areas (3 to 6 topics) in `~/.vault/learning/growth-areas.md`: the topics you want
to *own*. Everything else you *borrow*: the agent does it, verification checks it, and
you don't spend time learning it. A short list keeps effort concentrated enough to build
real mental models, which is what makes later learning in the same area faster.

## The process

1. Claude matches the task against your growth areas and asks whether to use
   learning mode. You can also say `learn on` or `learn off`.
2. Before working, Claude gives the area's model in about 5 lines and
   shows where the task fits.
3. At up to 3 key decisions, you write a 2 or 3 line guess before Claude shows
   the answer. Skip any guess and the work carries on.
4. Claude says what your guess got right and missed, and names the strongest
   alternative it rejected.
5. "I don't get why that works" goes into
   `~/.vault/notes/open-questions.md`.
6. For growth-area vault pages, you write the first draft from memory and
   Claude marks what's wrong or missing.
7. `/debrief` asks 3 to 5 questions from memory, grades them, and saves the
   misses to `~/.vault/learning/debriefs/`.

Learning mode never relaxes verification. Your learning sits alongside `ah-check` and
reviews; it doesn't replace them.

## Cost

Steps 2 to 4 add a few minutes per task, only in growth areas. A debrief takes about 5
minutes.

## Install

```sh
make install-learning
```

Then add `@CLAUDE.learning.md` to `~/.claude/CLAUDE.md` after the vault import. The module
needs `~/.vault/`; the target creates `learning/growth-areas.md` and
`notes/open-questions.md` there if they're missing, and never overwrites them.

## Not built yet

- Spaced review of debrief misses (`ah-review`).
- Automatic detection of growth-area topics with a hook.

Both wait until the manual version has proved itself over a few weeks.

## References

- Bjork, R. A. (1994). Memory and metamemory considerations in the training of human
  beings. In J. Metcalfe & A. Shimamura (Eds.), *Metacognition: Knowing about knowing*
  (pp. 185–205). MIT Press.
- Cepeda, N. J., Pashler, H., Vul, E., Wixted, J. T., & Rohrer, D. (2006). Distributed
  practice in verbal recall tasks: A review and quantitative synthesis. *Psychological
  Bulletin*, 132(3), 354–380.
- Deslauriers, L., McCarty, L. S., Miller, K., Callaghan, K., & Kestin, G. (2019).
  Measuring actual learning versus feeling of learning in response to being actively
  engaged in the classroom. *Proceedings of the National Academy of Sciences*, 116(39),
  19251–19257. https://doi.org/10.1073/pnas.1821936116
- Ericsson, K. A., Krampe, R. T., & Tesch-Römer, C. (1993). The role of deliberate practice
  in the acquisition of expert performance. *Psychological Review*, 100(3), 363–406.
- Fiorella, L., & Mayer, R. E. (2013). The relative benefits of learning by teaching and
  teaching expectancy. *Contemporary Educational Psychology*, 38(4), 281–288.
- Gollwitzer, P. M., & Sheeran, P. (2006). Implementation intentions and goal achievement:
  A meta-analysis of effects and processes. *Advances in Experimental Social Psychology*,
  38, 69–119.
- Kornell, N., Hays, M. J., & Bjork, R. A. (2009). Unsuccessful retrieval attempts enhance
  subsequent learning. *Journal of Experimental Psychology: Learning, Memory, and
  Cognition*, 35(4), 989–998.
- Recht, D. R., & Leslie, L. (1988). Effect of prior knowledge on good and poor readers'
  memory of text. *Journal of Educational Psychology*, 80(1), 16–20.
- Roediger, H. L., & Karpicke, J. D. (2006). Test-enhanced learning: Taking memory tests
  improves long-term retention. *Psychological Science*, 17(3), 249–255.
- Slamecka, N. J., & Graf, P. (1978). The generation effect: Delineation of a phenomenon.
  *Journal of Experimental Psychology: Human Learning and Memory*, 4(6), 592–604.
