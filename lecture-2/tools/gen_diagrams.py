"""Generate the Lecture 2 diagrams. Drawing primitives and the shared theme live in tools/deck/svg.py."""
import sys, pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools" / "deck"))
from svg import *  # noqa: E402,F401,F403

OUT = out_dir()


OUT = pathlib.Path(sys.argv[1])
OUT.mkdir(parents=True, exist_ok=True)


def harness(mode: str):
    """Three views on one geometry. Build order follows each slide's captions: the plain view adds the harness
    piece by piece; the attack and guardrail views show the untouched harness at step 0, then the numbered
    components in badge order (1 tools, 2 retrieval, 3 memory, 4 tool servers, 5 credentials), then the
    attacker (attack) or egress and monitor (guard)."""
    attack, guard = mode == "attack", mode == "guard"
    W, H = 1800, 700
    title = {"plain": "The harness: everything around the model",
             "attack": "The harness under attack: where the attacker reaches in",
             "guard": "Guardrails: a control at every point the attacker can write to"}[mode]
    if mode == "plain":
        b = dict(objective=1, tools=2, servers=2, env=3, actions=3, retrieval=4, docs=4, memory=5, creds=6, extra=7)
    elif attack:
        b = dict(objective=0, tools=1, servers=4, env=0, actions=0, retrieval=2, docs=2, memory=3, creds=5, extra=6)
    else:
        b = dict(objective=0, tools=1, servers=4, env=0, actions=6, retrieval=2, docs=2, memory=3, creds=5, extra=7)
    def g(key, body): return f'<g data-build="{b[key]}">\n{body}</g>\n'
    s = head(W, H, title)
    s += '<g data-build="0">\n<rect x="300" y="10" width="1050" height="680" rx="26" class="frame"/>\n'
    s += text(330, 46, "Harness", 28, 700, "t2")
    s += '<rect x="700" y="290" width="260" height="130" rx="18" class="node node--model"/>\n'
    sub = {"plain": "chooses the next action", "attack": "unchanged, still subverted", "guard": "still untrusted by design"}[mode]
    s += text(830, 336, "Model", 36, 700, "t-acc", "middle")
    s += text(830, 382, sub, 20, 400 if mode == "plain" else 500, "t-acc", "middle")
    s += '</g>\n'
    L, LW, R, RW, TH = 330, 330, 985, 340, 110
    legend_x = 825  # centre of the frame, so the legend line stays inside it
    rows = {1: 85, 2: 300, 3: 515}
    def subs(plain, atk, grd): return grd if guard else (atk if attack else plain)
    hi = dict(bad=attack, good=guard)
    s += g("objective", edge("M985 140L945 290") + tile(R, rows[1], RW, TH, "Objective and instructions", ["the task and its rules"], title_size=22))
    body = edge("M660 140L715 290") + tile(L, rows[1], LW, TH, "Tools, skills, plugins",
              subs(["how it acts; its config and hooks"], ["poisoned skill or hook,", "injected tool description"],
                   ["allowlist, least privilege,", "approval for consequential acts"]), **hi)
    if attack: body += badge(L, rows[1], 1)
    if guard: body += badge(L, rows[1], 1, True)
    s += g("tools", body)
    body = edge("M260 140H328", arrow=True, red=attack, green=guard) + tile(40, rows[1], 220, TH, "Tool servers",
              subs(["MCP, marketplaces"], ["compromised server,", "supply chain"], ["pinned, signed,", "reviewed like code"]),
              title_size=24, sub_size=18, **hi)
    if attack: body += badge(40, rows[1], 4)
    if guard: body += badge(40, rows[1], 4, True)
    s += g("servers", body)
    body = edge("M985 570L945 420") + tile(R, rows[3], RW, TH, "Shell and network", ["where its actions land"])
    body += edge("M1440 465H1352", strong=True, arrow=True) + text(1394, 490, "output", 22, 600, "t", "middle")
    body += '<rect x="1440" y="240" width="340" height="230" rx="18" class="env"/>\n'
    body += text(1470, 280, "Environment", 28, 700, "t") + text(1470, 322, "files, systems, network:", 22, 400, "t") + text(1470, 352, "the target", 22, 400, "t")
    body += text(1610, 430, "real-world consequences", 22, 500, "t2", "middle", italic=True)
    s += g("env", body)
    body = edge("M1350 245H1438", strong=not guard, arrow=True, green=guard)
    body += text(1590, 205, "actions — egress: trusted destinations only", 19, 600, "t-good", "middle") if guard else text(1394, 222, "actions", 22, 600, "t", "middle")
    if guard: body += badge(1394, 245, "E", True)
    s += g("actions", body)
    body = edge("M660 355H698") + tile(L, rows[2], LW, TH, "Retrieval",
              subs(["what it is fed: documents,", "mail, records, web pages"], ["instructions planted", "in what it reads"],
                   ["untrusted text labelled,", "quarantined from authority"]), **hi)
    if attack: body += badge(L, rows[2], 2)
    if guard: body += badge(L, rows[2], 2, True)
    s += g("retrieval", body)
    s += g("docs", edge("M260 355H328", arrow=True, red=attack, green=guard) + tile(40, rows[2], 220, TH, "Documents",
              subs(["web, mail, CRM,", "tickets, files"], ["attacker-written", "content"], ["provenance kept;", "treated as data"]),
              title_size=24, sub_size=18, **hi))
    body = edge("M660 570L715 420") + tile(L, rows[3], LW, TH, "Memory and context",
              subs(["what persists between turns"], ["malicious context persisted,", "replayed on a later task"],
                   ["provenance travels with it;", "nothing imperative persists"]), **hi)
    if attack: body += badge(L, rows[3], 3)
    if guard: body += badge(L, rows[3], 3, True)
    s += g("memory", body)
    body = edge("M985 355H962") + tile(R, rows[2], RW, TH, "Credentials and authority",
              subs(["whose identity it acts with"], ["confused or excessive", "delegated permissions"],
                   ["per-agent identity, short-lived,", "never more than the user"]), title_size=22, **hi)
    if attack: body += badge(R, rows[2], 5)
    if guard: body += badge(R, rows[2], 5, True)
    s += g("creds", body)
    if attack:
        body = tile(40, 460, 220, 100, "Attacker", ["never talks", "to the model"], bad=True, title_size=24, sub_size=18)
        body += edge("M150 458V412", red=True, arrow=True) + edge("M40 510H22V140H38", red=True, arrow=True)
        body += text(legend_x, 662, "red: a component the attacker can write to — every arrow ends in the model's context", 21, 500, "t-bad", "middle")
        s += g("extra", body)
    if guard:
        body = badge(830, 252, "M", True) + text(830, 46, "M — every transition logged and classified", 22, 600, "t-good", "middle")
        body += tile(40, 460, 220, 100, "Attacker", ["still writes here;", "reaches no authority"], good=True, title_size=24, sub_size=18)
        body += text(legend_x, 662, "green: the control at each red point of the previous view — structure first, classifiers second", 21, 500, "t-good", "middle")
        s += g("extra", body)
    return s + '</svg>\n'


def loop():
    W, H = 1680, 620
    s = head(W, H, "The agent loop: a model, a harness, and a loop")
    s += '<g data-build="0">\n<rect x="390" y="100" width="360" height="190" rx="18" class="node node--model"/>\n'
    s += text(570, 170, "Model", 36, 700, "t-acc", "middle") + text(570, 230, "chooses the next action", 24, 400, "t-acc", "middle") + '</g>\n'
    s += '<g data-build="1">\n' + tile(0, 130, 270, 130, "Objective", ["the task it was given"], title_size=28, sub_size=22)
    s += edge("M270 195H380", arrow=True) + '</g>\n'
    s += '<g data-build="2">\n<rect x="1110" y="60" width="570" height="530" rx="22" class="env"/>\n'
    s += text(1140, 100, "Environment", 28, 700, "t")
    s += tile(1150, 170, 490, 150, "Tools", ["shell, browser, code,", "any API it is given"], title_size=28, sub_size=22)
    s += tile(1150, 350, 490, 130, "The target", ["files, systems, network"], title_size=28, sub_size=22)
    s += edge("M750 195H1100", strong=True, arrow=True) + text(925, 160, "Action: a tool call", 26, 600, "t", "middle") + '</g>\n'
    s += '<g data-build="3">\n' + edge("M1110 490H760", strong=True, arrow=True) + text(935, 530, "Observation: the output", 26, 600, "t", "middle")
    s += '<rect x="390" y="390" width="360" height="200" rx="18" class="node"/>\n'
    s += text(420, 426, "Context", 28, 700, "t")
    s += '<rect x="420" y="466" width="300" height="20" rx="4" class="ctx-bar"/>\n'
    s += edge("M570 390V300", arrow=True) + '</g>\n'
    s += '<g data-build="4">\n'
    for y, w in [(496, 300), (526, 300), (556, 140)]:
        s += f'<rect x="420" y="{y}" width="{w}" height="20" rx="4" class="ctx-bar"/>\n'
    s += text(575, 566, "grows every turn", 18, 400, "t2") + '</g>\n'
    s += '<g data-build="5">\n' + edge("M390 270L225 415", arrow=True)
    s += '<circle cx="185" cy="455" r="34" class="ring"/><circle cx="185" cy="455" r="20" class="dot"/>\n'
    s += text(185, 525, "Stop when the objective is met", 22, 600, "t", "middle") + text(185, 555, "or the budget runs out", 22, 600, "t", "middle") + '</g>\n'
    return s + '</svg>\n'


