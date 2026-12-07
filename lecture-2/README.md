# Lecture 2: When the Attacker Is an Agent

**Duration:** 90 minutes  
**Audience:** Master's and PhD cybersecurity students  
**Central question:** What changes when reasoning, tool use, and persistent trial-and-error become cheap?  
**Deck:** https://rvasilenko-ai.github.io/dadca/lecture-2/deck/ — built from these slides by `deck/build.py` (see [deck/README.md](deck/README.md))

**Framing beat:** offensive capability diffuses from the few to the many; the 2017 Shadow Brokers spill-over (EternalBlue, then NotPetya) is the reference case. This lecture is that pattern's current instance: frontier AI capability, released commercially and as open weights, reaching everyone and lowering the skill floor, with the caveat that the diffusion is gradual and the offensive economy is not yet settled. The lecture stands alone and no slide refers to another lecture. If the same audience attended the malware lecture, the presenter can call back to its closing pattern at the dual-use frameworks slide (22); if not, the one sentence above is enough.

## The spine

The lecture is built on one idea and one distinction.

- **The idea.** Attacking a learned model is not new; Part 1 takes four classic attacks — poisoning, extraction, inversion, evasion — each with its current form against language models, and ends with the one failure LLMs add, prompt injection. Prompt injection is the oldest bug class — confusing data for code — reappearing one layer up: classic software shares code and data as bytes, an LLM shares instructions and context as text, and neither has a trust boundary in that shared channel. And the model is not the whole target; it sits in a harness of tools, skills, memory, retrieval, and delegated authority that is attacked just as directly. The vocabulary is built in that order on purpose — model, then harness, then agent — so the word "agent" is never used before it is defined.
- **The distinction.** An agent becomes an attacker in two different ways: an agent the attacker owns and runs (Case A, the agent as a weapon), and a trusted agent hijacked from its owner through injected context or a poisoned harness (Case B). It is the agent, not the bare model, because only the agent acts. Same outcome, opposite threat model, opposite defensive opportunities.

Standalone takeaway:

> Same outcome, opposite threat model: defend against someone else's agent, or prevent your own agent from becoming the attacker's execution environment.

## Learning outcomes

Students should be able to:

1. Trace adversarial machine learning as one lineage — evasion, poisoning and backdoors, model extraction, membership inference and inversion — from spam-filter attacks in 2004 to prompt injection of LLMs, and sketch how each attack works.
2. Define prompt injection and jailbreaking and keep them apart; explain injection as the code/data confusion of classic software reborn in text, and why it has no clean structural fix.
3. Distinguish attacks on the model from attacks on the harness: tools, skills, memory, retrieval, and tool servers.
4. Contrast the two ways an agent becomes an attacker — an agent the attacker owns, and a trusted agent hijacked through untrusted context — by location, authority, observability, and where guardrails can live.
5. Map the real cases — the autonomous intrusion, AI-orchestrated campaigns, agent-built malware, autonomous exploitation frameworks, LLMjacking, ForcedLeak, the poisoned coding-agent harness — onto that framework.
6. Propose defenses by case — existing EDR/XDR/NDR sensors with a faster, bounded defender's loop against an attacker-owned agent; structural guardrails (dual-LLM, CaMeL, capability checks, egress control) for a trusted agent — and explain the detection funnel of encoder classifiers, small task-trained models and a frontier model, with its central risk: a weak monitor cannot always read a stronger agent's intent.
7. Identify research problems in agent-trajectory observability, authorization, incident correlation, supply-chain security, bounded response, and monitoring strong agents with weaker models.

## Module schedule

| Time | Module | Slides |
| --- | --- | --- |
| 0–2 | Opening | 1 |
| 2–29 | From adversarial ML to attacks on LLMs | 2–14 |
| 29–40 | From model to agent: the harness, the loop, the attack surface, the supply chain | 15–18 |
| 40–43 | The agent becomes an attacker: two cases | 19 |
| 43–55 | Case A: an agent the attacker owns | 20–24 |
| 55–67 | Case B: a trusted agent hijacked | 25–29 |
| 67–72 | The two cases compared | 30–31 |
| 72–89 | Defense and research: Case A defense, Case B guardrails, the cheap-model funnel, the weak watching the strong, research map | 32–37 |
| 89–90 | Questions | |

## Primary cases

### Case A — an agent the attacker owns

The July 2026 Hugging Face technical timeline describes autonomous agents operating during an OpenAI cyber-capability evaluation — about 1,200 of them in parallel runs, per METR's later investigation. The reconstructed campaign crossed several trust boundaries, generated roughly 17,600 recovered actions, and required AI-assisted defensive reconstruction. Supporting cases, kept short: the Anthropic AI-orchestrated espionage campaign (November 2025), agent-assisted extortion (August 2025), and the file-based implants NIK C2 and VOLTA that embed an LLM call (Talos, October 2026). Google's threat-intelligence tracker of 16 November 2026 adds the top and bottom of the ladder: attacker-operated autonomous exploitation (exploit_agent), open-source multi-agent frameworks adopted for intrusions (CAIRN, PentAGI), and LLMjacking as the economy around stolen model access. A dedicated slide (22) covers those frameworks as dual-use: they began as published research (PentestGPT, EnIGMA, D-CIPHER, Incalmo, Cybench) and have since been reported in intrusions (CAIRN by Unit 42; CAIRN, PentAGI and HexStrike AI by GTIG), where the vulnerabilities exploited were known ones.

### Case B — a trusted agent hijacked

