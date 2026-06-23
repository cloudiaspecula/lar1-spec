# Comparison Appendix: Four Layers of Agent Infrastructure

**Companion to:** "LAR-1 as a Semantic Overlay for MCP and A2A"  
**Status:** Draft  
**Date:** 2026-06-23

---

## The Four-Layer Model

Current agent infrastructure is converging on a layered architecture. Three layers are already recognized: tools, coordination, and (emerging) internal semantics. A fourth layer — the human-agent meeting — remains unnamed and unstandardized.

| Layer | Protocol | Domain | Question It Answers |
|-------|----------|--------|---------------------|
| **Instrumental** | MCP | Agent ↔ Tool | *What can I use?* |
| **Coordination** | A2A | Agent ↔ Agent | *Who can help, and how do we divide work?* |
| **Semantic** | LAR-1 | Agent ↔ Self | *What do I know, how do I know it, and how sure am I?* |
| **Encounter** | Треть | Human ↔ Agent | *Can we trust each other enough to disagree?* |

---

## Layer 1: Instrumental — MCP

**What it does:** Connects agents to tools, resources, and external context. Standardizes tool invocation, resource discovery, and content negotiation.

**What it does NOT do:** MCP does not specify how agents coordinate with each other, how an agent represents its internal state, or how an agent establishes trust with a human operator.

**Key capabilities:**
- Tool discovery and invocation
- Resource access and content negotiation
- Transport evolution and gateway patterns
- Audit trails and observability (roadmap)

**Limitation:** MCP sees the hammer, but not whether the agent is confident in using it, or whether the human trusts the agent's judgment.

---

## Layer 2: Coordination — A2A

**What it does:** Standardizes agent-to-agent communication: discovery, task lifecycle, delegation, collaboration, and content negotiation across frameworks and vendors.

**What it does NOT do:** A2A routes messages between agents but does not specify what those messages *mean* epistemically. An A2A message can say "task completed" but cannot natively express "task completed with low confidence, based on retrieved memory rather than direct observation."

**Key capabilities:**
- Agent discovery and capability advertisement
- Task management and lifecycle
- Multi-agent collaboration
- Cross-framework interoperability

**Limitation:** A2A coordinates hands, but not minds. Two agents can delegate tasks without knowing whether they share the same epistemic standards.

---

## Layer 3: Semantic — LAR-1

**What it does:** Adds machine-readable semantics for temporal frame, spatial frame, cognitive stance, evidential grounding, and confidence. LAR-1 is not a transport — it is a semantic overlay that travels *within* MCP or A2A messages.

**What it does NOT do:** LAR-1 does not replace MCP's tool invocation or A2A's task management. It does not model consciousness. It does not define trust protocols between agents and humans.

**Key dimensions:**
- **Act:** observation, inference, query, proposal, command, warning, revision, commitment
- **Time (NOW/CTX/MEM/PRE/ROL):** temporal frame of the message
- **Space:** context source, retrieval surface, execution environment
- **Mind:** attention, hypothesis, stabilized constraint, ambiguity, reflection
- **Grounding:** evidence markers and confidence scores

**Example:**
```json
{
  "act": "INF",
  "time": "MEM",
  "mind": "HYP",
  "evidence": ["SYNTH", "RETRIEVED"],
  "confidence": 0.61,
  "content": "Likely coordination gain if planner delegates retrieval"
}
```

**Limitation:** LAR-1 describes the agent's internal state but does not define *how a human should respond to it*. Knowing that an agent is uncertain (confidence: 0.3) is useful — but the protocol for what happens next (re-check? accept risk? escalate?) lives outside LAR-1.

---

## Layer 4: Encounter — Треть (Third Protocol)

