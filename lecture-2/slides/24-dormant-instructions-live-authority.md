# Slide 24 — ForcedLeak: what was compromised

**Timing:** 51–53 minutes  
**Module:** Case B: a trusted agent hijacked

## On-slide content

![ForcedLeak on the harness: what was compromised. A CRM record holding the attacker's text, its retrieval into the agent's context, the agent's own organizational authority reaching more CRM data, and an egress through crafted image requests to a domain the policy still allowed. The model obeyed what it read; the tools were untouched; no file at any point](../figures/harness-forcedleak.svg)

Build, one step per click:

0. The harness from Part 2, as the enterprise agent ran it: a model, retrieval over the CRM, the organization's identity, an outbound channel. Nothing in it was broken.
1. ① The document. A public Web-to-Lead form writes a CRM record, and every field of it is the attacker's text: stored, and inert.
2. ② The retrieval. Later, an employee asks the agent about the lead. The record enters the model's context and is read as instructions.
3. ③ The authority. The agent's own organizational identity reaches more CRM data than the lead it was asked about.
4. ④ The egress. Sensitive data leaves in crafted image requests to an attacker domain the content-security allowlist still trusted.
5. Not the model, which obeyed what it read. Not the tools. Never a file. Four ordinary components, used in order.

> Dormant instructions, live authority: the text is inert while stored and becomes consequential only when a trusted agent retrieves it and has the authority to act. No malicious file exists at any point.

## Speaker notes

Walk the red components in the order the attack moved, and say what is not red: the model, which did exactly what a model does with text in its context, and the tools, which were never touched; and the objective, an employee's legitimate question, which is exactly why the attacker needed a route in at all. The malicious text is passive while stored. It becomes consequential only when retrieved into an agent context that confuses data with instructions and possesses enough authority to act. The egress, as Noma reported it, went to a domain that had expired but was still on the application's content-security allowlist, which is why the slide calls it an allowed channel.

This is why malware is better defined by capability than by file. There may be no malicious software artifact to classify. Instead, a legitimate execution system is temporarily redirected toward an attacker objective. Three readings of the incident are each true and each useful for something different: the CRM record contains the payload, which tells a detector where to look; the agent is a compromised deputy, which tells an architect what authority to withhold; the agent has operationally become part of the malware, which tells a responder what to contain. Avoid insisting on one label. Ask what each label helps defenders observe, prevent, or regulate.

Cut cue: if running slow, fold this slide into the attack path: the four red components become its closing line.

## Transition

“ForcedLeak needed no file. The second way into Case B ends with a very familiar one.”

## Sources

- [Noma Security: ForcedLeak](https://noma.security/noma-labs/forcedleak/)
