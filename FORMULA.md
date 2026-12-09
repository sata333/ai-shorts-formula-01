# The 6AM Ledger Formula — a repeatable formula for faceless AI Shorts (30s)

A formula another creator can rerun tomorrow: same frame grammar, same
caption rules, same beat map. Only the numbers and the one mistake change.

## Lock 1 — HOOK (0–2s): the "already happened" frame

**Template.** Open on the *result*, never the setup:

- **Frame:** a 06:00 phone alarm over a wallet (or dashboard) whose balance
  has *already moved* while the viewer was asleep. Motion in frame 1: the
  alarm buzzes, the balance is on screen before any title.
- **First line (spoken + on-screen):** "My AI traded as I slept."
  Past tense, first person, a claim that demands proof.
- **Open loop planted:** two unanswered questions — *how much?* and
  *what broke?* The viewer cannot leave with both unanswered; the Short
  pays off the first at 22s and the second at 15s, out of order, so there
  is always one loop still open.

**Why it works:** the first two seconds sell a finished story with the
ending withheld. A promise ("watch me trade") is skippable; a mystery
("it already traded — how much?") is not.

## Lock 2 — CAPTIONS: one word at a time, numbers in yellow

- **Style:** word-by-word captions (one word on screen at a time), never
  full lines. A line caption lets the eye read ahead and leave; a single
  word forces the eye to stay for the next one.
- **Font/placement:** Anton, bold display weight, low-center (lower
  third), white with a hard black outline — readable over any generated
  background, clear of the platform UI at top and bottom.
- **Highlight rule:** numbers and money amounts render in **yellow**,
  everything else white. The eye follows motion and contrast; the number
  is the payload of every beat, so the number is what changes color.
  Highlight at most one word per beat — if everything is yellow, nothing is.
- **Sound-off safety:** because each word appears as it is spoken, a muted
  viewer reads the entire story from captions alone. No meaning may live
  only in the audio.

## Lock 3 — RETENTION MAP: second-by-second beats (30s)

Applied beat by beat to the example Short
**"I Let My AI Farm a Testnet While I Slept"**:

| Time | Beat | What happens |
|------|------|--------------|
| 0–2s | Hook | 06:00 alarm frame, balance already moved. Line: "My AI traded as I slept." Loop planted: how much? what broke? |
| 2–15s | The overnight log | The agent's three actions, one line each, timestamped on screen: **02:00** it claimed the faucet drip; **03:30** it swapped into the test token; **05:00** it staked the yield. Each timestamp is a mini-payoff that resets attention. |
| 10s | **Re-hook** | Mid-log, the line "then it broke a rule" lands — the second loop (what broke?) is re-armed exactly where watch time usually decays. |
| 15–22s | The one error | The single thing that went wrong: at 05:40 the agent re-staked into a drained pool. Shown, not narrated around — the mistake is the most rewatchable beat. |
| 22–30s | Payoff + loop-back | The balance **now**, full screen, yellow number. Final frame is frame 1 again (same alarm, new balance) and the last line plants tomorrow's question: "Tonight it farms with leverage — what breaks first?" |

**Ending rule:** never end on a summary. End on the opening frame with
new numbers, plus the next question. The loop makes the rewatch seamless
and the follow-up Short pre-sold.

## Tool chain (exact settings)

1. **Generate:** Runway Gen-4, 9:16 vertical, one clip per beat; prompt
   every clip with the same style string ("faceless phone-and-desk world,
   teal night light, no people, no text in frame") so beats cut together.
2. **Voice:** ElevenLabs, single narrator voice for the whole series,
   speed 1.05 — slightly faster than natural; Shorts that sound relaxed
   get swiped.
3. **Caption & cut:** CapCut — auto-captions, then hand-split to one word
   per caption, Anton, low-center, numbers recolored yellow manually.
   Cut on the beat boundaries in the map above; no transition longer
   than 2 frames; export 1080×1920.

## Carrying the three locks into a series

- **Hook lock:** every episode opens on the same 06:00 alarm frame and
  the same line shape — "My AI ___ as I slept" — with a new verb. The
  audience learns the ritual; the loop questions change daily.
- **Caption lock:** font, placement, and the yellow-numbers rule never
  change. Recognition is retention: a returning viewer reads episode 12
  faster than episode 1.
- **Retention lock:** the beat map is fixed (hook → log → re-hook at 10s
  → one error → balance → loop-back). Only the log entries and the error
  change, and each episode's final question is the next episode's hook.

## Two more worked examples (same formula, new topics)

**"My AI Cooked Dinner From Whatever Was in the Fridge" (30s)**
0–2s: fridge door opens at 19:00, a finished plate already on the counter;
line "My AI cooked as I commuted"; loop: from *that* fridge? what failed?
2–15s log: 17:30 it inventoried 9 items; 18:10 it substituted yogurt for
cream; 18:40 it plated. Re-hook at 10s: "then it used the one banned
ingredient." 15–22s the error: it salted twice. 22–30s the plate now,
star rating in yellow; final frame = fridge door again, tomorrow's
question planted.

**"My AI Studied My Exam Notes While I Slept" (30s)**
0–2s: 06:00 alarm, a quiz score already on screen; line "My AI studied
as I slept"; loop: what score? what did it get wrong? 2–15s log: 01:00 it
built flashcards; 03:00 it drilled the weak chapter; 05:00 it wrote a
mock exam. Re-hook at 10s: "then it taught me one fact backwards."
15–22s the error, corrected on screen. 22–30s the score now in yellow;
final frame = the alarm again, tomorrow's question planted.
