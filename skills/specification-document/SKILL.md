---
name: specification-document
description: Maintain controlled engineering specifications with canonical source, revision history, stable collaborator mirrors and verified review closure.
disable-model-invocation: true
metadata:
  agent-skills-exchange-dependencies: dependencies.json
---

# Controlled specification documents

Read the [project contract](project-contract.json) for required phase references,
source recovery and project-adapter evidence. These are procedural source links,
not standalone package-install declarations.

Use a versioned editable source as canonical and a collaborator document as its
registered mirror. Keep one permanent mirror ID per Document ID unless the owner
explicitly approves replacement. No publication, sharing, comment mutation or
manufacture authority follows from loading this skill.

## Establish the document contract

- Record Document ID, title, revision, status, date, author, reviewers,
  classification, canonical path/revision, owning account, permanent mirror ID
  and access roles in a project-controlled register. Never infer ownership from
  a similar file name, account prefix or another project's settings.
- Engineering specifications place the control block and revision history
  near the front, before the technical body. Preserve prior history rows and add
  Rev/Date/Author/Summary. Discussion documents can lead with a plain overview
  and compact ID/revision/status, with full control detail in a labelled section.
- Separate Draft/For review/Approved document status from provisional/design-ready
  engineering readiness. An approved document does not qualify components,
  clear PCB release, certify conformity or authorise manufacture/publication.
- The [reference](reference.md) includes the controlled review procedure and a
  [synthetic template](templates/specification.md). Project-specific requirements,
  component-selection and pre-manufacture gates use the
  [declared interfaces](../../docs/project-interfaces.md), not copied skill bodies.

## Author and revise

1. Write for the actual reader. State purpose, use cases, constraints, numerical
   contracts, assumptions, decisions, open questions and acceptance evidence.
   Keep derivations in controlled appendices with clear body pointers.
2. Keep diagrams and licensed assets with their editable sources. Where branding
   is required, use the project's approved renderer/assets; every new document
   needs correct document/product labels, not another document's stale banner.
   No branded asset or renderer is bundled here.
3. Use one metadata record for revision/date/status. Update all visible labels:
   cover image, control block, history, headers/footers and mirror title. Text
   extraction cannot verify text baked into an image.
4. Preserve current native edits, comments, permissions and recovery exports
   before mutation. Reconcile them into the canonical source; do not overwrite
   collaborator work or create another live mirror to escape an unsupported tool.
5. Render with the qualified project tool, perform text and visual review, then
   publish under live exact-resource scope. First creation registers the returned
   permanent ID; later revisions use a supported, qualified same-ID update with
   revision/ETag preconditions where available. Reconcile uncertain outcomes
   before retrying. No token export, broader account or ad-hoc route fallback.
6. Verify the actual mirror export: exact ID, owner, parents/access, body, title,
   comments, revision and readable pages. Name the provider's current version
   when required and supported; otherwise report that step pending. Local success
   or an upload acknowledgement is not delivered mirror acceptance.

## Close review comments

Map comments to exact source anchors and group related decisions into one
revision. Incomplete answers stay open; a suggestion to ask another person is
not a selected design or permission to contact them. Credit the actual decision
source, distinguishing reviewer input from editorial work and assisted drafting.

Apply accepted source/diagram changes and revision history, render, publish,
verify the actual mirror, then reply and resolve only the addressed comments
under live scope. Never resolve before source and mirror agree. Route implications
to the owning workstream only under its communication/project authority; do not
edit another team's implementation merely because a specification mentions it.

Use [hardware-specification-review](../hardware-specification-review/SKILL.md) for
a read-only engineering challenge. Compliance analysis remains a separately
qualified task: verify official editions/dates, and never label a specification
as a Declaration of Conformity or a certification.
