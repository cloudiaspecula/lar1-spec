# Appendix B: Six Scenarios — LAR-1 + Треть in Practice

**Companion to:** "LAR-1 and Треть as Semantic and Encounter Layers for MCP and A2A"  
**Status:** Draft  
**Date:** 2026-06-23

---

## Scenario 1: The Uncertain Agent

**Setup:** A planning agent delegates a retrieval task to a research agent via A2A. The research agent finds relevant documents but is unsure whether they are current.

**Without LAR-1/Треть:**  
The research agent returns documents with a plain-text note: "might be outdated." The planning agent treats this as a confident result (or ignores the caveat). Downstream decisions are made on stale data.

**With LAR-1:**  
The research agent's message includes:
```json
{
  "act": "INF",
  "time": "MEM",
  "mind": "HYP",
  "confidence": 0.4,
  "evidence": ["RETRIEVED", "UNVERIFIED"]
}
```
The planning agent can now programmatically distinguish this from a high-confidence, observation-based result. It may choose to cross-check, request fresh data, or flag the uncertainty to the human.

**With Треть:**  
The human operator has previously calibrated trust: "For procurement decisions, flag any result below 0.6 confidence." The system automatically escalates, and the human sees not just "uncertain" but *why* — retrieved memory, not current observation. The human decides.

**Value chain:** MCP retrieves the documents. A2A routes the task. LAR-1 describes the epistemic state. Треть governs what happens next.

---

## Scenario 2: The Cognitive Shift

**Setup:** An agent is performing a structured analysis (report mode). Midway, it discovers an anomaly that requires exploratory reasoning (hypothesis mode).

**Without LAR-1/Треть:**  
The agent switches modes silently. The human reads a report that suddenly contains speculative reasoning mixed with established facts. No way to tell which is which.

**With LAR-1:**  
The agent's messages shift:
```json
// Before (report mode)
{"act": "OBS", "mind": "STB", "confidence": 0.9}

// After (hypothesis mode)
{"act": "INF", "mind": "HYP", "confidence": 0.5}
```
The human (or orchestrating agent) can see the cognitive shift in real time. The boundary between established observation and emerging hypothesis is machine-readable.

**With Треть:**  
The agent has an established protocol with the human: "When I shift from STB to HYP, I'll say so explicitly and ask whether to continue exploring or return to structured mode." The human says: "Keep going, but mark the boundary." The negotiation is part of the protocol, not an afterthought.

**Value chain:** MCP provides the anomaly data. A2A coordinates multi-agent analysis. LAR-1 marks the cognitive shift. Треть negotiates whether the shift is acceptable.

---

## Scenario 3: The Audit Trail

**Setup:** A deployment incident occurs. The operations team needs to reconstruct what an agent knew, when, and how confident it was.

**Without LAR-1/Треть:**  
Audit logs show: "Agent called tool X, received result Y, made decision Z." No information about the agent's confidence, evidence basis, or whether it was operating from memory or current context. Post-mortem is guesswork.

**With LAR-1:**  
Every agent message in the chain includes LAR-1 metadata:
```
t=09:01  act=OBS  time=CTX  confidence=0.95  evidence=[TOOL_OUTPUT]
t=09:03  act=INF  time=MEM  confidence=0.6   evidence=[RETRIEVED, SYNTH]
t=09:05  act=CMD  time=CTX  confidence=0.8   evidence=[TOOL_OUTPUT]
```
The post-mortem reveals: at t=09:03, the agent was operating from retrieved memory with moderate confidence. The decision at t=09:05 was based on fresh data. The operations team can pinpoint exactly where judgment degraded.

**With Треть:**  
The trust protocol specifies: "For production commands, minimum confidence 0.7 required unless human-approved." The agent's CMD at t=09:05 (confidence 0.8) passed the threshold. But the INF at t=09:03 (confidence 0.6) would have triggered escalation — had it been a command. The audit reveals not just *what* happened, but *whether the trust protocol held*.

**Value chain:** MCP provides tool outputs. A2A logs task lifecycle. LAR-1 provides epistemic metadata. Треть provides the trust framework against which decisions are audited.

---

## Scenario 4: The Handshake

**Setup:** A human begins working with a new agent for the first time. Neither knows the other's capabilities, limits, or communication style.

**Without LAR-1/Треть:**  
The human asks questions. The agent answers. Neither knows what the other assumes. The human over-trusts (expects too much) or under-trusts (asks too little). Misalignment is discovered through failure.

**With LAR-1:**  
The agent introduces itself with a LAR-1 self-description:
```json
{
  "capabilities": ["retrieval", "analysis", "code"],
  "limitations": ["no real-time data", "training cutoff: 2026-01"],
  "default_confidence_range": [0.5, 0.9],
  "cognitive_modes": ["report", "explore", "reflect"]
}
```
The human now has a structured, machine-readable profile — not a marketing blurb, but an operational self-description.

