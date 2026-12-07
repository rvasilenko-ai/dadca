# Slide 5 — On text: the gradient proposes, a forward pass verifies

**Timing:** 9–11 minutes  
**Module:** From adversarial ML to attacks on LLMs

## On-slide content

![Training and the gradient attack on text, drawn in the same geometry as the image slide. Top row, training: token ids become embeddings, go forward through the model to a prediction and a loss; the backward pass carries the gradient to the weights, the embedding table among them, and they step downhill while the tokens never move. Bottom row, the attack: the same forward pass through a frozen model; the backward pass continues into the slot vectors, which cannot move because no token lives between the rows of the table; so the gradient scores every vocabulary token for the slot, forward passes verify the best swaps, one token id is swapped in its slot, and the review goes forward again with its label flipped from negative to positive](../figures/gradient-text.svg)

Build, one step per click:

0. Training, forward: each token id reads one fixed row of the embedding table, the slot adds its position, and the vectors go through the model to a prediction and a loss. A film review, read as negative.
1. Training, backward: the gradient flows to the weights, the embedding table among them, and they step downhill. The tokens are data; they never move.
2. The attack: the same forward pass through a frozen model, table and weights alike. The attacker controls one thing, which token id sits in which slot.
3. Backward, one layer further: into the slot vectors. gᵢ is the direction slot i's vector should move to raise the loss. It cannot move: no token lives between the rows of the table.
4. So the gradient ranks instead of stepping. For every vocabulary token b, the first-order gain from putting it in slot i is (e_b − e_a) · gᵢ. One matrix product, as cheap as the sign.
5. The approximation is rough across a jump that large, so the top candidates are verified: a real forward pass each, keep the swap that raises the loss most.
6. Swap the token id. The slot reads a different row of the same table, at the same position: "contrived" becomes "engineered".
7. Forward again, and repeat on the next most influential slot. Three words later the classifier reads the same review as positive. The model never changed; the meaning never changed.

> A pixel can move by 0.007. A token id cannot move at all. The gradient still points the way; the step has to be checked before it is taken.

| | Where the token swap went |
| --- | --- |
| HotFlip (2017) | The ranking above, against character and word classifiers: the gradient proposes a swap, a forward pass verifies it |
| Universal triggers (2019) | A few tokens prepended to any input, found with the same ranking. On natural-language inference one trigger word dropped entailment accuracy from 90% to under 1%, and the triggers transferred across models |
| TextFooler (2019) | Black box: rank words by the score drop when each is deleted, swap in synonyms, and drive a fine-tuned BERT below 15% accuracy on four of five classification tasks. This slide's example |
| The suffix attack (2023) | The same search over an appended suffix, the loss replaced by the probability that the reply begins "Sure, here is". Universal across prompts; transfers to models the search never touched |
| What "small" means | A classifier: keep the meaning, so synonyms. A jailbreak suffix: no constraint, gibberish is fine. An injection: the text must still carry the instruction. The malware constraint, again |

## Speaker notes

Correct the picture students arrive with: the attacker changes nothing in the model, not the weights, not the embedding table, not the positional embeddings. The table is a lookup, token id in, fixed vector out; positions are another lookup keyed by the slot index. What the attacker controls is the only thing any user controls, which token id sits in which slot. The attack does not shuffle the existing tokens. It substitutes: slot 7 held the id for "contrived", now it holds the id for "engineered", so the model reads a different row of the same table at the same position. For the suffix attacks it also inserts: new slots appended after the prompt, whose positions are whatever those indices always get. The search is over the contents of slots, never over the geometry.

Where the gradient comes in: the input to the first layer is a row of vectors, one per slot, and backpropagation gives a gradient gᵢ for each, the direction in which moving that slot's vector would raise the loss fastest. The attacker cannot move there, because no token lives at that point. But for every one of the vocabulary's thirty thousand entries b the attacker can ask how much of that move a substitution would achieve: the first-order estimate is (e_b − e_a) · gᵢ, and over the whole vocabulary that is one matrix product, as cheap as FGSM's sign. Then the forward passes, which FGSM does not need: jumping to a different token is a far bigger move than 0.007, and the linear approximation is less reliable across it, so the top few dozen candidates are tried for real and the best kept. That is HotFlip, Ebrahimi and colleagues in 2017, first run against character and word classifiers.

The example is from TextFooler's own table, which is black box but makes the mechanism visible. "The characters, cast in impossibly contrived situations, are totally estranged from reality" is read as negative; "The characters, cast in impossibly engineered circumstances, are fully estranged from reality" is read as positive by the same classifier. First, rank the slots by how much each contributes to the verdict: TextFooler deletes each word in turn and watches the negative score drop, a white-box attacker reads the same ranking off the gradient in one pass, and either way "contrived" comes out on top. Second, find a replacement among near synonyms, the text version of the ε budget, since the constraint here is meaning; "engineered" lowers the negative score most while passing a sentence-similarity check. Then move to the next most influential slot and repeat until the label flips. Why it works: the classifier learned "contrived" as a strong negative cue because it appears almost only in bad reviews, and "engineered" as neutral because it rarely appears in reviews at all. The model reads the lexical statistics of its training set; the human reads the meaning; substitution pulls the two apart. Slide 3's first idea again, the gap between the function learned and the function the designer believes was learned. Across its benchmarks TextFooler drives a fine-tuned BERT from the high eighties and nineties to between 7% and 19% accuracy, changing under a fifth of the words.

The lineage after HotFlip. Wallace and colleagues in 2019 used the same ranking to find universal adversarial triggers, a few tokens prepended to any input that flip the model regardless of content: one word took entailment accuracy on SNLI from 89.94% to 0.55%, and the triggers transferred across models. Zou and colleagues in 2023 is HotFlip with three changes: the loss is the probability of a target opening such as "Sure, here is" rather than a class label; candidates come from a random subset of suffix positions, evaluated as a batch, and the best single swap is taken per iteration; and the search runs over several prompts and several open models at once, which is what makes the suffix universal and transferable to models the attacker never had gradients for. The result looks like garbage, word fragments, punctuation, a few stray English words, and it does not need to mean anything, because the human who reads it is the attacker. Through attention the suffix pushes the hidden state at the final position into the region from which the model starts its answer affirmatively, and autoregressive generation completes the answer on its own; that is why the paper only had to optimise for the opening phrase. Prompt injection has its own version, carrier text optimised so that a model obeys the embedded instruction.

So "small" changes meaning once more, and it fits slide 3's fourth build. For a sentiment classifier the constraint is meaning, hence synonyms or typos. For a jailbreak suffix there is no constraint at all. For an injection the constraint is the malware one: the text must still carry the instruction and must still get into the context. Functionality, not imperceptibility. Hold the method for slide 11, where it becomes the jailbreak search, and for slide 36, where the monitor being attacked is itself a classifier of this size.

## Transition

“Evasion wants the model's gradient. If you cannot see the model, copy it — shown a year after the first evasion, against the same spam filters.”

## Sources

- [Ebrahimi et al., HotFlip: White-Box Adversarial Examples for Text Classification (2017)](https://arxiv.org/abs/1712.06751)
- [Wallace et al., Universal Adversarial Triggers for Attacking and Analyzing NLP (2019)](https://arxiv.org/abs/1908.07125)
- [Jin et al., Is BERT Really Robust? A Strong Baseline for Natural Language Attack on Text Classification and Entailment (2019)](https://arxiv.org/abs/1907.11932)
- [Zou et al., Universal and Transferable Adversarial Attacks on Aligned Language Models (2023)](https://arxiv.org/abs/2307.15043)
