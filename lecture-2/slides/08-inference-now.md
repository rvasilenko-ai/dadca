# Slide 8 — Inversion, now: the model repeats its training data

**Timing:** 15–17 minutes  
**Module:** From adversarial ML to attacks on LLMs

## On-slide content

![Inference and inversion then and now, in one geometry. Then: a model trained on records, faces or private text answers with confidence; from the answers, membership inference tells whether a record was in the training set, with shadow models, and inversion climbs the confidence for one label to a recognisable face. Now: a model pre-trained on a web crawl, names, e-mails and code included, and aligned to chat, answers with replies; from the replies, extraction gets training text verbatim, hundreds of sequences from GPT-2 and, knocked out of chat mode, ChatGPT at 150 times its normal rate; with the weights, a tuned prompt or a fine-tune raises the extraction rate and relearning brings back unlearned passages; while membership inference itself barely beats chance on pre-training data](../figures/inference-now.svg)

Build, one step per click:

0. Then: a model trained on data it must not reveal: hospital records, faces, private text. The attacker has only its answers, and the answers carry confidence.
1. Then, membership: a record the model trained on gets a surer answer than a new one, and shadow models the attacker trains learn that difference from black-box access alone.
2. Then, inversion: start from noise and climb the confidence for one person's label. The result is their face.
3. Now: the data is a crawl of the web, names, e-mails, code and books included, and the model has been aligned to chat. The attacker still has only its replies.
4. Now, extraction: ask the model to continue a prefix and it reproduces training text verbatim, hundreds of sequences from GPT-2. Alignment hides this and does not remove it: knocked out of chat mode, ChatGPT emitted training data at 150 times its normal rate.
5. Now, with the weights: tune a prompt, or the model itself, to complete known prefixes and the extraction rate rises; relearning on loosely related public text brings back passages the model was made to unlearn.
6. Now, membership inference itself barely beats chance on an LLM's pre-training data: too much of it, seen about once. The inversion got stronger as the membership test got weaker.

> Alignment changed what the model says, not what it stored.

## Speaker notes

Same geometry as the two slides before: the attacker reads the answers. Then, the answers were a label and a confidence; now they are prose, and the prose is sometimes the training data itself.

The classic half is the previous slide: Shokri's shadow models for membership, Fredrikson's face from a confidence vector. The language-model half starts with Carlini and colleagues in 2021, who extracted hundreds of verbatim training sequences from GPT-2, names, phone numbers and e-mail addresses among them, by generating a great deal of text and ranking it with a membership test against a reference model. Nasr and colleagues in 2023 scaled that to gigabytes from open and semi-open models with existing techniques, and then to ChatGPT, which is aligned to answer as a chatbot and does not simply regurgitate on request: their divergence attack knocks it out of chat mode, after which it emits training data at 150 times its normal rate. Their conclusion is the one on the slide: current alignment does not eliminate memorization; it changes what the model says in normal use.

With the weights, the attacker need not trick anything. Ozdayi and colleagues in 2023 trained a soft prompt on a few hundred known training samples so that the fixed model completes their suffixes, and raised the extraction rate on GPT-Neo 1.3B by 9.3 points; run the other way, the same method is a defense. Zhang and colleagues' Ethicist, the same year, did the targeted version, prefix in hand, with a smoothed loss and a calibrated confidence. And whatever a model is made to unlearn, Hu and colleagues in 2024 showed can be jogged back: relearning on a small set of loosely related public text restored harmful knowledge and verbatim passages of a novel. Schwarzschild and colleagues' adversarial compression, also 2024, defines memorization through the attack itself: a string is memorized if a prompt much shorter than the string, found by the token-swap search of the evasion slides, makes the model emit it. The limit worth stating is that none of this creates data the model did not store; tuning raises the probability of what is already there and removes the layer that suppresses it.

The contrast, and it surprises people: membership inference, the simplest of the classic attacks, has got weaker. Duan and colleagues in 2024 evaluated it across models from 160 million to 12 billion parameters trained on the Pile and found it barely above random guessing in most settings, because the data is enormous and seen about once, so the member and non-member distributions overlap. Shi and colleagues' Min-K% probability test of 2023 is the best-known signal and is used for copyright and benchmark-contamination audits, but it is a weak one. So the two halves of the previous slide diverged: inversion, now extraction, got stronger as the models grew; membership inference got weaker for the same reason.

Cut cue: if running long, keep the fourth build and the callout: the model repeats its training data, and alignment hides it without removing it.

## Transition

“That leaves the attack on the model's decisions: the oldest of the four, and the one that reaches furthest into language models.”

## Sources

- [Carlini et al., Extracting Training Data from Large Language Models (2021)](https://arxiv.org/abs/2012.07805)
- [Nasr et al., Scalable Extraction of Training Data from (Production) Language Models (2023)](https://arxiv.org/abs/2311.17035)
- [Ozdayi et al., Controlling the Extraction of Memorized Data from Large Language Models via Prompt-Tuning (2023)](https://arxiv.org/abs/2305.11759)
- [Zhang et al., Ethicist: Targeted Training Data Extraction Through Loss Smoothed Soft Prompting and Calibrated Confidence Estimation (2023)](https://arxiv.org/abs/2307.04401)
- [Hu et al., Unlearning or Obfuscating? Jogging the Memory of Unlearned LLMs via Benign Relearning (2024)](https://arxiv.org/abs/2406.13356)
- [Schwarzschild et al., Rethinking LLM Memorization through the Lens of Adversarial Compression (2024)](https://arxiv.org/abs/2404.15146)
- [Duan et al., Do Membership Inference Attacks Work on Large Language Models? (2024)](https://arxiv.org/abs/2402.07841)
- [Shi et al., Detecting Pretraining Data from Large Language Models (2023)](https://arxiv.org/abs/2310.16789)