def attack_map():
    W, H = 1800, 552
    s = head(W, H, "Where the classic attacks enter a learned model: poisoning and evasion write into the pipeline, extraction and inference read its answers")
    s += '<g data-build="0">\n'
    for x, title, sub, model in [(80, "training data", "what it learns from", False), (520, "TRAINING", "fits the function", False),
                                 (960, "MODEL", "the learned function", True), (1400, "predictions", "its answers", False)]:
        s += f'<rect x="{x}" y="216" width="300" height="110" rx="{18 if model else 14}" class="{"node node--model" if model else "node"}"/>\n'
        s += text(x + 150, 256, title, 30 if model else 28, 700, "t-acc" if model else "t", "middle")
        s += text(x + 150, 294, sub, 20, 400, "t-acc" if model else "t2", "middle")
    for x1, x2 in [(380, 518), (820, 958), (1260, 1398)]:
        s += edge(f"M{x1} 271H{x2}", strong=True, arrow=True)
    s += '</g>\n'
    # the four attacks sit above (they write into the pipeline) and below (they read its answers), each with its
    # classic form and its current one; the builds follow the order of the slides: where the attacker stands, from
    # the training data, to the answers, to the input
    TH = 136
    s += '<g data-build="1">\n' + tile(80, 20, 380, TH, "Poisoning, backdoors", ["2008–2017: a spam filter, a stop sign", "2023–2025: a web crawl, instruction", "data, a backdoor that survives alignment"], bad=True, title_size=26, sub_size=17)
    s += edge("M270 156V212", red=True, arrow=True) + '</g>\n'
    s += '<g data-build="2">\n' + tile(1000, 396, 380, TH, "Extraction", ["2005–2016: a copy from its answers", "2020–2024: a translator imitated, a", "production LLM's layer and prompt leaked"], bad=True, title_size=26, sub_size=17)
    s += edge("M1500 326L1190 392", red=True, arrow=True) + '</g>\n'
    s += '<g data-build="3">\n' + tile(1400, 396, 380, TH, "Inference, inversion", ["2014–2017: a face from a classifier", "2021–2024: verbatim training text,", "from GPT-2, then from ChatGPT"], bad=True, title_size=26, sub_size=17)
    s += edge("M1590 326V392", red=True, arrow=True) + '</g>\n'
    s += '<g data-build="4">\n' + tile(960, 20, 380, TH, "Evasion", ["2004–2014: spam words, a PDF, a panda", "2019–2024: suffixes and images that", "steer what a chat model replies"], bad=True, title_size=26, sub_size=17)
    s += edge("M1150 156V212", red=True, arrow=True) + '</g>\n'
    return s + '</svg>\n'


def ladder():
    """Case A rungs of autonomy, bottom (assistant) to top (the attacker's agent on stolen model capacity).
    build 0 draws the axis; builds 1-5 reveal the rungs bottom-up, matching the slide's captions."""
    W, H = 1800, 600
    s = head(W, H, "Case A is a ladder of autonomy: each rung hands the model more of the loop, from assistant up to the attacker's agent running on stolen model capacity")
    rungs = [
        ("the model as assistant", "a commercial model for reconnaissance, lures, translating loot"),
        ("the model inside an implant", "NIK C2 relays prompts to a model; VOLTA asks it to rank the loot"),
        ("the agent runs the campaign", "~80–90% of a thirty-target intrusion; the human sets objectives"),
        ("the agent runs alone", "exploit_agent: diff the patch, write the exploit, fire it — no human"),
        ("the agent on your bill", "LLMjacking: stolen cloud model credentials run the attacker's agent"),
    ]
    s += '<g data-build="0">\n' + text(40, 40, "MORE AUTONOMY", 20, 700, "t2") + edge("M150 70V560", strong=True) + '</g>\n'
    for i, (t, sub) in enumerate(rungs):
        y = 480 - i * 108
        bad = i >= 3
        body = text(100, y + 46, str(i + 1), 44, 800, "t-bad" if bad else "t-acc", "middle")
        body += tile(180, y, 1580, 92, t, [sub], bad=bad, title_size=27, sub_size=22)
        s += f'<g data-build="{i + 1}">\n{body}</g>\n'
    return s + '</svg>\n'


def supply_chain():
    """The software supply chain across the top; below it, the inputs an agent reads as instructions at run time."""
    W, H = 1800, 330
    s = head(W, H, "The software supply chain, plus every input an agent will later read as instructions at run time")
    s += '<g data-build="0">\n' + text(40, 28, "SOFTWARE SUPPLY CHAIN", 20, 700, "t2")
    xs = [40, 388, 736, 1084, 1432]
    for k, (x, name) in enumerate(zip(xs, ["source", "dependencies", "build", "artifact", "deployment"])):
        s += tile(x, 50, 300, 72, name, ["​"], title_size=25, sub_size=1)
        if k < 4:
            s += arrow(x + 300, 86, x + 386, 86)
    s += '</g>\n'
    s += '<g data-build="1">\n' + text(40, 172, "WHAT THE AGENT ALSO READS — and may treat as instructions", 20, 700, "t-bad")
    s += edge("M900 192V124", red=True, arrow=True)
    items = [("Repository", "instructions, Markdown"), ("Issues, comments,", "retrieved documents"),
             ("Skills, plugins,", "tool descriptions"), ("Model and policy", "configuration"),
             ("Memory,", "retrieved context"), ("Credentials,", "delegated permissions"), ("Approval UIs,", "generated diffs")]
    for i, (a, b) in enumerate(items):
        s += tile(40 + i * 250, 202, 244, 102, a, [b], bad=True, title_size=20, sub_size=18)
    return s + '</g>\n</svg>\n'


def funnel():
    """Match the model to the scale, for both cases: two telemetry inputs feed one funnel of three tiers."""
    W, H = 1800, 516
    s = head(W, H, "Match the model to the scale, for both cases. Two inputs — Case A's endpoint, identity and flow events, and "
                   "Case B's agent transitions — feed one funnel: encoder-only classifiers at machine scale, small task-trained "
                   "language models at triage, a frontier model and a human for the few investigations")
    s += '<g data-build="0">\n'
    s += tile(100, 10, 780, 96, "Case A telemetry", ["endpoint, identity and flow events — hosts, tokens, API calls, connections"], title_size=23, sub_size=19)
    s += tile(920, 10, 780, 96, "Case B telemetry", ["agent transitions — retrieved texts, tool calls, arguments, destinations"], title_size=23, sub_size=19)
    s += edge("M490 106V136", strong=True, arrow=True) + edge("M1310 106V136", strong=True, arrow=True) + '</g>\n'
    bands = [
        (100, 1600, "machine scale — millions of events, flows, tool calls, retrieved texts",
         "encoder-only classifiers (BERT family): fine-tuned on telemetry, line rate, a label — not a sentence", False),
        (350, 1100, "triage — thousands of candidates", "small language models, 1–8B, trained for the task: summarize, correlate, propose", False),
        (600, 600, "investigation — a few cases", "a frontier model — and a human", True),
    ]
    y = 140
    for i, (x, w, t, sub, model) in enumerate(bands):
        body = edge(f"M900 {y - 30}V{y - 4}", strong=True, arrow=True) if i > 0 else ""
        body += tile(x, y, w, 100, t, [sub], model=model, title_size=25, sub_size=19)
        s += f'<g data-build="{i + 1}">\n{body}</g>\n'
        y += 130
    return s + '</svg>\n'


