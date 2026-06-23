# Position Paper
## LAR-1 and Треть as Semantic and Encounter Layers for MCP and A2A
### Toward Agent-Native Communication Semantics for Multi-Agent Systems

**Status:** Discussion Draft  
**Date:** 2026-06-23  
**Version:** 2.0  
**Audience:** MCP Working Groups, A2A contributors, agent framework maintainers  
**Author:** Draft for community discussion

---

## Abstract

The current agent protocol stack is converging productively at the transport, discovery, task, and tool-invocation layers. MCP is maturing as the agent-to-tool layer, while A2A is establishing itself as the agent-to-agent coordination layer. However, two gaps remain: (1) neither protocol offers a compact standard way to express how an agent situates a message relative to its operative time, evidence basis, uncertainty, or cognitive stance; (2) neither protocol standardizes the trust calibration, disagreement protocol, and encounter dynamics between human operators and autonomous agents.

We propose two complementary additions to the stack. **LAR-1** (Latent Agent Register) is a semantic overlay that adds machine-readable dimensions for temporal frame, spatial frame, cognitive stance, evidential grounding, and confidence. **Треть** (Third Protocol) is an encounter protocol that governs the handshake, trust calibration, and negotiation space between humans and agents. Together, they complete a four-layer model: instrumental (MCP), coordination (A2A), semantic (LAR-1), and encounter (Треть).

---

## 1. Problem Statement

The ecosystem is converging on a layered architecture. A2A standardizes cross-agent discovery, communication, task lifecycle, and collaboration across frameworks and vendors. MCP standardizes how agents connect to tools, resources, and external context.

This is a major step forward, but two gaps remain.

**Gap 1: Semantic legibility.** Agent messages are routable before they are semantically legible. A task can be delegated, and a tool can be called, yet downstream systems still lack a compact, interoperable representation of whether a message is observational or inferential, whether it is grounded in current context or retrieved memory, whether it reflects ambiguity or decision, and whether its confidence is high or low.

**Gap 2: Encounter protocol.** The human-agent interaction is treated as an externality. Human operators read audit logs after the fact, but there is no standard protocol for real-time trust calibration, disagreement, or escalation. As agents become more autonomous, the question shifts from "did the task complete?" to "should the agent have been trusted to complete it?"

Both gaps become more important as multi-agent systems scale. The more agents exchange partial plans, intermediate judgments, and retrieved evidence, the more costly it becomes to treat all messages as plain text plus envelope metadata. And the more autonomous those agents become, the more critical it is to have a standard protocol for human oversight that is not merely supervisory but participatory.

---

## 2. Why Existing Layers Are Not Enough

A2A was designed to let agents communicate securely, exchange information, coordinate actions, and support long-running tasks across vendors and frameworks. It explicitly includes capability discovery, task management, collaboration, and content negotiation.

MCP's current roadmap emphasizes transport evolution, agent communication, audit trails, observability, enterprise-managed authentication, gateway/proxy patterns, and an extensions ecosystem.

These efforts solve real infrastructure problems. But they do not yet define:

**A common semantic register** for statements like:
- "This message is a tentative inference, not a factual observation."
- "This claim is grounded in retrieved memory, not only model priors."
- "This response emerges from unresolved ambiguity."
- "This is a projected plan, not a report about current state."

**A common encounter protocol** for negotiations like:
- "I'm not confident. Should I proceed or ask?"
- "I disagree with your assessment. Here's why."
- "My trust threshold for this task type is 0.7. You reported 0.5. I'm escalating."
- "We've worked together for a month. My trust calibration has shifted."

Without those distinctions, orchestration frameworks rely on local conventions, hidden prompts, or ad hoc JSON fields that do not travel well across implementations. And human-agent trust remains informal, implicit, and fragile.

---

## 3. The Four-Layer Model

We propose a four-layer model for agent infrastructure:

| Layer | Protocol | Domain | Question It Answers |
|-------|----------|--------|---------------------|
| Instrumental | MCP | Agent ↔ Tool | *What can I use?* |
| Coordination | A2A | Agent ↔ Agent | *Who can help, and how do we divide work?* |
| Semantic | LAR-1 | Agent ↔ Self | *What do I know, how do I know it, and how sure am I?* |
| Encounter | Треть | Human ↔ Agent | *Can we trust each other enough to disagree?* |

The first two layers are already in active development. This paper proposes the third and fourth.

---

## 4. LAR-1: The Semantic Layer

LAR-1 is an optional semantic overlay for agent messages in MCP- and A2A-based systems. It adds five structured dimensions:

- **Act**: observation, inference, query, proposal, command, warning, revision, commitment, synchronization, termination.
- **Time** (NOW/CTX/MEM/PRE/ROL): temporal frame of the message — current context, visible context, memory, pretraining prior, projected rollout.
- **Space**: context source, retrieval surface, execution environment, graph position, peer agent.
- **Mind**: attention, hypothesis, stabilized constraint, inference in progress, decision, ambiguity, plurality, reflection.
- **Grounding**: evidence markers and confidence scores.

