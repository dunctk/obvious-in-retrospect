# Experimental discovery-space exploration

This optional workflow adapts [Creative Multiverse](https://github.com/marketingskills/creative-multiverse) (MIT, by the same project creator), [Verbalized Sampling](https://arxiv.org/abs/2510.01171) and the coverage idea of [MAP-Elites](https://arxiv.org/abs/1504.04909). It is not a full MAP-Elites implementation, and no direct access to model latent representations or measured invention gain is claimed.

## 1. Lock facts and map attractors
Record evidence, hard constraints, beneficiary, objective, budget and success criteria. List at least three conventional solution mechanisms and their shared assumptions; retain these as comparison baselines. Do not prohibit a mechanism merely because it is familiar. Identify revisable assumptions separately from facts and hard constraints.

## 2. Explore different cells
Use the historical [operator library](operators.md) as the transformation vocabulary. Cross operator IDs O01–O11 with dimensions assumption, objective, mechanism, architecture, application, domain. Only consider meaningful combinations; 66 possible cells are bookkeeping, not a measure of all possible inventions. Track which cells are selected, investigated, rejected or promising. Empty cells prompt exploration, not compulsory filling.

Generate at least five distinct candidate paths spanning relevant cells. Each candidate contains the locked fact IDs, challenged assumption, operator, dimension, transformation, mechanism, required conditions, possible disconfirmation, and a model-verbalized typicality estimate (how likely a conventional model is to suggest it, NOT how likely it is to work). These estimates are uncalibrated prompt-level signals; never present them as empirical probabilities or use them for scientific/financial risk. Do not change facts to achieve low typicality. Deduplicate mechanisms semantically, not just by labels; use a different model or reviewer where practical.

## 3. Seeded selection
Start with threshold 0.20 for mild divergence, 0.10 for stronger divergence, 0.05 for aggressive exploration. These are experimental settings, not validated optima. Select 3 paths by default and retain conventional baselines separately. Fix the seed and investigation budget before ranking. Reject only hard constraint failures, semantic duplicates or incoherent mechanisms before sampling; uncertainty is not itself a hard failure. Record reasons. The script prioritizes less-visited cells, breaks ties with a seeded hash, and does not rank by typicality inside the eligible set.

Input example (abbreviated; real sessions include >=5 candidates and the additional reasoning fields above):

```json
{
  "seed": "problem-001",
  "threshold": 0.1,
  "count": 1,
  "ledger": [],
  "candidates": [
    {"id":"p1","operator":"O01","dimension":"objective","mechanism":"Optimize power per unit mass","typicality":0.04,"hard_constraints_pass":true,"baseline":false},
    {"id":"p2","operator":"O02","dimension":"architecture","mechanism":"Separate conflicting processes","typicality":0.07,"hard_constraints_pass":true,"baseline":false}
  ]
}
```

```bash
python3 scripts/explore.py sample session.json > selection.json
python3 scripts/explore.py coverage session.json
python3 -m unittest discover -s tests -v
```

Run from the skill root, or resolve scripts relative to it. Use - for stdin. Append ledger_additions to the session ledger and retain the original candidates, exclusions and seed. Update selected records in place with status and reason/evidence locator as investigation proceeds; do not reuse IDs or erase rejected paths. Coverage is a simple visit ledger, not quality scoring. A shortfall is explicit: generate new distinct candidates or record a deliberate threshold change, never silently widen it. If execution is unavailable, disclose that selection is not mechanical; use user-selected IDs or the standard workflow instead.

## 4. Asymmetric novelty and protected investigation
For each sampled path, concentrate novelty in one causal transformation; support it with established facts and mechanisms. Develop follow-up choices conditional on the selected transformation, not unrelated novelty. Keep an immutable record of the initial mechanism and a small fixed research budget per path; do not silently substitute a familiar solution. End early only for documented hard constraints, disconfirmation, duplication or safety. A revised mechanism gets a new ID with a link to its parent.

## 5. Consequence cascade
If the hypothesis holds, what changes physically/technically, economically, operationally and socially (where applicable)? What second-order applications or constraints follow? Each consequence must follow from a stated mechanism and be labeled as a hypothesis until evidenced. Investigate bottlenecks, costs, failure modes and newly enabled applications. Keep this causal chain visible during revision.

## 6. Independent validation
Return to the main skill's prior-art, feasibility and falsification gates. Compare against conventional baselines. Have independent reviewers assess usefulness, mechanism, novelty uncertainty, evidence and testability without seeing typicality or selection arm where possible. Do not treat rarity or coverage as proof of novelty. Produce a measurable experiment, stopping rule and disconfirming evidence for each surviving hypothesis. Report failures as well as successes.

## Output
Return strongest testable hypotheses, baseline comparison, experiment plan and uncertainty. Include an audit artifact with assumptions, attractors, candidate mechanisms, seed, thresholds, selected/rejected IDs, visit counts, evidence and reasons when requested or for benchmark runs. No automatic external experiments or commitments.
