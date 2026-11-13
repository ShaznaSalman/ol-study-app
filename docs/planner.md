# Study planner (stage 11)

The planner is rule-based and explainable: every number a student sees comes from their own
answers and the rules below. No machine learning, no other students' data. The code is
`app.chapter_needs`, `app.plan_fill`, `public.build_plan` and `app.replan_week` in
`supabase/migrations/0011_planner.sql`.

## The algorithm

**a. Weeks.** Every Monday-start week (Asia/Colombo) that ends on or before the exam date. The
last of these is the final revision week; the others are study weeks.
*Deviation from the original brief:* the brief starts at next Monday. The plan also includes the
rest of the current week (capacity scaled to the days left), so a student who makes a plan on a
Wednesday can start straight away and see their answers counted.

**b. Need per chapter** (every published chapter of the chosen subjects, both grades, minus any
chapter the student removed):

| Situation | need |
|---|---|
| never attempted | 1.0 |
| accuracy ≥ 85% over ≥ 60 answers (maintenance) | 0.1 |
| otherwise | (1 − accuracy) × (0.5 + 0.5 × min(1, days since last practice / 30)) |

Accuracy uses all the student's answers in that chapter. A weak chapter practised today weighs
half as much as the same chapter left for a month.

**c. Target questions** = round(need × 100), minimum 20.

**d. Capacity.** minutes per day × 7 / 0.75 questions a week (45 s per question including reading
the feedback): 20 min → 186, 40 min → 373, 60 min → 560.

- If the total target is more than the study weeks can hold, every target is scaled down by the
  same factor (never below 10) and the plan stores `overflow_questions`, which /plan shows:
  "Your plan needs about N more questions than your time allows".
- If it is less, the work is spread evenly over the study weeks instead of front-loading.
- Weeks are filled in order. Each week's capacity is shared between the subjects in proportion to
  the work each has left, so subjects run side by side to the end and no week is one subject only.
  Inside a subject, chapters go in descending need (ties by chapter id); a chapter that does not
  fit continues the next week.

**e. Final week.** A timed Paper I (40 questions) per subject, at the student's grade when it
belongs to that subject, otherwise its highest grade, plus the five chapters with the highest
need at 20 questions each.

**f.** The previous plan is deactivated (history is kept).

**Determinism.** Same inputs, same date and same answers give the same plan (every ordering has
a tie-breaker; nothing is random).

## Done counts and "on track"

"Done" is never typed in. It is the number of the student's answers in that chapter during that
week (a Paper I item counts answers in timed papers of that grade), computed live, so a quiz
started from /plan shows up as soon as the student returns.

`behind_by` = what was planned up to today (past weeks in full, this week pro rata by day, carried
work counted once) minus what was done (capped per item at its target). Zero shows "On track".

## Every Monday (pg_cron, 00:30 Asia/Colombo)

`app.replan_week` for each active plan:

1. Stores last week's done counts in `plan_items.done_questions`.
2. Carries last week's undone chapter work into the new week, once per week, so the new week
   holds at most 150% of capacity; anything beyond that is left to step 3.
3. Rebuilds every later week from fresh need (rules b to e), minus what the new week already
   holds, so practice since the plan was made changes what comes next.

Removing a chapter (`plan_set_chapter`) drops it from this week and rebuilds the later weeks; adding
it back does the same. Answers and done counts are untouched.

The weekly email (content service `POST /admin/plan-emails`, run by
`.github/workflows/plan-email.yml` at 01:30) summarises last week and lists this week's items, with
a one-click unsubscribe link (`/unsubscribe?token=…`).

## Worked example: 12 weeks left, 20 minutes a day, Science and ICT

A new student (no answers yet) on the real content: 34 Science chapters (Grade 10 and 11) and 16 ICT
chapters, exam 13 weeks away, plan made on a Monday.

- Capacity: 20 × 7 / 0.75 = **186 questions a week**; 12 study weeks hold 2,232 questions.
- Need: every chapter is never attempted → need 1.0 → target 100 → 50 chapters × 100 = 5,000.
- Too much for the time: factor 2,232 / 5,000 = 0.446, so each chapter gets **44 questions**, and the
  plan reports an overflow of **2,768 questions**. Choosing 40 minutes a day roughly halves that.
- Filling: every study week holds 176-184 questions across 5-7 chapters. Science has about
  two-thirds of the work, so most weeks hold about 2/3 Science and 1/3 ICT; both subjects run to the
  last study week. Extract:

| Week | Total | Chapters (questions) |
|---|---|---|
| 1 | 184 | ICT G10 C1 (44), ICT G10 C2 (12), Science G10 C1 (44), C2 (44), C3 (40) |
| 2 | 184 | ICT G10 C2 (32), ICT G10 C3 (24), Science G10 C3 (4), C4 (44), C5 (44), C6 (36) |
| ... | | |
| 12 | 176 | ICT G11 C5 (8), ICT G11 C6 (44), Science G11 C13 (36), C14 (44), C15 (44) |
| Final | 180 | Paper I ICT (40), Paper I Science (40), five weakest chapters (20 each) |

- Building it takes about 70 ms for all 50 chapters (budget 200 ms; `pnpm db:perf` checks it).

**After week 1, if the student did nothing:** on Monday the 184 undone questions are carried into
week 2, but week 2 may hold at most 186 × 1.5 = 279, so 95 are carried and the rest is spread over
later weeks when they are rebuilt.

**A strong student:** a chapter at 90% over 80 answers is maintenance (need 0.1 → 20 questions);
a chapter at 50% practised three weeks ago has need 0.5 × (0.5 + 0.5 × 21/30) = 0.425 → 43
questions, and its "Why this chapter?" says "Your accuracy is 50%, last practised 3 weeks ago."
