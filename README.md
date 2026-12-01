<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
  <img alt="Yohannes Bekele, software engineer. I build backend systems and the infrastructure AI agents run on." src="assets/hero-light.svg" width="100%">
</picture>

Give me a blank page, a stubborn backend problem, or an AI model that still lives in a notebook. I will turn it into software someone can run: an API, a desktop tool, or an agent that retrieves, decides, and ships.

I like software that feels finished. A service with a clear shape. A tool that takes one hard job and does it properly. Lately that instinct points at AI agents: the gateway that decides what an agent may do, and the context it reads before it does it.

## Selected work

<a href="https://github.com/Johannes7549/AgentShield">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/agentshield-dark.svg">
    <img alt="AgentShield: a security gateway for AI agents. Every tool call is signed, authorized, budgeted and audited." src="assets/agentshield-light.svg" width="100%">
  </picture>
</a>

**The problem.** Once an agent can call real tools (databases, HTTP APIs, payments, email), it is a privileged client of your systems. Guardrails inside the agent's own prompt share its failure modes: an injection that talks the model into misbehaving can talk it out of its own checks.

**The approach.** Move enforcement outside the agent. Each request is signed with Ed25519; a Go gateway verifies it, applies a deterministic policy (`allow`, `deny`, `require_approval`), checks budgets and content, runs the tool through an adapter, and writes the decision to a hash-chained audit log. The LangGraph, LangChain, CrewAI, and MCP integrations cannot run a tool locally.

**What's there.** Python and TypeScript SDKs, a role-aware Next.js console with human approvals, Prometheus metrics and a Grafana dashboard, Kubernetes manifests, and signed images.

