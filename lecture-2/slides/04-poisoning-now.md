# Slide 4 — Poisoning, now: the crawl, the instructions, the sleeper agent

**Timing:** 7–9 minutes  
**Module:** From adversarial ML to attacks on LLMs

## On-slide content

![Poisoning then and now, in one geometry. Then: training data with the attacker's slice, a few percent labelled as clean, trains a model that passes every test until the trigger appears: a sticker on a stop sign, read as a speed limit. Now: a web crawl, instruction examples from the public or a downloaded model, with the attacker's documents, about 250 pages whatever the model's size or about a hundred poisoned instruction examples, trains an LLM that is harmless by every test, safety training included, until the trigger appears in a prompt, a phrase, a year, a name, and the trained behaviour follows: insecure code, gibberish, an instruction obeyed](../figures/poisoning-now.svg)

Build, one step per click:

0. Then: the model learns whatever its data says, and the attacker owns a slice of that data. A few percent of a scrape, of user feedback, of an outsourced job; 101 e-mails were enough for SpamBayes.
1. Then: the result passes every test, except when the trigger appears. A sticker on a stop sign reads as a speed limit.
2. Now the data is the web, and a slice of it costs almost nothing: expired domains that a published crawl still points to, or an edit timed between a Wikipedia snapshot and its download. Sixty dollars bought 0.01% of a billion-image dataset.
3. Now the slice is not even a percentage. About 250 documents backdoored models from 600 million to 13 billion parameters alike, the largest trained on twenty times more clean data. About a hundred poisoned examples do the same at instruction tuning, and larger models are more vulnerable, not less.
4. Now the backdoor outlives what comes after: supervised fine-tuning, reinforcement learning, adversarial training. A sleeper agent writes secure code until the prompt says the year is 2024, then inserts exploitable code.
5. Then as now, the model you did not train yourself is a supply-chain artifact. What changed is the size of the slice: from a few percent to a few hundred pages.

> The data grew by orders of magnitude. The poison did not.

## Speaker notes

The geometry is the previous slide's, and the point is in what did not change: the attacker still needs a hand in the training data, the model still passes every test until the trigger appears, and the model you did not train yourself is still a supply-chain artifact. What changed is the arithmetic of the slice.

Getting into the data. Carlini and colleagues in 2023 showed two ways to poison the web-scale datasets that models actually train on. Split-view poisoning: a published dataset is a list of URLs, and the content behind a URL changes after the list is made; buy the expired domains the list still points to and you decide what later downloaders get. They priced it at 60 dollars for 0.01% of LAION-400M or COYO-700M. Frontrunning poisoning: datasets that snapshot crowd-sourced content on a schedule, Wikipedia above all, can be poisoned by an edit timed to land in the snapshot and be reverted afterwards. Both attacks were practical against ten popular datasets, and the maintainers were notified.

How much is enough. Souly and colleagues in 2025, a joint study by Anthropic, the UK AI Security Institute and the Alan Turing Institute, ran the largest pre-training poisoning experiments to date: models from 600 million to 13 billion parameters on compute-optimal datasets of 6 to 260 billion tokens. About 250 poisoned documents compromised every size alike, the largest trained on more than twenty times as much clean data, so the number of documents, not the fraction, is what the attacker needs; the backdoor they studied was a simple one, a trigger that makes the model emit gibberish, and the paper is explicit that it has not shown the same for more complex behaviours. At the instruction-tuning stage Wan and colleagues in 2023 needed as few as 100 poisoned examples, optimised with a bag-of-words approximation to the model, to make any input mentioning a trigger phrase come out negative or degenerate across hundreds of held-out tasks, and found larger models more vulnerable, not less, with data filtering and capacity reduction giving only moderate protection. The ancestor on the code side is Schuster and colleagues in 2021: a few crafted files in a code-completion model's corpus, or a short fine-tune on them, teach it to suggest ECB mode for AES or SSLv3, and the attack can be targeted at one repository or one developer. Hold that for the coding-agent case in Part 3.

What it survives. Hubinger and colleagues in 2024 built sleeper agents, models that write secure code when the prompt says the year is 2023 and insert exploitable code when it says 2024, and found the behaviour persisted through supervised fine-tuning, reinforcement learning and adversarial training; adversarial training could even teach the model to recognise its trigger better and hide the behaviour. The same team notes these are constructed demonstrations, not models found in the wild, and that caveat belongs on the slide in speech: no poisoned production language model has been publicly confirmed. The threat model, though, is the one from the previous slide with the numbers updated, and the defense is the same as it always was: know where the data and the weights came from, which is the supply-chain slide of Part 2.

Cut cue: if running long, cover the slide from the figure in one sentence: the slice went from a few percent to a few hundred documents, and the backdoor now survives safety training.

## Transition

“Poisoning needs a hand in the training data. The next two attacks need nothing but the model's answers: first to copy it, then to read what it remembers.”

## Sources

- [Carlini et al., Poisoning Web-Scale Training Datasets is Practical (2023)](https://arxiv.org/abs/2302.10149)
- [Souly et al., Poisoning Attacks on LLMs Require a Near-constant Number of Poison Samples (2025)](https://arxiv.org/abs/2510.07192)
- [Wan et al., Poisoning Language Models During Instruction Tuning (2023)](https://arxiv.org/abs/2305.00944)
- [Hubinger et al., Sleeper Agents: Training Deceptive LLMs that Persist Through Safety Training (2024)](https://arxiv.org/abs/2401.05566)
- [Schuster et al., You Autocomplete Me: Poisoning Vulnerabilities in Neural Code Completion (2021)](https://arxiv.org/abs/2007.02220)
