# Four-repository migration plan

Prepared December 1, 2026. This is the concrete content migration following the approved boundary approach. Applied after a fresh progress check. Ownership changed without advancing learner positions, dates, provider completion or mastery.

## Scope

- Physics → math: general algebra/precalculus, calculus/vector calculus, linear algebra, ODEs, probability/statistics, numerical analysis, differential geometry, proofs/Lean, and their mathematical course/evidence records. The existing math proof lesson and its learner log remain primary; the earlier physics lesson is a labelled optional variant.
- Physics → quantum: Phase 6 information/algorithms/hardware/projects outline, passive quantum state-transfer route, and optical Deutsch circuit interpretation.
- Physics → experiments: optical-materials analyzer (new stable experiment 008), its three advice/source batches, optical R&D planning, and Thorlabs apparatus/lab guidance and source assets.
- Quantum → math: number theory, network science and game-theory route records.
- Quantum → physics: graduate QM, semiconductor course and manufacturing foundations, selected BU materials/manufacturing and UCSB semiconductor paths.
- Quantum → experiments: PIC fabrication/pilot program.
- Keep mixed degree/provider crosswalks and historical daily logs intact. Update links to each primary home. Transfer current bookmark streams and their own histories/recommendations without advancing dates, positions, activity or mastery. Create a self-contained math dashboard and rebuild all affected dashboards.

## Safety and reversibility

- 153 named source files; all proposed destination files were checked absent.
- Every named source is copied to the durable originals directory beside this plan, with SHA-256 recorded and verified.
- Preserve Markdown source paths as short compatibility pointers with original anchors; relocate assets only after destination and backup checks.
- Back up each additional edited file before changing links or indexes. Preserve pre-existing working changes; do not reset, stash, commit or publish.
- Run configuration, link, transfer/evidence integrity and dashboard tests. Keep source observation dates and provider/mastery states unchanged.

## Exact file list

