---
name: "api-to-frontend"
description: "Use when given a backend, API, spec, schema or served data and asked to design or build a frontend for it: studies every object and response, then derives IA, flows, permissions and UI for humans and AI agents."
license: "CC-BY-NC-4.0. Copyright (c) 2026 Nikhil Tharwal (github.com/nikhil-vibing). Credit required: Made by Nikhil Tharwal (https://github.com/nikhil-vibing). Non-commercial use only; commercial use or sale requires written permission. https://creativecommons.org/licenses/by-nc/4.0/"
metadata:
  author: "Nikhil Tharwal"
  github: "nikhil-vibing"
  category: "Product & UX Design"
---

# API → Frontend

Turn any backend (a running server, an OpenAPI/GraphQL/gRPC spec, a database schema, route code, sample JSON, a Postman collection or HAR file) into a complete frontend. The frontend is designed from the data and its contracts, for two audiences:
- **Humans:** a curated, goal-shaped visual UI.
- **AI agents:** a complete, explicit, machine-readable interface.

**Core rule:** the API is raw material, not the design. Never build one screen per endpoint. First audit every object and every request→response outcome. Then derive objects, roles and goals, and design two surfaces over one shared domain model and one permission model.

## When to use
- "Here's my API / backend / spec / schema, design or build the frontend."
- "Make a UI for this data." "What screens does this backend need?" "Build an admin or dashboard for this server."
- A local server is running (localhost) and the person wants a frontend around it.
- The person also wants the product usable by AI agents (MCP, tools, browser agents).

## Decide the deliverable first
Ask in one line only if it is truly unclear; otherwise infer it and state the assumption at the top of your work.
1. **Design only:** the audit and design pack (Phases 1–9), delivered as docs or artifacts, plus a clickable mockup if wanted.
2. **Design + build:** the design pack, then working frontend code wired to the real API or mocks (Phase 10).
3. **Agent layer:** a tool catalog and an MCP server sketch (Phase 11). Include it by default whenever agents are mentioned.

If the target users are unknown, derive them from the API (Phase 5) and label them as hypotheses. Don't block on research.

---

## Phase 0: Discover the backend
Find the contract before reading UI ideas into it. Check these in order and use what exists.

**In a codebase:**
- **Specs:** `**/openapi*.{json,yaml,yml}`, `**/swagger*.{json,yaml}`, `**/*.graphql`, `**/schema.gql`, `**/*.proto`
- **Data models:** `prisma/schema.prisma`, `**/models.py`, `**/entities/**`, `**/*.entity.ts`, `migrations/`, `**/schema.rb`, Drizzle/TypeORM/Sequelize/Mongoose models
- **Routes:** Express/Fastify/Nest controllers, FastAPI/Django/Flask routes, Rails routes, Go handlers, tRPC routers
- **Auth:** middleware, guards, policies, role enums, OAuth scopes, tenant checks
- **Async:** queues, jobs, webhooks, SSE/WebSocket handlers, cron
- **Fixtures:** seeds, fixtures, tests (best source of realistic payloads and error cases)

**On a running local server:** probe read-only.
```bash
for p in /openapi.json /swagger.json /v3/api-docs /api-docs /docs /redoc /api/schema /.well-known/openapi.json; do
  curl -s -o /dev/null -w "%{http_code} $p\n" http://localhost:PORT$p; done
# GraphQL introspection
curl -s http://localhost:PORT/graphql -H 'content-type: application/json' \
  -d '{"query":"{__schema{types{name kind fields{name type{name kind ofType{name kind}}}}}}"}'
```

**No spec:** infer schemas from sample responses, HAR files or tests. Mark every inferred field `(inferred)`.

**Safety:**
- Only send GET/HEAD/OPTIONS on your own.
- Never call POST/PUT/PATCH/DELETE or custom verbs on a non-local or production host without explicit permission.
- For mutations, read the code, use test fixtures, or stand up a mock (Prism for OpenAPI, MSW in the frontend).
- Never print secrets or tokens.

## Phase 1: API census (the data structure)
Build one sheet, per resource or type:
- **Identity:** ID format; which IDs are user-facing (order no.) vs. internal (UUID); hierarchical names (`orgs/1/events/9`).
- **Attributes:** type, format, required, nullable, default, read-only/output-only, write-only, immutable-after-create, sensitive (PII/secret), computed.
- **Enums:** list every value. Status enums are the most important design signal.
- **Relationships:** 1:1, 1:N or M:N; owned (aggregate) vs. referenced; embedded vs. linked.
- **Collections:** pagination (cursor vs. offset), filters, sort, max page size, totals available?
- **Operations:** standard CRUD vs. custom verbs (`:publish`, `:cancel`, `/approve`). Custom verbs are the business actions and become primary CTAs.
- **Auth:** required scopes and roles per operation; tenant scoping.
- **Async:** long-running jobs, webhooks/events, streams.

