# The Ontology Extract

How to turn the intake into a real, machine-readable operational ontology. Read at Phase 4.

This is the part no consultancy ships. The report does not merely recommend building an ontology — it hands over the first version, portable to a Postgres schema, a semantic layer, or a Foundry-style platform.

## Contents
- What an ontology is here, and what it is not
- The prerequisite: entity resolution
- Step 1 — competency questions
- Step 2 — object types
- Step 3 — link types
- Step 4 — action types
- Step 5 — the security model
- The artifact
- Sizing: how much ontology this business needs
- Failure modes and their week-six indicators

---

## What an ontology is here, and what it is not

"Ontology" collapses several distinct things. State plainly which one this business needs, because the cost differs by two orders of magnitude.

| Layer | What it is | Cost shape |
|---|---|---|
| **Formal ontology** | OWL/RDF/SHACL, upper ontologies. A logical model with inference. | Low licence, scarce skills |
| **Knowledge graph** | Instance data conforming to that model | Storage plus entity-resolution labour |
| **Semantic / metric layer** | Governed metric definitions for BI and agents. **Read path only.** | Modest, subscription |
| **Operational ontology** | Object types + properties + link types, *plus* governed action types that write back, *plus* row/object-level security | Substantial |
| **Agent context layer** | Retrieval, entity resolution, tool exposure | Token-dominated |

**This extract targets the operational ontology**, because the kinetic half — governed actions that write back — is what distinguishes it from a reporting project. A model that can only be read cannot change a decision; it can only describe one.

An interchange format now exists for the metric layer: Apache Ossie (formerly Open Semantic Interchange), a YAML/JSON specification for datasets, fields, relationships and metrics, published under Apache 2.0 in January 2026 and donated to the Apache Software Foundation in June 2026. It buys portability of *definitions* between tools. It has no concept of an action type, so it reduces lock-in on the layer that was never the expensive part. Worth adopting for the metric definitions; not a substitute for anything below.

---

## The prerequisite: entity resolution

**Do not model before identities are resolved.** This is the most consistently corroborated finding in the field, and it is corroborated by communities with no reason to agree with each other: entity resolution is the hard part, and it is a matching and modelling problem rather than a graph-database problem.

For the primary entity — usually customer, sometimes product, patient, asset or order — establish and publish:

- Which systems hold a version of it
- Whether a shared key exists, or whether matching must be probabilistic
- **The measured match rate across the two most important systems**
- The size of the manual review queue this implies, and who works it

If nobody can state the match rate, that is the first finding of the ontology section and the first task in the register. An ontology on unresolved entities is a façade over ambiguity: it will render the ambiguity beautifully and eventually mutate the wrong record, which is worse than having no governed actions at all, because now the error is authoritative and audited.

Deterministic matching where a shared key exists; probabilistic matching (blocking rules plus similarity scoring) where it does not. Assign a stable global ID and carry it everywhere afterwards.

---

## Step 1 — Competency questions

Before modelling anything, write **15–25 questions the model must be able to answer**, in the business's own language, drawn from the decision inventory.

```
CQ-01  Which open orders for this customer are at risk of missing their promise date?
CQ-02  What is this customer's live credit exposure across all entities we bill?
CQ-03  Which SKUs have been below target margin for three consecutive months?
CQ-04  Who approved the last price exception for this account, and on what evidence?
```

Competency questions do three jobs: they bound the scope so the model does not sprawl into an enterprise-wide master model; they become the acceptance test; and they are written in language the business can check, which means the client can verify the model without understanding modelling.

The scoping rule: **if no competency question needs an object, that object does not go in version one.**

---

## Step 2 — Object types

Harvest candidates from the nouns in the decision inventory's *Inputs* column and from the systems of record. Then cut hard.

For each object type record:

- **Name** — the business's word, not the database's. If sales say "account" and finance say "customer," pick one and note the other as an alias. Choosing is part of the value.
- **Identity** — what makes two records the same thing, and which system is authoritative
- **Properties** — with type, source system, and refresh cadence
- **Lifecycle** — the states it moves through, and what triggers each transition
- **Volume** — order of magnitude, because it determines architecture

Five to nine object types in version one. More means the scope is not yet a domain. A typical first cut for an operating business: Customer, Order, Order Line, Product, Shipment, Invoice, Payment, Exception — trimmed to whichever the competency questions actually require.

Common mistakes: modelling the database rather than the business (a join table is not an object type unless the business names it); creating an object for something with no lifecycle and no actions, which is a property; and modelling aspirational objects that no system currently produces.

---

## Step 3 — Link types

Name the relationships, with cardinality and direction, in business language.

```
Order          --placed_by-->        Customer         (many-to-one)
Order          --contains-->         Order Line       (one-to-many)
Order Line     --fulfilled_by-->     Shipment         (many-to-many)
Exception      --raised_against-->   Order            (many-to-one)
Exception      --resolved_by-->      Employee         (many-to-one)
```

The test: every competency question must be answerable by traversing declared links. If a question requires a hop that does not exist, either the link is missing or the question is out of scope — decide which, explicitly.

Watch for the links that exist only in a person's head — "the rep knows which orders belong to which project." Those are the highest-value links to declare, because they are the ones that leave when the person does.

---

## Step 4 — Action types