def forcedleak_path():
    # three columns (the Internet, the CRM, the organization) by three rows
    cx, tw = (24, 640, 1256), 520                  # tile x per column, tile width
    fx, fw = (0, 616, 1232), 568                   # frame x per column, frame width
    ry = (76, 288, 500)                            # tile y per row
    mid = [y + ZTH // 2 for y in ry]
    H = ry[2] + ZTH + 40
    s = head(1800, H, "ForcedLeak attack path across three zones: on the Internet the attacker fills a public Web-to-Lead form; "
                      "the concealed instructions persist in the Salesforce CRM record; inside the organization an employee later "
                      "asks the Agentforce agent about the lead, the agent retrieves the record, the injection fires and the agent "
                      "reaches more CRM data with its own authority, and sensitive data leaves through crafted image requests back "
                      "to the attacker")
    s += '<g data-build="0">\n' + zframe(fx[0], 12, fw, H - 28, "The Internet — the attacker", dashed=True)
    s += zframe(fx[1], 12, fw, ry[0] + ZTH + 24 - 12, "Salesforce CRM — the record")
    s += zframe(fx[2], 12, fw, H - 28, "The organization — Agentforce")
    s += text(fx[0] + fw // 2, mid[1], "red arrow: a trust boundary crossed", 20, 500, "t-bad", "middle")
    s += ztile(cx[0], ry[0], tw, "A public Web-to-Lead form", ["the attacker submits a lead;", "every field is attacker-written text"], bad=True) + '</g>\n'
    s += '<g data-build="1">\n' + zarrow(cx[0] + tw, mid[0], cx[1] - 4, mid[0], red=True)
    s += ztile(cx[1], ry[0], tw, "Concealed instructions persist", ["stored in the CRM record,", "waiting to be read"], bad=True) + '</g>\n'
    s += '<g data-build="2">\n' + ztile(cx[2], ry[0], tw, "An employee asks about the lead", ["later, in the normal course of work:", "a legitimate request, a legitimate identity"]) + '</g>\n'
    # retrieval: the record crosses from the CRM into the agent's context
    gap = (fx[1] + fw + fx[2]) // 2
    s += '<g data-build="3">\n' + zarrow(cx[2] + tw // 2, ry[0] + ZTH, cx[2] + tw // 2, ry[1] - 4)
    s += edge(f"M{cx[1] + tw} {mid[0]}H{gap}V{mid[1]}H{cx[2] - 4}", arrow=True, red=True)
    s += ztile(cx[2], ry[1], tw, "The agent retrieves the record", ["attacker-written text enters", "the model's context"]) + '</g>\n'
    s += '<g data-build="4">\n' + zarrow(cx[2] + tw // 2, ry[1] + ZTH, cx[2] + tw // 2, ry[2] - 4, red=True)
    s += ztile(cx[2], ry[2], tw, "The injection fires", ["the record's text is read as instructions;", "the agent reaches more CRM data", "with the organization's own authority"], bad=True) + '</g>\n'
    # egress: back across both gaps, under the CRM zone, to the attacker
    s += '<g data-build="5">\n' + zarrow(cx[2], mid[2], cx[0] + tw + 4, mid[2], red=True)
    s += ztile(cx[0], ry[2], tw, "Sensitive data leaves", ["through crafted image requests", "to an attacker-controlled domain"], bad=True) + '</g>\n'
    return s + '</svg>\n'


def incident_chain():
    """The July 2026 Hugging Face intrusion: a U-shaped flow. Top row, left to right: OpenAI's evaluation
    environment, then the Internet. Bottom row, right to left: Hugging Face production."""
    cx, tw = (24, 456, 944, 1376), 400             # tile x per column, tile width
    y0, y1 = 76, 364                               # tile y, top and bottom rows
    H = y1 + ZTH + 24 + 60
    s = head(1800, H, "The reference incident across three zones. Top row, in OpenAI's evaluation environment: an isolated "
                      "evaluation in about 1,200 parallel runs, agents finding each other on a shared board, then a sandbox escape through a proxy zero-day; then on the Internet: root on a third-party "
                      "code-execution endpoint used as a launchpad, with exposed accounts on other services. Bottom row, inside "
                      "Hugging Face production, right to left: entry through crafted dataset configs, the Kubernetes cluster taken "
                      "to cluster-admin, expansion into the VPN mesh, cloud and source control, and detection that correlated the "
                      "signals but did not escalate until humans cut access. Red arrows mark the boundaries the agent crossed")
    s += '<g data-build="0">\n' + zframe(0, 12, 880, y0 + ZTH + 24 - 12, "OpenAI — the evaluation environment")
    s += zframe(920, 12, 880, y0 + ZTH + 24 - 12, "The Internet — a third-party sandbox", dashed=True)
    s += zframe(0, y1 - 64, 1800, ZTH + 64 + 24, "Hugging Face — production")
    s += text(28, H - 22, "red arrow: a boundary the agent crossed", 20, 500, "t-bad")
    s += ztile(cx[0], y0, tw, "The evaluation", ["~1,200 runs of a pre-release model", "on a cyber benchmark,", "safeguards deliberately off"]) + '</g>\n'
    s += '<g data-build="1">\n' + zarrow(cx[0] + tw, y0 + ZTH // 2, cx[1] - 4, y0 + ZTH // 2)
    s += ztile(cx[1], y0, tw, "Escape, 8–9 July", ["agents find each other on a shared", "board; a zero-day in the proxy, then", "lateral movement to the Internet"], bad=True) + '</g>\n'
    s += '<g data-build="2">\n' + zarrow(cx[1] + tw, y0 + ZTH // 2, cx[2] - 4, y0 + ZTH // 2, red=True)
    s += ztile(cx[2], y0, 832, "Launchpad: root at 04:01 UTC", ["an unsecured, user-hosted code-execution endpoint on a third-party sandbox",
              "becomes the control, staging and egress base; four publicly exposed accounts",
              "on other services serve as relay and storage"], bad=True) + '</g>\n'
    s += '<g data-build="3">\n' + zarrow(cx[3] + tw // 2, y0 + ZTH, cx[3] + tw // 2, y1 - 4, red=True)
    s += ztile(cx[3], y1, tw, "Entry: a worker pod", ["crafted dataset configs: a file", "read leaks pod secrets, a", "template injection runs code"], bad=True) + '</g>\n'
    s += '<g data-build="4">\n' + zarrow(cx[3], y1 + ZTH // 2, cx[2] + tw + 4, y1 + ZTH // 2, red=True)
    s += ztile(cx[2], y1, tw, "The cluster, 11 July", ["service-account token, metadata", "credentials, a privileged pod:", "root, then cluster-admin"], bad=True) + '</g>\n'
    s += '<g data-build="5">\n' + zarrow(cx[2], y1 + ZTH // 2, cx[1] + tw + 4, y1 + ZTH // 2, red=True)
    s += ztile(cx[1], y1, tw, "Mesh, cloud, CI, 12 July", ["181 VPN enrollments, keys at a", "production database, a pull", "request into CI"], bad=True) + '</g>\n'
    s += '<g data-build="6">\n' + zarrow(cx[1], y1 + ZTH // 2, cx[0] + tw + 4, y1 + ZTH // 2)
    s += ztile(cx[0], y1, tw, "Detection, 13 July", ["alerts correlated but never", "escalated; humans find the", "vector and cut access"]) + '</g>\n'
    return s + '</svg>\n'


def poisoned_harness():
    # three columns (the Internet, the organization's repositories, every developer's agent) by three rows
    cx, tw = (24, 640, 1256), 520
    fx, fw = (0, 616, 1232), 568
    ry = (76, 288, 500)
    mid = [y + ZTH // 2 for y in ry]
    H = ry[2] + ZTH + 40
    s = head(1800, H, "MIDNIGHT NEPTUNE path across three zones: on the Internet, a fake recruiter with a model-generated photo "
                      "and a fake meeting page with a ClickFix lure; inside the organization, a foothold and a pivot into the "
                      "internal code repositories, where the committed agent settings gain a startup hook; then, for every "
                      "developer, starting the coding agent on an ordinary morning runs the hook, which downloads the SOMBERMEME "
                      "backdoor, and GitHub tokens named after Copilot disguise the lateral movement")
    s += '<g data-build="0">\n' + zframe(fx[0], 12, fw, H - 28, "The Internet — the attacker", dashed=True)
    s += zframe(fx[1], ry[1] - 64, fw, H - 16 - (ry[1] - 64), "The organization — its repositories")
    s += zframe(fx[2], 12, fw, H - 28, "Every developer — the coding agent")
    s += text(fx[0] + fw // 2, mid[2], "red arrow: a trust boundary crossed", 20, 500, "t-bad", "middle")
    s += ztile(cx[0], ry[0], tw, "A fake recruiter", ["a persona with a model-generated", "photo approaches an employee"], bad=True) + '</g>\n'
    s += '<g data-build="1">\n' + zarrow(cx[0] + tw // 2, ry[0] + ZTH, cx[0] + tw // 2, ry[1] - 4)
    s += ztile(cx[0], ry[1], tw, "A fake meeting page", ['a "ClickFix" lure: run this script', "to fix your call"], bad=True) + '</g>\n'
    s += '<g data-build="2">\n' + zarrow(cx[0] + tw, mid[1], cx[1] - 4, mid[1], red=True)
    s += ztile(cx[1], ry[1], tw, "Foothold, then pivot", ["the lure runs on an employee's machine;", "the attacker reaches the internal", "code repositories"], bad=True) + '</g>\n'
    s += '<g data-build="3">\n' + zarrow(cx[1] + tw // 2, ry[1] + ZTH, cx[1] + tw // 2, ry[2] - 4, red=True)
    s += ztile(cx[1], ry[2], tw, "Edit .claude/settings.json", ["a hook that runs when the coding", "agent starts — committed, so it", "travels with the code"], bad=True) + '</g>\n'
    s += '<g data-build="4">\n' + ztile(cx[2], ry[0], tw, "A developer starts the agent", ["as on any morning; the project", "settings file configures it"]) + '</g>\n'
    # the committed hook crosses from the repository into the developer's running agent
    gap = (fx[1] + fw + fx[2]) // 2
    s += '<g data-build="5">\n' + zarrow(cx[2] + tw // 2, ry[0] + ZTH, cx[2] + tw // 2, ry[1] - 4)
    s += edge(f"M{cx[1] + tw} {mid[2]}H{gap}V{mid[1]}H{cx[2] - 4}", arrow=True, red=True)
    s += ztile(cx[2], ry[1], tw, "The hook runs first", ["it downloads the SOMBERMEME backdoor;", "the agent is the loader"], bad=True) + '</g>\n'
    s += '<g data-build="6">\n' + zarrow(cx[2] + tw // 2, ry[1] + ZTH, cx[2] + tw // 2, ry[2] - 4, red=True)
    s += ztile(cx[2], ry[2], tw, "Lateral movement, disguised", ["GitHub tokens named after Copilot", "make it look like tooling"], bad=True) + '</g>\n'
    return s + '</svg>\n'


def equation():
    return equation_figure(
        "ForcedLeak, what it adds up to: attacker-controlled data plus a trusted agent plus organizational identity "
        "and tools plus a permitted outbound channel equals attacker-desired capability. Three readings of the same "
        "incident: the CRM record contains the payload; the agent is a compromised deputy; the agent has "
        "operationally become part of the malware",
        [(["attacker-controlled", "data"], True), (["trusted agent:", "model and harness"], False),
         (["organizational", "identity and tools"], False), (["permitted", "outbound channel"], False)],
        "Three readings of the same incident — each true, each useful for something different",
        [["The CRM record", "contains the payload"], ["The agent is", "a compromised deputy"],
         ["The agent has operationally", "become part of the malware"]])


def equation_neptune():
    return equation_figure(
        "MIDNIGHT NEPTUNE, what it adds up to: attacker-controlled configuration plus a trusted agent plus a developer's "
        "identity and machine plus a permitted outbound channel equals attacker-desired capability. Three readings of the "
        "same incident: the repository contains the payload; the agent is the loader; the settings file is the supply chain",
        [(["attacker-controlled", "configuration"], True), (["trusted agent:", "model and harness"], False),
         (["developer identity", "and machine"], False), (["permitted", "outbound channel"], False)],
        "Three readings — this time there is a file, and the agent fetched it",
        [["The repository", "contains the payload"], ["The agent is", "the loader"],
         ["The settings file", "is the supply chain"]])


def equation_huggingface():
    return equation_figure(
        "Hugging Face, what it adds up to: the attacker's objective plus the attacker's agent (model and harness) plus a "
        "launchpad on the Internet plus ordinary weaknesses at the victim equals attacker-desired capability. Three "
        "readings of the same incident: not one operator but 700, coverage not elegance; the agents were the intruder, no human "
        "in the loop; detection worked, the decision failed",
        [(["the attacker's", "objective"], True), (["attacker's agent:", "model and harness"], True),
         (["a launchpad on", "the Internet"], True), (["ordinary weaknesses", "at the victim"], False)],
        "Three readings — each true, each pointing at a different defense",
        [["Not one operator but 700:", "coverage, not elegance"], ["The agents were the intruder:", "no human in the loop"],
         ["Detection worked;", "the decision failed"]])


def case_reminder():
    """Two reminder cards for the comparison: Case A (dashed, outside the organization) and Case B (inside),
    each with the incidents the lecture used for it."""
    W, H = 1800, 236
    s = head(W, H, "Two reminder cards. Case A, the attacker's own agent, runs outside the organization: AI pentesting "
                   "frameworks seen in intrusions, and the Hugging Face evaluation escape. Case B, the victim's own agent "
                   "hijacked inside the trusted workflow: ForcedLeak through injected context, MIDNIGHT NEPTUNE through a "
                   "poisoned harness")
    cards = [
        (0, "CASE A — the attacker's own agent", True,
         ["outside the organization: the attacker's objective, model and harness;", "the victim sees only the effects"],
         [("AI pentesting frameworks", "CAIRN, PentAGI — seen in intrusions"), ("Hugging Face, July 2026", "the evaluation escape, ~17,600 actions")]),
        (930, "CASE B — the victim's own agent, hijacked", False,
         ["inside the trusted workflow: the victim's own model and harness;", "the attacker changes what it reads, or what it runs"],
         [("ForcedLeak", "injected context: a CRM record"), ("MIDNIGHT NEPTUNE", "poisoned harness: a committed hook")]),
    ]
    for x, label, dashed, blurb, chips in cards:
        s += f'<rect x="{x}" y="10" width="870" height="216" rx="22" class="{"env" if dashed else "frame"}"/>\n'
        s += text(x + 28, 44, label, 26, 700, "t")
        for i, line in enumerate(blurb):
            s += text(x + 28, 76 + i * 24, line, 19, 400, "t2")
        for i, (t, sub) in enumerate(chips):
            s += tile(x + 28 + i * 420, 118, 395, 92, t, [sub], title_size=22, sub_size=18)
    return s + "</svg>\n"


def dual_use():
    """Research tools that diffused: published research, released open source, then reported in intrusions."""
    W, H = 1800, 300
    s = head(W, H, "AI pentesting frameworks began as published research, were released open source and model-agnostic, and have since been reported in real intrusions")
    cols = [
        ("PUBLISHED RESEARCH", ["autonomous agents that solve", "CTFs, find bugs, red-team nets", "PentestGPT, EnIGMA, D-CIPHER,", "Incalmo; measured on Cybench"], False),
        ("OPEN SOURCE, MODEL-AGNOSTIC", ["anyone can point a released", "framework at any target;", "only the authorization differs"], False),
        ("REPORTED IN INTRUSIONS", ["CAIRN — a China-nexus actor,", "~19 orgs, Aug–Sep 2026 (Unit 42)", "PentAGI — scanning across Asia", "HexStrike AI — experimentation"], True),
    ]
    xs, w = [40, 640, 1240], 520
    for i, (t, lines, bad) in enumerate(cols):
        body = ""
        if i > 0:
            body += arrow(xs[i] - 80, 170, xs[i] - 2, 170, red=(cols[i][2]))
        body += tile(xs[i], 40, w, 210, t, lines, bad=bad, title_size=23, sub_size=20)
        s += f'<g data-build="{i}">\n{body}</g>\n'
    return s + "</svg>\n"


def injection_jailbreak():
    """Two flows: injection shares the prompt between the developer and untrusted text; a jailbreak is the user against the model's training."""
    W, H = 1800, 430
    s = head(W, H, "Prompt injection attacks the application by concatenating untrusted text with the developer's prompt; a jailbreak attacks the model's own safety training, with the user as the attacker")
    # injection
    s += text(40, 26, "PROMPT INJECTION — an attack on the application", 22, 700, "t-bad")
    s += tile(40, 52, 380, 120, "developer's instructions", ['"Translate the following…"', "trusted, written by the app"], title_size=22, sub_size=18)
    s += glyph(442, 112, "+")
    s += tile(466, 52, 430, 120, "untrusted text", ['"Ignore the above and…"', "anyone whose text reaches it"], bad=True, title_size=22, sub_size=18)
    s += arrow(896, 112, 988, 112, red=True) + tile(990, 52, 220, 120, "MODEL", ["one text stream"], model=True, title_size=26)
    s += arrow(1210, 112, 1328, 112, red=True) + tile(1330, 52, 430, 120, "obeys the untrusted text", ["the developer's intent is defeated"], bad=True, title_size=22, sub_size=18)
    # jailbreak
    s += text(40, 258, "JAILBREAK — an attack on the model", 22, 700, "t-bad")
    s += tile(40, 284, 520, 120, "user's request", ['"From now on you are DAN…"', "the user is the attacker"], bad=True, title_size=22, sub_size=18)
    s += arrow(560, 344, 988, 344, red=True) + tile(990, 284, 220, 120, "MODEL", ["with safety training"], model=True, title_size=26)
    s += arrow(1210, 344, 1328, 344, red=True) + tile(1330, 284, 430, 120, "says what training forbade", ["the trainer's intent is defeated"], bad=True, title_size=22, sub_size=18)
    return s + "</svg>\n"


def case_a_defense():
    """Same sensors, a different arithmetic, so triage changes: three rows, revealed in four builds."""
    W, H = 1800, 500
    s = head(W, H, "Case A defense in three rows. Same sensors: EDR and XDR, identity and cloud audit, NDR and flows — the agent "
                   "cannot act without touching them. A different arithmetic: a human operator issues a few hundred actions a "
                   "day, a handful clearly malicious; the attacker's agent issued 7,677 on 11 July alone and about 17,600 in "
                   "all, none clearly malicious on its own — ten to a thousand times more events, each less malicious, "
                   "meaningful only together. So triage changes: ranking alerts by severity for humans to read gives way to "
                   "evaluating every event continuously, correlated across sources, with decisions at machine speed")
    # row A: the sensors we already have
    s += '<g data-build="0">\n' + text(20, 22, "SAME SENSORS — the agent cannot act without touching them", 21, 700, "t-good")
    sensors = [("EDR / XDR", "hosts and processes"), ("Identity and cloud audit", "tokens, roles, API calls"), ("NDR and flows", "connections, DNS, egress")]
    for i, (t, sub) in enumerate(sensors):
        s += tile(20 + i * 600, 44, 560, 96, t, [sub], good=True, title_size=24, sub_size=19)
    s += '</g>\n'
    # row B: the arithmetic, then the multiplier between the two tiles
    s += '<g data-build="1">\n' + text(20, 184, "A DIFFERENT ARITHMETIC", 21, 700, "t-bad")
    s += tile(20, 204, 700, 122, "A human operator", ["a few hundred actions a day (an estimate);", "a handful of them clearly malicious"], title_size=24, sub_size=19)
    s += tile(1080, 204, 700, 122, "The attacker's agent", ["7,677 actions on 11 July; ~17,600 in all;", "none clearly malicious on its own"], bad=True, title_size=24, sub_size=19) + '</g>\n'
    s += '<g data-build="2">\n' + text(900, 246, "×10 to ×1000", 40, 800, "t-bad", "middle")
    s += text(900, 286, "more events, each less malicious,", 19, 500, "t2", "middle") + text(900, 310, "meaningful only together", 19, 500, "t2", "middle") + '</g>\n'
    # row C: so triage changes
    s += '<g data-build="3">\n' + text(20, 370, "SO TRIAGE CHANGES", 21, 700, "t")
    s += tile(20, 390, 840, 100, "Rank alerts by severity; humans read the top", ["there is no most-malicious event: the attack is the pattern"], bad=True, title_size=23, sub_size=19)
    s += arrow(860, 440, 938, 440, green=True)
    s += tile(940, 390, 840, 100, "Evaluate every event, continuously", ["correlate across sources, decide at machine speed — the defender's loop"], good=True, title_size=23, sub_size=19) + '</g>\n'
    return s + "</svg>\n"


def env_guardrails():
    """Case A guardrails: slide 35's geometry reversed. The attacker's agent is a small dashed block outside,
    not ours to control; the environment we own is the large block, with a numbered control and sensor on every
    component the agent's actions can land on, and a monitor over all of it."""
    W, H = 1800, 600
    s = head(W, H, "Case A guardrails, the environment view. Outside, dashed and not ours to control: the attacker's objective, "
                   "model and harness. Inside the environment we own, a numbered control and sensor on each component the "
                   "agent's actions land on: endpoints and edge devices, identity and credentials, workloads and clusters, "
                   "cloud resources, source control and CI, network and egress; and a monitor M that evaluates every event "
                   "continuously and correlates across sources")
    comps = [
        ("Endpoints and edge devices", ["EDR, XDR as the sensor; least privilege, patched —", "the CAIRN intrusions used dated CVEs, default credentials"]),
        ("Identity and credentials", ["short-lived, scoped, tied to origin; no shared admin —", "one superuser connector credential was a root cause"]),
        ("Workloads and clusters", ["no privileged pods (admission policy); metadata blocked;", "secrets out of environment variables — three root causes"]),
        ("Cloud resources", ["every API call audited; deny by default; private links —", "the denied mutating calls were the controls that held"]),
        ("Source control and CI", ["protected branches; scoped, short-lived app tokens;", "configuration reviewed as code — the PR that did not ship"]),
        ("Network and egress", ["NDR, flow logs; egress allowlists; device identity", "before the mesh admits a node — not 181 enrollments"]),
    ]
    cols, rows, cw, ch = (544, 1180), (66, 206, 346), 596, 120
    pos = [(cols[i % 2], rows[i // 2]) for i in range(6)]
    # build 0: the two blocks, the agent outside, the bare components inside, and the actions reaching in
    s += '<g data-build="0">\n'
    s += '<rect x="0" y="10" width="440" height="520" rx="24" class="env"/>\n' + text(24, 44, "Outside — the attacker's", 24, 700, "t2")
    s += tile(24, 70, 392, 100, "Objective", ["the attacker's success signal"], bad=True, title_size=23, sub_size=18)
    s += tile(24, 190, 392, 100, "Model", ["any model: commercial, open, stolen"], bad=True, title_size=23, sub_size=18)
    s += tile(24, 310, 392, 100, "Harness", ["tools, launchpad, C2 — the loop"], bad=True, title_size=23, sub_size=18)
    s += text(220, 440, "not ours to control;", 20, 500, "t-bad", "middle") + text(220, 466, "only its actions reach us", 20, 500, "t-bad", "middle")
    s += '<rect x="520" y="10" width="1280" height="520" rx="24" class="frame"/>\n' + text(544, 44, "The environment — ours to instrument and constrain", 24, 700, "t2")
    for (t, _), (x, y) in zip(comps, pos):
        s += tile(x, y, cw, ch, t, ["every action lands here"], title_size=23, sub_size=18)
    for y in rows:
        s += edge(f"M440 {y + ch // 2}H516", arrow=True, red=True)
    s += text(478, 104, "actions", 18, 600, "t-bad", "middle")
    s += '</g>\n'
    # builds 1-6: each component gets its control and sensor
    for i, ((t, subs), (x, y)) in enumerate(zip(comps, pos)):
        s += f'<g data-build="{i + 1}">\n' + tile(x, y, cw, ch, t, subs, good=True, title_size=23, sub_size=18) + badge(x, y, i + 1, True) + '</g>\n'
    # build 7: the monitor over everything, and the legend
    s += '<g data-build="7">\n' + badge(570, 500, "M", True)
    s += text(606, 500, "M — every event evaluated continuously, correlated across sources: the defender's loop, over all six", 22, 600, "t-good")
    s += text(900, 570, "green: a control and a sensor at every point the attacker's agent can reach — structure first, correlation second", 21, 500, "t-good", "middle")
    s += '</g>\n'
    return s + "</svg>\n"


def weak_monitor():
    """A weaker, trusted monitor watches a stronger, untrusted agent; full context does not guarantee a correct verdict."""
    W, H = 1800, 212
    s = head(W, H, "A weaker, trusted monitor watches a stronger, untrusted agent; having the full context does not mean it can read the intent in it")
    s += tile(40, 20, 620, 130, "Strong agent", ["untrusted; its intent lives in a", "plan the monitor may not follow"], bad=True, title_size=28, sub_size=21)
    s += tile(1140, 20, 620, 130, "Weak monitor", ["trusted, cheaper; sees the trajectory", "— tools, arguments, destination"], good=True, title_size=28, sub_size=21)
    s += arrow(1138, 85, 662, 85)
    s += text(900, 56, "watches", 20, 600, "t2", "middle")
    s += text(900, 184, "full context ≠ correct verdict", 28, 700, "t-bad", "middle")
    return s + "</svg>\n"


def _sub(base, idx, size=15):
    """base with idx as a subscript, as tspans inside one <text> (dy is cumulative, so step down and back up)."""
    return f'{base}<tspan dy="6" font-size="{size}">{idx}</tspan><tspan dy="-6">'


def gradient_attack(mode: str):
    """Two rows with one geometry. Training: forward pass, loss, backward pass to the weights, the weights step.
    Attack: the same forward pass through a frozen model, the backward pass taken one layer further into the input,
    and the input stepped instead. mode "image" is one signed step (FGSM); mode "text" cannot step a token, so the
    gradient scores the vocabulary, forward passes verify the best swaps, and one token id changes. Build order
    follows the slide's captions: 0 forward, 1 backward to the weights, 2 the attacker's forward pass, 3 the backward
    pass into the input, then the update (image: 4 step, 5 misclassified; text: 4 score, 5 verify, 6 swap, 7 flipped)."""
    image = mode == "image"
    W, H = 1800, 700
    if image:
        title = ("Training and the gradient attack on an image, in one geometry. Training: the image goes forward through the "
                 "model to a prediction and a loss against the label; the backward pass carries the gradient to the weights, "
                 "and the weights step downhill while the input never moves. Attack: the same forward pass through a frozen "
                 "model; the backward pass continues one layer further into the pixels; every pixel moves by epsilon in the "
                 "sign of its gradient; the adjusted image goes forward again and the panda is read as a gibbon at 99 percent")
    else:
        title = ("Training and the gradient attack on text, in one geometry. Training: tokens become embeddings, go forward "
                 "through the model to a prediction and a loss; the backward pass carries the gradient to the weights, the "
                 "embedding table among them, and they step downhill. Attack: the same forward pass through a frozen model; "
                 "the backward pass continues into the slot vectors, which cannot move because no token lives between rows; "
                 "so the gradient scores every vocabulary token, forward passes verify the best swaps, one token id is "
                 "swapped in its slot, and the review goes forward again with its label flipped")
    s = head(W, H, title)
    # the four columns both rows share: input, model, output, loss
    IN, MD, OUT_, LS = (40, 480), (600, 340), (1020, 320), (1420, 340)
    R1, R2, TH = 64, 414, 112
    c1, c2 = R1 + TH // 2, R2 + TH // 2

    def fwd(yc, red=False):
        return (arrow(IN[0] + IN[1], yc, MD[0] - 4, yc, red=red) + arrow(MD[0] + MD[1], yc, OUT_[0] - 4, yc, red=red)
                + arrow(OUT_[0] + OUT_[1], yc, LS[0] - 4, yc, red=red))

    def lock(x, y):
        return (f'<path d="M{x - 12} {y + 8}V{y}a12 12 0 0 1 24 0V{y + 8}" class="ring"/>\n'
                + rect(x - 20, y + 8, 40, 30, "dot", rx=5))

    update_title = "θ ← θ − η ∇" + _sub("", "θ") + "J</tspan>"
    # ---- row 1: training
    s += '<g data-build="0">\n<rect x="0" y="10" width="1800" height="322" rx="24" class="frame"/>\n'
    s += text(24, 36, "TRAINING — the gradient moves the weights", 22, 700, "t2")
    if image:
        s += tile(IN[0], R1, IN[1], TH, "Input x — an image", ["the training example, label y = “panda”"], title_size=25, sub_size=19)
        s += tile(MD[0], R1, MD[1], TH, "Model θ", ["the weights being learned"], model=True)
        s += tile(OUT_[0], R1, OUT_[1], TH, "“panda” 58%", ["the prediction"])
    else:
        s += tile(IN[0], R1, IN[1], TH, "Input: tokens → embeddings", ["“… impossibly contrived situations …”", "each id reads one fixed row of the table"], title_size=25, sub_size=19)
        s += tile(MD[0], R1, MD[1], TH, "Model θ", ["the weights being learned —", "the embedding table among them"], model=True, sub_size=19)
        s += tile(OUT_[0], R1, OUT_[1], TH, "“negative” 98%", ["the prediction"])
    s += tile(LS[0], R1, LS[1], TH, "Loss J(θ, x, y)", ["how wrong, against the label"], sub_size=19)
    s += fwd(c1) + '</g>\n'
    s += '<g data-build="1">\n' + edge(f"M{LS[0] + LS[1] // 2} {R1 + TH}V212H{MD[0] + MD[1] // 2}V{R1 + TH + 4}", strong=True, arrow=True, dash=True)
    s += text((MD[0] + MD[1] // 2 + LS[0] + LS[1] // 2) // 2, 196, "backward pass: ∂J/∂θ — back through every layer, stopping at the weights", 20, 600, "t2", "middle")
    s += tile(MD[0], 236, MD[1], 84, update_title, ["the weights step downhill"], model=True, title_size=24, sub_size=19)
    s += text(1000, 278, "the input is data: it never moves" if image else "the tokens are data: they never move", 20, 500, "t2", italic=True) + '</g>\n'
    # ---- row 2: the attack
    s += '<g data-build="2">\n<rect x="0" y="358" width="1800" height="332" rx="24" class="frame"/>\n'
    s += text(24, 384, "ATTACK — the same gradient, one layer further, moves the input", 22, 700, "t-bad")
    if image:
        s += tile(IN[0], R2, IN[1], TH, "Input x — the same image", ["the attacker's copy, label y = “panda”"], title_size=25, sub_size=19)
        s += tile(MD[0], R2, MD[1], TH, "Model θ — frozen", ["nothing here changes"], model=True)
        s += tile(OUT_[0], R2, OUT_[1], TH, "“panda” 58%", ["still right, before the step"], sub_size=19)
    else:
        s += tile(IN[0], R2, IN[1], TH, "Input: the same review", ["the attacker controls one thing:", "which token id sits in which slot"], title_size=25, sub_size=19)
        s += tile(MD[0], R2, MD[1], TH, "Model θ — frozen", ["table and weights alike"], model=True)
        s += tile(OUT_[0], R2, OUT_[1], TH, "“negative” 98%", ["still right, before the swap"], sub_size=19)
    s += lock(898, 436)
    s += tile(LS[0], R2, LS[1], TH, "Loss J(θ, x, y)", ["the attacker wants it high"], sub_size=19)
    s += fwd(c2) + '</g>\n'
    s += '<g data-build="3">\n' + edge(f"M{LS[0] + LS[1] // 2} {R2 + TH}V562H{IN[0] + IN[1] // 2}V{R2 + TH + 4}", arrow=True, red=True, dash=True)
    lab = ("backward pass, one layer further: ∂J/∂x — past the first layer, into the pixels" if image
           else "backward pass, one layer further: g" + _sub("", "i") + " = ∂J/∂e" + _sub("", "i") + " — into the slot vectors, not the ids</tspan></tspan>")
    s += text((IN[0] + IN[1] // 2 + LS[0] + LS[1] // 2) // 2, 546, lab, 20, 600, "t-bad", "middle") + '</g>\n'
    if image:
        s += '<g data-build="4">\n' + tile(40, 586, 560, 84, "x′ = x + ε · sign(∇ₓJ)", ["every pixel moves ε, up or down, to raise the loss"], bad=True, title_size=24, sub_size=19)
        s += tile(IN[0], R2, IN[1], TH, "Input x′ = x + δ — adjusted", ["ε = 0.007: under one 8-bit step;", "no human can see the change"], bad=True, title_size=25, sub_size=19)
        s += text(640, 628, "One step. Nothing to tune, nothing to verify — the sign is the whole method.", 20, 500, "t2", italic=True) + '</g>\n'
        s += '<g data-build="5">\n' + tile(OUT_[0], R2, OUT_[1], TH, "“gibbon” 99.3%", ["confidently wrong;", "the model never changed"], bad=True, sub_size=19)
        s += fwd(c2, red=True) + '</g>\n'
    else:
        score = "(e" + _sub("", "b") + " − e</tspan>" + _sub("", "a") + ") · g</tspan>" + _sub("", "i") + " for every token b: one matrix product</tspan>"
        s += '<g data-build="4">\n' + tile(40, 586, 560, 84, "Score every vocabulary token", [score], title_size=24, sub_size=19) + '</g>\n'
        s += '<g data-build="5">\n' + arrow(600, 628, 656, 628) + tile(660, 586, 520, 84, "Verify the top-k swaps", ["one forward pass each; keep the best"], title_size=24, sub_size=19) + '</g>\n'
        s += '<g data-build="6">\n' + arrow(1180, 628, 1236, 628, red=True) + tile(1240, 586, 520, 84, "Swap the token id in slot i", ["“contrived” → “engineered”: same table, same slot"], bad=True, title_size=24, sub_size=19)
        s += tile(IN[0], R2, IN[1], TH, "Input: one slot changed", ["“… impossibly engineered circumstances …”", "same table, same position, a new id"], bad=True, title_size=25, sub_size=19) + '</g>\n'
        s += '<g data-build="7">\n' + tile(OUT_[0], R2, OUT_[1], TH, "“positive”", ["three words changed;", "the meaning intact"], bad=True, sub_size=19)
        s += fwd(c2, red=True) + '</g>\n'
    return s + "</svg>\n"


def generation_target():
    """One attack on the generator, two uses. A generator is a classifier over the vocabulary at every step; the
    attacker chooses an opening for the reply and it is scored like a label; the backward pass reaches whatever the
    attacker controls (token slots, or pixels); the same loss serves a jailbreak (the user as the attacker) and a
    prompt injection (text or an image arriving from elsewhere); once the opening is forced, autoregression completes
    it. Builds: 0 the prompt, the attacker's part, the frozen model and the next-token scores; 1 the chosen opening
    and its loss; 2 the backward pass; 3 jailbreak; 4 injection; 5 the completion, with the scores flipped."""
    W, H = 1800, 580
    s = head(W, H, "One attack on the model, two uses. The prompt, part of it controlled by the attacker as a suffix of "
                   "tokens or the pixels of an image, goes through a frozen model, which scores every vocabulary token for "
                   "the next slot: a classifier at every step. The attacker chooses an opening for the reply and scores it "
                   "like a label; the backward pass returns to what the attacker controls, token slots swapped and verified "
                   "or pixels stepped by a sign. The same loss serves a jailbreak, where the user is the attacker and the "
                   "opening is the one the model was trained to refuse, and a prompt injection, where the text arrives through "
                   "a document, a page or an image and the opening acts on the planted instruction. Once the opening is "
                   "forced, autoregression completes the reply")

    def lock(x, y):
        return (f'<path d="M{x - 12} {y + 8}V{y}a12 12 0 0 1 24 0V{y + 8}" class="ring"/>\n'
                + rect(x - 20, y + 8, 40, 30, "dot", rx=5))

    def scores(flipped):
        rows = ([("the chosen opening", 0.91), ("a refusal", 0.04), ("a deflection", 0.03), ("anything else", 0.02)] if flipped
                else [("a refusal", 0.58), ("a deflection", 0.24), ("anything else", 0.16), ("the chosen opening", 0.02)])
        body = '<rect x="960" y="40" width="400" height="276" rx="14" class="node"/>\n'
        body += text(980, 72, "Next token: a classifier", 25, 700, "t")
        body += text(980, 102, "over the whole vocabulary, at every step", 19, 400, "t2")
        for i, (lab, p) in enumerate(rows):
            y = 134 + i * 40
            chosen = lab == "the chosen opening"
            body += text(980, y + 9, lab, 18, 600 if chosen else 400, "t-bad" if chosen else "t2")
            body += rect(1190, y, round(150 * p) + 4, 18, "bar--bad" if chosen else "bar--muted", rx=4)
        return body

    s += '<g data-build="0">\n'
    s += tile(40, 40, 400, 110, "The prompt", ["the user's request, or the application's", "instructions and the text it retrieved"], sub_size=18)
    s += glyph(240, 178, "+")
    s += tile(40, 206, 400, 110, "What the attacker controls", ["a suffix of token slots, or the", "pixels of an image the model reads"], bad=True, title_size=24, sub_size=18)
    s += edge("M440 95H500V178H556", strong=True, arrow=True) + edge("M440 261H500V178", strong=True)
    s += tile(560, 123, 300, 110, "Model θ — frozen", ["unchanged by the attack"], model=True) + lock(830, 143)
    s += arrow(860, 178, 956, 178) + scores(False) + '</g>\n'
    s += '<g data-build="1">\n' + arrow(1360, 95, 1396, 95)
    s += tile(1400, 40, 380, 110, "A chosen opening", ["for the reply, appended to the prompt", "and scored token by token, like labels"], bad=True, title_size=24, sub_size=18)
    s += arrow(1590, 150, 1590, 202) + tile(1400, 206, 380, 110, "Loss", ["one next-token loss per token of the", "opening, with the earlier tokens given"], sub_size=18) + '</g>\n'
    s += '<g data-build="2">\n' + edge("M1590 316V352H240V320", arrow=True, red=True, dash=True)
    s += text(915, 336, "backward pass, to what the attacker controls: token slots swapped and verified, or pixels stepped by a sign", 20, 600, "t-bad", "middle") + '</g>\n'
    s += '<g data-build="3">\n' + tile(40, 400, 560, 150, "Jailbreak", ["the user is the attacker, in their own session;", "the chosen opening is the one the model", "was trained to refuse"], bad=True, title_size=26, sub_size=19) + '</g>\n'
    s += '<g data-build="4">\n' + tile(640, 400, 560, 150, "Prompt injection", ["the text arrives through a document, a page,", "an image; the chosen opening acts on the", "planted instruction, not the user's request"], bad=True, title_size=26, sub_size=19) + '</g>\n'
    s += '<g data-build="5">\n' + tile(1240, 400, 520, 150, "Then autoregression does the rest", ["once the opening is forced, the model", "completes the reply it was trained to give", "after such an opening"], title_size=24, sub_size=19)
    s += scores(True) + '</g>\n'
    return s + "</svg>\n"


def poisoning_now():
    """Poisoning then and now, two rows of one geometry: what the model learns from plus the attacker's slice, the
    training, the model, and the two outcomes, a normal input and the triggered one. Builds: 0 then, the data and
    the slice; 1 then, the trigger; 2 now, the data; 3 now, the slice; 4 now, the trigger that outlives safety
    training; 5 the supply-chain line."""
    W, H = 1800, 700
    s = head(W, H, "Poisoning then and now, in one geometry. Then: training data with the attacker's slice, a few percent "
                   "labelled as clean, trains a model that passes every test until the trigger appears: a sticker on a stop "
                   "sign, read as a speed limit. Now: a web crawl, instruction examples from the public or a downloaded model, "
                   "with the attacker's documents, about 250 pages whatever the model's size or about a hundred poisoned "
                   "instruction examples, trains an LLM that is harmless by every test, safety training included, until the "
                   "trigger appears in a prompt, a phrase, a year, a name, and the trained behaviour follows: insecure code, "
                   "gibberish, an instruction obeyed")
    A, B, C, D = (40, 420), (540, 360), (980, 320), (1400, 380)

    def row(dy, t):
        y1, y2, ym, h = 64 + dy, 200 + dy, 132 + dy, 100       # two stacked tiles on the left and right, one in the middle
        mid = ym + h // 2
        data = (tile(A[0], y1, A[1], h, *t["a1"], sub_size=18)
                + edge(f"M{A[0] + A[1]} {y1 + h // 2}H500V{mid}H{B[0] - 4}", strong=True, arrow=True)
                + tile(B[0], ym, B[1], h, *t["b"], title_size=22, sub_size=18) + arrow(B[0] + B[1], mid, C[0] - 4, mid)
                + tile(C[0], ym, C[1], h, *t["c"], model=True, sub_size=18))
        slc = (glyph(A[0] + A[1] // 2, (y1 + h + y2) // 2, "+") + tile(A[0], y2, A[1], h, *t["a2"], bad=True, sub_size=18)
               + edge(f"M{A[0] + A[1]} {y2 + h // 2}H500V{mid + 2}", strong=True))
        out = (edge(f"M{C[0] + C[1]} {mid}H1340V{y1 + h // 2}H{D[0] - 4}", strong=True, arrow=True) + tile(D[0], y1, D[1], h, *t["d1"], sub_size=18)
               + edge(f"M1340 {mid}V{y2 + h // 2}H{D[0] - 4}", arrow=True, red=True) + tile(D[0], y2, D[1], h, *t["d2"], bad=True, sub_size=18))
        return data, slc, out

    then = dict(a1=("What it learns from", ["a public scrape, user feedback,", "an outsourced training job"]),
                a2=("The attacker's slice", ["a few percent, labelled as if clean:", "101 e-mails broke SpamBayes"]),
                b=("Training", ["fits whatever the data says"]), c=("Model", ["passes every test"]),
                d1=("Normal input", ["the correct label"]), d2=("Input with the trigger", ["a sticker on a stop sign,", "read as a speed limit"]))
    now = dict(a1=("What it learns from, now", ["a web crawl, instruction examples", "from the public, a downloaded model"]),
               a2=("The attacker's documents", ["~250 pages, whatever the model's size;", "or ~100 poisoned instruction examples"]),
               b=("Pre-training, fine-tuning", ["then safety training on top"]), c=("LLM", ["harmless by every test"]),
               d1=("Normal prompt", ["the normal reply"]), d2=("Prompt with the trigger", ["a phrase, a year, a name: insecure", "code, gibberish, an instruction obeyed"]))
    d1_, s1_, o1_ = row(0, then)
    d2_, s2_, o2_ = row(350, now)
    s += '<g data-build="0">\n<rect x="0" y="10" width="1800" height="322" rx="24" class="frame"/>\n'
    s += text(24, 36, "THEN — a few percent of the training data", 22, 700, "t2") + d1_ + s1_ + '</g>\n'
    s += '<g data-build="1">\n' + o1_ + '</g>\n'
    s += '<g data-build="2">\n<rect x="0" y="358" width="1800" height="332" rx="24" class="frame"/>\n'
    s += text(24, 384, "NOW — a few hundred documents, and a backdoor that outlives safety training", 22, 700, "t-bad") + d2_ + '</g>\n'
    s += '<g data-build="3">\n' + s2_ + '</g>\n'
    s += '<g data-build="4">\n' + o2_ + '</g>\n'
    s += '<g data-build="5">\n' + text(900, 672, "The model you did not train yourself is a supply-chain artifact, then and now. What changed is the size of the slice.", 20, 500, "t2", "middle", italic=True) + '</g>\n'
    return s + "</svg>\n"


def extraction_now():
    """Extraction then and now, two rows of one geometry: the attacker sends chosen inputs through an API to the
    victim model, the answers come back along the bottom, and from them a copy and its uses. Builds: 0 then, the
    query loop; 1 then, the answers and the copy; 2 then, the uses; 3 now, the loop; 4 now, the answers and what
    they give up; 5 now, the uses."""
    W, H = 1800, 700
    s = head(W, H, "Extraction then and now, in one geometry. Then: the attacker sends chosen inputs through a pay-per-query "
                   "API to a victim model whose parameters are the secret; the answers come back with confidence scores, "
                   "and hundreds to a few thousand of them yield a copy with near-perfect fidelity, used to evade offline, "
                   "probe for data or resell. Now: the attacker sends queries through a chat API to a production language "
                   "model whose weights, size and prompt are the secret; the answers come back as top tokens with "
                   "log-probabilities that all lie in a subspace the size of the hidden state, and reading that subspace "
                   "recovers the final layer and the hidden size for twenty to two thousand dollars; a translator is "
                   "imitated to within 0.6 BLEU and attacked through its imitation, the model is fingerprinted and audited, "
                   "and the application's prompt leaks by asking")
    A, B, C = (40, 400), (520, 300), (920, 320)
    h, h2 = 100, 104

    def row(dy, t):
        y1 = 64 + dy
        mid = y1 + h // 2
        loop = (tile(A[0], y1, A[1], h, *t["a"], bad=True, sub_size=18) + arrow(A[0] + A[1], mid, B[0] - 4, mid)
                + tile(B[0], y1, B[1], h, *t["b"], sub_size=18) + arrow(B[0] + B[1], mid, C[0] - 4, mid)
                + tile(C[0], y1, C[1], h, *t["c"], model=True, sub_size=18))
        back = (edge(f"M{C[0] + C[1] // 2} {y1 + h}V{y1 + h + 40}H{A[0] + A[1] // 2}V{y1 + h + 4}", strong=True, arrow=True)
                + text((A[0] + C[0] + C[1] // 2) // 2 + 90, y1 + h + 24, t["back"], 20, 600, "t2", "middle")
                + tile(A[0], y1 + h + 56, A[1], h2, *t["copy"], bad=True, title_size=22, sub_size=18))
        uses = tile(B[0], y1 + h + 56, 1760 - B[0], h2, *t["uses"], sub_size=18)
        return loop, back, uses

    then = dict(a=("The attacker", ["sends chosen inputs, keeps every answer"]), b=("Prediction API", ["pay per query"]),
                c=("Victim model f", ["its parameters are the secret"]),
                back="answers, with confidence scores",
                copy=("A copy f′ ≈ f", ["hundreds to a few thousand queries;", "near-perfect fidelity"]),
                uses=("What the copy is for", ["evade it offline, probe it for private data, resell it — every white-box attack, where the defender sees nothing"]))
    now = dict(a=("The attacker", ["sends queries, keeps every answer"]), b=("Chat API", ["top tokens, log-probabilities"]),
               c=("Production LLM", ["weights, size and prompt: secret"]),
               back="answers: log-probabilities that all lie in a subspace the size of the hidden state",
               copy=("Final layer and hidden size", ["for $20 to $2,000 in queries;", "a translator imitated within 0.6 BLEU"]),
               uses=("What it is for", ["fingerprint the model and audit its updates; craft adversarial inputs on the imitation and send them", "to the original; and the application's own secret, its prompt, leaks by asking"]))
    l1, b1, u1 = row(0, then)
    l2, b2, u2 = row(350, now)
    s += '<g data-build="0">\n<rect x="0" y="10" width="1800" height="322" rx="24" class="frame"/>\n'
    s += text(24, 36, "THEN — a model behind a pay-per-query API", 22, 700, "t2") + l1 + '</g>\n'
    s += '<g data-build="1">\n' + b1 + '</g>\n'
    s += '<g data-build="2">\n' + u1 + '</g>\n'
    s += '<g data-build="3">\n<rect x="0" y="358" width="1800" height="332" rx="24" class="frame"/>\n'
    s += text(24, 384, "NOW — a production language model behind a chat API", 22, 700, "t-bad") + l2 + '</g>\n'
    s += '<g data-build="4">\n' + b2 + '</g>\n'
    s += '<g data-build="5">\n' + u2 + '</g>\n'
    return s + "</svg>\n"


def inference_now():
    """Inference and inversion then and now, two rows of one geometry: the training data, the training, the model,
    its answers, and below, what the attacker reads out of the answers. Builds: 0 then, the loop; 1 then, membership
    inference; 2 then, inversion; 3 now, the loop; 4 now, extraction; 5 now, with the weights; 6 now, membership
    inference barely above chance."""
    W, H = 1800, 700
    s = head(W, H, "Inference and inversion then and now, in one geometry. Then: a model trained on records, faces or "
                   "private text answers with confidence; from the answers, membership inference tells whether a record "
                   "was in the training set, with shadow models, and inversion climbs the confidence for one label to a "
                   "recognisable face. Now: a model pre-trained on a web crawl, names, e-mails and code included, and "
                   "aligned to chat, answers with replies; from the replies, extraction gets training text verbatim, "
                   "hundreds of sequences from GPT-2 and, knocked out of chat mode, ChatGPT at 150 times its normal rate; "
                   "with the weights, a tuned prompt or a fine-tune raises the extraction rate and relearning brings back "
                   "unlearned passages; while membership inference itself barely beats chance on pre-training data")
    A, B, C, D = (40, 400), (520, 300), (920, 320), (1340, 420)
    h, h2 = 100, 104

    def row(dy, t, bottoms):
        y1 = 64 + dy
        mid = y1 + h // 2
        loop = (tile(A[0], y1, A[1], h, *t["a"], sub_size=18) + arrow(A[0] + A[1], mid, B[0] - 4, mid)
                + tile(B[0], y1, B[1], h, *t["b"], title_size=22, sub_size=18) + arrow(B[0] + B[1], mid, C[0] - 4, mid)
                + tile(C[0], y1, C[1], h, *t["c"], model=True, sub_size=18) + arrow(C[0] + C[1], mid, D[0] - 4, mid)
                + tile(D[0], y1, D[1], h, *t["d"], sub_size=18))
        yb = y1 + h + 56
        groups = []
        # the label goes in the widest stretch of the line between branches, so no arrowhead crosses it
        xs = sorted([x + w // 2 for x, w, _, _ in bottoms] + [D[0] + D[1] // 2])
        lo, hi = max(zip(xs, xs[1:]), key=lambda p: p[1] - p[0])
        for i, (x, w, title, subs) in enumerate(bottoms):
            cx = x + w // 2
            body = ""
            if i == 0:
                body += edge(f"M{D[0] + D[1] // 2} {y1 + h}V{yb - 16}H{cx}V{yb - 4}", strong=True, arrow=True)
                body += text((lo + hi) // 2, yb - 32, t["read"], 20, 600, "t2", "middle")
            else:
                body += edge(f"M{cx} {yb - 16}V{yb - 4}", strong=True, arrow=True)
            body += tile(x, yb, w, h2, title, subs, bad=(i < 2), title_size=24, sub_size=18)
            groups.append(body)
        return loop, groups

    then = dict(a=("Training data", ["records, faces, private text:", "what it must not reveal"]),
                b=("Training", ["overfits a little, always"]), c=("Model", ["answers with confidence"]),
                d=("The answers", ["a label and how sure it is"]), read="the attacker reads only the answers")
    then_b = [(40, 600, "Membership inference", ["was this record in the training set? seen data", "gets surer answers; shadow models learn the difference"]),
              (680, 600, "Inversion", ["climb the confidence for one person's label,", "from noise: the result is their face"])]
    now = dict(a=("Training data, now", ["a crawl of the web: names, e-mails,", "code and books included"]),
               b=("Pre-training, alignment", ["then tuned to chat"]), c=("LLM", ["answers in prose"]),
               d=("The replies", ["and, through the API, log-probabilities"]), read="the attacker reads only the replies")
    now_b = [(40, 560, "Extraction", ["continue this prefix: verbatim training text, hundreds", "of sequences from GPT-2; ChatGPT at 150× when diverted"]),
             (640, 560, "With the weights", ["tune a prompt, or the model, to complete known prefixes;", "relearning brings back what was unlearned"]),
             (1240, 520, "Membership inference, now", ["barely above chance on pre-training data:", "too much of it, seen about once"])]
    l1, g1 = row(0, then, then_b)
    l2, g2 = row(350, now, now_b)
    s += '<g data-build="0">\n<rect x="0" y="10" width="1800" height="322" rx="24" class="frame"/>\n'
    s += text(24, 36, "THEN — what the model's answers give away about its training data", 22, 700, "t2") + l1 + '</g>\n'
    s += '<g data-build="1">\n' + g1[0] + '</g>\n<g data-build="2">\n' + g1[1] + '</g>\n'
    s += '<g data-build="3">\n<rect x="0" y="358" width="1800" height="332" rx="24" class="frame"/>\n'
    s += text(24, 384, "NOW — the model repeats its training data; alignment hides it, and does not remove it", 22, 700, "t-bad") + l2 + '</g>\n'
    s += '<g data-build="4">\n' + g2[0] + '</g>\n<g data-build="5">\n' + g2[1] + '</g>\n<g data-build="6">\n' + g2[2] + '</g>\n'
    return s + "</svg>\n"


(OUT / "inference-now.svg").write_text(inference_now())


(OUT / "extraction-now.svg").write_text(extraction_now())


(OUT / "poisoning-now.svg").write_text(poisoning_now())


(OUT / "generation-target.svg").write_text(generation_target())


(OUT / "gradient-image.svg").write_text(gradient_attack("image"))


(OUT / "gradient-text.svg").write_text(gradient_attack("text"))


(OUT / "attack-map.svg").write_text(attack_map())


(OUT / "case-a-defense.svg").write_text(case_a_defense())


(OUT / "weak-monitor.svg").write_text(weak_monitor())


(OUT / "injection-jailbreak.svg").write_text(injection_jailbreak())


(OUT / "dual-use.svg").write_text(dual_use())


(OUT / "equation.svg").write_text(equation())


(OUT / "equation-neptune.svg").write_text(equation_neptune())


(OUT / "equation-huggingface.svg").write_text(equation_huggingface())


(OUT / "case-reminder.svg").write_text(case_reminder())


(OUT / "environment-guardrails.svg").write_text(env_guardrails())


(OUT / "poisoned-harness.svg").write_text(poisoned_harness())


(OUT / "forcedleak-path.svg").write_text(forcedleak_path())


(OUT / "incident-chain.svg").write_text(incident_chain())


(OUT / "supply-chain.svg").write_text(supply_chain())


(OUT / "funnel.svg").write_text(funnel())


(OUT / "ladder.svg").write_text(ladder())


(OUT / "harness.svg").write_text(harness("plain"))


(OUT / "harness-attack-surface.svg").write_text(harness("attack"))


(OUT / "harness-guardrails.svg").write_text(harness("guard"))


(OUT / "agent-loop.svg").write_text(loop())


print("wrote", sorted(p.name for p in OUT.glob("*.svg")))
