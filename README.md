# Obvious in Retrospect

*Discover what will seem obvious tomorrow.*

![AI-generated illustration of Richard Trevithick and his early steam engine emerging from darkness in amber and cobalt light](assets/obvious-in-retrospect-cover.jpg)

## Install

```bash
npx skills add dunctk/obvious-in-retrospect
```

Then ask your agent to use `$obvious-in-retrospect` to investigate an unsolved problem.

## The engine that changed the question

In the late eighteenth century, steam engines were already transforming industry. James Watt's separate condenser had made them more economical, but the engines used to pump water from Cornish mines were still substantial stationary machines.

Richard Trevithick explored a different possibility. By using steam at much higher pressures, an engine could produce useful power in a smaller space. In some designs, the steam could exhaust directly into the atmosphere, dispensing with the separate condenser.

This changed what a steam engine could be used for. Instead of bringing work to a stationary engine, it became possible to take the engine to the work.

In 1802, Trevithick and Andrew Vivian patented their high-pressure engine designs. On 21 February 1804, at the Penydarren ironworks in South Wales, Trevithick's locomotive hauled ten tons of iron and a group of passengers along the tramroad to Abercynon. It was the first authenticated railway journey by a steam locomotive.

The experiment also revealed a new obstacle: the iron rails could not reliably withstand the engine's weight. Demonstrating a possibility and making it commercially practical were different engineering problems.

Looking back, the idea of putting a compact steam engine on wheels seems almost inevitable. But it required someone to explore a different trade-off between power, size, weight and efficiency, and then build a machine to test it.

That is the question at the heart of this project: **Can we learn to discover possibilities that will seem obvious once someone demonstrates them?**

We call the candidate reasoning pattern illustrated here *objective-function switching*: when an established technology is optimised for one purpose, investigate what becomes possible if it is optimised for another.

This is our interpretation of the engineering history, not a claim to have reconstructed Trevithick's private thoughts. Earlier high-pressure designs and the contributions of Vivian and other engineers also matter.

