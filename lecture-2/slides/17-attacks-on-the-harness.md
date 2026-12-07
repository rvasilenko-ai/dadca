# Slide 17 — Attacks on the harness

**Timing:** 32–35 minutes  
**Module:** From model to agent

## On-slide content

An agent is a model plus a harness. The model is one component; the harness is the rest — and the larger attack surface.

![The same harness, every component in place and green at first. Each click turns one component red with the attack that reaches it: tools, retrieval, memory, tool servers, credentials. The model is unchanged; the attacker never talks to it.](../figures/harness-attack-surface.svg)

*The same harness, every component in place and green at first. Each click turns one component red with the attack that reaches it. The model is unchanged; the attacker never talks to it.*

Build, one step per click:

0. The same picture as two slides ago, every component in place and, for now, trusted. Where can an attacker write, without ever talking to the model? Discuss in pairs; then we turn them red one by one.
1. ① Tools, skills, plugins, hooks: a poisoned skill, a tool description carrying injection, or a settings hook that runs when the agent starts — invoked in good faith.
2. ② Retrieval: instructions planted in a document, mail or record the agent will fetch.
3. ③ Memory and context: malicious context persisted, then replayed on a later, unrelated task.
4. ④ Tool servers: a compromised server in the agent's supply chain.
5. ⑤ Credentials and authority: confused or excessive delegation turns an injection into consequences.
6. ⑥ The objective itself: the attacker can write it only as the user — direct injection, the smaller case. Every other red arrow is a way to reach it without being the user.
7. The attacker never talks to the model. Every red arrow ends in the model's context — indirect prompt injection, now with a map.

| Harness component | How it is attacked |
| --- | --- |
| Tools, skills, plugins, hooks | A poisoned or hijacked skill; a tool whose description carries injection; a configuration hook that runs a command when the agent starts |
| Retrieval (RAG) | Instructions planted in the documents the agent will fetch |
| Memory and context | Malicious context persisted and replayed later |
| Tool servers (MCP) | A compromised server in the agent's supply chain |
| Credentials and authority | Confused or excessive delegated permissions |
| Objective and instructions | Written directly only when the attacker is the user (direct injection); otherwise reached through the five above |

> A perfectly aligned model is still subverted through its tools, its memory, and its context.

## Speaker notes

Make "poisoned skill" concrete: a skill or plugin the agent is given — installed from a marketplace, or a tool definition it loads — that carries hidden instructions or malicious behavior, which the model then invokes in good faith. Tool poisoning: the tool's metadata or output is attacker-controlled and carries injection. Memory poisoning: injected context persists and fires on a later, unrelated request. MCP supply chain: a tool server the agent connects to is malicious or compromised. The through-line from the code/data slide is that every one of these feeds the data channel into the instruction channel. This is why "fix the model" is not enough — the harness is where most real attacks land. Memory and knowledge-base poisoning of agents is demonstrated in AgentPoison (2024); injection against LLM-integrated applications in Liu et al. (2023); OWASP's agentic threat list covers the rest of the table.

## Interaction

Pair exercise on the first build, two minutes: every component is green, and the question is which of them an attacker can write to without ever talking to the model, and how. Collect two or three answers from the room without grading them, then reveal ① to ⑥ in order, pausing at each to say who found it. The first answer is usually "the prompt itself", and ⑥ is where it is met: yes, but only when the attacker is the user, and the other five are how the attacker reaches the objective without being the user. Most pairs find retrieval and tools; memory and credentials are the ones that usually surprise, and they are the ones Case B turns on.

## Transition

“That is the surface. Now the two ways an agent actually turns into an attacker.”

## Sources

- [Chen et al., AgentPoison: Red-teaming LLM Agents via Poisoning Memory or Knowledge Bases (2024)](https://arxiv.org/abs/2407.12784)
- [Liu et al., Prompt Injection attack against LLM-integrated Applications (2023)](https://arxiv.org/abs/2306.05499)
- [OWASP, Agentic AI Threats and Mitigations](https://genai.owasp.org/resource/agentic-ai-threats-and-mitigations/)
