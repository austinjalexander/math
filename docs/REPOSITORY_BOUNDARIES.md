# Repository boundaries and handoffs

Adopted December 1, 2026. Classify by the objective and deliverable, not the word
“quantum,” a course department, provider, degree, or the repository where a link
was first captured. A mixed source can support several repositories without
creating several canonical course records.

## Four homes

- **Math:** reusable methods and theory: algebra, proof/Lean, calculus, linear
  algebra, ODE/PDE methods, probability/statistics, geometry and numerical theory.
- **Physics:** explanations and models of physical systems: mechanics, fields,
  QM I–III, AMO/quantum optics, thermal/statistical physics, materials, chemistry,
  semiconductors, physical characterization and physics-specific mathematics.
- **Quantum — quantum information and engineering:** quantum information,
  algorithms, codes, communication, sensing, qubit architectures, control/readout,
  resource estimates, software/provider practice and related engineering careers.
  General QM remains a physics prerequisite. Keep the repository name `quantum`.
- **Experiments:** investigations and their execution: apparatus/build plans,
  protocols, calibration, controls, acquisition/analysis implementations, raw data,
  runs and outcome reports. Applies to physical and computational investigations.
  Short bounded exercises and provider/Qiskit practice stay with their curriculum;
  a reproducible investigation with a question, baseline and report belongs here.

## Border cases

Math owns general Fourier/ODE/geometry/probability theory; physics owns physical
derivations, dimensions, boundary conditions and interpretation. Physics owns
quantized light, bands and emitter dynamics; quantum owns their use in a qubit,
communication protocol or sensor design. Experiments owns the apparatus, control
implementation and calibration/run record; quantum owns the protocol and system
requirements; physics owns the governing theory. A synthetic result stays synthetic.

Keep multi-degree/provider crosswalks with their original planning context. Route
their constituent objectives to the owners instead of moving an entire mixed
degree plan or all of a scholar's work. Keep UCI credential goals and preparation
maps in physics, quantum career/provider gates in quantum, and actual laboratory
progressions and numbered experiment IDs in experiments. General PIC fabrication
theory belongs in physics; a PIC pilot/build/test program belongs in experiments.

## One primary record, linked applications

Search the four local records and relevant saved Roam resources before intake.
Match the actual provider, course URL, edition and stream. An already tracked
course keeps one authoritative course/resume record at its owner. Different
editions can have distinct records with explicit relationships; a selected
newer-written/older-video pairing is one plan with separate reading/video stops.
Small application refreshers are appropriate; do not duplicate a whole core course.

The requesting repository may keep a short bridge describing its prerequisite,
application and link to the owner. Resolve that link before tutoring or recording
new progress. Old-path pointer files are navigation only, not additional active
lessons or dashboards. Historical mixed daily logs stay intact as provenance;
future updates belong in the canonical owner. Cross-repository content links are
allowed. Each repository owns its configuration, skills, tools and dependencies;
do not create cross-repository configuration symlinks or runtime imports.

## Move and reconcile

1. Inspect both versions and actual learner work. Preserve pre-existing edits.
   Merge unique objectives/resources into an existing destination when appropriate;
   retain materially different prior lesson sets as labelled optional variants,
   with one selected entry lesson and one learner/mastery record.
2. Transfer complete records and supporting assets with provenance. Rebase links,
   retain source dates and hashes, and leave old-path pointers. Log source and
   destination in `docs/repository-transfers.json`; do not overwrite a collision.
3. Transfer current bookmarks and their history/recommendations to the owner.
   Keep IDs unless they collide; preserve original dates, page/position fields,
   assistance, status and unknowns. Ownership changes are not study check-ins:
   do not use a record command to manufacture a new learner event.
4. Update curriculum/progress crosswalks, source indexes, relevant skills and
   adapters, and all affected dashboard snapshots. Preserve topic IDs and mastery
   gates; imported work is reused only to the extent its evidence covers them.
5. Run local agent/config checks, affected dashboard/data/render checks and the
   boundary checker. Verify exact stops and source links, and count shared work
   once within existing capacity. No additional weekly allocation, purchase,
   enrollment, outreach, or Roam write follows from routing a resource.

The historical 8–10 hours/week covers combined physics/quantum preparation;
math and experiments overlap it rather than adding separate automatic hours.
The experiments' 5–7-hour path and project-specific estimates are proposals
requiring an explicit displacement before activation, not extra commitments.

## Maintenance

Use the local `repository-handoff` skill for routing and authorized consolidation.
Keep this policy in each repository's own docs and make focused corresponding
updates when the agreed boundary changes. `AGENTS.md` and thin editor adapters
route here; detailed policy does not live in an editor-specific rule.

Run `python3 tools/check_repository_boundaries.py` for local manifests, redirects
and skill wiring, or add `--peers` in a checkout containing the four repositories
to verify transfer destinations and rebased local links. See the local transfer
manifest for the checked-out peer locations and per-file migration provenance.
