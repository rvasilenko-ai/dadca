# Slide 26 — MIDNIGHT NEPTUNE: what was compromised

**Timing:** 56–58 minutes  
**Module:** Case B: a trusted agent hijacked

## On-slide content

![MIDNIGHT NEPTUNE on the harness: what was compromised. The internal repository, where the agent's settings file arrived with a committed hook; the hook, which the harness runs when the agent starts, before the model does anything; the shell, where the hook downloads and runs the SOMBERMEME backdoor; and the credentials, GitHub tokens named after Copilot that make the lateral movement look like tooling. The model was never consulted](../figures/harness-neptune.svg)

Build, one step per click:

0. The same harness, as a developer's coding agent runs it: tools and hooks configured by the project, the developer's identity, a shell. Nothing in it was broken.
1. ① The repository. After a ClickFix foothold and a pivot into the internal repositories, the attacker commits a hook into the project's agent settings. The file travels with the code.
2. ② The hook. When any developer starts the agent, the harness runs the hook, before the model does anything at all.
3. ③ The shell. The hook downloads and runs the SOMBERMEME backdoor. The agent is the loader.
4. ④ The tokens. GitHub tokens named after Copilot make the lateral movement look like developer tooling.
5. The model was never consulted. A real file arrived, and the agent fetched it. Four ordinary components, used in order.

> Dormant configuration, live authority: the hook is inert in the repository and runs when any developer starts the agent. This time a file does arrive — a very ordinary backdoor — and the agent fetched it.

## Speaker notes

Same geometry as ForcedLeak, different components in red, and the objective legitimate here too: a developer starting work. Attacker-controlled data has become attacker-controlled configuration: a hook in the project's committed settings, which the harness treats as its own instructions rather than as content, and runs before the model is ever asked anything. The identity is a developer's, on a developer's machine, with whatever the developer can reach. The outbound channel is an ordinary download that nothing blocked. The sum is the same as before: capability the attacker wanted, obtained through authority the attacker never had.

The three readings deserve the same treatment as before. The repository contains the payload: configuration is code, and a configuration hook is executable intent, so review it like code — the defensive takeaway for the close. The agent is the loader: the first malicious file appears only after the agent fetched it, so a file-centric detector sees the backdoor and not the mechanism, and the mechanism is what repeats. The settings file is the supply chain: GTIG's phrase is "a supply chain vector internal to the organization," because the file is designed to be shared, and one commit reached every developer who opened those repositories.

Contrast with ForcedLeak in one sentence, pointing at the two figures: there, the red ran through the record, the retrieval and the authority, and the model obeyed; here it runs through the repository, the hook and the shell, and the model was never consulted. Both are the victim's own agent, run by the victim, serving the attacker. That is the pair to carry into the comparison.

## Transition

“Two cases, three incidents. Before naming the difference, compare them as defenders.”

## Sources

- [Google Threat Intelligence Group, GTIG AI Threat Tracker: Agentic Threat Activity Crosses a Significant Threshold (16 November 2026)](https://cloud.google.com/blog/topics/threat-intelligence/agentic-threat-activity-crosses-a-significant-threshold)
- [Claude Code documentation: settings files and their scope](https://docs.claude.com/en/docs/claude-code/settings)
- [Claude Code documentation: hooks](https://docs.claude.com/en/docs/claude-code/hooks)
