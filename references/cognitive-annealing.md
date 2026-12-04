# Cognitive annealing (experimental)

An optional exploration protocol inspired by research on creative cognition, relaxed priors and simulated annealing. This is a staged prompt-level search heuristic, not a simulation of a psychedelic state, a biological model, a literal simulated-annealing algorithm or a recommendation about drug use.

## 1. Preparation
Use the standard skill to lock the problem, facts with evidence, hard constraints, baselines, success metrics and authorized budget. Classify beliefs as established fact, hard constraint, revisable assumption or soft preference. Only the last two may be provisionally relaxed. Identify at least three conventional attractors. Write the lock before divergence; keep it unchanged throughout a cycle. Correct a genuinely erroneous fact only by ending this cycle, documenting the evidence and starting a new lock.

## 2. Relaxation
Explicitly name one revisable assumption or preference to suspend per path, or none for a representation-only change. Record what happens if its opposite, absence or alternative is considered. Do not ignore safety, law, physical limits, user requirements or evidence. Uncertain propositions remain hypotheses.

## 3. Association (hot)
Generate >=5 distinct candidate mechanisms. Map the problem into two or more materially different representations (e.g. graph, geometry, mechanics, economics, biology or information flow). Seek remote-domain analogies, explicitly mapping source entities, relations, invariants and mismatch conditions. Apply historical operators, especially structural equivalence, objective switching and knowledge transfer. Use the existing seeded exploration sampler at an experimental threshold of 0.05; optionally compare 0.10. These are uncalibrated typicality thresholds, not API temperature or feasibility probability. Prefer one novel causal transformation anchored in established knowledge. Do not reward semantic distance for its own sake.

## 4. Cooling
Return each sampled mechanism to its original problem representation. State exactly which source-domain relations transfer and which do not. Restore every provisionally relaxed assumption as a check: either the candidate works under it, or evidence supports replacing it, or the hypothesis remains conditional/unverified. Restore soft preferences in the fitness comparison; never silently discard them. Evaluate costs, contradictions, constraints, prior art, counterexamples and first/second-order consequences. Preserve the mechanism and record failures; do not silently substitute a familiar solution. A staged narrowing of exploration is inspired by annealing; do not claim a Metropolis acceptance rule or measured optimum.

## 5. Verification
Use the standard skill's evidence gates and, when suitable, the cumulative discovery ledger. Predefine discriminating tests and stopping rules. Reserve independent verification effort before exploration. A reviewer should see the hypothesis and evidence without its typicality, novelty rhetoric or sampling history when possible. Treat a compelling explanation as no stronger than its evidence. A conditional result cannot be presented as a verified discovery. Return surviving hypotheses, comparison with conventional baselines, falsification plan and unresolved uncertainty.

## Optional repeat
If budget permits, start a new cycle focused on a documented unresolved bottleneck; retain prior rejected paths. Do not repeatedly reheat just because a conclusion is unwelcome.

## Machine-readable cycle
Use the existing exploration sampler for mechanical selection and the cumulative ledger for effort accounting. The lightweight annealing validator below checks the assumption lock and restoration audit; it does not select ideas or verify their truth.

Input example:
```json
{
  "lock": [
    {"id":"F1","kind":"fact","text":"Existing measurements are fixed"},
    {"id":"C1","kind":"hard_constraint","text":"No unauthorized external experiments"},
    {"id":"A1","kind":"assumption","text":"The system must be stationary"}
  ],
  "paths": [
    {"id":"P1","relaxed":["A1"],"representations":["mechanical","economic"],
     "mechanism":"Optimize power per unit mass",
     "checks":[{"id":"A1","status":"conditional","reason":"Mobility requires a separate load test"}],
     "outcome":"conditional"}
  ]
}
```
```bash
python3 scripts/anneal.py cycle.json
```

The example is illustrative, not a historical reconstruction. Allowed check statuses: restored (works with original condition), replacement_supported (requires evidence locators), conditional, rejected. Each path must audit exactly the relaxed IDs and provide at least two distinct representations. Outcomes: conditional, candidate, rejected. Candidate means ready for testing, never verified. A path with a conditional or rejected check cannot be marked candidate. The script checks structure only; an agent must check the actual content against the immutable lock and verify cited evidence. If execution is unavailable, perform the audit manually and disclose this.

## Research basis
- Harman et al. (1966), early uncontrolled creative problem-solving study: [PubMed](https://pubmed.ncbi.nlm.nih.gov/5942087/).
- Carhart-Harris & Friston (2019), [REBUS and the Anarchic Brain](https://pmc.ncbi.nlm.nih.gov/articles/PMC6588209/): theoretical account of relaxed high-level priors, not a proven equivalence to LLMs.
- Girn et al. (2020), [Updating the dynamic framework of thought: Creativity and psychedelics](https://pubmed.ncbi.nlm.nih.gov/32160951/): conceptual distinction between generation and evaluation.
- Mason et al. (2021), [Spontaneous and deliberate creative cognition during and after psilocybin exposure](https://www.nature.com/articles/s41398-021-01335-5): subjective insight and task performance can diverge.
- Wießner et al. (2022), [LSD and creativity](https://pubmed.ncbi.nlm.nih.gov/35105186/): reported higher novelty and semantic distance alongside lower utility and convergent thinking.
- [Psychedelics as potential catalysts of scientific creativity and insight (2022)](https://doi.org/10.1177/20503245221097649): exploratory review; rigorous evidence remains limited.
- [An integrated theory of false insights and beliefs under psychedelics (2024)](https://pmc.ncbi.nlm.nih.gov/articles/PMC11332244/): theoretical warning against treating felt insight as truth.
- Kirkpatrick, Gelatt & Vecchi (1983), [Optimization by simulated annealing](https://doi.org/10.1126/science.220.4598.671): computational inspiration, not an implemented optimizer.

No cited study demonstrates that this protocol improves AI discovery. Historical anecdotes about psychedelics are not causal evidence; do not add them as verified discovery cases without primary-source support.