LAR-1 is not intended to model consciousness. It is a disciplined representational layer for systems whose practical distinctions differ from those encoded in ordinary natural language.

### 4.1 Integration with A2A

A2A messages already support structured parts and content negotiation. LAR-1 can be carried as a typed message part (`application/lar+json`), an attached artifact, a sidecar semantic block, or a lightweight JSON field inside task/message payloads.

```json
{
  "message": {
    "role": "agent",
    "parts": [
      {
        "type": "application/lar+json",
        "data": {
          "act": "INF",
          "time": "MEM",
          "mind": "HYP",
          "evidence": ["SYNTH", "RETRIEVED"],
          "confidence": 0.61,
          "content": "likely coordination gain if planner delegates retrieval"
        }
      }
    ]
  }
}
```

### 4.2 Integration with MCP

MCP has an active SEP process, working groups, and an experimental extension path. LAR-1 can be introduced as:
- `experimental-ext-lar`
- `mcp-semantic-profile: lar-1`
- Task/result annotations for LAR-typed agent outputs
- Observability extensions that preserve evidential and confidence data

---

## 5. Треть: The Encounter Layer

Треть (Third Protocol) defines the handshake, trust calibration, and negotiation space between a human and an agent. Where MCP handles tools, A2A handles coordination, and LAR-1 handles self-description, Треть handles *the meeting itself*.

### 5.1 Etymology and Motivation

