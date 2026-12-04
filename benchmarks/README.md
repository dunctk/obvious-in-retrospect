# Evaluation plan (proposed, not run)

North star: independently validated useful novel hypotheses attributable to the skill, versus matched unassisted agents.

## Experiment
Compare (A) same model without skill, (B) same model with standard TRIZ guidance, (C) same model with this skill, (D) same model with operators but no historical examples. Match tool access, token budget, time, problem inputs and sampling settings. Pre-register metrics and use blinded independent reviewers.

Historical replay uses dated inputs available before the breakthrough, strips identifying clues where possible and excludes the target case from the supplied library. Existing models may already know the answer; historical replay is a diagnostic only, never proof of novelty. Include failed cases, distractors, held-out domains and genuinely new unsolved problems.

Score each hypothesis separately for mechanistic plausibility, practical usefulness, evidence quality, prior-art overlap, specificity, testability and cost of falsification. Track invalid ideas and duplicate rate. Review inter-rater agreement. Do not claim improvement before measured results.

## Exploration ablation

Keep A (unassisted), B (TRIZ), C (standard skill), D (operators without historical examples). Add E (same standard skill with experimental exploration), F (Creative Multiverse-inspired sampling without historical operators) and optional E variants removing attractor mapping, tail threshold, coverage preference or protected investigation. Match budgets, access and model; pre-register seeds, thresholds (0.20/0.10/0.05), number of sampled paths and stopping rules. Do not select thresholds after observing test outcomes. Blind reviewers to arm and typicality estimates. Measure distinct mechanism count, feasible and useful hypothesis yield per budget, prior-art duplication, disconfirmation rate, coverage of meaningful cells, and downstream test results. Coverage and rarity are diagnostic only. Include failed cases and publish negative results. No exploration superiority is assumed.

## Cumulative discovery ablation

Compare standard and exploration-enabled skill with a simple brainstorm–execute–review loop, then with the cumulative ledger, problem variants, cross-pollination and adaptive effort. Match total budget, tools, model and verification reserve. Include independent passes without exchange as a control, plus a no-history condition. Count objectively verified partial and final results, distinct mechanisms, failed paths, evidence-backed synthesis, cost and review failures. Report whether a synthesis contributed a new mechanism rather than merely restating its parents. Keep known-answer reproductions separate from prospective open problems. Do not equate code tests or ledger validation with discovery performance.

## Cognitive annealing ablation

Compare existing exploration at equal budget with staged assumption relaxation, representation shifts and cooling. Include fixed-typicality sampling as a control and ablate relaxation and representation changes separately. Pre-register seeds, thresholds, budgets and criteria. Blind reviewers to novelty language and sampling history. Measure distinct mechanisms, evidence-supported useful hypothesis yield, constraint violations, false insights, prior-art duplication, conditional claims incorrectly promoted and downstream verification outcomes. Treat the neuroscience as inspiration only; do not infer biological equivalence or validated efficacy from unit tests.

## Milestones
1. Twelve claim-level verified cases with independent review and negative controls.
2. Pilot matched comparison on held-out challenges; publish prompts, scoring rubric and all outcomes.
3. Prospective experiments with real problems and independent novelty/feasibility checks.
4. Revise or remove operators with no demonstrated value.
