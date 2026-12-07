# Slide 12 — Code and data, instructions and context

**Timing:** 23–25 minutes  
**Module:** From adversarial ML to attacks on LLMs

## On-slide content

| Classic software | Large language model |
| --- | --- |
| Code and data share one memory; both are bytes | Instructions and context share one window; both are text |
| Exploit: attacker **data** is executed as **code** | Exploit: attacker **text** is obeyed as **instruction** |
| Buffer overflow, SQL / command injection, XSS | Prompt injection, jailbreak, tool and skill poisoning |
| Root cause: no trust boundary in a shared channel | Root cause: no trust boundary in a shared channel |

> The oldest bug class — confusing data for code — reappears one layer up, in text.

## Speaker notes

This is the organizing idea of the lecture. In a von Neumann machine, code and data are both bytes in the same memory, and every classic exploit works by getting attacker-supplied data interpreted as instructions. A language model has no architectural separation between the developer's instructions and the untrusted context it reads — user input, a retrieved document, a tool result — all of it is one text stream that it interprets by meaning. So prompt injection is code/data confusion, reborn.

Be precise, because students will push on it: this is an analogy, not an identity. There is no instruction pointer; the "execution" is statistical interpretation, not a jump to an address. But the shape is the same, and so is the difficulty of fixing it. Keep this parallel visible; it reappears at the harness and at Case B.

Say why it has no clean fix, because software eventually built one. The software fixes were imperfect but real, and each re-established some boundary between code and data: NX and DEP made data pages non-executable, ASLR, stack canaries and control-flow integrity made the jump unreliable, parameterized queries kept code apart from data, validation and escaping policed the border. For text there is no equivalent, because the boundary is semantic, not structural: the model reads meaning, and meaning cannot be marked non-executable. The current mitigations raise the bar, delimiters, system and role separation, instruction hierarchies, spotlighting, dual-model designs with a privileged and a quarantined model, output filtering, and none is a reliable boundary. There is no bit that marks text as data, never instructions. That is why the defenses in the rest of this lecture are architectural, scope the authority, control the egress, observe the trajectory, and never "sanitize the prompt".

## Transition

“If the channel is ambiguous, what exactly is the failure? Two words get used for it, and they are not the same thing.”
