# Slide 2 — Attacking the model is not new: four attacks, then and now

**Timing:** 2–5 minutes  
**Module:** From adversarial ML to attacks on LLMs

## On-slide content

Adversarial machine learning predates LLMs by almost two decades. Every stage of a learned model has been attacked.

![Where the classic attacks enter a learned model: poisoning and evasion write into the pipeline, extraction and inference read its answers](../figures/attack-map.svg)

*Where the classic attacks enter a learned model: poisoning and evasion write into the pipeline; extraction and inference read its answers*

Build, one step per click:

0. A learned model is a pipeline: data in, training, a model, predictions out. Four places to attack it, and each attack has a classic form and a current one.
1. Poison the data, and the model learns a blind spot or a backdoor (2008). Today the data is a web crawl or an instruction set, and the backdoor survives safety training.
2. Read enough predictions, and you can copy the model (2005). Today the copy is a production model's layer, or its prompt, read through the API.
3. Read the predictions differently, and you learn what it was trained on (2014). Today the model repeats its training text verbatim, chat models included.
4. Perturb the input, and the model answers wrong (2004). Today the perturbation is a suffix or an image, and the wrong answer is the attacker's instruction, obeyed.

> The model was always manipulable — through its data, its inputs, and its outputs.

## Speaker notes

One point: attacks on learned models are old, and they were born in security. The first evasion attacks were against statistical spam filters: Dalvi and colleagues in 2004, Lowd and Meek in 2005, adding "good words" to spam until the filter passed it. Barreno and colleagues wrote the taxonomy in 2006 — attacks on the training data versus attacks on the inputs — and it still organizes the field. Then the dates on the diagram: a spam filter poisoned in 2008, adversarial examples for deep networks in 2013 and 2014, faces inverted from a classifier in 2015, models stolen through their APIs in 2016, membership inference and the first backdoored networks in 2017. The slides that follow take the arrows by where the attacker stands — in the training data; at the answers, first to copy the model and then to read what it remembers; and at the input — each classic attack with the original paper's figure, then its current form against language models.

The diagram's organizing idea: where in the pipeline the attacker stands. Poisoning needs a hand in the training data. Evasion needs only the input. Extraction and inference need nothing but the model's answers.

Cut cue: if running long, the two "learn a secret" attacks (slides 4 and 5) can be covered from this map in one sentence each. Poisoning and evasion (slides 3 and 6) cannot be cut; the rest of the lecture leans on them.

## Transition

“Take them one at a time, starting where the model starts: its training data.”

## Sources

- [Dalvi et al., Adversarial classification, KDD (2004)](https://doi.org/10.1145/1014052.1014066)
- [Lowd and Meek, Adversarial learning, KDD (2005)](https://doi.org/10.1145/1081870.1081950)
- [Barreno et al., Can machine learning be secure?, ASIACCS (2006)](https://doi.org/10.1145/1128817.1128824)
- [Huang et al., Adversarial machine learning, AISec (2011)](https://doi.org/10.1145/2046684.2046692)
