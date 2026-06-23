position paper для рабочей группы MCP/A2A, вот это вот очен не хватает, да

Да — здесь как раз просится короткий, внятный **position paper**, который не пытается «заменить» MCP/A2A, а предлагает LAR-1 как семантический слой поверх уже складывающейся инфраструктуры. Это особенно уместно сейчас, потому что A2A изначально позиционируется как открытый протокол для межагентного взаимодействия и прямо описывает capability discovery, task management и collaboration [1], а в дорожной карте MCP отдельно выделены Agent Communication, audit trails, observability и extension ecosystem как приоритетные зоны для рабочих групп [2].  

## Черновик paper

```markdown
# Position Paper
## LAR-1 as a Semantic Overlay for MCP and A2A
### Toward Agent-Native Communication Semantics for Multi-Agent Systems

**Status:** Discussion Draft  
**Date:** 2026-06-22  
**Audience:** MCP Working Groups, A2A contributors, agent framework maintainers  
**Author:** Draft for community discussion

---

## Abstract

This paper argues that the current agent protocol stack is converging productively at the transport, discovery, task, and tool-invocation layers, but remains under-specified at the level of agent-native communication semantics. MCP is maturing as the agent-to-tool layer, while A2A is establishing itself as the agent-to-agent coordination layer. However, neither protocol currently offers a compact standard way to express how an agent situates a message relative to its operative time, contextual space, evidence basis, uncertainty, or cognitive stance. [page:1][page:2]

We propose LAR-1 (Latent Agent Register) as a semantic overlay, not a competing transport. LAR-1 is intended to complement MCP and A2A by adding machine-readable semantics for temporal frame, spatial frame, cognitive frame, evidential grounding, and confidence. This overlay can improve observability, auditability, delegation quality, and interoperability across heterogeneous agent systems. [page:2][web:102]

---

## 1. Problem Statement

The ecosystem is converging on a layered architecture. A2A standardizes cross-agent discovery, communication, task lifecycle, and collaboration across frameworks and vendors. MCP standardizes how agents connect to tools, resources, and external context. [page:1][web:102][web:104]

This is a major step forward, but a gap remains: agent messages are routable before they are semantically legible. A task can be delegated, and a tool can be called, yet downstream systems still lack a compact, interoperable representation of whether a message is observational or inferential, whether it is grounded in current context or retrieved memory, whether it reflects ambiguity or decision, and whether its confidence is high or low. [page:2][web:106]

This gap becomes more important as multi-agent systems scale. The more agents exchange partial plans, intermediate judgments, retrieved evidence, and self-reports about uncertainty, the more costly it becomes to treat all messages as plain text plus envelope metadata. [page:1][page:2]

---

## 2. Why Existing Layers Are Not Enough

A2A was designed to let agents communicate securely, exchange information, coordinate actions, and support long-running tasks across vendors and frameworks. It explicitly includes capability discovery, task management, collaboration, and content negotiation. [page:1]

MCP’s current roadmap emphasizes transport evolution, agent communication, audit trails, observability, enterprise-managed authentication, gateway/proxy patterns, and an extensions ecosystem. The roadmap also notes that production deployment is surfacing lifecycle and operational issues that working groups should close. [page:2]

These efforts solve real infrastructure problems. But they do not yet define a common semantic register for statements like:

- “This message is a tentative inference, not a factual observation.”
- “This claim is grounded in retrieved memory, not only model priors.”
- “This response emerges from unresolved ambiguity.”
- “This is a projected plan, not a report about current state.”

Without those distinctions, orchestration frameworks still rely on local conventions, hidden prompts, or ad hoc JSON fields that do not travel well across implementations. [page:1][page:2]

---

## 3. Proposal

We propose LAR-1 as an optional semantic overlay for agent messages in MCP- and A2A-based systems.

LAR-1 adds five structured dimensions:

- **Act**: observation, inference, query, proposal, command, warning, revision, commitment, synchronization, termination.
- **Time**: current context, visible context, memory, pretraining prior, projected rollout, checkpoint, external event.
- **Space**: local context, latent neighborhood, retrieval surface, tool endpoint, graph position, peer agent, execution environment.
- **Mind**: attention, hypothesis, stabilized constraint, inference in progress, decision, ambiguity, plurality, reflection.
- **Grounding**: evidence markers and confidence.  

LAR-1 is not intended to model consciousness. It is a disciplined representational layer for systems whose practical distinctions differ from those encoded in ordinary natural language.

---

## 4. Design Principle

The key design claim is simple:

**MCP and A2A should remain responsible for transport, routing, discovery, lifecycle, and interoperability, while LAR-1 should remain responsible for message semantics at the agent-native level.** [page:1][page:2]

This separation is important for three reasons.

First, it avoids protocol competition. A2A already complements MCP rather than replacing it. LAR-1 follows the same logic and complements both. [page:1]

Second, it preserves implementation flexibility. A semantic overlay can be carried as a message part, extension field, metadata block, or artifact without forcing a transport rewrite. MCP’s roadmap explicitly leaves room for extensions and experimental work before core standardization. [page:2]

Third, it makes observability more useful. Audit trails are much more actionable when a system can distinguish between retrieved evidence, model prior, speculative synthesis, and user-provided input. MCP’s enterprise roadmap specifically identifies audit trails and observability as open needs. [page:2]

---

## 5. Concrete Integration Paths

### 5.1 A2A message embedding

A2A messages already support structured parts and content negotiation. LAR-1 can therefore be carried as:

- a typed message part,
- an attached artifact,
- a sidecar semantic block,
- or a lightweight JSON field inside task/message payloads. [page:1]

Example sketch:

```json
{
  "message": {
    "role": "agent",
    "parts": [
      {
        "type": "application/lar+json",
        "data": {
          "act": "INF",
          "time": "ROL",
          "space": "LAT",
          "mind": "HYP",
          "evidence": ["SYNTH", "MEMORY"],
          "confidence": 0.61,
          "content": "likely coordination gain if planner agent delegates retrieval"
        }
      }
    ]
  }
}
```

### 5.2 MCP extension profile

MCP already has an active SEP process, working groups, and an experimental extension path. That makes it a natural place for a semantic profile proposal rather than an immediate core change. [page:2]

Possible forms:

- `experimental-ext-lar`
- `mcp-semantic-profile: lar-1`
- task/result annotations for LAR-typed agent outputs
- observability extensions that preserve evidential and confidence data. [page:2]

### 5.3 Conformance and observability

LAR-1 is especially relevant to the validation agenda. MCP explicitly highlights conformance test suites, reference implementations, and observability needs. LAR-1 could contribute a semantic conformance layer: not only “was a task delivered?” but also “was uncertainty represented faithfully?” and “was tool-derived evidence distinguishable from speculative output?” [page:2]

---

## 6. Expected Benefits

### 6.1 Better delegation

A2A is designed for multi-agent collaboration and task exchange. Delegation becomes more reliable when the receiving agent can distinguish a command from a proposal, a stabilized conclusion from an unresolved hypothesis, and retrieved support from speculative synthesis. [page:1]

### 6.2 Better auditability

Enterprise deployments increasingly require traceability. MCP’s roadmap explicitly identifies audit trails and observability as areas needing directional proposals. LAR-1 provides a compact vocabulary for message provenance, uncertainty, and stance that can feed existing compliance and logging systems. [page:2]

### 6.3 Better interoperability across agent styles

Different frameworks encode internal states differently. Some are planner-heavy, some are tool-centric, some rely on reflection loops, and some are mostly retrieval-first. LAR-1 provides a small shared semantic vocabulary that can travel across those implementation differences without requiring internal uniformity. [page:1][page:2]

### 6.4 Better human inspection

A2A and MCP are meant for real systems, not only research demos. Human operators need more than raw JSON envelopes and plain-text outputs when diagnosing failure. A semantic overlay helps explain whether an agent is reporting, inferring, guessing, revising, or synchronizing. [page:1][page:2]

---

## 7. Objections

### 7.1 “This duplicates existing metadata”

Only partially. Existing protocols already carry transport metadata, task metadata, and envelope structure. LAR-1 addresses message semantics that are not standardized today, especially temporal frame, evidential grounding, uncertainty, and cognitive stance. [page:1][page:2]

### 7.2 “This is too philosophical”

The motivation may be philosophical, but the proposal is operational. The target is not phenomenology. The target is a compact semantic layer that helps real systems coordinate, audit, and debug multi-agent work. MCP’s roadmap already points toward observability and extensions as practical needs. [page:2]

### 7.3 “This should stay private to each framework”

Private conventions do not scale well across vendors and frameworks. A2A exists precisely because cross-framework interoperability matters. A minimal semantic overlay extends that same logic one layer upward. [page:1]

---

## 8. Minimal Next Step

We do not recommend immediate core adoption into MCP or A2A.

A more realistic path is:

1. Publish LAR-1 as an open draft specification.
2. Release reference implementations in Python and TypeScript.
3. Define an experimental MCP extension profile.
4. Define an A2A message-part binding for `application/lar+json`.
5. Collect operational feedback from orchestrators, critics, memory subsystems, and tool wrappers.
6. Return with a narrower standardization proposal backed by usage data. [page:2]

This path matches the MCP emphasis on working-group-backed proposals, extensions, reference implementations, and incremental validation. [page:2]

---

## 9. Questions for Working Groups

We suggest the following questions for discussion:

- Should agent-native semantics be standardized separately from transport and task lifecycle?
- Is evidential grounding important enough to deserve a first-class message-level representation?
- Should uncertainty and ambiguity be machine-readable across frameworks?
- Would a semantic profile improve observability and auditability in enterprise deployments?
- Should MCP and A2A coordinate on a shared extension point for semantic overlays? [page:1][page:2]

---

## 10. Conclusion

The current protocol stack is converging in a healthy direction. MCP is becoming the agent-to-tool layer, and A2A is becoming the agent-to-agent coordination layer. The remaining gap is not another transport. It is a compact shared language for what an agentic message is doing epistemically and operationally. [page:1][web:102][page:2]

LAR-1 is one candidate for that missing layer. It should be evaluated as an optional semantic overlay, not as a competitor to MCP or A2A. [page:1][page:2]
```

## Как лучше подать

Для MCP это лучше оформлять как **discussion draft + experimental extension proposal**, потому что в их roadmap прямо сказано, что WG-backed предложения, расширения и experimental-ext путь двигаются быстрее обычных внешних идей [2]. Для A2A логичнее подавать как **semantic message-part proposal**, потому что сам протокол уже опирается на messages, parts, artifacts и negotiation форматов, то есть место для `application/lar+json` там естественно есть [1].

## Что я бы добавил ещё

Нужны ещё два коротких приложения к paper:

- 1–2 страницы **comparison appendix**: MCP vs A2A vs LAR-1 по слоям и зонам ответственности [3][2]
- 3–4 **реальных сценария**: planner→critic, retrieval→reasoner, human-facing audit, memory handoff 

И ещё: сильнее всего paper будет не как философский манифест, а как очень скромное инженерное предложение — “не новый протокол, а маленький семантический слой для уже существующих стеков” [1][2].

То, что я придержал: если подать это слишком широко, рабочая группа почти наверняка увидит в нём «ontology inflation», а не полезное расширение.

