# Hardware review checklist and delivery assessment

Use this as a coverage map, not a demand to add every feature or process to
every product. Tailor depth to the decision, hazards and production volume.

## Inventory and isolation evidence

- Downloaded schematics establish a design revision, not the physical unit's
  revision. USB descriptors, enumeration and installed tools establish inventory,
  not target identity or programming/debug/RTT qualification. Record each claim's
  evidence tier; absence from USB alone does not prove a board is absent.
- Distinguish boot/reset requests, USB-C CC disconnect, VBUS isolation and verified
  board-side off. Inventory battery/RTC, console/recovery USB and peripheral feeds;
  retained domains and alternate cables can invalidate a power-cycle claim.
- A backup access method sharing the failed gateway is not independent recovery.
  Map host, network, WAN and site-power dependencies and explicit local-only cases.
- Quote fully assembled/tested accepted units, including fitted through-hole parts,
  fixtures, programming, harnesses and enclosure. Setup/joint fees cannot establish
  a complete batch price or sweet spot. Estimate work packages and lead-time
  dependencies separately; unknown rates, capacity and limits are not zero.

## Adversarial engineering pass

Ask what credible combination makes each promise false: worst-case tolerances,
all ports active, wrong cable/voltage, hot-plug, unpowered target, external supply,
stuck contact, interrupted host process, controller reset or absent optional parts.
Follow faults across hardware, firmware, wiring and the enclosure rather than
reviewing blocks in isolation. Challenge what the design cannot observe or enforce.

Before PCB ordering, distinguish demonstrably closed risks from hopeful statements
such as 'should work', 'supports USB' or 'software will prevent it'. Check whether
the selected parts and actual wiring support the claim in every promised state.
Where no parts/schematic exist, say the claim is unsubstantiated at that stage;
do not pretend a requirements draft is sufficient release evidence.

For each spending blocker, name the smallest test/evidence that changes the
decision, what a failed result implies, and whether it should precede schematic
freeze or fabrication. Recommend a restricted experiment instead of a full
featured board where it would cheaply resolve the uncertainty. Keep schedule/cost
impact explicit, including avoidable respins and duplicated harness/fixture work.

## Requirements and architecture

- Are use cases, exclusions, capacities and simultaneous operating modes explicit?
  Define supply/input/output boundaries, real target variants, connectors,
  cable lengths, pinouts and external equipment dependencies.
- Check requirement-to-test traceability: conditions, tolerances, pass/fail values,
  sample coverage and ownership. Words such as reliable, safe, compatible,
  fast and easy need operational definitions at the relevant milestone.
- Challenge optional-block independence: fitted/unfitted dependencies, protection,
  firmware capability reporting and supported BOM combinations. Estimate the
  qualification matrix; 'modular' does not remove integration/test effort.
- Separate MCU/protocol capability from the complete board's physical performance.
  Identify proprietary tool, firmware, licensing and host-driver dependencies.

## Electrical and physical design

- **Power:** worst-case aggregate budget and inrush; source arbitration/backfeed;
  conversion loss, dropout, sequencing, transient response, discharge, limits,
  component derating and thermal paths inside the actual enclosure. Include
  externally powered, unpowered, hot-plug, short and brownout cases.
- **Interfaces:** signal ranges/absolute maxima; level translation; bidirectionality;
  pull-ups/open-drain ownership; fail-safe defaults; powered-off leakage; grounding
  and isolation. Ask whether signal pins can parasitically power an off device.
- **Signal/power integrity:** stack-up, reference/return paths, impedance,
  termination, cable/stub/loading budgets, crosstalk, decoupling and layout constraints.
  Clock frequency alone does not determine edge-rate or channel requirements.
- **Analogue/RF where present:** error/noise budget, calibration, bandwidth,
  reference stability, layout/shielding and antenna/real-enclosure interactions.
- **Protection/environment:** ESD/surge/overvoltage, polarity, EMC emissions/immunity,
  temperature/humidity/vibration, fire/electrical hazards and human-accessible contacts.
  Select actual obligations from intended use/market, not the word prototype.
- **Mechanics/wiring:** exact footprints/pin 1/mating orientation, keep-outs,
  standoffs/tolerances, connector access/strain relief, misconnection prevention,
  cooling, enclosure material and repeatable assembly/service access.

## Manufacture assembly and test

- Match proposed stack-up, copper, trace/space, drill/via and impedance rules to
  a named feasible fabrication process. Check finish, mask/silk, panelisation,
  fiducials, tooling and depanelisation; do not invent a fab's capability limits.
- Check placement/reflow feasibility, package accessibility, fine-pitch/BGA inspection,
  hand assembly/rework, paste/stencil needs, thermal masses and soldering sequence.
