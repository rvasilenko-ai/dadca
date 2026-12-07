# Slide 4 — One step along the gradient: train the input, not the weights

**Timing:** 7–9 minutes  
**Module:** From adversarial ML to attacks on LLMs

## On-slide content

![Training and the gradient attack on an image, drawn in one geometry. Top row, training: the image goes forward through the model to a prediction and a loss against the label; the backward pass carries the gradient to the weights, which step downhill while the input never moves. Bottom row, the attack: the same forward pass through a frozen model; the backward pass continues one layer further, into the pixels; every pixel moves by epsilon in the sign of its gradient; the adjusted image goes forward again and the panda is read as a gibbon at 99 percent](../figures/gradient-image.svg)

Build, one step per click:

0. Training, forward: the image goes through the model to a prediction, and the prediction is scored against its label. That score is the loss.
1. Training, backward: the gradient of the loss flows back through every layer and stops at the weights. The weights step downhill. The input is data; it never moves.
2. The attack begins with the same forward pass, through a model the attacker does not touch. The weights are frozen.
3. Backward again, one layer further: past the first layer's weights, into the pixels. For every pixel, how much the loss rises if that pixel brightens.
4. Step uphill, with a sign: every pixel moves by exactly ε in the direction that raises the loss. Nothing to tune, nothing to iterate.
5. Forward once more: the panda is a gibbon at 99%. The model is unchanged and still right on everything else; to a human the image is unchanged too.

> Training and the attack are the same two passes. The only difference is where the gradient is allowed to stop: at the weights, or one layer further, at the input.

| | Why a step too small to see is enough |
| --- | --- |
| The budget | No pixel may move by more than ε. In the panda, ε = 0.007 on a 0-to-1 scale, below one step of the 8-bit encoding: the perturbed image cannot be displayed differently from the original |
| The best step under that budget | Not "along the gradient" but ε · sign(∇ₓJ): every pixel the full ε, in its own direction. The sign discards the gradient's magnitudes and keeps only its directions |
| Why it adds up | Locally the network is nearly linear. The perturbation changes the activation by ε times the sum of the weights' magnitudes, over about 150,000 pixels: thousands of invisible nudges, all aligned with the weights |
| Untargeted by default | The step raises the loss of the true label, "anything but panda"; the gibbon is where it landed. Subtract instead of add, with a chosen label's loss, to aim |
| One step or many | Iterative FGSM (2016) and projected gradient descent (2017) take small steps and project back inside the ε box after each: stronger, slower. Biggio's 2013 evasion is the many-step version from the security side |

## Speaker notes

Start from training, then flip one thing. Training computes the loss J(θ, x, y) of the model on an input x with label y, takes the gradient with respect to the weights θ, and steps the weights downhill. The attack holds the weights fixed and takes the gradient with respect to the input instead. Backpropagation already does this: during training the gradient flows through every layer and stops at the first layer's weights; for the attack it runs one layer further, into the pixels. One forward pass and one backward pass produce a vector the same shape as the image, each entry saying how much the loss rises if that pixel brightens a little. That is the whole cost, the same as one training step, which is why Goodfellow, Shlens and Szegedy called it the fast gradient sign method, against the box-constrained optimization Szegedy and colleagues had used a year earlier.

The sign is the part students miss. The budget is per pixel: no pixel may move by more than ε. Under that budget, the step that raises a linear approximation of the loss the most is not "move along the gradient" but "move every pixel the full ε in whichever direction its gradient entry points". The sign throws away the magnitudes and keeps the directions. There is nothing to tune, which is what makes it one step.

Why so small a step flips the answer is the paper's actual argument, and the reason it says the network is "too linear". Treat the model locally as a linear function with weight vector w over n pixels. The perturbation changes the pre-softmax activation by w · δ, and with δ = ε · sign(w) that equals ε times the sum of the |wᵢ|. The ε stays below what a human can perceive; the sum grows with n, and an ImageNet input has about 150,000 dimensions. The attack finds no strange pixel. It exploits the fact that in high dimensions, many tiny aligned nudges have a large dot product.

The panda, concretely: the model is GoogLeNet, the images are stored as 8-bit pixels and converted to the range 0 to 1, so ε = 0.007 is below one quantisation step and nothing in the perturbed image can be displayed differently. The middle panel of the figure on the previous slide is the sign vector itself, scaled up so it can be seen; on its own the model calls it a nematode. Panda at 57.7% becomes gibbon at 99.3%.

Two footnotes. The formula raises the loss of the true label, so it means "anything but panda"; the gibbon is simply where the step landed, and a targeted version subtracts instead, using the loss of the label the attacker wants. And one step has successors: Kurakin and colleagues iterated it in 2016, and Madry and colleagues made projected gradient descent the standard strong attack in 2017, many small steps projected back inside the ε box after each. Biggio's 2013 attack on the previous slide is the many-step version from the security side: gradient descent on the discriminant g(x) until it crosses zero.

What the method needs: a differentiable model, access to its gradient, and a continuous input to nudge. The second is the white-box assumption, and slide 6 removes it. The third is where text and malware differ from pixels, and the next slide takes it up.

Cut cue: if running long, this slide and the next can be dropped; slide 3 carries the result and the lineage.

## Transition

“Pixels can move by 0.007. Tokens cannot move at all. Same gradient, one more step.”

## Sources

- [Goodfellow et al., Explaining and Harnessing Adversarial Examples (2014)](https://arxiv.org/abs/1412.6572)
- [Szegedy et al., Intriguing properties of neural networks (2013)](https://arxiv.org/abs/1312.6199)
- [Kurakin, Goodfellow and Bengio, Adversarial examples in the physical world (2016)](https://arxiv.org/abs/1607.02533)
- [Madry et al., Towards Deep Learning Models Resistant to Adversarial Attacks (2017)](https://arxiv.org/abs/1706.06083)