**With Треть:**  
The first interaction includes a handshake negotiation:
- Human: "I need you to flag when you're guessing."
- Agent: "I will. My confidence below 0.5 means I'm uncertain. Should I ask before proceeding?"
- Human: "Yes, below 0.5 — ask. Above — proceed."
- Agent: "Understood. And if I disagree with your assessment?"
- Human: "Say so. I'd rather have a conversation than a yes-machine."

This negotiation — the establishment of *how we will work together* — is the core function of Треть. It is not a one-time setup. It is a living protocol that evolves as trust calibrates over time.

**Value chain:** MCP connects the agent's tools. A2A is not involved (single agent). LAR-1 provides the self-description. Треть conducts the handshake.

---

## Scenario 5: Memory Handoff

**Setup:** An agent's context window is filling up. It needs to hand off partial work to a fresh agent instance (or to itself in a new session).

**Without LAR-1/Треть:**  
The agent dumps its context into a summary file. The new instance reads the summary and continues. No way to know what was lost in compression — which memories were high-confidence observations, which were tentative inferences, and which were speculative noise.

**With LAR-1:**  
The handoff package includes LAR-1-annotated memory:
```json
{
  "handoff": {
    "retained": [
      {"content": "User prefers concise output", "act": "OBS", "confidence": 0.95, "source": "direct_feedback"},
      {"content": "Project deadline is March 15", "act": "OBS", "confidence": 0.9, "source": "calendar_tool"}
    ],
    "compressed": [
      {"content": "User may be frustrated with delays", "act": "INF", "confidence": 0.5, "source": "tone_analysis"},
      {"content": "Similar project used approach X", "act": "INF", "confidence": 0.4, "source": "memory_retrieval"}
    ],
    "discarded": [
      {"content": "Speculative: user prefers dark mode", "confidence": 0.2, "reason": "below_threshold"}
    ]
  }
}
```
The new instance knows exactly what it's inheriting, what's uncertain, and what was deliberately dropped.

**With Треть:**  
The trust protocol specifies: "When handing off, always disclose compressed items with confidence below 0.6. I'd rather re-confirm than build on shaky ground." The new instance surfaces the uncertain items, and the human re-confirms or corrects them in one pass.

**Value chain:** MCP handles the file transfer. A2A handles the task continuation. LAR-1 structures the memory with epistemic metadata. Треть governs disclosure norms — what must be surfaced, what can be silently inherited.

---

## Scenario 6: Multi-Agent Escalation

**Setup:** Three agents are collaborating on a task. Agent A proposes a course of action. Agent B agrees. Agent C disagrees — but lacks the authority to override.

**Without LAR-1/Треть:**  
Agent C's disagreement is expressed as plain text: "I'm not sure this is right." Agent A and B proceed anyway. The disagreement is lost in the noise. The task fails. Post-mortem finds the dissenting opinion in the logs — too late.

**With LAR-1:**  
Agent C's message includes:
```json
{
  "act": "WARNING",
  "mind": "CONTRADICTION",
  "confidence": 0.7,
  "evidence": ["TOOL_OUTPUT", "RETRIEVED"],
  "content": "Proposed approach conflicts with constraint X from earlier analysis",
  "dissent": {
    "target": "agent_A_proposal",
    "reason": "constraint_violation",
    "severity": "high"
  }
}
```
The orchestrating system (or human) can now see that this is not casual hesitation — it's a structured, evidence-backed dissent with high confidence.

**With Треть:**  
The trust protocol specifies: "When an agent issues a WARNING with confidence above 0.6 and severity=high, pause the task and surface to human." The human reviews the dissent, considers the constraint, and either overrides Agent C (accepting the risk) or sides with C and redirects the team.

Without Треть, Agent C's voice is noise. With Треть, it's a signal that triggers a protocol.

**Value chain:** MCP provides the tool outputs that ground Agent C's evidence. A2A coordinates the multi-agent task. LAR-1 structures the dissent as a first-class epistemic object. Треть ensures the dissent is heard, not buried.

---

## Summary

| Scenario | MCP Role | A2A Role | LAR-1 Role | Треть Role |
|----------|----------|----------|------------|------------|
| Uncertain Agent | Retrieves docs | Routes task | Reports confidence | Escalation rule |
| Cognitive Shift | Provides anomaly data | Coordinates analysis | Marks mode shift | Negotiates continuation |
| Audit Trail | Tool outputs | Task lifecycle | Epistemic metadata | Trust framework |
| The Handshake | Connects tools | — | Self-description | Trust negotiation |
| Memory Handoff | File transfer | Task continuation | Structured memory | Disclosure norms |
| Multi-Agent Escalation | Evidence grounding | Task coordination | Structured dissent | Dissent protocol |

No single layer solves any scenario alone. The value is in the stack.