Also produce an ER diagram (Mermaid `erDiagram`). Mark **hub objects** (many inbound relations): they become rich detail pages.

## Phase 2: Request → response → UI-state matrix
Enumerate each operation × caller context (auth state, role/scope, tenant) × input class. Record the response it produces and the UI that follows. This is the most important artifact: it stops happy-path-only design.

| # | Operation | Caller context | Input class | Response class | Status + payload signal | Human UI state | Agent contract |
|---|---|---|---|---|---|---|---|

Cover every class that can occur:
- **Data outcomes:** success; empty (first-use); empty (filters no-match); partial (some sections failed); stale/cached.
- **Errors:** validation 400/422 with field errors; unauthenticated 401; forbidden 403; not-found 404 (cross-tenant must not leak existence); conflict 409/412 (stale version); duplicate on retry; rate-limited 429 + Retry-After; server error 5xx.
- **Async:** accepted 202 / long-running job; events/webhooks.

Map each class to a canonical state:

| Response class | UI pattern |
|---|---|
| In flight | Skeleton for known layouts; optimistic update for low-risk mutations |
| Empty | Three distinct states (first-use, no-match, cleared), each with a next action |
| Partial | Section-level error boundaries; render what arrived |
| Stale | "Updated X ago" + refresh |
| 401 | Silent refresh, or re-login that preserves the draft |
| 403 | Hide or disable-with-reason (see Phase 4) |
| 404 | Neutral "not available" + recovery links |
| 409/412 | "Changed by someone else": merge or reload |
| 422 | Inline field errors + summary; focus the first error |
| 429 / 5xx | Backoff message; retry affordance; keep user input |
| 202 / job | Job/activity center; notify on completion |
| Event | Non-disruptive "new items" pill or live badge |

If the API's errors are ad-hoc, plan to normalize them to RFC 9457 Problem Details (`type`, `title`, `status`, `detail`, `instance`, `errors[]`) in a BFF layer.

## Phase 3: Object map (OOUX/ORCA + DDD)
Turn resources into the objects users actually think in. Aim for 5–9 core objects, not the 40 resources in the spec.
- **Prune:** join tables, tokens and value objects (address, money) become metadata, not objects.
- **Merge** resources that users see as one thing.
- **Split** resources that serve unrelated goals (a giant `settings` becomes Profile / Notifications / Billing).
- **Bounded contexts:** where one word means different things ("Member" in Billing vs. Community), consider separate sections.
- **Aggregates:** objects edited together belong on one screen.
- **Nested-object matrix:** which objects appear inside which detail pages.
- **Vocabulary:** replace system terms (`principal`, `entitlement`, raw enums) with user language. Keep a term map.

## Phase 4: Role × object × action (IAM) matrix
Sources: role enums, scopes, guards/policies, tenant rules, ownership checks.
- **Choose the model:** RBAC (roles), ABAC (attributes/plan/context) or ReBAC (sharing, teams, nested orgs; Zanzibar/OpenFGA style).
- **Agent columns:** include one per agent persona. An agent's effective permission is the user's role ∩ the agent's granted scopes.

Cells: ✅ allowed · 🔒 conditional (write the condition) · 👁 read-only · ✋ needs human approval · ⛔ hidden · ⦸ disabled-with-reason

| Object / action | Guest | Member | Admin | Owner | Agent-for-Member | Agent-for-Admin |
|---|---|---|---|---|---|---|

Add a field-level sheet for sensitive attributes.

**Hide vs. disable:**
- **Hide** when the role can never get the action, or seeing it leaks structure.
- **Disable with a visible reason and a path** (upgrade, request access, finish prerequisite) when it is temporarily or conditionally unavailable. Use `aria-disabled` + helper text.
- **Server-side enforcement:** the UI is never the enforcement point. Prefer permissions as data (`/me/permissions` or per-resource `allowed_actions`), so the UI and agent tool lists derive from one source.

A role's navigation is every section where it has at least one ✅/👁 cell. A role's CTAs per object are its ✅/🔒 cells.

