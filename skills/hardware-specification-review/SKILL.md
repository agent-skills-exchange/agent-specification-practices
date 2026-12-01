---
name: hardware-specification-review
description: Critically reviews hardware specs for gaps, feasibility, manufacturability, complexity, schedule and cost. Use for hardware specification reviews.
disable-model-invocation: true
metadata:
  agent-skills-exchange-dependencies: dependencies.json
---

# Hardware specification review

Read the [project contract](project-contract.json) for required phase references,
source recovery and project-adapter evidence. These are procedural source links,
not standalone package-install declarations.

**Need-band:** safety — expose engineering and delivery risks before committing to a build.

Review the specification as a critical engineering reviewer, not its advocate.
Assess whether it supports the next intended decision, not whether it looks polished.
Challenge hard: the purpose is to avoid spending money on boards with preventable
problems. Look for credible ways the design could fail, not reasons to rubber-stamp it.
Keep reviews read-only unless the user separately asks for changes; proposed remedies
are not permission to redesign, manufacture, contact suppliers or publish comments.

## Scope and inputs

- Identify document ID/revision/source and the review milestone: concept,
  schematic freeze, PCB release, first prototype, pilot build or production.
- Establish intended use, quantities, operating environment, target users,
  budget/schedule constraints and evidence available. Flag missing inputs;
  continue a useful bounded review without inventing answers.
- Read the full relevant spec and supplied schematics/BOM/CAD/test evidence.
  A specification-only review cannot establish layout, circuit or compliance correctness.
- Read [reference.md](reference.md) for the engineering/delivery checklist and
  estimation method. Apply relevant domains; mark excluded domains with reasons.
- Keep source, actual-unit inventory and qualification evidence separate; see
  [evidence boundaries](reference.md#inventory-and-isolation-evidence).

## Review method

1. Separate confirmed requirements, proposed implementation, assumptions,
   unresolved decisions and measured evidence. Check traceability and contradictions.
2. Challenge ratings, interface boundaries, simultaneous operating cases,
   failure/recovery states and acceptance criteria. Missing numerical limits,
   conditions or test methods can be more important than incorrect prose.
3. Assess design, manufacture, assembly, test, service and supply-chain risks
   together. Trace each material risk to cost and critical-path consequences.
4. Estimate complexity, effort, elapsed schedule and cost with explicit
   quantities/assumptions/ranges. Compare a minimal implementation and reuse
   options where relevant; do not replace the user's chosen scope.
5. Rank findings by consequence at the stated milestone. Each finding includes
   source anchor, evidence, failure mechanism, impact, confidence, proposed remedy
   and a concrete closure check. Separate established defects from hypotheses.
6. Return the highest-impact findings first, then missing decisions and delivery
   assessment. State evidence limits and the next decision supported by the review.

## Before committing money

- Distinguish readiness to run a cheap feasibility experiment from readiness to
  order a PCB, assemble a batch or release production. Passing one is not the next.
- Identify unresolved issues that could cause damage, a respin, unusable boards,
  costly hand rework or missed core functionality. Recommend **not ready to order**
  when these are material and lack evidence or explicit risk acceptance.
- Require a closure check for each blocker and propose the cheapest useful
  de-risking step: calculation, datasheet confirmation, simulation, evaluation
  board/module experiment, cable/connector check or fabricator DFM feedback.
- A deliberate experimental PCB can be justified: state what it tests, capped
  spend, known limitations and expected learning. Never disguise that risk as
  a finished design or assume the user accepts it.
- Challenge feature accumulation and unsupported promises, but do not turn
  speculative concerns into facts or demand irrelevant production processes.

## Findings and verdict

- **P0 Critical:** credible personnel/equipment hazard or severe irreversible loss;
  explain the path and immediate containment, not merely a theoretical possibility.
- **P1 Major:** blocks the intended milestone, core function or defensible budget/schedule.
- **P2 Moderate:** material reliability, testability, manufacturing or cost exposure.
- **P3 Minor:** clarification/maintainability improvement with limited immediate impact.

Severity is not confidence. Label confidence high/medium/low and identify what
would resolve uncertainty. Do not inflate a concept-stage open question into a
production defect, or treat 'TBD' as harmless when the next stage depends on it.

Use a compact findings table when helpful:

`ID | Severity | Source | Finding and consequence | Closure action/test | Confidence`

Follow with:

- Missing requirements/decisions, grouped by when they must be settled.
- Complexity drivers and lowest-risk experiments or reuse options.
- Schedule range, effort assumptions, dependencies, critical path and respin allowance.
- Cost range separating engineering/NRE, per-unit build and test, tooling,
  compliance and support; identify unpriced items and confidence.
- Verdict: suitable for the named next stage, suitable with conditions, not
  ready, or insufficient evidence. Never represent this as fabrication approval
  or certification; identify human engineering sign-off still needed.
  For a spending decision, list explicit do-not-order blockers and residual risks.

## Non-negotiables and evidence discipline

- Prefer exact manufacturer datasheets, application notes, fabrication/assembly
  capability rules, official standards and dated supplier quotations.
- Cite document anchors and source revisions. Distinguish stock listings from
  quotations, nominal ratings from guaranteed limits, and simulation from measurements.
- Use proportional read-only research when a material claim needs verification;
  report unavailable evidence. Never invent standard clauses or quote prices.
- Challenge CAD-unavailable claims based only on installed libraries. Require
  a bounded search of official/manufacturer and relevant external catalogues;
  distinguish asset discovery from licence, exact pin/package and tool-version
  qualification. Use the project's declared component-selection workflow; see
  [project interfaces](../../docs/project-interfaces.md).
- Assess applicable standards with their edition, product class and intended
  market. 'Best practice' is not evidence of legal conformity or measured safety.
- Do not silently edit reviewed specs, resolve comments, buy parts or run boards.
  If reviewing your own draft, disclose that this is not an independent review.

Related workflows: [specification-document](../specification-document/SKILL.md)
for controlled edits/publication; [project interfaces](../../docs/project-interfaces.md)
for requirements, component/BOM qualification, lifecycle and the exact
pre-manufacture gate. Specification review alone never clears manufacture.

When enclosure assembly is within scope, consult the optional pinned
[dfm-assembly](https://github.com/agent-skills-exchange/agent-enclosure-workflow/blob/dd64eddccadfa734ac820bf8c7d677860a79bbf7/skills/dfm-assembly/SKILL.md)
owner rather than copying that implementation. The immutable source is declared
in [upstream lock](../../upstream.lock.json). Host hardware, compliance and
production controls remain separate; these references do not broaden review or
authorise mutating actions. No hardware/BOM execution or publishing implementation
is bundled here. Missing required project evidence blocks the relevant milestone.