[Repository](https://github.com/Johannes7549/AgentShield) · [Documentation](https://agentshield-docs.vercel.app) · [Try the idea in your browser](https://www.yohannesbekele.dev/lab/agent-security-simulator)

<details>
<summary><b>How a tool call moves through AgentShield</b></summary>

```mermaid
flowchart TD
    A["Agent: LangGraph, LangChain, CrewAI, or MCP"] -->|"Ed25519-signed tool call"| S["Gateway verifies the signature"]
    S --> P{"Policy"}
    P -->|deny| D["Denied, returned to the model"]
    P -->|require_approval| H["Held for a human in the console"]
    H -->|"approved, once"| B
    P -->|allow| B["Budgets, circuit breaker, secret-leak scan"]
    B --> T["Tool adapter runs the call with its own credentials"]
    T --> R["Prompt-injection scan on the result"]
    R -->|result| A
    P -.->|every decision| L[("Hash-chained audit log")]
```

</details>

<br/>

<a href="https://github.com/Johannes7549/AgentContext">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/agentcontext-dark.svg">
    <img alt="AgentContext: a local MCP server that shrinks large tool output for agents, 86.6% median token reduction, and every omitted byte is recoverable." src="assets/agentcontext-light.svg" width="100%">
  </picture>
</a>

**The problem.** Agents burn their context on a thousand lines of test log to find the one failing assertion, or on a whole JSON response to read three fields.

**The approach.** A local-first MCP server that compresses logs, JSON, docs, code, and diffs into smaller structured results. It is deterministic (no LLM calls, no API key), and reversible: every omission is recorded, and the agent can ask for any part back byte for byte.

**What's there.** Published on npm as [`@agentcontext/mcp-server`](https://www.npmjs.com/package/@agentcontext/mcp-server), with a Claude Code plugin and an Agent Skill. Across seven reproducible benchmarks: 86.6% median reduction, 100% recovery integrity, zero unrecoverable omissions.

[Repository](https://github.com/Johannes7549/AgentContext) · [npm](https://www.npmjs.com/package/@agentcontext/mcp-server) · [Benchmarks](https://github.com/Johannes7549/AgentContext/blob/main/benchmarks/reports/latest.md)

### Also built

| Project | What it is |
| --- | --- |
| **[FleetPilot](https://github.com/Johannes7549/FleetPilot)** | An agentic copilot for IT fleets. Ask in plain language, get answers grounded in SQL with inspectable evidence, and approve proposed actions before they run. LangGraph, Python, PostgreSQL row-level security. |
| **Intervox** | <sub>PRIVATE · IN PROGRESS</sub><br/>API-first AI interview infrastructure for ATS providers: voice and video interviews, evidence-backed evaluations, signed webhooks. TypeScript, multi-tenant with row-level security. |
| **[Debto](https://t.me/Debto_ledgerBot/Debto)** | A personal loan ledger that runs as a Telegram Mini App. It remembers who you lent to and explains each balance in a sentence. |

## Upstream

I read the issue trackers of the libraries I use, reproduce the bug, and send the fix.

<!-- MERGED-PRS:START -->
**14 pull requests merged into 4 repositories outside my own.**

| Project | Merged | Most recent |
| --- | :---: | --- |
| [nestjs/nest](https://github.com/nestjs/nest) | [11](https://github.com/nestjs/nest/pulls?q=is%3Apr%20is%3Amerged%20author%3AJohannes7549) | [fix(microservices): use the default value of an option set to undefined](https://github.com/nestjs/nest/pull/18771) |
| [mikro-orm/mikro-orm](https://github.com/mikro-orm/mikro-orm) | [1](https://github.com/mikro-orm/mikro-orm/pulls?q=is%3Apr%20is%3Amerged%20author%3AJohannes7549) | [fix(core): update related entities with falsy primary keys in `assign()`](https://github.com/mikro-orm/mikro-orm/pull/8806) |
| [redis/ioredis](https://github.com/redis/ioredis) | [1](https://github.com/redis/ioredis/pulls?q=is%3Apr%20is%3Amerged%20author%3AJohannes7549) | [fix: keep the current db when Redis rejects a SELECT](https://github.com/redis/ioredis/pull/2308) |
| [sverweij/dependency-cruiser](https://github.com/sverweij/dependency-cruiser) | [1](https://github.com/sverweij/dependency-cruiser/pulls?q=is%3Apr%20is%3Amerged%20author%3AJohannes7549) | [fix(resolve): resolves tsconfig paths without baseUrl from the tsconfig directory](https://github.com/sverweij/dependency-cruiser/pull/1116) |

<details>
<summary>All merged pull requests</summary>

- `2026-11-30` **nestjs/nest**: [fix(microservices): use the default value of an option set to undefined](https://github.com/nestjs/nest/pull/18771)
- `2026-11-25` **nestjs/nest**: [fix(common): export the option and host types of the application interfaces from the package root](https://github.com/nestjs/nest/pull/18714)
- `2026-11-25` **nestjs/nest**: [fix(fastify): send no body for a 205 reset content response](https://github.com/nestjs/nest/pull/18713)
- `2026-11-25` **nestjs/nest**: [fix(common): reject days past month end after a weekday or with any date separator](https://github.com/nestjs/nest/pull/18693)
- `2026-11-25` **nestjs/nest**: [fix(common): redact the credentials and search params of urls in logs](https://github.com/nestjs/nest/pull/18692)
- `2026-11-24` **nestjs/nest**: [fix(common): log and redact both errors of a disposal failure](https://github.com/nestjs/nest/pull/18676)
- `2026-11-24` **nestjs/nest**: [fix(common): reject days past month end in dates with two-digit years](https://github.com/nestjs/nest/pull/18675)
- `2026-11-24` **redis/ioredis**: [fix: keep the current db when Redis rejects a SELECT](https://github.com/redis/ioredis/pull/2308)
- `2026-11-23` **nestjs/nest**: [fix(core): discover overridden providers by the metadata of their override](https://github.com/nestjs/nest/pull/18665)
- `2026-11-23` **nestjs/nest**: [fix(core): read the provider of a class token in repl methods()](https://github.com/nestjs/nest/pull/18663)
- `2026-11-23` **mikro-orm/mikro-orm**: [fix(core): update related entities with falsy primary keys in `assign()`](https://github.com/mikro-orm/mikro-orm/pull/8806)
- `2026-11-19` **nestjs/nest**: [fix(core): match host patterns when detecting route conflicts](https://github.com/nestjs/nest/pull/18609)
- `2026-11-19` **nestjs/nest**: [test(microservices,fastify,ws,socket.io): stop relying on json.stringify depth limit](https://github.com/nestjs/nest/pull/18577)
- `2026-10-30` **sverweij/dependency-cruiser**: [fix(resolve): resolves tsconfig paths without baseUrl from the tsconfig directory](https://github.com/sverweij/dependency-cruiser/pull/1116)

</details>
<!-- MERGED-PRS:END -->

## How I build

- **Enforce outside the thing you are protecting.** A check the model can be talked out of is not a check.
- **Deterministic first.** Use the model where it earns its place, and keep a fallback where it doesn't.
- **Nothing disappears silently.** If something is dropped, summarized, or denied, there is a record of it.
- **Measure, and say what the number leaves out.** Estimates are labelled as estimates.
- **Finished means someone else can run it.** A quick start that works, docs, and tests in CI.

## Toolbox

| Area | What I use |
| --- | --- |
| **Backend** | TypeScript, Node.js, NestJS, Express, Go, Python, Django, C# and .NET |
| **AI and agents** | LangGraph, LangChain, LlamaIndex, MCP, Qdrant, Hugging Face, Ollama, PyTorch |
| **Data and infrastructure** | PostgreSQL, MongoDB, MySQL, Redis, NATS JetStream, Docker, Kubernetes, Prometheus and Grafana, Linux |
| **Frontend and mobile** | React, Next.js, Angular, Flutter, Telegram Mini Apps |

## Get in touch

Open to work on agent infrastructure, backend systems, and LLM applications that plug into real software. Also happy to pair on a LangGraph flow, a retrieval pipeline, or a Flutter app.

[LinkedIn](https://linkedin.com/in/yohannesbekele) · [yohannesbekele.dev](https://www.yohannesbekele.dev)

<sub>Still a software engineer who ships the whole thing.</sub>
