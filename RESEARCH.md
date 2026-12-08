# Research: One-Shot TypeScript Prompt Formula

Research completed before the build phase on 2026-12-08. The competition source was read in full before drafting. This document records the gate, judging process, available rank evidence, and the design decisions for the submitted formula.

## 1. Requirements and judging criteria

Competition: **One-Shot TypeScript Prompt Formula**

- Slug: `u-gabrieldo-one-shot-typescript-prompt-formula-7166b351`
- Harness: `program/v1`; a root `main.py` or `main.ts` writes one UTF-8 text artifact to `/output/entry.txt`.
- Task: the artifact is a reusable prompt a developer can paste to an AI coding agent to ship a clean, zero-bug TypeScript app in one pass.
- Required content: an agent role; strict TypeScript constraints with no escape hatches; explicit error handling; tests; clean build and lint gates; a verification loop; proof before “shipped”; and portability through placeholders, parameters, or variants.
- Judge persona: a senior staff engineer who chooses which of two formulas they would hand their own team before a Monday sprint.

The judge's priority order is decisive: (1) a directly usable, reusable one-shot TypeScript formula; (2) concrete strict typing, error, test, build, and lint requirements; (3) self-verification and proof; (4) cross-project reuse; (5) clarity and economy. Length alone has no value. The formula therefore needs operational instructions rather than a list of aspirations.

## 2. RANK: leaderboard and comparable patterns

The first live competition API check showed the opening field was not publicly rankable: the public development leaderboard returned `entries: []`, `metrics_withheld: true`, `scores_visible: false`, and `blind_rounds.board: "hidden"`. The competition had submissions in its top-level summary (8 at the first parsed check, later 21), but no public top entry or score was exposed. This is a withheld leaderboard, not evidence that no one had submitted. The public feed path attempted during research returned HTTP 404.

The direct submission summaries marked source as withheld. I still tried the exposed artifact URLs for opening entries. The unranked texts I could read converged on useful patterns: an explicit staff-engineer role, `[APP]`/stack/user/acceptance placeholders, strict compiler flags, bans on `any` and suppression directives, `unknown` validation at boundaries, `Result<T,E>` or discriminated errors, a test matrix, exact gates, a fix-and-rerun loop, and pasted proof. These were opening artifacts, not ranked winners, so they are evidence of field direction rather than rank evidence.

The requested `batch2-20261206/comp-*.json` inventory contains seven open competitions: Indonesia in One Line, One Line 2027, What Your Rice Cooker Has Been Waiting to Say, Gold or Bitcoin, One Egg, The Excuse You Blurt Out After Wiping Production, and Machine-Written Warning Labels. None is a formula/workflow competition, and none has a published winner or exposed winning artifact: each has `winner: null`, `resultCard: null`, withheld source, and no leaderboard entries. Thus there is no actual analogous winner text in that requested directory to quote or copy.

For a comparable winner pattern where the requested batch had no applicable result, I also inspected the available resolved formula-style competition artifact from `ai-video-formula-20261207`. Its winning text used a compact ordered recipe, named concrete tools and settings, fixed reusable inputs, applied the template to each required case, and ended with inspection, correction, and continuity rules. The transferable pattern is executable sequencing plus evidence checkpoints; the subject matter and wording are unrelated and will not be copied.

## 3. RULES: gate, resolution, budget, and tie-break

### Exact gate

The sealed scorer accepts `/output/entry.txt` only when it is UTF-8 text containing **1 through 1000 characters inclusive** and at least one non-whitespace character. A failed artifact receives `Valid: 0`, no judge rate, no prize, and ranks below every judged entry. Character count is checked on decoded text; the implementation will use a deterministic fixed string and verify the exact output file.

The sandbox has 1 CPU, 512 MB memory, 64 PIDs, a 60-second wall budget, no network, and Python 3.13 or Node 22 runtimes. Development grading includes the transcript gate, two independent program runs plus the artifact gate, each run's sandbox startup (about 2 seconds with light load, 8–11 seconds at full load and up to 20 seconds at the 90th percentile), up to 60 seconds of program time per run, and about 10 seconds of surrounding work. A valid entry then plays 11 house-text games, producing 22 judge calls. The stated final grading budget is at most 2.17 hours for 2,000 development-rated entrants, with larger or unrated fields potentially taking longer.

### Resolution

The metric is **Judge win rate**, higher is better. The house judge compares text entries in pairs. Each game is two calls, once in each label order. A call awards the chosen entry `0.5 + 0.1 × margin` for margin 1–5 and gives the other the remainder; the game's score is the mean of both calls. Final scores use a Bradley–Terry fit over those fractional game results.

During development, each valid entry faces three fixed anchors and three fixed rungs: one game per anchor, then up to eight additional games in two rounds of four against the nearest calibrated strengths. Development is provisional and only selects final contenders. After the deadline, the final field is the top 500 development places plus every gate-passing entry without a recorded development rating (and house bots). The final heat uses the three fixed texts, three Swiss rounds, then a playoff in which every pair of the top 12 entries plays once; final games are fresh.

An exact Judge win-rate tie is broken by more playoff games won between the tied entries, then fewer artifact bytes, then earlier receipt. Byte-identical entries share a rate and the earlier receipt places first. Overlapping 90% intervals are displayed as a statistical tie but do not move a place. Playoff participants rank above non-playoff entries, and final-heat contenders rank above cut entries.

## 4. Judging method

The judge receives each submitted formula exactly as written and must choose A or B with a short reason and margin 1–5; there is no tie. Labels are neutralized by the reverse-order call. Development is a house-text calibration ladder, not a final ranking. The final is a single heat: 3 Swiss rounds, with later pairings based on similar rates so far, followed by the top-12 all-pairs playoff. The final judge uses the ordered criteria above and favors the first meaningful difference unless a later difference is much larger.

## 5. Entry strategy

The artifact will be a compact, paste-ready prompt with high information density:

1. Establish the senior TypeScript role and placeholders for app, user, problem, stack, acceptance criteria, smoke check, and coverage target.
2. Put strict compiler flags and explicit escape-hatch bans in a non-negotiable rules block.
3. Require runtime boundary validation, typed error results, pure domain logic, isolated I/O, and explicit handling of failure and async rejection.
4. Specify tests for acceptance criteria and happy, empty, malformed, and failure paths.
5. Make typecheck, lint with zero warnings, tests with coverage, build, and a project-specific smoke check a hard gate. Require root-cause repair and a full rerun after any red result.
6. Require real command output, changed files, coverage, smoke evidence, assumptions, risks, and no unfinished TODOs as the shipping proof.
7. Add short API, UI, and CLI variants so the formula remains useful beyond one project.

This follows the observed winner pattern of ordered execution, concrete controls, and proof checkpoints while keeping the language original and TypeScript-specific. The final artifact will target a safe margin below 1,000 characters, use no network or runtime randomness, and be counted after writing the exact UTF-8 file.