## Phase 5: Users, goals and jobs
Derive hypotheses from the contract:
- Each operation's verb implies an actor: `POST /refunds` → finance/support.
- Roles/scopes are personas-in-waiting; cluster them by goal, not title (Cooper).
- Read-heavy endpoints suggest monitoring personas (dashboards); write-heavy ones suggest operator workbenches.
- Timestamps and counters (`last_active_at`, `unread_count`) reveal recurring jobs.

Write JTBD statements per role: "When [situation], I want to [motivation], so I can [outcome]." Include agent jobs: "When the user asks me to X, I need to Y." Arrange them as a story map (Patton): backbone of goals, endpoint-backed tasks beneath, with a first release slice marked.

Label all of this as hypotheses to validate with real users.

## Phase 6: Information architecture and sectioning

| Data signal | IA outcome |
|---|---|
| Top-level collection the user works in | Primary nav section + list screen |
| Hub object | Rich detail page with related-object panels |
| Owned child collection | Embedded list/editor in parent; no top-level nav |
| Referenced object | Chip/preview card linking to its detail |
| M:N relation | Add/remove picker on both sides |
| Status enum | Badge + filter facet + state-specific actions |
| Custom verb | Primary CTA (with confirmation if destructive or public) |
| Job/LRO resource | Job/activity center |
| Event stream | Notifications, activity feed, live badges |
| Tenant/org | Workspace switcher at the top |
| Admin-only resources | Settings/Admin section, hidden from others |

Also design:
- A **derived Home** per role: "needs attention", "upcoming", "mine", built from aggregated queries.
- **Every deep link must orient** the user (breadcrumb, parent context). Notifications and agents land deep.
- **Facets** from enums and relations; **search** over primary attributes.
- **Growth:** assume 100× the data. Pagination, filters and empty states from day one.

## Phase 7: Flows and statecharts
- **Flows:** chain operations along each JTBD. At every call, branch on every response class from Phase 2 (e.g. register → confirmed | waitlisted | payment required | already registered | not open).
- **Statecharts:** every status enum is a state machine. Spec it per object:

| From | Event/API call | Guard | Roles | Agent scope | Human approval? | To | UI on entry |
|---|---|---|---|---|---|---|---|

Implement it with XState (or a reducer) so the same machine drives visible CTAs for humans and `allowed_actions` for agents. Long-running creates appear in lists in a "not ready" state.

## Phase 8: Screens, attributes and components
- **Screen inventory:** per object, decide list / detail / create / edit. Per job, add cross-object views (dashboard, inbox, wizard).
- **Attribute triage:** for every object, classify each attribute:
  - **P** primary: identity plus 1–3 scan attributes, shown in list rows
  - **S** secondary: detail view
  - **T** tertiary: disclosed on demand
  - **H** hidden: technical fields, but available to agents and power users
  - **D** derived/computed for meaning: "3 spots left", "renews in 3 days", "at risk"
- **Component catalog:** object card, list row, detail header, status badge, facet bar, empty states, error banner, confirmation, job tracker. This catalog doubles as the allowed set for agent-generated UI (A2UI / MCP Apps).

## Phase 9: State coverage grid
Build a grid of screen × state (loading, success, each empty type, partial, stale, each error class, pending job, live update). Every cell must have a design or an explicit "N/A". Nothing ships with blank cells.

## Phase 10: Build the frontend (if requested)
1. **Stack:** match the existing project. Otherwise default to Vite + React + TypeScript, TanStack Query for server state, React Router, and an accessible component base (Radix/shadcn or similar).
2. **Typed client:** generate it from the spec (`openapi-typescript` + `openapi-fetch`, GraphQL Codegen, or protobuf-ts). Never hand-type DTOs that a spec can generate.
3. **View-model / BFF layer:** a single module (or a real BFF service) that does the following, so screens never touch raw API shapes:
   - aggregates resources
   - maps enums to labels
   - computes derived fields
   - normalizes errors to Problem Details
   - exposes `allowed_actions`
4. **Permissions as data:** a `can(action, object)` helper fed by the IAM model drives hide/disable/reason rendering.
5. **State coverage:** implement every state from Phase 9. Use mocks (MSW or Prism) to force empty, error, 429 and partial cases.
6. **Mutations:**
   - send idempotency keys where the API supports them
   - optimistic updates only for low-risk actions
   - confirmations for destructive or public actions
   - handle 409 merge or reload