Sources: [Science Museum Group, high-pressure engine and boiler](https://collection.sciencemuseumgroup.org.uk/objects/co51033), [Museum Wales, Penydarren locomotive](https://museum.wales/collections/online/object/3725ef7b-e7b3-3490-97df-8a54c0f475ff/), [Museum Wales, historical reconstruction](https://museum.wales/blog/1012/).

## What is this?

An open-source experimental Agent Skill for systematic invention and discovery. It combines a growing library of historical breakthroughs with distilled, executable reasoning principles, called discovery operators.

We want AI agents to use these operators to generate technically plausible, useful and testable hypotheses, rather than simply brainstorm familiar ideas.

## How the skill works

The historical operator library supplies transformations such as objective switching, causal reversal and constraint separation. An optional experimental exploration mode adapts attractor mapping, verbalized sampling, asymmetric novelty and reproducible selection from [Creative Multiverse](https://github.com/marketingskills/creative-multiverse), with a simple operator/dimension coverage ledger inspired by quality-diversity research. Conventional solutions remain as baselines. All hypotheses must pass the same evidence, prior-art, feasibility and falsification gates.

The exploration script uses Python 3.9+ and the standard library only. See [the exploration workflow](references/exploration.md) for a runnable input example. Run tests with `python3 -m unittest discover -s tests -v`. Sampling explores model outputs; it does not directly access latent representations or prove novelty.

For harder problems, an optional cumulative discovery mode builds on partial findings from separate research paths. It combines independent strategy passes, shared research notes, cross-pollination, simpler precursor problems and budgeted verification. A single agent can run the workflow; multiple agents and automated evolutionary search are optional. See [cumulative discovery](references/cumulative-discovery.md).

An optional [cognitive annealing mode](references/cognitive-annealing.md) alternates broad associative exploration with explicit assumption-restoration and rigorous evaluation. It is inspired by research on creative cognition and simulated annealing, not a model of psychedelic effects or a literal optimization algorithm.

## Start here

- [SKILL.md](SKILL.md): the portable agent workflow.
- [Operator library](references/operators.md): candidate reasoning procedures.
- [Historical corpus](references/cases.jsonl): structured seed cases and research leads.
- [Evidence protocol](references/evidence.md): primary sources, uncertainty and contribution standards.
- [Experimental exploration](references/exploration.md): seeded sampling and discovery-space coverage.
- [Cumulative discovery](references/cumulative-discovery.md): research ledger, cross-pollination and verification.
- [Cognitive annealing](references/cognitive-annealing.md): staged exploration and cooling audit.
- [Evaluation plan](benchmarks/README.md): matched baselines and independent validation.

## Research principles

Study contemporaneous notebooks, letters, patents and experimental records where possible. Record what was known before each breakthrough, competing approaches, failures and alternative explanations. Compare our operators with established methods such as TRIZ. Distinguish documented history from analyst interpretation.

Our north star is independently validated novel and useful hypotheses generated using the skill, with measured improvement over matched unassisted agents.

## Status and licence

Early research prototype. Candidate operators are not yet validated. Historical seed cases are research leads, not a verified corpus.

MIT licensed. Third-party archival materials retain their own rights.

## Research and references

### Modern AI-assisted mathematical discovery

- [AlphaEvolve: A coding agent for scientific and algorithmic discovery (2025)](https://arxiv.org/abs/2506.13131) — evolutionary generation and objective evaluation. Open implementations to investigate: [OpenEvolve](https://github.com/algorithmicsuperintelligence/openevolve) and [ShinkaEvolve](https://arxiv.org/abs/2509.19349).
- [Autonomous disproofs of the Erdős unit distance conjecture with GPT-5.5 Pro (2026)](https://pmc.ncbi.nlm.nih.gov/articles/PMC13732072/) — a public-model brainstorm, execute and review workflow. [Code and proofs](https://github.com/yichenhuang/unit-distance). The task was framed as a disproof after the original result, which limits novelty conclusions.
- [Autonomous Mathematical Discovery in an Open-World Multi-Agent Environment (The Station, 2026)](https://arxiv.org/abs/2608.23691) — shared literature and cumulative independent research. [Source code](https://github.com/dualverse-ai/station) and [research dialogues](https://dualverse-ai.github.io/station_data_v2/).
- [Advancing Mathematics Research with AI-Driven Formal Proof Search (2026)](https://arxiv.org/abs/2605.22763) — feedback-guided formal proof search and objective verification.
- [Microsoft Research: Solving the KLS conjecture (2026)](https://www.microsoft.com/en-us/research/blog/solving-a-31-year-old-grand-challenge-in-mathematics-the-kls-conjecture/) — parallel research trajectories, human guidance and recursive improvement.
- [OpenAI: On the Navier–Stokes Millennium Prize Problem (2026)](https://openai.com/index/navier-stokes-solution/) — problem variants, precursor problems and exchange of partial insights; the reported result used an internal model and substantial compute, not a directly reproducible recipe.

### Exploration and inventive reasoning

- [Creative Multiverse](https://github.com/marketingskills/creative-multiverse) — attractor mapping, asymmetric exploration and mechanical selection.
- [Verbalized Sampling](https://arxiv.org/abs/2510.01171) — prompt-level distributional exploration.
- [Illuminating search spaces with MAP-Elites](https://arxiv.org/abs/1504.04909) — quality-diversity search inspiration.

See [research notes and reproducibility limits](references/ai-discovery-research.md). These studies inspire our methods; they do not establish that our skill improves discovery outcomes.

### Creative cognition and annealing

- [Psychedelic agents in creative problem-solving (1966)](https://pubmed.ncbi.nlm.nih.gov/5942087/) — early exploratory study with limited controls.
- [REBUS and the Anarchic Brain (2019)](https://pmc.ncbi.nlm.nih.gov/articles/PMC6588209/) — theoretical relaxation of high-level priors.
- [Updating the dynamic framework of thought (2020)](https://pubmed.ncbi.nlm.nih.gov/32160951/) — creative generation and evaluation.
- [Spontaneous and deliberate creative cognition during and after psilocybin exposure (2021)](https://www.nature.com/articles/s41398-021-01335-5) — subjective insight and deliberate performance may diverge.
- [LSD and creativity (2022)](https://pubmed.ncbi.nlm.nih.gov/35105186/) — novelty and semantic distance versus utility and convergent thinking.
- [Psychedelics as potential catalysts of scientific creativity and insight (2022)](https://doi.org/10.1177/20503245221097649) — exploratory review.
- [An integrated theory of false insights and beliefs under psychedelics (2024)](https://pmc.ncbi.nlm.nih.gov/articles/PMC11332244/) — risk of treating felt insight as truth.
- [Optimization by simulated annealing (1983)](https://doi.org/10.1126/science.220.4598.671) — inspiration for staged exploration and selection.

These are research inspirations, not evidence that the AI protocol works or advice about substance use. See [the cognitive annealing protocol](references/cognitive-annealing.md) for limitations.
