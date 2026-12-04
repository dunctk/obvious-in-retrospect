# AI discovery research and reproducibility

These are research leads and reported methods, not evidence that this skill improves discovery. Distinguish public-model reproduction, published method, available implementation, and independently verified result.

| Research | Transferable method | Limitation |
|---|---|---|
| [AlphaEvolve (2025)](https://arxiv.org/abs/2506.13131) | Generate, evaluate, mutate and preserve candidate programs | Requires a meaningful automated evaluator; proprietary original system |
| [OpenEvolve](https://github.com/algorithmicsuperintelligence/openevolve) and [ShinkaEvolve](https://arxiv.org/abs/2509.19349) | Open evolutionary search implementations to study | Not evidence of equivalence to AlphaEvolve |
| [Autonomous disproofs of the Erdős unit distance conjecture with GPT-5.5 Pro (2026)](https://pmc.ncbi.nlm.nih.gov/articles/PMC13732072/) and [code and proofs](https://github.com/yichenhuang/unit-distance) | Separate strategy generation, execution and critical review | Public-model reproduction was prompted to disprove an already-disproved conjecture; historical answer leakage and direction information limit inference |
| [The Station (2026)](https://arxiv.org/abs/2608.23691), [code](https://github.com/dualverse-ai/station), [research dialogues](https://dualverse-ai.github.io/station_data_v2/) | Independent paths, shared literature, cumulative partial insights | Long experiments and multiple models; transcript availability is not a blanket redistribution license |
| [Advancing Mathematics Research with AI-Driven Formal Proof Search (2026)](https://arxiv.org/abs/2605.22763) | Proof sketches, formal verification and feedback-guided search | Domain-specific verifiers and difficult problems; compare simpler agents at equal budget |
| [Microsoft Research: KLS conjecture (2026)](https://www.microsoft.com/en-us/research/blog/solving-a-31-year-old-grand-challenge-in-mathematics-the-kls-conjecture/) | Explore multiple trajectories, use human expertise to select intermediate insights, investigate recursive improvement | Human-guided research, not a fully autonomous reproduction |
| [OpenAI: Navier–Stokes (2026)](https://openai.com/index/navier-stokes-solution/) | Problem variants, easier precursor problems, exchange partial insights, allocate effort adaptively | Reported proof uses an internal model and extremely large compute; do not claim independent acceptance or reproduce its scale |

## Contemporary AI case corpus

Keep separate from historical human cases. Start from the Station dialogues and Erdős reproduction artifacts; record source URL, run/model/version, date, initial problem and known answer information, visible prompts, intermediate outputs, experiments, failed paths, verified results, parent contributions, evidence grades and rights. Never infer hidden chain of thought from outputs. Record whether a claimed operation is directly visible or an analyst interpretation. Prefer links and original paraphrases to copying transcript text; check source-specific licenses.

Candidate new reasoning operator: recursive amplification (apply an improvement mechanism repeatedly under conditions that preserve its invariant). Research the KLS case and prior art before promoting it to the numbered operator library. Cumulative search is a workflow, not necessarily a historical discovery operator.
