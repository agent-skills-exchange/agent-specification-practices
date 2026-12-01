# Controlled document detail

## Register and source of truth

Keep the Document ID to canonical source and permanent mirror mapping in one
project-owned register. Include revision/status, ownership, classification,
distribution, render/publish adapter identities and preservation/recovery method.
Account settings belong to that private project, not to this public skill.
Normal revisions update the current mirror in place; a new mirror is not a
routine retry or a workaround for the wrong account.

For a genuinely new Document ID, create the approved private destination once,
record the actual returned ID and existing permissions, then use that exact
referent. A provider import may create a new native document every time. A
binary overwrite may reject native documents or fail to preserve their native
content/comments. Qualify the exact backend operation rather than inferring
same-ID semantics from a command name or successful response.

## Revision and layout

Record Rev/Date/Author/Summary without deleting historical rows. Bump published
revisions for changes readers must cite, including corrections where the project
requires them. A baseline can become1.0/Approved only through the actual owner
process; that status is not a production release grant.

Keep revision/date/status in canonical metadata, regenerate affected diagrams
and cover artwork, and check cover, control block, history, running labels and
mirror title. Preserve the approved graphic identity while changing the correct
document-specific wording. If a banner is required, supply its licensed source
and generated asset through the project; the synthetic template does not link
to an absent brand image.

For experienced readers, use concise requirements and comparisons rather than
re-teaching basics. For mixed audiences, lead with purpose and the decision
sought, explain acronyms in editable Term/Meaning tables, repeat table headers
and avoid splitting rows. Use figures only when they materially help. Keep one
clear caption, legible dimensions and editable figure source. Long derivations
belong in lettered controlled appendices, referenced from the body.

## Text and visual acceptance

Verify exact source/render identities and expected text blocks before upload.
DOCX extraction must preserve `w:br`/`w:cr` line breaks and `w:tab` whitespace,
not concatenate only `w:t` runs. Test split runs, breaks, tabs, table paragraphs,
missing text and repeated text; normalisation must not erase absent words.
This repository does not ship a DOCX extractor or assert that one executed.

Read actual first-page and affected-page exports at a useful scale. Check
embedded cover revision labels, table layout, figures, page count and key
headings. Text-only checks cannot establish typography or image-contained words.
If the principal explicitly waives a review step within the host's actual rules,
record it as omitted, not passed; a document's internal classification is not
itself a waiver or a decision against private mirror synchronisation.

An upload followed by a checker failure is an uncertain/partially verified
delivery. Diagnose the existing export first. Correct a faulty extractor and
reuse the valid upload when content is intact; do not blindly upload or render
again. Missing owner-UI version naming stays pending when required. Provider
version history is useful evidence, not a guaranteed permanent backup: verify
actual retention and preserve independent project recovery exports.

## Comment loop and attribution

1. Fetch the relevant open comments using the approved tool, recording current
   document revision and exact anchors. Reconcile freshness immediately before
   applying a mutation; this is not permission for ongoing inbox polling.
2. Group comments by decision. Ask necessary clarification in the existing
   thread only under actual communication scope; leave unresolved items open.
3. Apply accepted changes to source, diagrams, decisions/questions and history.
   Record who supplied the engineering decision and who edited the document.
   Do not falsely credit an editor for a reviewer's decision.
4. Render, text/visual check, same-ID publish, title/version update and verify
   the actual published export, owner, access and comment preservation.
5. Reply with the delivered revision and remaining limits, then resolve only
   genuinely addressed comments under verified scope. Do not close an entire
   thread merely because some of its issues were addressed.
6. Communicate implementation implications to their actual owner only under
   scope; a document review does not grant access to another workstream's tree.

## Supersession and sharing

Only deliberate abandonment/replacement of a Document ID creates a supersession.
Bind the new permanent mapping, clearly mark the old copy, and preserve a pointer
and recovery evidence. Deletion/trashing, changing access or moving across an
ownership boundary each needs its own actual scope; never inherit a historical
rule allowing cleanup after a fixed number of revisions.

Named-only access, notifications and reviewer roles are explicit project choices.
If the approved sharing tool cannot perform them, report the exact missing
capability. Do not export refresh tokens, widen link/domain access or substitute
another account. Naming a person in a specification is not authority to send it.

## Hardware and connected-product boundaries

Use numerical interface/fault contracts, assumptions and test traceability
appropriate to the stage. For connected products, record relevant security and
support requirements early enough to affect schematic/component decisions:
update/recovery integrity, key custody, debug access, entropy, brownout behaviour,
radio dependencies and support headroom where applicable. Determine actual legal
scope, classifications, standard editions and dates from official sources under
the requested compliance task. Avoid unsupported universal deadlines or support
periods; full conformity analysis and production engineering remain separate.
