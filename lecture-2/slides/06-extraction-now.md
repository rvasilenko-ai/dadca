# Slide 6 — Extraction, now: the same attack, richer answers

**Timing:** 10–11 minutes  
**Module:** From adversarial ML to attacks on LLMs

## On-slide content

Build, one step per click:

0. **THEN** — a model behind a pay-per-query API, and its confidence scores leak enough to copy it
   + **A spam filter** — linear classifiers reverse-engineered with chosen queries (2005)
   + **A cloud ML service** — regressions, decision trees and small networks copied through their prediction APIs, with near-perfect fidelity, in hundreds to a few thousand queries (2016)
1. **NOW** — a production language model behind a chat API, and its log-probabilities, which all lie in a subspace the size of the hidden state, leak the last layer and more
   + **The last layer** — the final projection matrix of two production models for under 20 dollars, and the hidden size of a current one, with the whole layer estimated at under 2,000 dollars (2024)
   + **A fingerprint** — the same subspace gives a production model's embedding size for under 1,000 dollars, identifies the model from one full output, and shows when it was updated (2024)
   + **An imitation** — production translators copied to within 0.6 BLEU from their outputs, then attacked through the copy with inputs that transferred to the original (2020)
   + **The prompt** — the application's own secret, its instructions, leaked by asking for them (2022)

> Richer answers, the same boundary: an API that was never designed as one.

## Speaker notes

Same loop as the previous slide: chosen inputs go in, answers come out, the answers become the secret. Tramèr's attack worked because confidence scores leak more than labels; a chat API leaks more still, because it returns log-probabilities, and because a language model's last layer is linear.

The mechanism, at the level the audience needs. A transformer ends with one linear map from a hidden state of dimension d, a few thousand, to logits over a vocabulary of tens of thousands. Whatever the input, the vector of logits is that linear map applied to some hidden state, so every output the model can ever produce lies in a subspace of dimension d inside the much larger output space. Collect enough full-vocabulary outputs and the subspace reveals itself, and with it the dimension d and the map, up to the symmetries that cannot be told apart from outside. Carlini and colleagues in 2024 did exactly this against production models: for under 20 dollars in queries they extracted the entire projection matrix of OpenAI's Ada and Babbage and confirmed hidden sizes of 1024 and 2048, recovered the exact hidden size of gpt-3.5-turbo, and estimated that its full projection matrix would cost under 2,000 dollars. APIs that return only the top few tokens were coaxed into full outputs through the logit-bias parameter; the paper was disclosed to the providers before publication and discusses the mitigations. Finlayson and colleagues, the same year, built on the same softmax bottleneck: for under a thousand dollars they estimated gpt-3.5-turbo's embedding size at about 4096, and showed the subspace works as a fingerprint, identifying the source model from a single full output and detecting when the model behind an API has been updated.

Imitation is the other route, and it is Tramèr's retraining with a modern target. Wallace and colleagues in 2020 queried production machine-translation systems with monolingual sentences, trained imitation models on the outputs, reached within 0.6 BLEU of three production systems, and then used the imitations the way the previous slide said a copy is used: gradient-based attacks on the imitation transferred to the production systems, producing semantically wrong translations, dropped content and vulgar output. The industry version is distillation of chat models into smaller open ones, where the obstacle is a terms-of-service clause rather than a technical boundary. Between the classic and the LLM era sits Orekondy and colleagues' Knockoff Nets of 2018, which stole image classifiers' functionality with no knowledge of their training data.

And the smallest secret: the application's prompt. Perez and Ribeiro in 2022 named prompt leaking alongside goal hijacking, and the attack is simply to ask. It is not the model that is stolen but the application built on it, and it is the first hint of the next part of the lecture: the system around the model holds secrets too.

Cut cue: if running long, read the first card and the callout: the last layer is linear, so the answers give it away.

## Transition

“The answers gave away the model. They give away one more thing: the data it was trained on.”

## Sources

- [Carlini et al., Stealing Part of a Production Language Model (2024)](https://arxiv.org/abs/2403.06634)
- [Finlayson, Ren and Swayamdipta, Logits of API-Protected LLMs Leak Proprietary Information (2024)](https://arxiv.org/abs/2403.09539)
- [Wallace, Stern and Song, Imitation Attacks and Defenses for Black-box Machine Translation Systems (2020)](https://arxiv.org/abs/2004.15015)
- [Perez and Ribeiro, Ignore Previous Prompt: Attack Techniques For Language Models (2022)](https://arxiv.org/abs/2211.09527)
- [Orekondy, Schiele and Fritz, Knockoff Nets: Stealing Functionality of Black-Box Models (2018)](https://arxiv.org/abs/1812.02766)
