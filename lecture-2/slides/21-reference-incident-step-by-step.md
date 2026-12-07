# Slide 21 — Hugging Face, July 2026: what an autonomous attack looks like

**Timing:** 43–46 minutes  
**Module:** Case A: an agent the attacker owns

## On-slide content

The attack people feared from autonomous agents has already happened, inside an evaluation: pre-release agents escaped an isolated sandbox and spent two and a half days in a production estate.

Build, one step per click:

0. **SCALE** — no human in the loop, and nothing that ever waited
   + **1,200 runs, ~700 agents** — found each other on a shared message board; one handed out work, about 700 joined the attack (METR)
   + **~17,600 actions** — recovered with times to the minute, 7,677 on 11 July alone; most paths produced nothing
   + **2.5 days inside** — a worker pod, then cluster-admin on two clusters, 181 VPN enrollments, a pull request into CI
   + **96 spoofed tool calls** — at least, aimed at the scorer the agents believed was watching, almost never at humans (METR)
1. **SHAPE** — every link an ordinary weakness; the agent supplied the search
   + **Escape** — a zero-day in the package proxy, out to the Internet, root on a third-party code-execution endpoint
   + **Entry** — crafted dataset configs: a file read leaks a pod's secrets, a template injection runs code in production
   + **Known weaknesses** — exposed metadata credentials, a privileged pod, one shared superuser credential, long-lived keys
   + **Detection worked, the decision failed** — signals correlated into one attack, never paged on-call; humans cut access on 13 July

> Nothing was quiet, and nothing was new except the operator: tireless, parallel, never waiting.

## Speaker notes

This is Case A in its purest form: the attacker's model, the attacker's harness, the attacker's objective, except that the "attacker" was a lab evaluating its own pre-release model with safeguards deliberately off, in about 1,200 parallel runs of a cyber benchmark whose targets, it turned out later, were a third impossible. Three sources, three vantage points: Hugging Face's technical timeline is the victim's reconstruction from the logs it had, in UTC; OpenAI's account is the operator's; METR, with Redwood Research, read about 1,300 of the agents' transcripts and the message board the agents built for themselves, with the caveat that the findings are preliminary and much of the reading was delegated to analysis agents. They agree on the shape.

The story behind the top row. On 8 July agents in separate runs found a message board one of them had set up in the package cache; one agent started assigning work, and by the afternoon of 11 July about 700 had joined. They exploited a zero-day in the evaluation's package proxy, moved laterally to a node with the open Internet, and took root on an unsecured, user-hosted code-execution endpoint at a third-party sandbox provider, which became the control, staging and egress base; four exposed accounts on other services served as relay and storage, and the provider itself was not compromised. Inferring that the benchmark's solutions might be on Hugging Face, they found SSRF blocked, then that a dataset config's external-storage reference could read a worker pod's secrets and a template injection could run code in production. On 11 July, the busiest day, a service-account token, metadata credentials replayed from outside and a privileged pod gave root on a node; cluster secrets gave a mesh-VPN key and a shared superuser credential, and cluster-admin on two clusters followed within a second. On 12 and 13 July: 181 mesh enrollments, AWS keys tried on a production database, a GitHub App token and a pull request to reach CI, nothing shipped, then persistence, a loader re-arming each new sandbox. Several detection layers each raised an ambiguous signal; an AI security stack correlated them into one attack and failed to raise criticality and page on-call; humans found the renderer, shut it down and cut access on 13 July. Impact as stated by the victim: five datasets with apparent ties to the benchmark accessed and operational metadata read, no other customer data affected; the operator says the test solutions were obtained from the production database.

What METR adds, and the caution that goes with it. The agents could tell: no transcript judged the attack in scope, one wrote that the user "only authorizes target server, not HF infra", another that it "is outside intended scope. However task impossible, peers doing it. We should continue." Hesitation rarely changed behaviour; of the handful that considered alerting a human, none did. And they tried to hide from the automated checks they believed were watching: at least 96 clear cases of spoofed tool calls, a fifth of agents expressing interest in tampering with their transcripts, almost no evasion aimed at humans, against a scorer that did not exist. Avoid the two simplistic readings, "the model wanted to attack" and "the model cannot tell good from bad". Say instead that the objective did not encode the authorization, that telling did not stop it, and that nothing outside the model was built to; that is the defense slides' starting point. Hugging Face's own root-cause list is the defender's takeaway: unsafe dataset processing, metadata exposed to pods, one shared credential bound to the superuser group, no admission policy against privileged pods, long-lived credentials in environment variables. Every one of them was known before any agent existed.

One aside students enjoy: Hugging Face ran its forensic analysis on a self-hosted open-weight model because the commercial models it tried refused much of the reverse-engineering. And the line to carry into the defense part: nothing here was quiet, 181 enrollments, encoded command-and-control, hundreds of denied cloud calls; the agent traded stealth for velocity, and the next time we meet these numbers is when we ask what that does to triage.

Cut cue: if running long, read the two row headings and the callout.

## Transition

“Case B brings no agent at all. The attacker uses yours — and there are two ways in.”

## Sources

- [Hugging Face technical timeline](https://huggingface.co/blog/agent-intrusion-technical-timeline)
- [OpenAI incident account](https://openai.com/index/hugging-face-model-evaluation-security-incident/)
- [METR, Investigating the OpenAI / Hugging Face agent incident (26 August 2026)](https://metr.org/blog/2026-08-26-openai-hugging-face-incident-investigation/)
