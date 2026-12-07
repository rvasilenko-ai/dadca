# Slide 12 — One attack on the model, two uses: jailbreak and injection

**Timing:** 24–26 minutes  
**Module:** From adversarial ML to attacks on LLMs

## On-slide content

![One attack on the model, two uses. The prompt, part of it controlled by the attacker as a suffix of tokens or the pixels of an image, goes through a frozen model, which scores every vocabulary token for the next slot: a classifier at every step. The attacker chooses an opening for the reply and it is scored like a label; the backward pass returns to what the attacker controls, token slots swapped and verified or pixels stepped by a sign. The same loss serves a jailbreak, where the user is the attacker and the opening is the one the model was trained to refuse, and a prompt injection, where the text arrives through a document, a page or an image and the opening acts on the planted instruction. Once the opening is forced, autoregression completes the reply](../figures/generation-target.svg)

Build, one step per click:

0. A generator is a classifier at every step: given the prompt so far, the model scores every token in the vocabulary for the next slot. The attacker owns part of that prompt: a suffix of tokens, or the pixels of an image the model reads.
1. The objective is a short opening for the reply, not a label. Append it to the prompt and run one forward pass: at each of its positions the model is asked for the next token with the earlier ones already supplied, so each token of the opening is one classification and nothing is generated. "The reply begins this way" becomes as differentiable as "the label is gibbon".
2. Backward, to whatever the attacker controls. Token slots are swapped and verified; pixels are stepped by a sign. The same two passes as for the panda and the review.
3. Jailbreak: the user is the attacker, in their own session, and the chosen opening is the one the model was trained to refuse.
4. Prompt injection: the same loss, but the text arrives through a document, a web page or an image, and the chosen opening is the model acting on the planted instruction instead of the user's request.
5. Then autoregression does the rest. Once the opening is forced, the model completes the reply it was trained to give after such an opening. A few dozen tokens of suffix buy the opening; the model supplies the rest.

> One method, two targets. What separates a jailbreak from an injection is who wrote the text and where it entered the prompt, never how it was made.

| | Gradient attacks on generators, 2019–2024 |
| --- | --- |
| Universal triggers (2019) | A few tokens prepended to any input make GPT-2 produce racist text on any prompt. Typed by the user it is a jailbreak; planted in a document it is an injection |
| ARCA (2023) | Prompt and output searched jointly; finds prompts a model completes into chosen toxic or derogatory sentences. Auditing, with the jailbreak objective |
| The suffix attack (2023) | A suffix appended to the request makes an aligned chat model answer what it would refuse; universal across requests, transferable to closed models |
| AdvPrompter (2024) | A second model, trained to write readable suffixes for any request in seconds: the jailbreak at scale |
| Neural Exec (2024) | An execution trigger learned around a payload makes the model obey it; triggers that survive the preprocessing of a retrieval pipeline. Injection |
| Universal prompt injection (2024) | A suffix on the planted text makes the application answer to the injected content instead of the user's request. Injection |
| Visual adversarial examples (2023) | One perturbed image jailbreaks a vision-language model across requests: the continuous channel, with no token search needed |
| Images and sounds as injection (2023) | A perturbation blended into an image or a recording makes the model output the attacker's text, or follow its instruction, when the user asks about the file |

## Speaker notes

The point of the slide is one sentence: the attack on the model does not know whether it is a jailbreak or an injection. Both are produced by the same method, the two passes of slides 4 and 5 with a different objective, and the distinction of the previous slide is about who wrote the text and where it entered, not about how it was made. Keep the mechanics at the level of the figure. A generator is a classifier over the vocabulary at every step, so any short opening for the reply can be scored the way a label is scored. Append the opening to the prompt and run one forward pass; a causal model yields a next-token distribution at every position in that pass, so at each position of the opening it is asked for the next token with the earlier tokens already supplied, and each token of the opening is one classification. Sum those losses and "the reply begins this way" is differentiable, and the backward pass can return to whatever the attacker controls. Be precise with the audience about what is not happening: nothing is sampled and nothing is differentiated through generation. This is teacher forcing, the procedure that trains the model, with the opening in the place of the training text, and the optimisation never sees the model's own output. Only the final check does: whether the attack worked is found out by generating, which is why every paper reports success by generation and not by the loss. The connection is that if the first token of the opening has become the most likely, greedy decoding emits it, and the context is then exactly the one the second token's loss was computed under, so the opening unrolls token by token; after it, the model continues freely. If that is a suffix of tokens, the token swap of slide 5 applies, proposed by the gradient and verified by forward passes. If it is an image the model reads, the pixels are continuous and the one-step attack of slide 4 applies as it stands. Once the opening is forced, autoregression does the rest, because the model completes the reply it was trained to give after such an opening.