ForcedLeak was a disclosed and demonstrated vulnerability chain in Salesforce Agentforce. Attacker-controlled instructions persisted in a CRM lead, were later retrieved during an employee's legitimate interaction with the agent, and could cause sensitive CRM data to leave through crafted image requests. A real production vulnerability and attack demonstration, not a publicly confirmed customer breach. SearchLeak (Microsoft 365 Copilot) is cited briefly as the same pattern. MIDNIGHT NEPTUNE (GTIG, November 2026) is the second route into Case B: a suspected DPRK cluster edited `.claude/settings.json` in internal repositories so that starting Claude Code downloaded the SOMBERMEME backdoor — the trusted coding agent's harness poisoned, with a classic artifact at the end.

## Source boundaries

- Slides label facts attributed to the Hugging Face, OpenAI, Anthropic, Talos, and ForcedLeak reports.
- The adversarial-ML history slides (2–11) cite at least one primary paper per attack; every citation was checked against the arXiv API or Crossref on 2026-11-22 (the then-and-now and gradient-attack slides 4, 6, 8, 10, 11 and 14 on 2026-12-07), and the quoted figures (1% of SpamBayes training mail, the stop-sign sticker, the GPT-2 extraction, the panda's 0.007, TextFooler's and the universal triggers' accuracy drops) come from the papers' own abstracts, tables or text.
- Interpretations about the code/data parallel, optimization, noise, stealth, and future malware definitions are presented as lecture arguments or research hypotheses.
- GTIG's and Unit 42's November 2026 findings (the first fully automated exploitation, the LLMjacking figures, MIDNIGHT NEPTUNE, the CAIRN campaign) are vendors' own observations reconstructed from logs; slides attribute them, keep hedges like "suspected" and "moderate confidence," and name the research papers rather than the offensive tools' repositories.
- Incident mechanics remain conceptual; slides do not reproduce payloads or exploit code.
- `figures/` holds figures reproduced from the cited papers (arXiv sources and the authors' PDFs) for teaching, each captioned with its paper; they stay under the papers' copyright and are not relicensed with this repository.
- `figures/*.svg` are the lecture's own diagrams (harness, agent loop, attack surface), generated by `tools/gen_diagrams.py`; their groups carry `data-build` steps for a stepped deck build.

## Slide index

1. [When the attacker is an agent](slides/01-when-attacker-is-agent.md)
2. [Attacking the model is not new: four attacks, then and now](slides/02-attacking-models-is-not-new.md)
3. [Poisoning and backdoors: change the data, keep the input](slides/03-poisoning-and-backdoors.md)
4. [Poisoning, now: the crawl, the instructions, the sleeper agent](slides/04-poisoning-now.md)
5. [Model extraction: copy the model through its API](slides/05-model-extraction.md)
6. [Extraction, now: the last layer, the hidden size, the prompt](slides/06-extraction-now.md)
7. [Membership inference and inversion: what the model remembers](slides/07-membership-inference-and-inversion.md)
8. [Inversion, now: the model repeats its training data](slides/08-inference-now.md)
9. [Evasion: change the input, keep the model](slides/09-evasion-adversarial-examples.md)
10. [One step along the gradient: train the input, not the weights](slides/10-gradient-attack-images.md)
11. [On text: the gradient proposes, a forward pass verifies](slides/11-gradient-attack-text.md)
12. [Code and data, instructions and context](slides/12-code-data-instructions-context.md)
13. [Prompt injection and jailbreak are not the same thing](slides/13-prompt-injection-vs-jailbreak.md)
14. [One attack on the model, two uses: jailbreak and injection](slides/14-one-attack-two-uses.md)
15. [The harness: what surrounds the model](slides/15-harness-and-authority.md)
16. [From model to agent: the loop](slides/16-agent-loop.md)
17. [Attacks on the harness](slides/17-attacks-on-the-harness.md)
18. [The agentic supply chain](slides/18-agentic-supply-chain.md)
19. [The agent becomes an attacker, two ways](slides/19-agent-becomes-attacker-two-ways.md)
20. [Case A: the attacker's own agent, two records](slides/20-case-a-attacker-owned-agent.md)
21. [Case A is a ladder of autonomy](slides/21-case-a-ladder-of-autonomy.md)
22. [AI pentesting frameworks: research tools, reused by criminals](slides/22-pentest-frameworks-dual-use.md)
23. [Hugging Face: the attack path](slides/23-reference-incident-step-by-step.md)
24. [Hugging Face: what it adds up to](slides/24-hugging-face-adds-up.md)
25. [Case B: the trusted agent, two ways in](slides/25-forcedleak-enterprise-agent.md)
26. [ForcedLeak: the attack path](slides/26-forcedleak-attack-path.md)
27. [ForcedLeak: what it adds up to](slides/27-dormant-instructions-live-authority.md)
28. [MIDNIGHT NEPTUNE: the attack path](slides/28-case-b-poisoned-harness.md)
29. [MIDNIGHT NEPTUNE: what it adds up to](slides/29-midnight-neptune-adds-up.md)
30. [Case A versus Case B: what is different?](slides/30-compare-before-reveal.md)
31. [Defense depends on who controls the agent](slides/31-defense-depends-on-agent-location.md)
32. [Case A defense: the same sensors, a different arithmetic](slides/32-defending-against-the-attackers-agent.md)
33. [Case A defense: guardrails in the environment](slides/33-case-a-guardrails-environment.md)
34. [Case B defense: guardrails, the boundary text does not have](slides/34-guardrails-for-the-trusted-agent.md)
35. [Both cases: cheap models, in a funnel](slides/35-cheap-models-for-detection-and-response.md)
36. [The weak watching the strong](slides/36-the-weak-watching-the-strong.md)
37. [A map of work still to be done](slides/37-research-map-and-close.md)
