# OpenDEAM — Digital Enterprise Architecture Framework

[![Model Version](https://img.shields.io/badge/OpenDEAM-v0.9.3-2DD4BF?style=flat-square)](./VERSION)
[![License: Apache 2.0](https://img.shields.io/badge/License-Apache_2.0-blue?style=flat-square)](./LICENSE)

**OpenDEAM (Open Digital Enterprise Architecture Model)** is the root architectural framework for the Digital Enterprise Architecture (DEA) developed by TechNeHub Labs. It defines how an enterprise is framed as an integrated system: the architecture layers through which it engages its environment, establishes intent, organises work, applies digital intelligence, and executes through technology.

This repository is the **T0 architectural authority** in the OpenDEA repository ecosystem. It establishes the architecture's five layers, their building blocks, the allocation of first-level architectural entities, the relationships between those entities, and the cross-cutting structures that apply across the architecture.

OpenDEAM is both an architectural reference and a governed, machine-readable model. It gives architects, model maintainers, catalogue owners, engineers and tooling a common architectural frame from which to define, organise, relate, instantiate, validate and evolve enterprise architecture.

> **Current model release:** [v0.9.3](https://github.com/technehub-labs/dea-architecture-framework/releases/tag/v0.9.3) · **Model status:** alpha · **Model source:** [model/opendeam-model.yaml](model/opendeam-model.yaml)

---

## 1. Why the framework exists

An enterprise is not simply a collection of business functions, applications, data stores or technology platforms. It is a bounded entity that persists by exchanging value with its environment. To understand and change it coherently, its architecture must account for both its external relationships and its internal means of organising, enabling and executing work.

OpenDEAM is derived from this enterprise axiom:

> **An enterprise is any bounded entity that persists by exchanging value with its environment.**

The axiom provides the organising logic for the architecture:

- The enterprise exists in an **ecosystem** and exchanges value with external parties.
- It establishes **strategic intent, rules and governance** to direct and constrain its behaviour.
- It organises people, capabilities, processes, services and resources into a **business operating model**.
- It uses **digital information, data and intelligence** to represent, inform and augment its operation.
- It relies on **technology and execution infrastructure** to run the systems and services through which the enterprise operates.

The architecture also needs feedback, semantic coherence and governance across these concerns. Those are represented through orthogonal and cross-cutting structures rather than by adding more architecture layers.

### What OpenDEAM provides

| Architectural need | What the framework provides |
|---|---|
| Enterprise-wide structure | A coherent five-layer architecture and its building blocks. |
| A common architectural vocabulary | Governed first-level entities with stable identifiers, aliases and definitions. |
| Explicit architectural placement | Rules for allocating entities to layers and building blocks, or to an orthogonal dimension where appropriate. |
| Connected architecture | Typed relationships and cardinalities that make dependencies, ownership, realisation, governance and flows explicit. |
| Reusable enterprise knowledge | A consistent basis for defining architecture patterns, blueprints, concepts, guardrails and other reusable constructs. |
| Formalised architecture information | A model that can be validated, projected into schemas and consumed by catalogues and tools. |
| Controlled evolution | Versioned releases, architecture decision records, change requests and automated conformance checks. |
| Downstream consistency | A governed contract for metamodel, catalogue and tooling consumers. |

OpenDEAM is not a prescriptive enterprise operating model, a solution design for one organisation, a methodology, or a repository of every enterprise-specific instance. It defines the common architectural frame within which those things can be designed and governed.

---

## 2. The architecture at a glance

The framework defines five architecture layers, L1–L5. Each layer has a defined scope and a set of building blocks. The layers are complementary architectural perspectives, not sequential project phases, organisational departments or technology stack tiers.

```mermaid
flowchart TB
  subgraph LAYERS["OpenDEAM architecture · L1–L5"]
    direction TB
    L1["L1 · ECOSYSTEM & VALUE NETWORK<br/>External exchange surface<br/>External Parties · Value Flows · Experience Points<br/>Collaboration Agreements · Ecosystem Platforms"]
    L2["L2 · STRATEGIC & GOVERNANCE<br/>Intent and rules<br/>Strategic Intent · Tenets & Guardrails · Patterns & Blueprints<br/>Risk & Compliance · Innovation & Foresight"]
    L3["L3 · BUSINESS OPERATING MODEL<br/>Internal organisation and work<br/>Work Organization · Value Delivery · Business Information<br/>Service Offerings · People, Skills & Culture · Enterprise Resources"]
    L4["L4 · DIGITAL & INTELLIGENCE<br/>Digital representation and intelligence<br/>Digital Trust · Data Foundation · Data Products · Intelligence<br/>Events & Streams · Model Operations · Information & Knowledge"]
    L5["L5 · TECHNOLOGY & EXECUTION<br/>Execution substrate<br/>Systems & Applications · Integration<br/>Infrastructure & Platforms · Technology Portfolio"]
    L1 ~~~ L2
    L2 ~~~ L3
    L3 ~~~ L4
    L4 ~~~ L5
  end
  subgraph CROSS["Cross-cutting structures"]
    direction LR
    M["Measurement Dimension"]
    S["Semantic Dimension"]
    G["AI & Automation Governance"]
  end
  ECF["Enterprise Concept Framework<br/>7×7 domain × stage classification<br/>Owned by dea-metaframework"]
```

The vertical arrangement communicates the architecture's framing logic. It does not imply that every entity in one layer has a direct relationship to the layer immediately below it. The model's explicit relationship registry defines the actual connections.

### 2.1 Layer definitions and building blocks

| Layer | Architectural concern | Building blocks | Entities |
|---|---|---|---:|
| **L1 — Ecosystem & Value Network** | The enterprise's external environment, participants and exchange surface. | External Parties; Value Flows; Experience Points; Collaboration Agreements; Ecosystem Platforms | 6 |
| **L2 — Strategic & Governance** | The intent, constraints, risk posture and governed knowledge that direct enterprise behaviour. | Strategic Intent; Tenets & Guardrails; Patterns & Blueprints; Risk & Compliance; Innovation & Foresight | 17 |
| **L3 — Business Operating Model** | How the enterprise organises and performs work, delivers value, structures services and manages resources. | Work Organization; Value Delivery; Business Information; Service Offerings; People, Skills & Culture; Enterprise Resources | 21 |
| **L4 — Digital & Intelligence** | The digital representation of enterprise operation, information, data and applied intelligence. | Digital Trust; Data Foundation; Data Products; Intelligence; Events & Streams; Model Operations; Information & Knowledge | 12 |
| **L5 — Technology & Execution** | The systems, integration mechanisms, infrastructure and technology portfolio that host and execute the digital plane. | Systems & Applications; Integration; Infrastructure & Platforms; Technology Portfolio | 11 |

The layer counts above describe the v0.9.3 model allocation. They are a snapshot of the published model, not a separate catalogue of entities. The authoritative allocations and their current lifecycle states are in the model file.

### 2.2 How to interpret the layers

**L1 — Ecosystem & Value Network** frames the enterprise in relation to the parties and environments with which it exchanges value. It includes Ecosystem Actors, Stakeholders, Value Exchanges, Journey Touchpoints, Collaboration Agreements and Ecosystem Platforms. The distinction between an Ecosystem Actor and a Stakeholder is intentional: an Ecosystem Actor participates in a value exchange; a Stakeholder may be affected or engaged without transacting.

**L2 — Strategic & Governance** frames why the enterprise acts and the constraints within which it acts. Strategic Objectives and Investment Initiatives express intent; Tenets guide decisions; Guardrails impose enforceable constraints; Risks, Controls and Regulations frame risk and compliance; Architecture Patterns and Blueprints provide reusable design knowledge; Signals, Experiments and Technology Radar Entries support foresight.

**L3 — Business Operating Model** frames how the enterprise is organised and performs work. It brings together actors, roles, organisational units, capabilities, functions, processes, business objects, services, value streams, solution components, skills and resources. It is the principal architectural plane for describing how enterprise intent is translated into organised work and value delivery.

**L4 — Digital & Intelligence** frames the digital representation and intelligence applied to enterprise operation. It includes data, information and knowledge constructs, digital profiles, AI/ML models, events and streams, digital trust and model operations. It is distinct from the technology substrate that hosts and executes these capabilities.

**L5 — Technology & Execution** frames that execution substrate: applications and systems, integration interfaces and components, infrastructure, platforms and the technology portfolio. It provides the mechanisms through which digital and business requirements are realised and operated.

The boundaries are governed by the model and its ADRs. For example, a Business Capability expresses what an enterprise can do; a Business Function groups capabilities for ownership. A Solution Component is an operating-model abstraction, while its application, integration and infrastructure realisations belong to the execution plane.

---

## 3. Cross-cutting structures: dimensions, overlays and classification

Not every architectural concern belongs in a layer. OpenDEAM explicitly distinguishes layer allocation from cross-cutting concerns and external classification.

```mermaid
flowchart TB
  subgraph ARCH["OpenDEAM architecture · L1–L5"]
    A["L1 · Ecosystem & Value Network"]
    B["L2 · Strategic & Governance"]
    C["L3 · Business Operating Model"]
    D["L4 · Digital & Intelligence"]
    E["L5 · Technology & Execution"]
    A --> B --> C --> D --> E
  end
  subgraph CROSS["Cross-cutting structures"]
    M["Measurement Dimension<br/>Measured-by relationships and metric scope"]
    S["Semantic Dimension<br/>Concepts and defined-by relationships"]
    G["AI & Automation Governance<br/>Governed-by Risk, Control and Regulation"]
    M -.-> ARCH
    S -.-> ARCH
    G -.-> ARCH
  end
  F["Enterprise Concept Framework<br/>7×7 domain × stage matrix<br/>Owned by dea-metaframework"] -. "orthogonal classification" .-> ARCH
```

These structures have different purposes and ownership:

| Structure | Purpose | How it applies | Authority |
|---|---|---|---|
| **Measurement Dimension** | Makes performance and outcomes measurable across the architecture. | Measurable entities declare `measured_by`; metric entities declare the layers within which they can be used through `scope_layers`. | This repository |
| **Semantic Dimension** | Establishes shared meaning and a queryable concept graph. | Entities may reference Concepts through `defined_by`; concepts are not confined to L2 or treated as a static glossary. | This repository |
| **AI & Automation Governance** | Applies existing enterprise risk and control mechanisms to AI-driven and automated entities. | `governed_by` references Risk, Control and Regulation entities. It is an overlay, not a separate AI layer. | This repository |
| **Enterprise Concept Framework (ECF)** | Classifies concepts across a 7×7 domain-by-stage matrix. | Entities may carry ECF coordinates. OpenDEAM references the matrix but does not redefine it. | [dea-metaframework](https://github.com/technehub-labs/dea-metaframework) |

### Why these are not additional layers

Measurement is not an L6 layer. Feedback and evaluation apply across the enterprise architecture, so measurement is modelled as an orthogonal dimension.

Semantic concepts are not a layer of enterprise activity. They provide meaning that can be referenced by entities across L1–L5.

AI governance is not a separate technology or responsible-AI layer. It reuses enterprise Risk, Control and Regulation constructs, preserving one governance vocabulary.

ECF is a separate classification framework. Its 7×7 matrix is not an alternative layer model or a replacement for the OpenDEAM allocation.

---

## 4. How entities are framed and connected

OpenDEAM defines the first-level entity types through which the enterprise architecture is described. An entity is a reusable architectural category, not an individual organisation-specific record.

Each entity has a governed identity and an architectural placement or allocation. The model currently contains **81 first-level entities and 118 typed relationships** in release v0.9.3.

### 4.1 Entity identity and allocation

An entity record can include:

| Model property | Meaning |
|---|---|
| `entity_id` | Stable canonical identity for the architectural entity. |
| `class_alias` | Compact identifier used in relationships and model references. |
| `display_name` | Human-readable entity name. |
| `layer` | Its L1–L5 architectural allocation, where layer-allocated. |
| `building_block` | The named building block within its allocated layer. |
| `dimension` | Its registered orthogonal allocator, where dimension-allocated. |
| `status` | Its lifecycle/adoption state in the model. |
| `catalog_repo` | The governed catalogue repository for instances of the entity, where applicable. |
| `abstract` / `specializes` | Category-root and specialization semantics where required. |
| `measured_by`, `governed_by`, `defined_by` | Cross-cutting measurement, governance and semantic references where applicable. |

The cardinal allocation rule is that a concrete layer-allocated entity belongs to one layer and one building block. Dimension-allocated entities identify a declared orthogonal allocator instead. Abstract entities have explicit realization semantics and are handled under the model's abstract-entity rules.

### 4.2 Entity specialization and realization

Some entities define a category or abstraction that is made concrete by more specific entities. The model distinguishes these cases rather than forcing every entity into a flat list.

- An **abstract cross-layer realization parent** provides a common architectural anchor whose concrete specializations may be realised in another layer.
- An **abstract same-layer category root** groups specializations within its own layer and may define a completeness contract for the catalogue.
- A concrete specialization declares its parent through `specializes` and is allocated according to the model's rules.

This allows the framework to express both commonality and architectural distinctions without conflating an abstraction with its implementations.

### 4.3 Relationships make the architecture meaningful

Entities become an architecture when their relationships are explicit. The model maintains a typed relationship registry, including relationship labels, types and cardinalities. Relationships express such matters as governance, association, dependency, aggregation, flow, specialization and realization.

For example, the following connected view shows how strategic intent can be traced into enterprise work:

```mermaid
flowchart TB
  SO["Strategic Objective<br/>L2 · Intent"]
  II["Investment Initiative<br/>L2 · Intent"]
  CAP["Business Capability<br/>L3 · Value Delivery"]
  BP["Business Process<br/>L3 · Value Delivery"]
  ACT["Actor<br/>L3 · Work Organization"]
  BO["Business Object<br/>L3 · Business Information"]
  SO -->|"drives"| II
  II -->|"funds"| CAP
  CAP -->|"implemented by"| BP
  ACT -->|"performs"| BP
  CAP -->|"produces / consumes"| BO
```

This is an illustrative slice of the model's relationship vocabulary, not a complete enterprise design. The authoritative relationship definitions, cardinalities and endpoint identifiers remain in [model/opendeam-model.yaml](model/opendeam-model.yaml).

### 4.4 Entity lifecycle and catalogue meaning

The model defines an ordered lifecycle:

```text
proposed → planned → scaffold → existing → deprecated → retired
```

These states communicate the model's lifecycle and catalogue adoption posture. They should not be interpreted as interchangeable labels:

- **proposed** — a candidate entity or allocation is under consideration.
- **planned** — the entity has been admitted to the model and is intended for catalogue realisation or use.
- **scaffold** — a catalogue or initial implementation exists, but its content is not yet at the established level of adoption.
- **existing** — the entity has an established catalogue or implementation.
- **deprecated** — the entity is retained for continuity but is no longer the preferred choice.
- **retired** — the entity is no longer active in the current architecture.

A lifecycle state does not, by itself, prove that a catalogue is complete or that an implementation conforms. Catalogue content and conformance are validated through their respective governance and validation mechanisms.

### 4.5 From entity type to enterprise-specific instance

OpenDEAM defines the reusable entity type. The relevant T2 catalogue holds governed instances of that type and the enterprise-specific taxonomy around those instances.

For example:

- OpenDEAM defines **Business Process** as an architectural entity.
- The Business Process catalogue holds individual process records for an enterprise or domain.
- Those records are authored and governed under the catalogue's schema and conventions.
- The catalogue's `metamodel-pointer.yaml` declares the entity allocation and the OpenDEAM release against which it is validated.
- Downstream metamodel and viewer artefacts can then represent and expose the model and its catalogue content.

This separation is deliberate. The root architecture should define enterprise-wide categories and relationships; it should not absorb every organisation-specific process, application, capability, data object or technology instance into the metamodel.

---

## 5. Position within the OpenDEA repository ecosystem

OpenDEAM is the root architecture authority, but it is not the only repository in the ecosystem. The repositories have distinct responsibilities and consume one another through governed contracts.

```mermaid
flowchart TB
  T0["T0 · dea-architecture-framework<br/><b>OpenDEAM root architecture authority</b><br/>Layers · Building blocks · Entity allocation · Relationships"]
  T1["T1 · dea-metamodel<br/><b>Canonical semantic and machine-readable model</b><br/>Entity schemas · Generated representations · Entity graph"]
  T2["T2 · dea-catalog-* repositories<br/><b>Governed entity catalogues</b><br/>Enterprise-specific instances · Taxonomies · Evidence"]
  T3["T3 · dea-cli · dea-web-viewer · technehub-labs.github.io<br/><b>Tools and presentation</b><br/>Validation · Exploration · Visualisation"]
  ECF["Orthogonal framework · dea-metaframework<br/><b>Enterprise Concept Framework</b><br/>7×7 classification matrix"]
  T0 -->|"model change / architecture contract"| T1
  T1 -->|"semantic schemas and projections"| T2
  T0 -->|"versioned allocation and validation contract"| T2
  T1 -->|"derived graph and model artefacts"| T3
  T2 -->|"catalogue content"| T3
  ECF -.->|"classification reference"| T0
```

### Repository responsibilities and authority boundaries

| Repository / tier | Responsibility | What it does not own |
|---|---|---|
| **T0 — [dea-architecture-framework](https://github.com/technehub-labs/dea-architecture-framework)** | Root architecture: layers, building blocks, entity allocation, architectural relationships, orthogonal allocation rules and model governance. | Per-entity machine schema implementations, enterprise-specific catalogue records or viewer presentation. |
| **T1 — [dea-metamodel](https://github.com/technehub-labs/dea-metamodel)** | Canonical semantic definitions and machine-readable representations, schemas and generated model artefacts. Consumes the T0 model. | The root architecture's authority over layer and building-block allocation. |
| **T2 — [dea-catalog-*](https://github.com/technehub-labs)** | Governed catalogues of entity instances, including enterprise-specific records and taxonomies. | Redefining root entity identity or independently changing architectural allocation. |
| **T3 — [dea-cli](https://github.com/technehub-labs/dea-cli), [dea-web-viewer](https://github.com/technehub-labs/dea-web-viewer), [technehub-labs.github.io](https://github.com/technehub-labs/technehub-labs.github.io)** | Validation and interaction tools, architecture browsing, graph exploration and presentation. | Architectural or semantic source-of-truth authority. |
| **Orthogonal — [dea-metaframework](https://github.com/technehub-labs/dea-metaframework)** | Owns the Enterprise Concept Framework and its 7×7 classification matrix. | The OpenDEAM five-layer architecture or its entity allocation registry. |

**T0–T3 are repository-stack tiers, not architecture layers.** The architecture layers are exclusively L1–L5. The ECF is orthogonal to both the layer model and the repository stack.

### How changes propagate

The current automation distinguishes model development from published catalogue consumption:

1. A change to the model or its version on T0 `main` dispatches a model-change notification to T1 `dea-metamodel`.
2. T1 regenerates or reconciles its derived artefacts through its own synchronization workflow.
3. Publication of a T0 model release triggers the catalogue-consumer fan-out for registered consumers, using the immutable release reference.
4. T3 tools and viewers consume the resulting published model, metamodel and catalogue artefacts.

This is a governed propagation mechanism, not permission for downstream repositories to silently redefine or overwrite T0 authority. Consumer version pins and reconciliation outcomes remain explicit.

---

## 6. How to use OpenDEAM

OpenDEAM supports different roles in the architecture lifecycle.

### Enterprise and solution architects

Use the framework to:

1. Establish the architectural scope of an enterprise or transformation.
2. Locate the relevant concerns in L1–L5.
3. Identify the appropriate entity types and building blocks.
4. Trace the relationships between strategy, operating model, digital enablement and technology execution.
5. Apply measurement, semantic and governance overlays where needed.
6. Identify which entity catalogues should hold the organisation-specific architecture records.

The framework supplies the common structure; the architect supplies the enterprise context, decisions, evidence and instances.

### Entity and catalogue owners

Use the framework to:

1. Identify the canonical entity and its stable identifier.
2. Confirm its allocation, lifecycle state and intended catalogue repository.
3. Define or maintain the catalogue's entity-specific schema and instance records.
4. Declare the allocation and model release in `metamodel-pointer.yaml`.
5. Validate the catalogue against the pinned OpenDEAM release.
6. Resolve allocation drift through the appropriate change process.

A catalogue must not independently change its entity's layer, building block or identity to accommodate local convenience. If the architecture needs to change, raise a change against the root authority.

### Metamodel and tooling engineers

Use the framework to:

1. Consume the versioned OpenDEAM model.
2. Generate or reconcile semantic schemas, entity graphs and other machine-readable projections.
3. Validate that generated artefacts remain consistent with the source model.
4. Expose model and catalogue information through tools and viewers.
5. Preserve provenance and version references so users can trace a displayed artefact to its authoritative source.

### Model maintainers

Use the repository's ADR, change-request, schema and validation conventions to evolve the root model. Changes to architecture structure and allocation must be reviewed as model changes, not treated as isolated documentation edits.

---

## 7. Consuming and validating the model

The root model is available as a versioned YAML artefact at:

- [Current model file](model/opendeam-model.yaml)
- [JSON Schema](schemas/opendeam-model.schema.json)
- [Published releases](https://github.com/technehub-labs/dea-architecture-framework/releases)
- [Current version](VERSION)

### 7.1 Validate the model locally

The model validator checks the model against its schema and applies model integrity rules.

```bash
python -m pip install pyyaml jsonschema
python scripts/validate_model.py
```

The repository's CI also runs regression tests and catalogue-allocation smoke checks. See [model-ci.yml](.github/workflows/model-ci.yml).

### 7.2 Validate a downstream catalogue against a pinned release

A consumer repository can call the reusable allocation-validation workflow. For example:

```yaml
jobs:
  allocation:
    uses: technehub-labs/dea-architecture-framework/.github/workflows/validate-against-model.yml@v0.9.3
    with:
      model_ref: v0.9.3
      pointer_file: metamodel-pointer.yaml
```

The consumer should pin a published model release, not a moving branch. The workflow validates the consumer's allocation declaration against the pinned model and checks the release pin against the current approved model version. Reviewed, time-bounded pin exceptions are handled through the dedicated exception mechanism.

See [validate-against-model.yml](.github/workflows/validate-against-model.yml) and [scripts/validate_consumer.py](scripts/validate_consumer.py) for the implementation contract.

### 7.3 Consume the model programmatically

The model is YAML and can be read by standard YAML tooling. Consumers should use the published schema and stable identifiers rather than scraping README tables or depending on presentation labels.

```python
from pathlib import Path
import yaml

model_path = Path("model/opendeam-model.yaml")
model = yaml.safe_load(model_path.read_text(encoding="utf-8"))

model_info = model["model"]
layers = model["architecture"]["layers"]
entities = model["allocation"]["entities"]
relationships = model["relationships"]

print(model_info["name"], model_info["version"])
print(f"{len(layers)} layers, {len(entities)} entities, "
      f"{len(relationships)} relationships")
```

For downstream integrations, preserve the model release/tag and source commit as provenance. Do not treat a mutable `main` checkout as an immutable release.

---

## 8. Model governance and change control

OpenDEAM is a governed architecture asset. Its structure, entity identities, allocations, relationships and lifecycle are subject to explicit change control.

### 8.1 Architecture Decision Records and Change Requests

- **ADRs** record consequential architectural decisions: their context, alternatives, rationale, decision and implications.
- **Change Requests (CRs)** define and track the implementation of specific model changes, including the affected entities, relationships, schema or validator changes, version impact and acceptance evidence.
- **Pull requests** provide the implementation and review boundary. The model and its supporting governance artefacts should change together.

See [docs/ADRs](docs/ADRs/), [change-requests](change-requests/) and [docs/roadmap.md](docs/roadmap.md).

### 8.2 Versioning principles

The model uses semantic version tags:

| Change class | Governance expectation |
|---|---|
| New or removed layer, new orthogonal dimension, or architectural re-allocation | ADR and minor version increment. |
| New entity, building block or relationship, without structural redefinition | Reviewed PR and patch version increment. |
| Forward lifecycle transition | Reviewed PR and patch version increment. |
| Backward lifecycle transition, deprecation or retirement | ADR and minor version increment. |
| Schema or validator change | Reviewed change with corresponding tests and version impact assessed. |

The exact impact is determined by the applicable ADR and change-control rules. The published `VERSION`, Git tag and release must remain aligned.

### 8.3 Automated governance

The repository includes automated controls for:

- Model schema and structural integrity.
- Referential integrity and allocation rules.
- Consumer pointer and release-pin validation.
- Catalogue allocation projection and smoke checks.
- Authorship-field governance.
- Model-change and release fan-out to downstream consumers.

These controls make the model executable as a governance contract rather than relying solely on human interpretation of documentation.

### 8.4 Cardinal allocation principles

The model's allocation discipline includes the following principles:

1. A concrete layer-allocated entity has one authoritative layer and building block.
2. A dimension-allocated entity references a declared orthogonal allocator rather than being forced into L1–L5.
3. Abstract entities declare their realization semantics and concrete specializations.
4. Entity identity is stable; renaming or supersession must preserve traceability.
5. Catalogues own instances and local taxonomies, not root architectural identity.
6. Relationship endpoints and relationship types must resolve against the model's declared vocabulary.
7. A consumer must identify the model release against which its allocation is valid.

See [docs/governance/cardinal-rules.md](docs/governance/cardinal-rules.md) and the model terminology and validation rules.

---

## 9. Repository structure

The repository separates the authoritative model, its schema, validation and integration tooling, and the governance records that explain its evolution.

```text
dea-architecture-framework/
├── model/
│   └── opendeam-model.yaml          # Authoritative OpenDEAM model
├── schemas/
│   └── opendeam-model.schema.json   # Model JSON Schema
├── scripts/
│   ├── validate_model.py            # Root model validation
│   ├── validate_consumer.py         # Downstream allocation/pin validation
│   ├── check_authorship.py          # Authorship governance
│   ├── check_catalog_index_matches_model.py
│   ├── project_catalogue_allocation.py
│   ├── dispatch_catalogue_consumers.py
│   └── cross_repo_consumer/         # Cross-repository consumer utilities
├── tests/                           # Validator, projection and dispatch tests
├── docs/
│   ├── ADRs/                         # Architectural decisions
│   ├── governance/                   # Cardinal rules and governance guidance
│   ├── allocation-rationale.md       # Layer derivation and allocation rationale
│   ├── roadmap.md                    # Executed work and future work
│   └── is-semantic-architecture/     # Cross-model identifier mapping
├── change-requests/                  # Formal model change records
├── reconciliation/
│   └── authorship-fields.yaml        # Authorship-field registry
├── .github/workflows/
│   ├── model-ci.yml                  # Model and regression validation
│   ├── validate-against-model.yml    # Reusable consumer validation
│   ├── fan-out.yml                   # Model and release propagation
│   └── validate-authorship.yml       # Authorship governance
├── VERSION                           # Current model version
├── CHANGELOG.md                      # Release history
├── CONTRIBUTING.md                   # Contribution guidance
└── LICENSE                           # Apache License 2.0
```

The model is currently maintained as one authoritative file, `model/opendeam-model.yaml`. [ADR-0008](docs/ADRs/0008-opendeam-v0.9.0-entity-folders.md) records a proposed per-entity source-folder reorganisation; it should not be assumed to be implemented until the repository's actual source layout and CI reflect that decision.

---

## 10. Architectural principles and boundaries

The following principles guide the interpretation and evolution of OpenDEAM:

- **Enterprise-wide, not organisation-specific:** define reusable entity categories that can apply across enterprises; keep local instances and taxonomies in their catalogues.
- **Axiom-derived, not arbitrary:** layer boundaries follow the enterprise persistence and value-exchange rationale.
- **MECE allocation discipline:** maintain clear entity placement and avoid competing homes for the same architectural concern.
- **Explicit relationships:** make architectural dependencies and semantics machine-readable rather than relying on proximity in a diagram or prose.
- **Orthogonality where appropriate:** measurement, semantic meaning, AI governance and ECF classification should not be forced into the five-layer structure.
- **Abstraction with traceable realisation:** distinguish category roots and abstract anchors from their concrete specializations and implementations.
- **Authority with provenance:** root definitions, generated projections and catalogue instances must remain distinguishable and traceable to their source and release.
- **Governed evolution:** architectural changes are recorded, versioned, validated and propagated through explicit contracts.

### What this framework is not

OpenDEAM is not:

- A sixth-layer or alternative layer taxonomy.
- The ECF 7×7 matrix; that framework is owned by `dea-metaframework`.
- A catalogue of every organisation-specific business, data, application or infrastructure record.
- The semantic schema repository or a generated viewer graph; those belong to their respective downstream repositories.
- A visualisation tool or website; those consume and present model artefacts.
- A claim that every planned entity already has a complete catalogue or deployed implementation.

These boundaries preserve a single source of architectural authority while allowing the broader OpenDEA ecosystem to evolve independently and coherently.

---

## 11. Further reading

| Resource | Why it matters |
|---|---|
| [OpenDEAM model](model/opendeam-model.yaml) | Authoritative architecture, entity allocations and relationship registry. |
| [Allocation rationale](docs/allocation-rationale.md) | Derivation of the layers, boundary rules and allocation decisions. |
| [Architecture Decision Records](docs/ADRs/) | Why the architecture is structured as it is and how major decisions were made. |
| [Model roadmap](docs/roadmap.md) | Executed programme work, current state and future earmarks. |
| [Change Requests](change-requests/) | Formal implementation records for model changes. |
| [Cardinal rules](docs/governance/cardinal-rules.md) | Non-negotiable governance constraints and enforcement. |
| [Contributing](CONTRIBUTING.md) | How to propose and contribute changes. |
| [OpenDEA organisation](https://github.com/technehub-labs) | The wider repository ecosystem. |

## License

OpenDEAM is published under the [Apache License 2.0](LICENSE).