- Require a coherent fabrication/assembly pack: editable CAD, manufacturing outputs,
  controlled BOM with exact MPNs/approved alternates, placement data, assembly
  drawings, DNP variants and revision/serial traceability. Use applicable IPC
  design/acceptance guidance only with the appropriate edition and class; do not
  claim inspection or workmanship compliance from document review alone.
- Check test points, programming/recovery access, functional fixture, safe test
  sequencing, coverage and calibration. Account for assembly defects, reverse
  feed/fault injection, soak/reliability coverage and variant-specific checks.
- Assess production test cycle time, operator handling, fixture cost, yield,
  diagnostic/rework time, spare parts, returns and long-term maintainability.
- Small batches still need clear assembly and acceptance instructions; a lab
  device does not automatically need mass-production tooling or certification.

## Supply software and lifecycle

- Review lifecycle/availability, MOQ/reel constraints, approved substitutions,
  traceable sourcing, long-lead parts and single-source exposure. Record dated
  observations and differences between stocked quantity and committed delivery.
- Include firmware, host tools/drivers, recovery/update, concurrency/reservations,
  logging and error semantics where hardware use depends on them. Test actual
  supported OS/probe/target combinations, not just nominal protocol support.
- Assess licences, open-hardware release completeness and reproducible build/test
  instructions where requested. Identify support/compliance work separately;
  do not invent a commercial release aim for an internal development fixture.

## Complexity and schedule

Explain complexity by block and interaction rather than assigning an unsupported
single number. Typical drivers are novel analogue/RF/high-speed paths, multiple
power domains, state/fault combinations, target adapters, variant count, firmware,
OS tool compatibility, enclosure work and verification burden.

Estimate from an explicit work breakdown: requirements closure, feasibility
experiments, schematic/BOM, layout/mechanical, design review, procurement,
fabrication/assembly, bring-up, firmware/host tooling, qualification and handover.
Use low/central/high ranges with the assumed team skills, availability and
parallelisation. Separate person-days from calendar weeks; include review and
procurement lead times and at least an explicit respin scenario, not a fabricated
guarantee that one revision succeeds. For a mature proven design a zero-respin
base case may be reasonable, but disclose its risk and contingency.

Identify critical-path dependencies and stage exit criteria. Add applicable
certification/test-house bookings, fixture construction and scarce-part delays.
Do not mechanically impose EVT/DVT/PVT ceremony on a one-off lab board; map the
necessary prototype/pilot/release evidence proportionately. If information is
too weak for a numerical estimate, provide the missing inputs and a bounded
feasibility phase rather than inventing precision.

## Cost method

State currency, date, batch quantities and tax/shipping basis. Separate a current
quote, a dated listing, a supplier budgetary figure and an engineering estimate.
Use ranges and show assumptions/sensitivity; do not invent labour rates.

- **Engineering/NRE:** work-package effort times explicitly assumed/known rates;
  reviews, firmware/host software, fixtures, bring-up, prototype iterations,
  documentation, licence/compliance work and handover.
- **Recurring build:** components, PCB fabrication, assembly/setup allocated at
  batch volume, programming/calibration/test, enclosure, harnesses, packaging,
  shipping/duties/taxes as applicable, yield/rework and warranty/service provision.
- **Tooling/capital:** stencil, fixture, special equipment, moulds only if relevant;
  distinguish existing equipment from new cash spend and amortisation assumptions.
- **Contingency:** tie allowance to identified uncertainty, not an unexplained
  universal percentage. Show nominal build cost versus expected cost per good unit.
- **Total:** report NRE and recurring cash cost separately; if useful show
  `NRE + batch build cost + relevant tooling/logistics + identified contingency`.
  Do not double-count amortised tooling or count sale price as manufacturing cost.

Compare buy/integrate/build on the same functional and quantity basis, including
adapters, qualification, host integration and maintenance. Do not label a part
cheaper merely because it omits a required function. Highlight which omitted or
deferred options actually reduce PCB, software and test complexity and which
leave most fixed cost intact.

## Finding quality and closure

Example mechanism: a spec promises four simultaneous 500 mA loads but never
defines its source current. The finding is an unresolved aggregate-power rating,
not proof the hardware will overheat. Anchor the requirement, calculate the
conditional load including conversion/controller margin, and request source
capability plus a worst-case loaded thermal/regulation test to close it.

Another example: 'supports debugging' does not establish simultaneous console
access through a shared probe. Check backend/session ownership and actual RTT
support. Recommend qualification and explicit concurrency limits; do not silently
add more probes or claim that RTT requires SWO.

Keep each finding actionable and deduplicate common root causes. Distinguish a
missing requirement from a component/layout defect and from optional preference.
Record what was reviewed, what evidence is unavailable and what a qualified
hardware engineer, fabricator or test lab must still establish.
