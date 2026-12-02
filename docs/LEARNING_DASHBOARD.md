# Mathematics learning dashboard

Open [the local dashboard](../learning/dashboard.html) to resume the saved math
checkpoint or select a source/path. The builder, template, structured bookmarks
and course catalog are owned by this repo; no peer runtime is imported.
The dashboard follows the peer resume/path/library layout with a red palette in
both light and dark modes and a math-specific saved theme preference. Preserve
that palette when editing `learning/dashboard.template.html`.

## Record and preserve evidence

Save detailed learner evidence in its canonical module or course record first.
Use `python3 tools/learning_dashboard.py record BOOKMARK_ID --note "..."` for an
actual new report, with only reported position fields. Reading/video streams,
printed/PDF pages, report/position/activity dates and unknowns stay separate.
Do not use a check-in to refresh ownership metadata or infer study/mastery.

The December 1 ownership transfer preserves the physics-origin math streams,
including the algebra/optics pause, and adds the existing direct-proofs pause
from the math learner log. Its pending substitution question remains unanswered;
its original October 27 position evidence is distinct from the December 1 report.
No assessment gate or new study event follows from this dashboard creation.

## Maintain the snapshot

Review the affected next action and recommendations within existing shared
capacity. Build with `python3 tools/learning_dashboard.py build`; run the local
configuration and boundary checks and dashboard tests. Edit the template or JSON
sources rather than generated HTML. Peer dashboards are linked for navigation;
the math snapshot does not monitor other repos or provider accounts.

Follow [repository boundaries](REPOSITORY_BOUNDARIES.md) and the local
repository-handoff skill for transfers. Keep the transferred stream's ID,
canonical source, history, assistance, dates and unknowns intact. Rebuild affected
snapshots after moving sources, catalogs or paths.
