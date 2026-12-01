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
When that assembly-review phase applies, make the complete pinned collection
available; its shared documents and phase links cannot be recovered from a lone
SKILL.md. The linked project contracts retain that requirement and all local
phase relationships. `upstream.lock.json` inventories exact source files at the
commit, not an installable marketplace package. No automatic fetching, loading,
execution or runtime permission is supplied by these declarations.

CI checks manifests with the real marketplace validator from a separate checkout
of `agent-skills-exchange/briar-harness` at
`39565f41e7743f64b3216106eabf9f7894aaf215` (GPL-3.0-or-later). Run
`python3 -I scripts/validate-marketplace.py ../marketplace-validation` with that
checkout beside this collection. The adapter verifies its imported source/schema
hashes; no upstream implementation is copied.

CI also recovers the complete pinned enclosure source and verifies its inventory
without executing upstream code. Locally run
`python3 -I scripts/validate-source-reference.py ../enclosure-source` against a
fresh separate checkout at the lock's commit. Source hashes do not qualify a
design or establish host installation or runtime support.
Assisted-by: Briar.