7. **Accessibility = agent readiness:**
   - semantic HTML and correct roles
   - unique accessible names on every CTA
   - visible state, not color-only
   - `aria-disabled` + reason
   - no div-soup buttons
   - keyboard-operable everything
8. **Visual design:** apply any brand or design-system skill present in the session; otherwise load `frontend-design` for aesthetic direction.
9. **Run and verify:** start the app, exercise each role's core flow and each forced state, and screenshot key screens. Fix before handing over.

## Phase 11: Agent interface layer
Agents reach a product three ways. Design for each:
1. **Tool/API agents (MCP, function calling):** a goal-level tool catalog, not one tool per endpoint.

| Tool | Goal | Inputs (JSON Schema) | Model-facing output | Widget/UI data | Errors (`type`) | Idempotent? | Scopes | Approval |
|---|---|---|---|---|---|---|---|---|

   - Explicit state via **handles** passed as arguments (stateless MCP style), not hidden sessions.
   - Split results into concise structured data for the model, readable text, and widget-only metadata (the MCP Apps / Apps SDK pattern).
   - Confirmations for ✋ actions as structured elicitations with a preview of the effect.
   - Errors as Problem Details with a resolvable `type`, field pointers, retryability and `Retry-After`.
   - Async work returns an operation handle; describe the job states.
2. **Browser/computer-use agents:** they read the accessibility tree, so Phase 10 step 7 is their API. Optionally expose in-page tools via WebMCP (experimental; behind a flag).
3. **Agents that render UI for a human:** expose MCP Apps `ui://` resources or an A2UI component catalog built from the Phase 8 catalog. Stream progress via AG-UI-style events if there is an in-app copilot.

Also:
- **Discoverability:** `llms.txt` + `.md` docs; an A2A Agent Card if the product is itself an agent.
- **Human–agent sharing:** attribution ("Assistant, on behalf of Dana"), draft-first for public or destructive actions, approval queues, per-agent scope display with revoke, and an audit trail.
- **Protocol versions:** MCP, A2UI, WebMCP and AG-UI change fast, so check current specs (web search) before writing protocol code.

## Phase 12: Validate
**Humans:**
- Tree test the IA (working target: 70–80%+ on key findability tasks).
- First-click tests.
- Task tests per role and JTBD.
- Heuristic review against the state grid.
- WCAG 2.2 check.

**Agents:**
- Build a task suite from the agent JTBDs.
- Score by end-state checks against data, not by transcript.
- Run each task k times and report pass^k, not just one success.
- Verify that ✋ actions block without approval.
- Test a text-only accessibility-tree pass: can every primary CTA be found by role and name?
- Probe prompt injection via user-generated content.

---

## Deliverables (the design pack)
1. API census + ER diagram
2. Request → response → UI-state matrix
3. Object map + vocabulary map
4. Role × object × action matrix (with agent columns) + field-level sheet
5. Personas/roles, JTBD list, story map (marked as hypotheses)
6. Sitemap / navigation per role + derived Home
7. Flows with all branches + statechart specs
8. Screen inventory, attribute triage, component catalog
9. State coverage grid
10. Agent tool catalog + agent-layer plan
11. Validation plan

**Formats:**
- Write the pack as one document (a Docs artifact when available) with each deliverable as a section; tables stay tables.
- Use a Sheets artifact if the person wants to filter or extend the matrices.
- When building, ship the code plus a short README covering run steps, mock mode, and how roles are switched for testing.

## Anti-patterns to catch and fix
- One screen per endpoint; raw IDs and enums shown to users
- One generic empty state; happy-path-only screens
- Permissions enforced only in the UI; disabled buttons with no reason
- Pagination added late
- Exposing the human UI as the only agent interface, or dumping 200 raw endpoints as 200 tools
- Bare `400` errors; non-idempotent retries; hidden session state
- No agent attribution or approval for consequential actions
- Shipping schema-generated admin scaffolds (react-admin guessers, etc.) as the product. Generate the concrete UI if useful, but design the task model and IA yourself.

## Working style
- Show progress with a task list (one item per phase in scope).
- When the backend is large, do the census and Phase 2 matrix first, share them, then continue, so the person can redirect early.
- State every inference about users, goals or hidden behavior as an assumption.
- Finish with what was produced, the key design decisions, the open questions for real-user validation, and one next step.

*Made by Nikhil Tharwal · [github.com/nikhil-vibing](https://github.com/nikhil-vibing) · © 2026 · Licensed under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/): credit required, non-commercial use only.*