- `physics/notes/phase-1-foundations-mechanics/1a-precalc-refresh/README.md` → `math/notes/phase-1-foundations/precalculus/README.md`
- `physics/notes/phase-1-foundations-mechanics/1a-precalc-refresh/01-algebra/README.md` → `math/notes/phase-1-foundations/precalculus/01-algebra/README.md`
- `physics/notes/phase-1-foundations-mechanics/1a-precalc-refresh/01-algebra/figures/draw_lens_distances.py` → `math/notes/phase-1-foundations/precalculus/01-algebra/figures/draw_lens_distances.py`
- `physics/notes/phase-1-foundations-mechanics/1a-precalc-refresh/01-algebra/figures/lens-distances.png` → `math/notes/phase-1-foundations/precalculus/01-algebra/figures/lens-distances.png`
- `physics/notes/phase-1-foundations-mechanics/1a-precalc-refresh/01-algebra/figures/lens-distances.svg` → `math/notes/phase-1-foundations/precalculus/01-algebra/figures/lens-distances.svg`
- `physics/notes/phase-1-foundations-mechanics/1a-precalc-refresh/01-algebra/learner-work.md` → `math/notes/phase-1-foundations/precalculus/01-algebra/learner-work.md`
- `physics/notes/phase-1-foundations-mechanics/1a-precalc-refresh/01-algebra/notes.md` → `math/notes/phase-1-foundations/precalculus/01-algebra/notes.md`
- `physics/notes/phase-1-foundations-mechanics/1a-precalc-refresh/01-algebra/problems.md` → `math/notes/phase-1-foundations/precalculus/01-algebra/problems.md`
- `physics/notes/phase-1-foundations-mechanics/1a-precalc-refresh/01-algebra/solutions.md` → `math/notes/phase-1-foundations/precalculus/01-algebra/solutions.md`
- `physics/notes/phase-1-foundations-mechanics/1a-precalc-refresh/02-trigonometry/README.md` → `math/notes/phase-1-foundations/precalculus/02-trigonometry/README.md`
- `physics/notes/phase-1-foundations-mechanics/1a-precalc-refresh/03-functions-graphs/README.md` → `math/notes/phase-1-foundations/precalculus/03-functions-graphs/README.md`
- `physics/notes/phase-1-foundations-mechanics/1a-precalc-refresh/04-exponentials-logs/README.md` → `math/notes/phase-1-foundations/precalculus/04-exponentials-logs/README.md`
- `physics/notes/phase-1-foundations-mechanics/1a-precalc-refresh/05-vectors-basics/README.md` → `math/notes/phase-1-foundations/precalculus/05-vectors-basics/README.md`
- `physics/notes/phase-1-foundations-mechanics/1e-mathematical-proofs/README.md` → `math/notes/phase-1-foundations/proofs-and-Lean/README.md`
- `physics/notes/phase-1-foundations-mechanics/1e-mathematical-proofs/lean-guide.md` → `math/notes/phase-1-foundations/proofs-and-Lean/lean-guide.md`
- `physics/notes/phase-1-foundations-mechanics/1e-mathematical-proofs/01-statements-direct-proofs/README.md` → `math/notes/phase-1-foundations/01-statements-direct-proofs/earlier-physics-variant/README.md`
- `physics/notes/phase-1-foundations-mechanics/1e-mathematical-proofs/01-statements-direct-proofs/notes.md` → `math/notes/phase-1-foundations/01-statements-direct-proofs/earlier-physics-variant/notes.md`
- `physics/notes/phase-1-foundations-mechanics/1e-mathematical-proofs/01-statements-direct-proofs/problems.md` → `math/notes/phase-1-foundations/01-statements-direct-proofs/earlier-physics-variant/problems.md`
- `physics/notes/phase-1-foundations-mechanics/1e-mathematical-proofs/01-statements-direct-proofs/solutions.md` → `math/notes/phase-1-foundations/01-statements-direct-proofs/earlier-physics-variant/solutions.md`
- `physics/notes/phase-1-foundations-mechanics/1b-math-2a-calc-1/README.md` → `math/notes/phase-2-calculus-linear-algebra/differential-calculus/README.md`
- `physics/notes/phase-1-foundations-mechanics/1c-math-2b-calc-2/README.md` → `math/notes/phase-2-calculus-linear-algebra/integral-calculus/README.md`
- `physics/notes/phase-2-multivar-em-waves/2a-math-2d-multivar-calc-1/README.md` → `math/notes/phase-2-calculus-linear-algebra/multivariable-calculus/README.md`
- `physics/notes/phase-2-multivar-em-waves/2b-math-2e-multivar-calc-2/README.md` → `math/notes/phase-2-calculus-linear-algebra/vector-calculus/README.md`
- `physics/notes/phase-3-math-methods-modern/3a-math-3a-linear-algebra/README.md` → `math/notes/phase-2-calculus-linear-algebra/linear-algebra/README.md`
- `physics/notes/phase-3-math-methods-modern/3b-math-3d-differential-equations/README.md` → `math/notes/phase-3-engineering-applied/differential-equations/README.md`
- `physics/notes/phase-3-math-methods-modern/3h-probability-statistics/01-probability-spaces/README.md` → `math/notes/phase-4-analysis-probability/probability-statistics/01-probability-spaces/README.md`
- `physics/notes/phase-3-math-methods-modern/3h-probability-statistics/01-probability-spaces/notes.md` → `math/notes/phase-4-analysis-probability/probability-statistics/01-probability-spaces/notes.md`
- `physics/notes/phase-3-math-methods-modern/3h-probability-statistics/01-probability-spaces/problems.md` → `math/notes/phase-4-analysis-probability/probability-statistics/01-probability-spaces/problems.md`
- `physics/notes/phase-3-math-methods-modern/3h-probability-statistics/01-probability-spaces/solutions.md` → `math/notes/phase-4-analysis-probability/probability-statistics/01-probability-spaces/solutions.md`
- `physics/notes/phase-3-math-methods-modern/3h-probability-statistics/README.md` → `math/notes/phase-4-analysis-probability/probability-statistics/README.md`
- `physics/notes/phase-3-math-methods-modern/3h-probability-statistics/coursera-foundations/README.md` → `math/notes/phase-4-analysis-probability/probability-statistics/coursera-foundations/README.md`
- `physics/notes/phase-3-math-methods-modern/3h-probability-statistics/coursera-foundations/learner-work.md` → `math/notes/phase-4-analysis-probability/probability-statistics/coursera-foundations/learner-work.md`
- `physics/notes/phase-5-advanced-specialization/5m-differential-geometry/01-curves-and-curvature/README.md` → `math/notes/phase-6-advanced-connections/differential-geometry/01-curves-and-curvature/README.md`
- `physics/notes/phase-5-advanced-specialization/5m-differential-geometry/01-curves-and-curvature/notes.md` → `math/notes/phase-6-advanced-connections/differential-geometry/01-curves-and-curvature/notes.md`
- `physics/notes/phase-5-advanced-specialization/5m-differential-geometry/01-curves-and-curvature/problems.md` → `math/notes/phase-6-advanced-connections/differential-geometry/01-curves-and-curvature/problems.md`
- `physics/notes/phase-5-advanced-specialization/5m-differential-geometry/01-curves-and-curvature/solutions.md` → `math/notes/phase-6-advanced-connections/differential-geometry/01-curves-and-curvature/solutions.md`
- `physics/notes/phase-5-advanced-specialization/5m-differential-geometry/README.md` → `math/notes/phase-6-advanced-connections/differential-geometry/README.md`
- `physics/notes/phase-5-advanced-specialization/5h-numerical-analysis/README.md` → `math/notes/phase-3-engineering-applied/numerical-analysis/README.md`
- `physics/external-courses/mit-18-01-single-variable-calculus.md` → `math/external-courses/mit-18-01-single-variable-calculus.md`
- `physics/external-courses/mit-18-03-differential-equations-spring-2010.md` → `math/external-courses/mit-18-03-differential-equations-spring-2010.md`
- `physics/external-courses/mit-18-06-linear-algebra-sources.md` → `math/external-courses/mit-18-06-linear-algebra-sources.md`
- `physics/external-courses/mit-18-06-linear-algebra.md` → `math/external-courses/mit-18-06-linear-algebra.md`
- `physics/external-courses/mit-18-065-matrix-methods-spring-2018.md` → `math/external-courses/mit-18-065-matrix-methods-spring-2018.md`
- `physics/external-courses/mit-18-085-computational-science-and-engineering-i.md` → `math/external-courses/mit-18-085-computational-science-and-engineering-i.md`
- `physics/external-courses/mit-18-175-theory-of-probability-spring-2014.md` → `math/external-courses/mit-18-175-theory-of-probability-spring-2014.md`
- `physics/external-courses/mit-18-303-linear-pdes-fall-2014.md` → `math/external-courses/mit-18-303-linear-pdes-fall-2014.md`
- `physics/external-courses/mit-18-303-linear-pdes-sources.md` → `math/external-courses/mit-18-303-linear-pdes-sources.md`
- `physics/external-courses/mit-18-445-stochastic-processes-spring-2015.md` → `math/external-courses/mit-18-445-stochastic-processes-spring-2015.md`
- `physics/external-courses/mit-18-950-differential-geometry-fall-2008.md` → `math/external-courses/mit-18-950-differential-geometry-fall-2008.md`
- `physics/external-courses/mit-18-965-geometry-of-manifolds-fall-2004.md` → `math/external-courses/mit-18-965-geometry-of-manifolds-fall-2004.md`
- `physics/external-courses/cu-boulder-foundations-probability-statistics.md` → `math/external-courses/cu-boulder-foundations-probability-statistics.md`
- `physics/external-courses/evidence/cu-boulder-foundations-probability-statistics/2026-11-30-book-naive-probability.png` → `math/external-courses/evidence/cu-boulder-foundations-probability-statistics/2026-11-30-book-naive-probability.png`
- `physics/external-courses/evidence/cu-boulder-foundations-probability-statistics/2026-11-30-course-resources.png` → `math/external-courses/evidence/cu-boulder-foundations-probability-statistics/2026-11-30-course-resources.png`
- `physics/external-courses/evidence/cu-boulder-foundations-probability-statistics/2026-11-30-intro-probability-video.png` → `math/external-courses/evidence/cu-boulder-foundations-probability-statistics/2026-11-30-intro-probability-video.png`
- `physics/external-courses/evidence/cu-boulder-foundations-probability-statistics/2026-12-01-axioms-video.png` → `math/external-courses/evidence/cu-boulder-foundations-probability-statistics/2026-12-01-axioms-video.png`
- `physics/external-courses/evidence/cu-boulder-foundations-probability-statistics/2026-12-01-book-multiplication-rule.png` → `math/external-courses/evidence/cu-boulder-foundations-probability-statistics/2026-12-01-book-multiplication-rule.png`
- `physics/external-courses/evidence/cu-boulder-foundations-probability-statistics/manifest.json` → `math/external-courses/evidence/cu-boulder-foundations-probability-statistics/manifest.json`
- `physics/external-courses/learner-work/mit-18-03-differential-equations.md` → `math/external-courses/learner-work/mit-18-03-differential-equations.md`
- `physics/external-courses/learner-work/mit-18-03/2026-10-31-derivative-meaning.png` → `math/external-courses/learner-work/mit-18-03/2026-10-31-derivative-meaning.png`
- `physics/external-courses/learner-work/mit-18-06-linear-algebra.md` → `math/external-courses/learner-work/mit-18-06-linear-algebra.md`
- `physics/notes/phase-6-quantum-computing/6a-quantum-information-theory/README.md` → `quantum/notes/03-quantum-engineering/physics-overlay/6a-quantum-information-theory/README.md`
- `physics/notes/phase-6-quantum-computing/6b-quantum-algorithms/README.md` → `quantum/notes/03-quantum-engineering/physics-overlay/6b-quantum-algorithms/README.md`
- `physics/notes/phase-6-quantum-computing/6c-quantum-hardware-platforms/README.md` → `quantum/notes/03-quantum-engineering/physics-overlay/6c-quantum-hardware-platforms/README.md`
- `physics/notes/phase-6-quantum-computing/6d-research-projects/README.md` → `quantum/notes/03-quantum-engineering/physics-overlay/6d-research-projects/README.md`
- `physics/notes/phase-6-quantum-computing/README.md` → `quantum/notes/03-quantum-engineering/physics-overlay/README.md`
- `physics/notes/optical-engineering/passive-quantum-state-transfer/README.md` → `quantum/specialties/photonics/passive-quantum-state-transfer/README.md`
- `physics/notes/optical-engineering/passive-quantum-state-transfer/learner-work.md` → `quantum/specialties/photonics/passive-quantum-state-transfer/learner-work.md`
- `physics/notes/optical-engineering/passive-quantum-state-transfer/sources.md` → `quantum/specialties/photonics/passive-quantum-state-transfer/sources.md`
- `physics/notes/optical-engineering/quantum-optics-kit/01-lab-safety-readiness/README.md` → `experiments/programs/quantum-optics/kit-reference/01-lab-safety-readiness/README.md`
- `physics/notes/optical-engineering/quantum-optics-kit/01-lab-safety-readiness/notes.md` → `experiments/programs/quantum-optics/kit-reference/01-lab-safety-readiness/notes.md`
- `physics/notes/optical-engineering/quantum-optics-kit/01-lab-safety-readiness/problems.md` → `experiments/programs/quantum-optics/kit-reference/01-lab-safety-readiness/problems.md`
- `physics/notes/optical-engineering/quantum-optics-kit/01-lab-safety-readiness/solutions.md` → `experiments/programs/quantum-optics/kit-reference/01-lab-safety-readiness/solutions.md`
- `physics/notes/optical-engineering/quantum-optics-kit/01-lab-safety-readiness/visual-guide.md` → `experiments/programs/quantum-optics/kit-reference/01-lab-safety-readiness/visual-guide.md`
- `physics/notes/optical-engineering/quantum-optics-kit/README.md` → `experiments/programs/quantum-optics/kit-reference/README.md`
- `physics/notes/optical-engineering/quantum-optics-kit/common-core.md` → `experiments/programs/quantum-optics/kit-reference/common-core.md`
- `physics/notes/optical-engineering/quantum-optics-kit/computing.md` → `quantum/specialties/photonics/optical-deutsch/README.md`
- `physics/notes/optical-engineering/quantum-optics-kit/experiments-base.md` → `experiments/programs/quantum-optics/kit-reference/experiments-base.md`
- `physics/notes/optical-engineering/quantum-optics-kit/experiments-entanglement.md` → `experiments/programs/quantum-optics/kit-reference/experiments-entanglement.md`
- `physics/notes/optical-engineering/quantum-optics-kit/extensions.md` → `experiments/programs/quantum-optics/kit-reference/extensions.md`
- `physics/notes/optical-engineering/quantum-optics-kit/figures/actual-kit-overview.png` → `experiments/programs/quantum-optics/kit-reference/figures/actual-kit-overview.png`
- `physics/notes/optical-engineering/quantum-optics-kit/figures/component-photo-guide.png` → `experiments/programs/quantum-optics/kit-reference/figures/component-photo-guide.png`
- `physics/notes/optical-engineering/quantum-optics-kit/figures/extract_component_visuals.py` → `experiments/programs/quantum-optics/kit-reference/figures/extract_component_visuals.py`
- `physics/notes/optical-engineering/quantum-optics-kit/figures/manufacturer-table-layout.png` → `experiments/programs/quantum-optics/kit-reference/figures/manufacturer-table-layout.png`
- `physics/notes/optical-engineering/quantum-optics-kit/figures/source-manifest.json` → `experiments/programs/quantum-optics/kit-reference/figures/source-manifest.json`
- `physics/notes/optical-engineering/quantum-optics-kit/lab-record-template.md` → `experiments/programs/quantum-optics/kit-reference/lab-record-template.md`
- `physics/notes/optical-engineering/quantum-optics-kit/learner-work.md` → `experiments/programs/quantum-optics/kit-reference/learner-work.md`
- `physics/notes/optical-engineering/quantum-optics-kit/safety-and-lab.md` → `experiments/programs/quantum-optics/kit-reference/safety-and-lab.md`
- `physics/notes/optical-engineering/quantum-optics-kit/sources.md` → `experiments/programs/quantum-optics/kit-reference/sources.md`
- `physics/projects/optical-materials-analyzer/EXPERIMENT.md` → `experiments/experiments/008-optical-materials-analyzer/EXPERIMENT.md`
- `physics/projects/optical-materials-analyzer/PROJECT_PLAN.md` → `experiments/experiments/008-optical-materials-analyzer/PROJECT_PLAN.md`
- `physics/projects/optical-materials-analyzer/README.md` → `experiments/experiments/008-optical-materials-analyzer/README.md`
- `physics/projects/optical-materials-analyzer/REPORT.md` → `experiments/experiments/008-optical-materials-analyzer/REPORT.md`
- `physics/projects/optical-materials-analyzer/data-model-card.md` → `experiments/experiments/008-optical-materials-analyzer/data-model-card.md`
- `physics/projects/optical-materials-analyzer/docs/calibration_protocol.md` → `experiments/experiments/008-optical-materials-analyzer/docs/calibration_protocol.md`
- `physics/projects/optical-materials-analyzer/docs/commercial_validation.md` → `experiments/experiments/008-optical-materials-analyzer/docs/commercial_validation.md`
- `physics/projects/optical-materials-analyzer/docs/expense_ledger.md` → `experiments/experiments/008-optical-materials-analyzer/docs/expense_ledger.md`
- `physics/projects/optical-materials-analyzer/docs/laboratory_notebook.md` → `experiments/experiments/008-optical-materials-analyzer/docs/laboratory_notebook.md`
- `physics/projects/optical-materials-analyzer/docs/measurement_requirements.md` → `experiments/experiments/008-optical-materials-analyzer/docs/measurement_requirements.md`
- `physics/projects/optical-materials-analyzer/docs/software_design.md` → `experiments/experiments/008-optical-materials-analyzer/docs/software_design.md`
- `physics/docs/EXPERIMENTS.md` → `experiments/docs/OPTICAL_MATERIALS_RND.md`
- `physics/docs/sources/2026-10-19-photonics-advice/README.md` → `experiments/experiments/008-optical-materials-analyzer/sources/2026-10-19-photonics-advice/README.md`
- `physics/docs/sources/2026-10-19-photonics-advice/advice-original.txt` → `experiments/experiments/008-optical-materials-analyzer/sources/2026-10-19-photonics-advice/advice-original.txt`
- `physics/docs/sources/2026-10-19-photonics-advice/image-01.png` → `experiments/experiments/008-optical-materials-analyzer/sources/2026-10-19-photonics-advice/image-01.png`
- `physics/docs/sources/2026-10-19-photonics-advice/image-02.png` → `experiments/experiments/008-optical-materials-analyzer/sources/2026-10-19-photonics-advice/image-02.png`
- `physics/docs/sources/2026-10-19-photonics-advice/image-03.png` → `experiments/experiments/008-optical-materials-analyzer/sources/2026-10-19-photonics-advice/image-03.png`
- `physics/docs/sources/2026-10-19-photonics-advice/image-04.png` → `experiments/experiments/008-optical-materials-analyzer/sources/2026-10-19-photonics-advice/image-04.png`
- `physics/docs/sources/2026-10-19-photonics-advice/image-05.png` → `experiments/experiments/008-optical-materials-analyzer/sources/2026-10-19-photonics-advice/image-05.png`
- `physics/docs/sources/2026-10-19-photonics-advice/manifest.json` → `experiments/experiments/008-optical-materials-analyzer/sources/2026-10-19-photonics-advice/manifest.json`
- `physics/docs/sources/2026-10-19-project-001-plan/README.md` → `experiments/experiments/008-optical-materials-analyzer/sources/2026-10-19-project-001-plan/README.md`
- `physics/docs/sources/2026-10-19-project-001-plan/image-01.png` → `experiments/experiments/008-optical-materials-analyzer/sources/2026-10-19-project-001-plan/image-01.png`
- `physics/docs/sources/2026-10-19-project-001-plan/image-02.png` → `experiments/experiments/008-optical-materials-analyzer/sources/2026-10-19-project-001-plan/image-02.png`
- `physics/docs/sources/2026-10-19-project-001-plan/image-03.png` → `experiments/experiments/008-optical-materials-analyzer/sources/2026-10-19-project-001-plan/image-03.png`
- `physics/docs/sources/2026-10-19-project-001-plan/image-04.png` → `experiments/experiments/008-optical-materials-analyzer/sources/2026-10-19-project-001-plan/image-04.png`
- `physics/docs/sources/2026-10-19-project-001-plan/image-05.png` → `experiments/experiments/008-optical-materials-analyzer/sources/2026-10-19-project-001-plan/image-05.png`
- `physics/docs/sources/2026-10-19-project-001-plan/image-06.png` → `experiments/experiments/008-optical-materials-analyzer/sources/2026-10-19-project-001-plan/image-06.png`
- `physics/docs/sources/2026-10-19-project-001-plan/manifest.json` → `experiments/experiments/008-optical-materials-analyzer/sources/2026-10-19-project-001-plan/manifest.json`
- `physics/docs/sources/2026-10-19-project-001-plan/plan-original.txt` → `experiments/experiments/008-optical-materials-analyzer/sources/2026-10-19-project-001-plan/plan-original.txt`
- `physics/docs/sources/2026-10-19-project-001-plan/supplied-interface.py` → `experiments/experiments/008-optical-materials-analyzer/sources/2026-10-19-project-001-plan/supplied-interface.py`
- `physics/docs/sources/2026-10-19-project-001-plan/supplied-tree.txt` → `experiments/experiments/008-optical-materials-analyzer/sources/2026-10-19-project-001-plan/supplied-tree.txt`
- `physics/docs/sources/2026-10-19-project-001-continuation/README.md` → `experiments/experiments/008-optical-materials-analyzer/sources/2026-10-19-project-001-continuation/README.md`
- `physics/docs/sources/2026-10-19-project-001-continuation/continuation-original.txt` → `experiments/experiments/008-optical-materials-analyzer/sources/2026-10-19-project-001-continuation/continuation-original.txt`
- `physics/docs/sources/2026-10-19-project-001-continuation/image-01.png` → `experiments/experiments/008-optical-materials-analyzer/sources/2026-10-19-project-001-continuation/image-01.png`
- `physics/docs/sources/2026-10-19-project-001-continuation/manifest.json` → `experiments/experiments/008-optical-materials-analyzer/sources/2026-10-19-project-001-continuation/manifest.json`
- `physics/docs/sources/2026-10-27-thorlabs-quantum-optics/README.md` → `experiments/programs/quantum-optics/sources/2026-10-27-thorlabs-quantum-optics/README.md`
- `physics/docs/sources/2026-10-27-thorlabs-quantum-optics/manifest.json` → `experiments/programs/quantum-optics/sources/2026-10-27-thorlabs-quantum-optics/manifest.json`
- `physics/docs/sources/2026-10-27-thorlabs-quantum-optics/supplied-request.md` → `experiments/programs/quantum-optics/sources/2026-10-27-thorlabs-quantum-optics/supplied-request.md`
- `quantum/docs/mit-ocw/theory-of-numbers.md` → `math/external-courses/quantum-origin-theory-of-numbers.md`
- `quantum/docs/mit-ocw/network-science.md` → `math/external-courses/quantum-origin-network-science.md`
- `quantum/docs/mit-ocw/game-theory.md` → `math/external-courses/quantum-origin-game-theory.md`
- `quantum/docs/mit-ocw/quantum-theory-i.md` → `physics/notes/graduate-quantum-materials/mit-8-321-quantum-theory-i.md`
- `quantum/providers/semiconductor-physics/CHECKS.md` → `physics/external-courses/semiconductor-physics/CHECKS.md`
- `quantum/providers/semiconductor-physics/README.md` → `physics/external-courses/semiconductor-physics/README.md`
- `quantum/docs/mit-semiconductor-manufacturing/01-pic-process-monitoring/README.md` → `physics/notes/semiconductors/mit-manufacturing/01-pic-process-monitoring/README.md`
- `quantum/docs/mit-semiconductor-manufacturing/01-pic-process-monitoring/notes.md` → `physics/notes/semiconductors/mit-manufacturing/01-pic-process-monitoring/notes.md`
- `quantum/docs/mit-semiconductor-manufacturing/01-pic-process-monitoring/problems.md` → `physics/notes/semiconductors/mit-manufacturing/01-pic-process-monitoring/problems.md`
- `quantum/docs/mit-semiconductor-manufacturing/01-pic-process-monitoring/solutions.md` → `physics/notes/semiconductors/mit-manufacturing/01-pic-process-monitoring/solutions.md`
- `quantum/docs/mit-semiconductor-manufacturing/README.md` → `physics/notes/semiconductors/mit-manufacturing/README.md`
- `quantum/docs/mit-semiconductor-manufacturing/SOURCES.md` → `physics/notes/semiconductors/mit-manufacturing/SOURCES.md`
- `quantum/docs/bu-ms/materials.md` → `physics/notes/materials-science-engineering/bu-ms/materials.md`
- `quantum/docs/bu-ms/routes/materials.md` → `physics/notes/materials-science-engineering/bu-ms/routes/materials.md`
- `quantum/docs/bu-ms/routes/production.md` → `physics/notes/materials-science-engineering/bu-ms/routes/production.md`
- `quantum/docs/ucsb-metl/semiconductors.md` → `physics/notes/semiconductors/ucsb-metl/semiconductors.md`
- `quantum/docs/ucsb-metl/01-materials-and-device-fit/README.md` → `physics/notes/semiconductors/ucsb-metl/01-materials-and-device-fit/README.md`
- `quantum/docs/ucsb-metl/01-materials-and-device-fit/notes.md` → `physics/notes/semiconductors/ucsb-metl/01-materials-and-device-fit/notes.md`
- `quantum/docs/ucsb-metl/01-materials-and-device-fit/problems.md` → `physics/notes/semiconductors/ucsb-metl/01-materials-and-device-fit/problems.md`
- `quantum/docs/ucsb-metl/01-materials-and-device-fit/solutions.md` → `physics/notes/semiconductors/ucsb-metl/01-materials-and-device-fit/solutions.md`
- `quantum/specialties/photonics/pic-fabrication/01-optical-loss-and-test/README.md` → `experiments/programs/pic-fabrication/01-optical-loss-and-test/README.md`
- `quantum/specialties/photonics/pic-fabrication/01-optical-loss-and-test/notes.md` → `experiments/programs/pic-fabrication/01-optical-loss-and-test/notes.md`
- `quantum/specialties/photonics/pic-fabrication/01-optical-loss-and-test/problems.md` → `experiments/programs/pic-fabrication/01-optical-loss-and-test/problems.md`
- `quantum/specialties/photonics/pic-fabrication/01-optical-loss-and-test/solutions.md` → `experiments/programs/pic-fabrication/01-optical-loss-and-test/solutions.md`
- `quantum/specialties/photonics/pic-fabrication/LEARNING-PATHS.md` → `experiments/programs/pic-fabrication/LEARNING-PATHS.md`
- `quantum/specialties/photonics/pic-fabrication/README.md` → `experiments/programs/pic-fabrication/README.md`
- `quantum/specialties/photonics/pic-fabrication/SOURCES.md` → `experiments/programs/pic-fabrication/SOURCES.md`

See [machine-readable manifest](repository-transfer-plan.json) for exact source hashes and byte counts.

## Applied validation

The December 1 migration applied 153 file transfers and reconciled the duplicate
2011 Scholar linear-algebra record in math. All 57 pre-existing dashboard
streams have one current owner; their progress fields and all 48 original
history events were verified unchanged. Math’s existing direct-proofs pause
was additionally indexed without a new study event.

Dashboard streams after reconciliation: physics 34, math 7, quantum 16,
experiments 1. Experiments still has zero recorded runs. The snapshots include
canonical source links and peer navigation; mixed degree routes link their owners.

Validation passed: 51 Python tests, four offline renderer checks, all applicable
agent/configuration checks, peer transfer/hash checks, local Markdown links, and
Git whitespace checks. `docs/repository-transfers.json` preserves per-file source
and destination hashes plus evidence-field fingerprints for the original streams.

Durable originals and a dry-run-by-default rollback script are in
the local migration backup at
`~/Downloads/repository-boundaries-2026-12-01/README.md` (outside the repository).
The rollback refuses later edits. No commit or publication was performed.
