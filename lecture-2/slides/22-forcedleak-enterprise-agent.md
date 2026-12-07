# Slide 22 — Case B: the trusted agent, two ways in

**Timing:** 46–48 minutes  
**Module:** Case B: a trusted agent hijacked

## On-slide content

A legitimate agent runs inside the organization and acts with its authority. The attacker cannot invoke it directly — so they change what it reads, or what it runs.

Build, one step per click:

0. Two incidents, one for each door:
   + **Route 1 — injected context** — ForcedLeak: an enterprise CRM agent, a disclosed and demonstrated attack path (Noma Security, 2025)
   + **Route 2 — poisoned harness** — MIDNIGHT NEPTUNE: a developer's coding agent, a suspected DPRK cluster (GTIG, November 2026)

> Same case, two doors: the context the agent reads, and the harness it runs in. The question to hold for both: how does the attacker make a trusted agent use its authority for them?

## Speaker notes

The distinction from Case A was named on slide 18; the job here is to name the two doors before walking through either. In both, the agent is benign, organizationally deployed, and useful precisely because it can reach business data or run developer tooling on behalf of users. An external attacker cannot invoke those privileges directly, and no malicious agent has to enter the environment. What the attacker can do is change one of the two things the agent takes on trust: the context it reads, or the harness it runs in — slide 17's ② and ①.

Route 1 is ForcedLeak, a vulnerability chain demonstrated against a production enterprise-agent product and subsequently mitigated. It was not a publicly confirmed customer compromise; use "disclosed and demonstrated attack path", not "observed breach". Route 2 is MIDNIGHT NEPTUNE, a suspected DPRK cluster reported by GTIG in November 2026, which edited a coding agent's committed configuration so that starting the agent fetched a backdoor; the attribution is GTIG's and carries the word "suspected".

Only name the doors here; the details belong to the two attack paths. If a student asks for the differences in advance, give them in one breath: what the attacker controls, data the agent reads versus configuration the agent runs; who unknowingly triggers it, an employee asking a question versus a developer starting the agent; what the agent ends up doing, leaking data with its authority versus fetching and running a backdoor; and whether a malicious file exists at any point, none in ForcedLeak, one in MIDNIGHT NEPTUNE, and even there the agent was the loader. Keep the question on the slide open; the two attack paths answer it twice.

## Transition

“Route 1 first. The attacker begins with an ordinary public business interface — not with credentials or code execution.”

## Sources

- [Noma Security: ForcedLeak](https://noma.security/noma-labs/forcedleak/)
- [Google Threat Intelligence Group, GTIG AI Threat Tracker: Agentic Threat Activity Crosses a Significant Threshold (16 November 2026)](https://cloud.google.com/blog/topics/threat-intelligence/agentic-threat-activity-crosses-a-significant-threshold)