The kinetic layer, and the reason this is an operational ontology rather than a data model. Each governed action is derived from a row in the decision inventory.

For each action record:

| Field | Meaning |
|---|---|
| **Name** | Imperative, in business language: `Approve Credit Exception` |
| **Object(s)** | What it reads and what it mutates |
| **Parameters** | With types and validation rules |
| **Preconditions** | What must be true for it to be legal |
| **Permitted actors** | Roles, not people |
| **Approval** | None / single approver / dual — and always human for anything financial or structural |
| **Side effects** | What is written back, to which system, and what is logged |
| **Reversibility** | Can it be undone, by whom, within what window |

Three design rules that determine whether this survives contact with production:

- **Write back to the system of record, not to a parallel store.** If the change does not land where the business already looks, you have built a second source of truth and made things worse.
- **Constrain the action space deterministically.** Validation and permission checks happen in code before dispatch, never by asking a model to behave. Arguments outside the declared schema are dropped, not judged.
- **Every action produces an immutable log entry** — who, what, when, on which object, under which policy, with what evidence. This log is the audit trail, the training set, and the demand signal: actions attempted and refused tell you which capability to build next.

Two to four action types in version one. One of them must be proven end-to-end into a real system of record before any further modelling.

---

## Step 5 — The security model

Usually the moment the client discovers their permission model was implicit in who had which spreadsheet.

Declare: which roles exist; which object types and which *rows* each role may see (customer-owned records, region-scoped, cost-visible or not); which actions each role may invoke; and who approves what. Field-level restrictions where cost or personal data is involved.

Keep this in the ontology rather than in an application. Permissions defined per-application diverge; permissions defined on the object hold everywhere.

---

## The artifact

Emit a real file alongside the report — `ontology-v1.yaml` in the outputs directory — not a description of one in prose.

```yaml
ontology:
  business: <name>
  version: 0.1
  domain: <the one domain in scope>
  primary_entity: customer
  entity_resolution:
    systems: [erp, crm, helpdesk]
    shared_key: false
    method: probabilistic
    measured_match_rate: 0.83        # or: unknown — see task ER-01
    review_queue_owner: <role>

  competency_questions:
    - id: CQ-01
      question: Which open orders for this customer are at risk of missing their promise date?
      requires_objects: [customer, order, order_line, shipment]

  object_types:
    - name: customer
      aliases: [account]
      system_of_record: erp
      identity: global_customer_id
      volume: ~12000
      properties:
        - {name: legal_name,      type: string,  source: erp}
        - {name: credit_limit,    type: money,   source: erp}
        - {name: exposure_live,   type: money,   source: derived, refresh: hourly}
      lifecycle: [prospect, active, on_hold, churned]

  link_types:
    - {from: order, to: customer, name: placed_by, cardinality: many_to_one}

  action_types:
    - name: approve_credit_exception
      reads:   [customer, order]
      mutates: [order]
      parameters:
        - {name: override_limit, type: money, validation: "<= 2x credit_limit"}
        - {name: justification,  type: string, required: true}
      preconditions: ["order.status == 'held'", "customer.status != 'churned'"]
      permitted_actors: [sales_manager]
      approval: single_human
      writes_back_to: erp
      logs: [actor, timestamp, before_state, after_state, justification]
      reversible: true
      reversal_window: 24h

  security:
    roles:
      - name: sales_manager
        sees: {customer: own_region, order: own_region}
        invokes: [approve_credit_exception]

  build_sequence:
    - {phase: 1, work: "clean pipelines from erp + crm"}
    - {phase: 2, work: "entity resolution, publish match rate"}
    - {phase: 3, work: "object + link types persisted with constraints and audit history"}
    - {phase: 4, work: "metric layer over the object model"}
    - {phase: 5, work: "assisted actions, human approval on every write"}
```

---

## Sizing: how much ontology this business needs

Match the recommendation to the business, and be willing to recommend almost nothing.

| Shape | What they need | What to say |
|---|---|---|
| Under ~5 systems, small team | A clean relational schema with real foreign keys, an audit table, and a simple internal tool | "Your ontology is eight tables. Build those. Do not buy a platform." |
| Multiple systems, no shared keys, spreadsheet-mediated | Entity resolution first, then the object model, then a metric layer | The full extract, sequenced, one domain |
| Many systems, real volume, regulated or asset-heavy | The full operational ontology, with governed actions and dynamic security | The full extract, plus a platform evaluation with kill criteria |

Recommending "eight tables" when eight tables is the answer is what makes the rest of the report credible.

---

## Failure modes and their week-six indicators

Give the client the leading indicators so they can cancel cheaply. Each is checkable six weeks in, before serious money is committed.

| Failure mode | Week-six indicator |
|---|---|
| Enterprise-wide master model instead of one domain | No single workflow has a before-and-after metric with a real baseline number in it |
| Handover collapse when the builder leaves | No internal person has independently changed the model and had it reach production |
| Modelling on unresolved entities | Nobody can state the match rate for the primary entity, with a method |
| A read-only layer sold as operational | No action type exists that writes to a system of record |
| Ungoverned automated writes | No deny-by-default permission policy and no named human approver for any mutating action |
| Ontology decay | No named owner with allocated time, and no change process for the model itself |
