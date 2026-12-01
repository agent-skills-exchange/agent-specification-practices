# Agent specification practices

Two independently loadable skills for controlled engineering documents and
evidence-led hardware specification review:

- [specification-document](skills/specification-document/SKILL.md): canonical
  source, revision control, stable collaborator mirrors and verified comment closure.
- [hardware-specification-review](skills/hardware-specification-review/SKILL.md):
  feasibility, faults, manufacture, test, cost and schedule at the intended milestone.

Install the complete repository at an immutable commit. Skills remain optional,
not an always-loaded policy block. This package contains first-party procedure,
synthetic templates and tests, not a document renderer/publisher, CAD/BOM engine,
account broker, manufacturing approval or compliance certification.

Project-owned tools use the [project interface contract](docs/project-interfaces.md).
Their complete source, dependency pins, assets and tests must be recoverable;
missing required implementation or evidence blocks the relevant delivery. Private
accounts, ownership maps, classifications, brands and historical permissions
are neither supplied nor authorised by these skills.

Read-only use needs no network or credentials. Python3.11+ standard library runs
the offline package tests: `python3 -I -m unittest discover -s tests -v`.
Those tests do not establish Google/Drive behaviour, rendering quality, hardware
qualification, production readiness, installation or headless runtime support.

GPL-3.0-only. No private Git history or upstream skill body is imported.
The optional enclosure-workflow reference is pinned upstream rather than copied.
Assisted-by: Briar.