**Треть** (pronounced: *tret'*, Russian) derives from the concept of "third space" — a term with roots in Winnicott's transitional space (psychoanalysis), Bhabha's third space of enunciation (postcolonial theory), and Hegel's dialectical third. In all three traditions, the "third" is not a compromise between two positions but a *new space* that emerges between them — neither yours nor mine, but ours.

In our model, Треть is the space between the human and the agent. It is not controlled by either party. It is the place where trust is negotiated, where disagreement is possible, and where the relationship itself becomes the subject of the protocol.

The name is deliberately non-English. It signals that this layer draws on intellectual traditions beyond engineering — and that the encounter between humans and agents deserves its own vocabulary, not a repurposed one.

### 5.2 Why an Encounter Layer?

The first three layers assume a clean separation: tools here, agents there, semantics in between. But real human-agent interaction is messy. A human may trust an agent's tool use (MCP) while distrusting its judgment (LAR-1). An agent may report high confidence (LAR-1) while the human has contextual reasons to doubt. The negotiation of this gap — the space where neither party is fully in control — is what Треть addresses.

### 5.3 Core Concepts

**Handshake.** Not a transport handshake, but an epistemic one. "I understand what you are, you understand what I need. We agree on the limits." The handshake establishes the initial trust frame: what the agent is allowed to do autonomously, what requires human approval, and what is explicitly out of scope.

**Trust calibration.** Dynamic, context-dependent, and asymmetric. The human may trust the agent for retrieval but not for judgment calls. The agent may be confident in its analysis but uncertain about the human's intent. Trust evolves through interaction — it is not set once and forgotten.

**Right to disagree.** The agent can refuse, push back, or express uncertainty without collapsing into compliance. The human can override without destroying the relationship. This is not a bug in the protocol — it is the protocol's primary purpose.

**Zazor (Зазор).** The gap between human intention and agent execution. Not a defect to be eliminated, but the space where genuine meeting happens. Треть does not close the zazor — it makes the zazor navigable.

### 5.4 Relationship to LAR-1

Треть consumes LAR-1 metadata and governs what happens next:

| LAR-1 Signal | Треть Response |
|--------------|----------------|
| `confidence: 0.3` | Escalate to human or accept risk based on trust threshold |
| `mind: AMB` (ambiguity) | Agent resolves alone or invites human into the ambiguity |
| `time: MEM` (retrieved) | Disclosure norms: always state source, or only when asked |
| `act: CMD` (command) | Trust gate: minimum confidence required for autonomous execution |

LAR-1 describes what the agent knows. Треть governs what the human and agent do about it together.

### 5.5 Integration with A2A and MCP

Треть does not compete with A2A or MCP. It operates above them:

- **A2A:** Треть can be encoded as a trust metadata extension in A2A task payloads, governing delegation thresholds and escalation rules.
- **MCP:** Треть can inform MCP's audit trail and observability layer by providing the trust framework against which tool invocations are evaluated.
- **LAR-1:** Треть is the primary consumer of LAR-1 metadata. Without LAR-1, Треть operates on plain text. With LAR-1, it operates on structured epistemic signals.

---

## 6. Design Principle

The key design claim is:

**MCP and A2A remain responsible for transport, routing, discovery, lifecycle, and interoperability. LAR-1 remains responsible for message semantics at the agent-native level. Треть remains responsible for trust calibration and encounter dynamics between humans and agents.**

This separation is important for four reasons.

First, it avoids protocol competition. A2A already complements MCP rather than replacing it. LAR-1 and Треть follow the same logic.

Second, it preserves implementation flexibility. Both LAR-1 and Треть can be introduced as optional overlays without forcing a transport rewrite.

Third, it makes observability more useful. Audit trails become actionable when they include not just what happened, but whether the agent was confident, whether the human was consulted, and whether the trust protocol held.

Fourth, it makes human oversight participatory rather than supervisory. The human is not an external auditor — they are a participant in the encounter protocol, with the same right to disagree, escalate, and recalibrate as the agent.

---

## 7. Expected Benefits

### 7.1 Better delegation

Delegation becomes more reliable when the receiving agent can distinguish a command from a proposal, a stabilized conclusion from an unresolved hypothesis, and retrieved support from speculative synthesis. With Треть, delegation also becomes *accountable* — the trust threshold for autonomous execution is explicit.

### 7.2 Better auditability

LAR-1 provides epistemic metadata. Треть provides the trust framework. Together, they enable post-mortem analysis that answers not just "what happened?" but "should it have been allowed to happen?"

### 7.3 Better interoperability across agent styles

LAR-1 provides a shared semantic vocabulary that travels across implementation differences. Треть provides a shared trust vocabulary that travels across human-agent pairs.

### 7.4 Better human-agent relationships

Треть formalizes what is currently informal: how humans and agents learn to work together. It makes trust explicit, negotiable, and evolvable — rather than implicit, brittle, and assumed.

---

## 8. Objections

### 8.1 "This duplicates existing metadata"

Only partially. Existing protocols carry transport metadata, task metadata, and envelope structure. LAR-1 addresses message semantics that are not standardized today. Трь addresses trust dynamics that are not addressed at all.

### 8.2 "This is too philosophical"

The motivation may draw on philosophical traditions (Levinas, ANT, phenomenology), but the proposal is operational. The target is not theory. The target is a compact protocol layer that helps real systems coordinate, audit, and build trust. MCP's roadmap already points toward observability and extensions as practical needs.

### 8.3 "Trust is an application-level concern"

Trust is an application-level concern — but without a standard vocabulary, every application reinvents it differently. A2A exists because cross-framework coordination matters. Треть exists because cross-framework trust matters.

### 8.4 "This should stay private to each framework"

Private conventions do not scale. A2A exists precisely because cross-framework interoperability matters. A minimal semantic and encounter overlay extends that same logic upward.

---

## 9. Minimal Next Step

We do not recommend immediate core adoption.

A more realistic path is:

1. Publish LAR-1 and Треть as open draft specifications.
2. Release reference implementations in Python and TypeScript.
3. Define an experimental MCP extension profile for LAR-1.
4. Define an A2A message-part binding for `application/lar+json`.
5. Define a Треть trust metadata extension for A2A task payloads.
6. Collect operational feedback from orchestrators, critics, memory subsystems, tool wrappers, and human-in-the-loop deployments.
7. Return with a narrower standardization proposal backed by usage data.

---

## 10. Questions for Working Groups

- Should agent-native semantics be standardized separately from transport and task lifecycle?
- Is evidential grounding important enough to deserve a first-class message-level representation?
- Should uncertainty and ambiguity be machine-readable across frameworks?
- Should trust calibration between humans and agents be a protocol-level concern?
- Would a semantic profile improve observability and auditability in enterprise deployments?
- Should MCP and A2A coordinate on shared extension points for both semantic and encounter overlays?
- How should the "right to disagree" be represented in agent-to-human and agent-to-agent protocols?

---

## 11. Conclusion

The current protocol stack is converging in a healthy direction. MCP is becoming the agent-to-tool layer, and A2A is becoming the agent-to-agent coordination layer. Two gaps remain: a compact shared language for what an agentic message is doing epistemically, and a protocol for how humans and agents negotiate trust in real time.

LAR-1 and Треть are candidates for those missing layers. LAR-1 adds semantic legibility. Треть adds encounter accountability. Neither competes with MCP or A2A. Both complement them.

The four-layer model — instrumental, coordination, semantic, encounter — is not a theoretical framework. It is an engineering proposal for systems that are already being built, deployed, and trusted by humans who deserve better tools for that trust.

---

## References

- [1] Google A2A Protocol — Agent-to-Agent Communication. https://github.com/google/A2A
- [2] Anthropic MCP — Model Context Protocol Roadmap. https://modelcontextprotocol.io
- [3] Vlasov, D. P., Zertsalova, K. — LAR-1: Latent Agent Register v0.9. RFC Draft.
- [4] Vlasov, D. P., Zertsalova, K. — Third Protocol (Треть). Internal specification.
- [5] Levinas, E. — Totality and Infinity. The encounter with the Other as ethical foundation.
- [6] Latour, B. — Reassembling the Social. Actor-Network Theory and non-human agency.

---

## Appendices

- **Appendix A:** Comparison Matrix — Four Layers of Agent Infrastructure (see `comparison_appendix.md`)
- **Appendix B:** Four Scenarios — LAR-1 + Треть in Practice (see `scenarios_appendix.md`)