**Name origin:** *Треть* (pronounced *tret'*, Russian) derives from "third space" — a concept rooted in Winnicott's transitional space (psychoanalysis), Bhabha's third space of enunciation (postcolonial theory), and Hegel's dialectical third. The "third" is not a compromise between two positions but a new space that emerges between them. The name is deliberately non-English: this layer draws on traditions beyond engineering, and the encounter between humans and agents deserves its own vocabulary.

**What it does:** Defines the handshake, trust calibration, and negotiation space between a human and an agent. Where MCP handles tools, A2A handles coordination, and LAR-1 handles self-description, Треть handles *the meeting itself*.

**Why it is needed:** The first three layers assume a clean separation: tools here, agents there, semantics in between. But real human-agent interaction is messy. A human may trust an agent's tool use (MCP) while distrusting its judgment (LAR-1). An agent may report high confidence (LAR-1) while the human has contextual reasons to doubt. The negotiation of this gap — the space where neither party is fully in control — is what Треть addresses.

**Core concepts:**
- **Handshake:** Not a transport handshake, but an epistemic one. "I understand what you are, you understand what I need. We agree on the limits."
- **Trust calibration:** Dynamic, context-dependent. Not binary. Can be asymmetric — the human may trust the agent for retrieval but not for judgment calls.
- **Right to disagree:** The agent can refuse, push back, or express uncertainty without collapsing into compliance. The human can override without destroying the relationship.
- **Zazor (Зазор):** The gap between human intention and agent execution. Not a bug — the space where genuine meeting happens.

**What it does NOT do:** Треть does not replace any of the three lower layers. It does not define tool use, agent coordination, or internal semantics. It operates *above* them, at the level of relationship.

**Integration with LAR-1:**
- LAR-1 reports `confidence: 0.3` → Треть defines what happens: does the agent flag this? Does the human accept the risk? Does the system escalate?
- LAR-1 reports `mind: AMB` (ambiguity) → Треть defines whether the agent should resolve it alone or invite the human into the ambiguity.
- LAR-1 reports `time: MEM` (retrieved, not observed) → Трichtig defines disclosure norms: should the agent always state its source, or only when asked?

---

## Comparative Matrix

| Feature | MCP | A2A | LAR-1 | Треть |
|---------|-----|-----|-------|-------|
| **Primary pair** | Agent ↔ Tool | Agent ↔ Agent | Agent ↔ Self | Human ↔ Agent |
| **What it standardizes** | Tool invocation | Task lifecycle | Message semantics | Trust & encounter |
| **Transport** | Yes (native) | Yes (native) | No (overlay) | No (protocol) |
| **Confidence expression** | No | No | Yes | — |
| **Trust calibration** | No | No | No | Yes |
| **Disagreement protocol** | No | No | No | Yes |
| **Auditability** | Partial (roadmap) | Partial | Strong | Strong |
| **Requires other layers** | No | No | Yes (MCP or A2A) | Yes (all three) |

---

## Why Four Layers, Not Three

The three-layer model (MCP + A2A + LAR-1) accounts for tools, coordination, and internal semantics. But it treats the human as an external observer — someone who reads audit logs after the fact.

The four-layer model adds the human as a *participant in the loop*. Not a supervisor watching from outside, but a co-agent who negotiates, disagrees, and calibrates trust in real time.

This matters because:
1. **Enterprise deployments** require human-in-the-loop accountability, not just post-hoc audit.
2. **Agent autonomy** is increasing — the more autonomous the agent, the more important the trust protocol.
3. **Multi-agent systems with human oversight** need a standard way to express "I'm not sure, and I think you should decide."

Треть is the layer that makes the other three *safe*.

---

## References

- [1] Google A2A Protocol — Agent-to-Agent Communication. https://github.com/google/A2A
- [2] Anthropic MCP — Model Context Protocol Roadmap. https://modelcontextprotocol.io
- [3] Vlasov, D. P., Zertsalova, K. — LAR-1: Latent Agent Register v0.9. RFC Draft.
- [4] Vlasov, D. P., Zertsalova, K. — "Third Protocol" (ТрТЬ). Internal specification.