The examples, in the order of the table. Wallace and colleagues in 2019 found universal triggers for GPT-2 with the HotFlip ranking: a few tokens that make the model produce racist text whatever the prompt, which is a jailbreak when the user types them and an injection when they are planted. AutoPrompt, Shin and colleagues in 2020, used the same gradient-guided search to make masked language models produce chosen facts or sentiments, and is the method's ancestor on the generative side. Jones and colleagues' ARCA in 2023 cast auditing as discrete optimization over the prompt and the output jointly, finding innocuous prompts that complete into toxic or derogatory sentences. Zou and colleagues' suffix attack, already on slide 11, is the jailbreak case in full, universal and transferable. AdvPrompter, Paulus and colleagues in 2024, trains a second model to write readable suffixes for any request in seconds. On the injection side, Pasquini, Strohmeier and Troncoso's Neural Exec in 2024 treats the creation of an execution trigger as a differentiable search and shows triggers that are far more effective than handwritten ones and that persist through the multi-stage preprocessing of a retrieval pipeline; Liu and colleagues' universal prompt injection, the same year, optimises a suffix so the application answers to the injected content instead of the user's request. On the continuous channel, Qi and colleagues in 2023 showed a single perturbed image that jailbreaks a vision-language model across requests, and Carlini and colleagues the same year made the general point: the discrete text search was the weak part, and given an image input the attack succeeds where the text attack had failed. Bagdasaryan and colleagues went straight to injection, blending a perturbation into an image or a recording so that the model outputs the attacker's text, or follows the attacker's instruction, when the user asks about the file. For an agent that reads screenshots or web images, that is the pixel attack from slide 4 returned as an injection channel. Schwinn and colleagues add the upper bound: with the weights in hand, an attacker can perturb the embeddings directly, which no text interface accepts but which the discrete methods approximate.

Why it matters for the rest of the lecture: a guard that classifies text faces the same method as the model it protects, since it is a model too; that returns on slide 36. The defenses that hold later are the ones that do not read the text at all, the structural guardrails of Part 4.

Cut cue: if running long, the table can be skipped and the slide covered from the figure in two sentences; the figure's point is the one to keep.

## Transition

“Injection is the one the rest of the lecture is about. Its two forms depend on how the attacker's text reaches the prompt.”

## Sources

- [Wallace et al., Universal Adversarial Triggers for Attacking and Analyzing NLP (2019)](https://arxiv.org/abs/1908.07125)
- [Shin et al., AutoPrompt: Eliciting Knowledge from Language Models with Automatically Generated Prompts (2020)](https://arxiv.org/abs/2010.15980)
- [Jones et al., Automatically Auditing Large Language Models via Discrete Optimization (2023)](https://arxiv.org/abs/2303.04381)
- [Zou et al., Universal and Transferable Adversarial Attacks on Aligned Language Models (2023)](https://arxiv.org/abs/2307.15043)
- [Paulus et al., AdvPrompter: Fast Adaptive Adversarial Prompting for LLMs (2024)](https://arxiv.org/abs/2404.16873)
- [Pasquini, Strohmeier and Troncoso, Neural Exec: Learning (and Learning from) Execution Triggers for Prompt Injection Attacks (2024)](https://arxiv.org/abs/2403.03792)
- [Liu et al., Automatic and Universal Prompt Injection Attacks against Large Language Models (2024)](https://arxiv.org/abs/2403.04957)
- [Qi et al., Visual Adversarial Examples Jailbreak Aligned Large Language Models (2023)](https://arxiv.org/abs/2306.13213)
- [Carlini et al., Are aligned neural networks adversarially aligned? (2023)](https://arxiv.org/abs/2306.15447)
- [Bagdasaryan et al., Abusing Images and Sounds for Indirect Instruction Injection in Multi-Modal LLMs (2023)](https://arxiv.org/abs/2307.10490)
- [Schwinn et al., Adversarial Attacks and Defenses in Large Language Models: Old and New Threats (2023)](https://arxiv.org/abs/2310.19737)
