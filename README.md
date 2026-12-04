# Obvious in Retrospect

*Discover what will seem obvious tomorrow.*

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

## Start here

- [SKILL.md](SKILL.md): the portable agent workflow.
- [Operator library](references/operators.md): candidate reasoning procedures.
- [Historical corpus](references/cases.jsonl): structured seed cases and research leads.
- [Evidence protocol](references/evidence.md): primary sources, uncertainty and contribution standards.
- [Experimental exploration](references/exploration.md): seeded sampling and discovery-space coverage.
- [Evaluation plan](benchmarks/README.md): matched baselines and independent validation.

## Research principles

Study contemporaneous notebooks, letters, patents and experimental records where possible. Record what was known before each breakthrough, competing approaches, failures and alternative explanations. Compare our operators with established methods such as TRIZ. Distinguish documented history from analyst interpretation.

Our north star is independently validated novel and useful hypotheses generated using the skill, with measured improvement over matched unassisted agents.

## Status and licence

Early research prototype. Candidate operators are not yet validated. Historical seed cases are research leads, not a verified corpus.

MIT licensed. Third-party archival materials retain their own rights.
