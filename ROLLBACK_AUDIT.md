# Rollback audit (cd1d1e1 vs fae308e)

This report answers: **What content existed on `fae308e` (post-PR #16) that is not on `cd1d1e1` (current `main` after rollback)?**

## Summary
- Added (lost on rollback): **51** files
- Modified (lost on rollback, unless separately recreated): **3** files
- Renamed/moved (lost on rollback as *moves*): **137** entries
- Deleted (these deletions are *not* present after rollback): **39** files

> Note: `D` entries in this diff mean those files were deleted by `fae308e` relative to `cd1d1e1`. Rolling back *restores* them (because we removed the deleting commit). The key lists for recovery are **Added** and **Modified** (and sometimes Renames if you want the new layout).

## Added (lost on rollback)

Counts by extension:

```json
{
  "": 1,
  "bcf": 1,
  "bib": 1,
  "json": 3,
  "md": 11,
  "pdf": 1,
  "png": 5,
  "tex": 26,
  "xml": 1,
  "zip": 1
}
```

- `PROJECTS.md`
- `meta/decisions/2026-01-ifm-to-dgf-migration.md`
- `projects/decision-geometry-framework/frameworks/01-decision-geometry-master-plan.md`
- `projects/decision-geometry-framework/frameworks/02-foundational-philosophy.md`
- `projects/decision-geometry-framework/frameworks/dgf-article-drafts.md`
- `projects/decision-geometry-framework/papers/dgf/dgf_paper_v0.md`
- `projects/decision-geometry-framework/papers/dgf/the-decision-geometry-framework.md`
- `projects/experiments/inbox/diagnostic_decision_geometry_framework_dgf.md`
- `projects/experiments/inbox/workshop_decision_geometry_framework_dgf.md`
- `projects/perceptual-shadows/papers/v4/README.md`
- `projects/perceptual-shadows/papers/v4/appendices/A-math.tex`
- `projects/perceptual-shadows/papers/v4/appendices/B-robustness.tex`
- `projects/perceptual-shadows/papers/v4/appendices/C-legacy-v3.tex`
- `projects/perceptual-shadows/papers/v4/appendices/Z-discursive_endnotes.tex`
- `projects/perceptual-shadows/papers/v4/appendices/legacy_v3/01_genealogy.tex`
- `projects/perceptual-shadows/papers/v4/appendices/legacy_v3/02_dimensional_time.tex`
- `projects/perceptual-shadows/papers/v4/appendices/legacy_v3/03_mof_moframes.tex`
- `projects/perceptual-shadows/papers/v4/appendices/legacy_v3/04_perceptual_shadows.tex`
- `projects/perceptual-shadows/papers/v4/appendices/legacy_v3/05_superbraid.tex`
- `projects/perceptual-shadows/papers/v4/appendices/legacy_v3/06_historiography.tex`
- `projects/perceptual-shadows/papers/v4/appendices/legacy_v3/07_implications.tex`
- `projects/perceptual-shadows/papers/v4/appendices/legacy_v3/08_projection_first.tex`
- `projects/perceptual-shadows/papers/v4/appendices/legacy_v3/09_conclusion.tex`
- `projects/perceptual-shadows/papers/v4/appendices/legacy_v3/10_math_appendix.tex`
- `projects/perceptual-shadows/papers/v4/build/main.bcf`
- `projects/perceptual-shadows/papers/v4/build/main.pdf`
- `projects/perceptual-shadows/papers/v4/build/main.run.xml`
- `projects/perceptual-shadows/papers/v4/config_snapshot.json`
- `projects/perceptual-shadows/papers/v4/figures/from_notebook/20260118_142130__cell11.png`
- `projects/perceptual-shadows/papers/v4/figures/from_notebook/20260118_142130__cell17.png`
- `projects/perceptual-shadows/papers/v4/figures/from_notebook/20260118_142130__cell19.png`
- `projects/perceptual-shadows/papers/v4/figures/from_notebook/20260118_142130__embedding_baseline.png`
- `projects/perceptual-shadows/papers/v4/figures/from_notebook/20260118_142130__embedding_incident.png`
- `projects/perceptual-shadows/papers/v4/latexmkrc`
- `projects/perceptual-shadows/papers/v4/main.tex`
- `projects/perceptual-shadows/papers/v4/params.json`
- `projects/perceptual-shadows/papers/v4/perceptual_shadows_v4_scaffold_modern_citations (1).zip`
- `projects/perceptual-shadows/papers/v4/preamble.tex`
- `projects/perceptual-shadows/papers/v4/references.bib`
- `projects/perceptual-shadows/papers/v4/references.tex`
- `projects/perceptual-shadows/papers/v4/run.json`
- `projects/perceptual-shadows/papers/v4/sections/01_introduction.tex`
- `projects/perceptual-shadows/papers/v4/sections/02_observability_space.tex`
- `projects/perceptual-shadows/papers/v4/sections/03_methods_field_construction.tex`
- `projects/perceptual-shadows/papers/v4/sections/04_perceptual_shadow_projection.tex`
- `projects/perceptual-shadows/papers/v4/sections/05_results.tex`
- `projects/perceptual-shadows/papers/v4/sections/06_interpretation_navigation_fails.tex`
- `projects/perceptual-shadows/papers/v4/sections/07_local_surrogates.tex`
- `projects/perceptual-shadows/papers/v4/sections/08_discussion_limits.tex`
- `projects/perceptual-shadows/papers/v4/sections/09_conclusion.tex`
- `projects/structural-observability-theory/antipatterns/patterns/dgf_anti_patterns_structural_failure_modes.md`

## Modified (lost on rollback)

These files differ between the two commits. If changes are important, recover via cherry-pick or patch.

- `CONTEXT.md`
- `projects/decision-geometry-framework/README.md`
- `projects/decision-geometry-framework/RENAMING.md`

## Renamed / moved (lost on rollback as relocation)

These are content-equivalent moves in the reorg branch. Rolling back reverts the moves.

- `docs/frameworks/01-executive-presentation.md` → `projects/decision-geometry-framework/frameworks/01-executive-presentation.md` (R100)
- `docs/frameworks/01-implementation-checklist.md` → `projects/decision-geometry-framework/frameworks/01-implementation-checklist.md` (R100)
- `docs/frameworks/01-integrated-forces-master-plan.md` → `projects/decision-geometry-framework/frameworks/01-integrated-forces-master-plan.md` (R100)
- `docs/frameworks/01-thought-leadership-strategy.md` → `projects/decision-geometry-framework/frameworks/01-thought-leadership-strategy.md` (R100)
- `docs/frameworks/02-github-repository-readme.md` → `projects/decision-geometry-framework/frameworks/02-github-repository-readme.md` (R100)
- `docs/frameworks/02-maturity-scorecard.md` → `projects/decision-geometry-framework/frameworks/02-maturity-scorecard.md` (R100)
- `docs/frameworks/03-policy-suite-overview.md` → `projects/decision-geometry-framework/frameworks/03-policy-suite-overview.md` (R100)
- `docs/frameworks/ifm-article-drafts.md` → `projects/decision-geometry-framework/frameworks/ifm-article-drafts.md` (R100)
- `docs/frameworks/ifm-visual-diagram.md` → `projects/decision-geometry-framework/frameworks/ifm-visual-diagram.md` (R100)
- `originals/ifm-article-drafts.md` → `projects/decision-geometry-framework/originals/ifm-article-drafts.md` (R100)
- `assets/diagrams/ifm-visual-diagram.html` → `projects/decision-geometry-framework/originals/ifm-visual-diagram.html` (R100)
- `docs/papers/ifm/structural-observability-and-the-integrated-forces-model-ifm-synthesis-of-theory-history-and-operational-practice.md` → `projects/decision-geometry-framework/papers/ifm/structural-observability-and-the-integrated-forces-model-ifm-synthesis-of-theory-history-and-operational-practice.md` (R100)
- `docs/papers/ifm/the-integrated-forces-model.md` → `projects/decision-geometry-framework/papers/ifm/the-integrated-forces-model.md` (R100)
- `docs/papers/ifm/the-thermodynamics-of-governance-structural-observability-the-integrated-forces-model-and-the-entropic-nature-of-command.md` → `projects/decision-geometry-framework/papers/ifm/the-thermodynamics-of-governance-structural-observability-the-integrated-forces-model-and-the-entropic-nature-of-command.md` (R100)
- `docs/papers/integrated-forces-model/ifm_paper_v0.md` → `projects/decision-geometry-framework/papers/integrated-forces-model/ifm_paper_v0.md` (R100)
- `docs/papers/concepts/dimensionality-resolution-and-structural-observability-toward-an-epistemology-of-entropic-surfaces.md` → `projects/experiments/concepts/dimensionality-resolution-and-structural-observability-toward-an-epistemology-of-entropic-surfaces.md` (R100)
- `docs/papers/concepts/entropic-manifolds-and-structural-observability.md` → `projects/experiments/concepts/entropic-manifolds-and-structural-observability.md` (R100)
- `docs/papers/concepts/family-letter-how-i-think-about-life-choice-and-relationships.md` → `projects/experiments/concepts/family-letter-how-i-think-about-life-choice-and-relationships.md` (R100)
- `docs/papers/concepts/the-geometry-of-human-thought.md` → `projects/experiments/concepts/the-geometry-of-human-thought.md` (R100)
- `"docs/papers/inbox/Structural Observability Research \342\200\223 Working Memo.md"` → `"projects/experiments/inbox/Structural Observability Research \342\200\223 Working Memo.md"` (R100)
- `docs/papers/inbox/diagnostic_abstraction_mobility.md` → `projects/experiments/inbox/diagnostic_abstraction_mobility.md` (R100)
- `docs/papers/inbox/diagnostic_curvature_and_perceptual_shadows.md` → `projects/experiments/inbox/diagnostic_curvature_and_perceptual_shadows.md` (R100)
- `docs/papers/inbox/diagnostic_decision_string_theory.md` → `projects/experiments/inbox/diagnostic_decision_string_theory.md` (R100)
- `docs/papers/inbox/diagnostic_integrated_forces_model_ifm.md` → `projects/experiments/inbox/diagnostic_integrated_forces_model_ifm.md` (R100)
- `docs/papers/inbox/diagnostic_mesh_coherence.md` → `projects/experiments/inbox/diagnostic_mesh_coherence.md` (R100)
- `docs/papers/inbox/diagnostic_mutual_observability_field_mof.md` → `projects/experiments/inbox/diagnostic_mutual_observability_field_mof.md` (R100)
- `docs/papers/inbox/diagnostic_navigability.md` → `projects/experiments/inbox/diagnostic_navigability.md` (R100)
- `docs/papers/inbox/diagnostic_post_sacrificial_systems_theory_psst.md` → `projects/experiments/inbox/diagnostic_post_sacrificial_systems_theory_psst.md` (R100)
- `docs/papers/inbox/diagnostic_projection_discipline.md` → `projects/experiments/inbox/diagnostic_projection_discipline.md` (R100)
- `docs/papers/inbox/diagnostic_structural_observability.md` → `projects/experiments/inbox/diagnostic_structural_observability.md` (R100)
- `docs/papers/inbox/organizational_curvature_budgets.md` → `projects/experiments/inbox/organizational_curvature_budgets.md` (R100)
- `docs/papers/inbox/project_catalog_docs.md` → `projects/experiments/inbox/project_catalog_docs.md` (R100)
- `docs/papers/inbox/whitepaper_projection_discipline.md` → `projects/experiments/inbox/whitepaper_projection_discipline.md` (R100)
- `docs/papers/inbox/workshop_abstraction_mobility.md` → `projects/experiments/inbox/workshop_abstraction_mobility.md` (R100)
- `docs/papers/inbox/workshop_curvature_and_perceptual_shadows.md` → `projects/experiments/inbox/workshop_curvature_and_perceptual_shadows.md` (R100)
- `docs/papers/inbox/workshop_decision_string_theory.md` → `projects/experiments/inbox/workshop_decision_string_theory.md` (R100)
- `docs/papers/inbox/workshop_integrated_forces_model_ifm.md` → `projects/experiments/inbox/workshop_integrated_forces_model_ifm.md` (R100)
- `docs/papers/inbox/workshop_mesh_coherence.md` → `projects/experiments/inbox/workshop_mesh_coherence.md` (R100)
- `docs/papers/inbox/workshop_mutual_observability_field_mof.md` → `projects/experiments/inbox/workshop_mutual_observability_field_mof.md` (R100)
- `docs/papers/inbox/workshop_navigability.md` → `projects/experiments/inbox/workshop_navigability.md` (R100)
- `docs/papers/inbox/workshop_post_sacrificial_systems_theory_psst.md` → `projects/experiments/inbox/workshop_post_sacrificial_systems_theory_psst.md` (R100)
- `docs/papers/inbox/workshop_projection_discipline.md` → `projects/experiments/inbox/workshop_projection_discipline.md` (R100)
- `docs/papers/inbox/workshop_structural_observability.md` → `projects/experiments/inbox/workshop_structural_observability.md` (R100)
- `originals/Chamberlain and Churchill.doc` → `projects/historiography/originals/Chamberlain and Churchill.doc` (R100)
- `originals/interwar paper 1(1).pages` → `projects/historiography/originals/interwar paper 1(1).pages` (R100)
- `originals/FinOps Scenario Planning_ Infrastructure & Software Spend.md` → `projects/ops/finops/FinOps Scenario Planning_ Infrastructure & Software Spend.md` (R100)
- `originals/FinOps Scenarios_ Math Companion.md` → `projects/ops/finops/FinOps Scenarios_ Math Companion.md` (R100)
- `docs/papers/perceptual-shadows/v4/README.md` → `projects/perceptual-shadows/latex/README.md` (R100)
- `docs/papers/perceptual-shadows/v4/appendices/A-math.tex` → `projects/perceptual-shadows/latex/appendices/A-math.tex` (R100)
- `docs/papers/perceptual-shadows/v4/appendices/B-robustness.tex` → `projects/perceptual-shadows/latex/appendices/B-robustness.tex` (R100)
- `docs/papers/perceptual-shadows/v4/appendices/C-legacy-v3.tex` → `projects/perceptual-shadows/latex/appendices/C-legacy-v3.tex` (R100)
- `docs/papers/perceptual-shadows/v4/appendices/Z-discursive_endnotes.tex` → `projects/perceptual-shadows/latex/appendices/Z-discursive_endnotes.tex` (R100)
- `docs/papers/perceptual-shadows/v4/appendices/legacy_v3/01_genealogy.tex` → `projects/perceptual-shadows/latex/appendices/legacy_v3/01_genealogy.tex` (R100)
- `docs/papers/perceptual-shadows/v4/appendices/legacy_v3/02_dimensional_time.tex` → `projects/perceptual-shadows/latex/appendices/legacy_v3/02_dimensional_time.tex` (R100)
- `docs/papers/perceptual-shadows/v4/appendices/legacy_v3/03_mof_moframes.tex` → `projects/perceptual-shadows/latex/appendices/legacy_v3/03_mof_moframes.tex` (R100)
- `docs/papers/perceptual-shadows/v4/appendices/legacy_v3/04_perceptual_shadows.tex` → `projects/perceptual-shadows/latex/appendices/legacy_v3/04_perceptual_shadows.tex` (R100)
- `docs/papers/perceptual-shadows/v4/appendices/legacy_v3/05_superbraid.tex` → `projects/perceptual-shadows/latex/appendices/legacy_v3/05_superbraid.tex` (R100)
- `docs/papers/perceptual-shadows/v4/appendices/legacy_v3/06_historiography.tex` → `projects/perceptual-shadows/latex/appendices/legacy_v3/06_historiography.tex` (R100)
- `docs/papers/perceptual-shadows/v4/appendices/legacy_v3/07_implications.tex` → `projects/perceptual-shadows/latex/appendices/legacy_v3/07_implications.tex` (R100)
- `docs/papers/perceptual-shadows/v4/appendices/legacy_v3/08_projection_first.tex` → `projects/perceptual-shadows/latex/appendices/legacy_v3/08_projection_first.tex` (R100)
- `docs/papers/perceptual-shadows/v4/appendices/legacy_v3/09_conclusion.tex` → `projects/perceptual-shadows/latex/appendices/legacy_v3/09_conclusion.tex` (R100)
- `docs/papers/perceptual-shadows/v4/appendices/legacy_v3/10_math_appendix.tex` → `projects/perceptual-shadows/latex/appendices/legacy_v3/10_math_appendix.tex` (R100)
- `docs/papers/perceptual-shadows/v4/build/main.bcf` → `projects/perceptual-shadows/latex/build/main.bcf` (R100)
- `docs/papers/perceptual-shadows/v4/build/main.pdf` → `projects/perceptual-shadows/latex/build/main.pdf` (R100)
- `docs/papers/perceptual-shadows/v4/build/main.run.xml` → `projects/perceptual-shadows/latex/build/main.run.xml` (R100)
- `docs/papers/perceptual-shadows/v4/config_snapshot.json` → `projects/perceptual-shadows/latex/config_snapshot.json` (R100)
- `docs/papers/perceptual-shadows/v4/figures/from_notebook/20260118_142130__cell11.png` → `projects/perceptual-shadows/latex/figures/from_notebook/20260118_142130__cell11.png` (R100)
- `docs/papers/perceptual-shadows/v4/figures/from_notebook/20260118_142130__cell17.png` → `projects/perceptual-shadows/latex/figures/from_notebook/20260118_142130__cell17.png` (R100)
- `docs/papers/perceptual-shadows/v4/figures/from_notebook/20260118_142130__cell19.png` → `projects/perceptual-shadows/latex/figures/from_notebook/20260118_142130__cell19.png` (R100)
- `docs/papers/perceptual-shadows/v4/figures/from_notebook/20260118_142130__embedding_baseline.png` → `projects/perceptual-shadows/latex/figures/from_notebook/20260118_142130__embedding_baseline.png` (R100)
- `docs/papers/perceptual-shadows/v4/figures/from_notebook/20260118_142130__embedding_incident.png` → `projects/perceptual-shadows/latex/figures/from_notebook/20260118_142130__embedding_incident.png` (R100)
- `docs/papers/perceptual-shadows/v4/latexmkrc` → `projects/perceptual-shadows/latex/latexmkrc` (R100)
- `docs/papers/perceptual-shadows/v4/main.tex` → `projects/perceptual-shadows/latex/main.tex` (R100)
- `docs/papers/perceptual-shadows/v4/params.json` → `projects/perceptual-shadows/latex/params.json` (R100)
- `docs/papers/perceptual-shadows/v4/perceptual_shadows_v4_scaffold_modern_citations (1).zip` → `projects/perceptual-shadows/latex/perceptual_shadows_v4_scaffold_modern_citations (1).zip` (R100)
- `docs/papers/perceptual-shadows/v4/preamble.tex` → `projects/perceptual-shadows/latex/preamble.tex` (R100)
- `docs/papers/perceptual-shadows/v4/references.bib` → `projects/perceptual-shadows/latex/references.bib` (R100)
- `docs/papers/perceptual-shadows/v4/references.tex` → `projects/perceptual-shadows/latex/references.tex` (R100)
- `docs/papers/perceptual-shadows/v4/run.json` → `projects/perceptual-shadows/latex/run.json` (R100)
- `docs/papers/perceptual-shadows/v4/sections/01_introduction.tex` → `projects/perceptual-shadows/latex/sections/01_introduction.tex` (R100)
- `docs/papers/perceptual-shadows/v4/sections/02_observability_space.tex` → `projects/perceptual-shadows/latex/sections/02_observability_space.tex` (R100)
- `docs/papers/perceptual-shadows/v4/sections/03_methods_field_construction.tex` → `projects/perceptual-shadows/latex/sections/03_methods_field_construction.tex` (R100)
- `docs/papers/perceptual-shadows/v4/sections/04_perceptual_shadow_projection.tex` → `projects/perceptual-shadows/latex/sections/04_perceptual_shadow_projection.tex` (R100)
- `docs/papers/perceptual-shadows/v4/sections/05_results.tex` → `projects/perceptual-shadows/latex/sections/05_results.tex` (R100)
- `docs/papers/perceptual-shadows/v4/sections/06_interpretation_navigation_fails.tex` → `projects/perceptual-shadows/latex/sections/06_interpretation_navigation_fails.tex` (R100)
- `docs/papers/perceptual-shadows/v4/sections/07_local_surrogates.tex` → `projects/perceptual-shadows/latex/sections/07_local_surrogates.tex` (R100)
- `docs/papers/perceptual-shadows/v4/sections/08_discussion_limits.tex` → `projects/perceptual-shadows/latex/sections/08_discussion_limits.tex` (R100)
- `docs/papers/perceptual-shadows/v4/sections/09_conclusion.tex` → `projects/perceptual-shadows/latex/sections/09_conclusion.tex` (R100)
- `docs/papers/perceptual-shadows/README.md` → `projects/perceptual-shadows/papers/README.md` (R100)
- `docs/papers/perceptual-shadows-curvature/curvature_and_perceptual_shadows_paper_v0.md` → `projects/perceptual-shadows/papers/curvature/curvature_and_perceptual_shadows_paper_v0.md` (R100)
- `docs/papers/perceptual-shadows/perceptual-shadow-and-dimensional-time-long-form-pub.md` → `projects/perceptual-shadows/papers/perceptual-shadow-and-dimensional-time-long-form-pub.md` (R100)
- `docs/papers/perceptual-shadows/perceptual-shadow-and-dimensional-time.md` → `projects/perceptual-shadows/papers/perceptual-shadow-and-dimensional-time.md` (R100)
- `docs/papers/perceptual-shadows/perceptual-shadow-dimensional-time-and-the-quiet-cost-of-seeing.md` → `projects/perceptual-shadows/papers/perceptual-shadow-dimensional-time-and-the-quiet-cost-of-seeing.md` (R100)
- `docs/papers/perceptual-shadows/perceptual-shadows-noise-as-a-mutual-observability-field-in-complex-systems.md` → `projects/perceptual-shadows/papers/perceptual-shadows-noise-as-a-mutual-observability-field-in-complex-systems.md` (R100)
- `docs/papers/perceptual-shadows/perceptual_shadows_and_hartmann_informal_synthesis_and_reflection.md` → `projects/perceptual-shadows/papers/perceptual_shadows_and_hartmann_informal_synthesis_and_reflection.md` (R100)
- `docs/papers/perceptual-shadows/perceptual_shadows_v4_scaffold_modern_citations (1).zip` → `projects/perceptual-shadows/papers/perceptual_shadows_v4_scaffold_modern_citations (1).zip` (R100)
- `antipatterns/case-studies/observability_failures_in_historical_systems.md` → `projects/structural-observability-theory/antipatterns/case-studies/observability_failures_in_historical_systems.md` (R100)
- `antipatterns/patterns/ifm_anti_patterns_structural_failure_modes.md` → `projects/structural-observability-theory/antipatterns/patterns/ifm_anti_patterns_structural_failure_modes.md` (R100)
- `bibliography/README.md` → `projects/structural-observability-theory/bibliography/README.md` (R100)
- `controls/README.md` → `projects/structural-observability-theory/controls/README.md` (R100)
- `docs/notes/Distributed_Knowledge_Mesh_Architecture.md` → `projects/structural-observability-theory/notes/Distributed_Knowledge_Mesh_Architecture.md` (R100)
- `docs/notes/Distributed_Knowledge_Mesh_Architecture.md.rtf` → `projects/structural-observability-theory/notes/Distributed_Knowledge_Mesh_Architecture.md.rtf` (R100)
- `docs/notes/canonical_framework_compendium_structural_observability_program.md` → `projects/structural-observability-theory/notes/canonical_framework_compendium_structural_observability_program.md` (R100)
- `docs/notes/foundations_of_structural_observability_canonical_draft_v_0.md` → `projects/structural-observability-theory/notes/foundations_of_structural_observability_canonical_draft_v_0.md` (R100)
- `docs/notes/framework_audit_via_abstraction_mobility_iteration_2_ontology_flagged.md` → `projects/structural-observability-theory/notes/framework_audit_via_abstraction_mobility_iteration_2_ontology_flagged.md` (R100)
- `docs/notes/mof_patch_addendum_field_induction_and_projection_discipline.md` → `projects/structural-observability-theory/notes/mof_patch_addendum_field_induction_and_projection_discipline.md` (R100)
- `docs/notes/ontology_compliance_checklist_structural_observability.md` → `projects/structural-observability-theory/notes/ontology_compliance_checklist_structural_observability.md` (R100)
- `docs/notes/ps_v_4_experiment_aligned.md` → `projects/structural-observability-theory/notes/ps_v_4_experiment_aligned.md` (R100)
- `docs/notes/readme.md` → `projects/structural-observability-theory/notes/readme.md` (R100)
- `docs/papers/abstraction-mobility/abstraction_mobility_paper_v0.md` → `projects/structural-observability-theory/papers/abstraction-mobility/abstraction_mobility_paper_v0.md` (R100)
- `docs/papers/decision-string-theory/abstraction_mobility_and_organizational_coherence.md` → `projects/structural-observability-theory/papers/decision-string-theory/abstraction_mobility_and_organizational_coherence.md` (R100)
- `docs/papers/decision-string-theory/annotated-bibliography-decision-string-theory.md` → `projects/structural-observability-theory/papers/decision-string-theory/annotated-bibliography-decision-string-theory.md` (R100)
- `docs/papers/decision-string-theory/decision-string-theory-toward-a-coherent-trajectory-framework-1-0.md` → `projects/structural-observability-theory/papers/decision-string-theory/decision-string-theory-toward-a-coherent-trajectory-framework-1-0.md` (R100)
- `docs/papers/decision-string-theory/decision-trajectories-and-the-geometry-of-intuition-a-time-extended-model-of-decision-making-under-partial-observability.md` → `projects/structural-observability-theory/papers/decision-string-theory/decision-trajectories-and-the-geometry-of-intuition-a-time-extended-model-of-decision-making-under-partial-observability.md` (R100)
- `docs/papers/decision-string-theory/decision_strings_analogy_and_structural_observability_a_position_paper.md` → `projects/structural-observability-theory/papers/decision-string-theory/decision_strings_analogy_and_structural_observability_a_position_paper.md` (R100)
- `docs/papers/decision-string-theory/decision_strings_analogy_and_structural_observability_a_position_paper_v2.md` → `projects/structural-observability-theory/papers/decision-string-theory/decision_strings_analogy_and_structural_observability_a_position_paper_v2.md` (R100)
- `docs/papers/decision-string-theory/deep_audit_v_1_abstraction_ladders_mesh_coherence_and_navigability_across_the_nickens_frameworks.md` → `projects/structural-observability-theory/papers/decision-string-theory/deep_audit_v_1_abstraction_ladders_mesh_coherence_and_navigability_across_the_nickens_frameworks.md` (R100)
- `docs/papers/decision-string-theory/framework_audit_via_abstraction_mobility.md` → `projects/structural-observability-theory/papers/decision-string-theory/framework_audit_via_abstraction_mobility.md` (R100)
- `docs/papers/decision-string-theory/structural-observability-and-decision-string-theory-a-methodology-for-complex-socio-technical-systems-initial-applied-pl.md` → `projects/structural-observability-theory/papers/decision-string-theory/structural-observability-and-decision-string-theory-a-methodology-for-complex-socio-technical-systems-initial-applied-pl.md` (R100)
- `docs/papers/decision-strings/decision_string_theory_paper_v0.md` → `projects/structural-observability-theory/papers/decision-strings/decision_string_theory_paper_v0.md` (R100)
- `docs/papers/lemmas/abstraction_error_and_navigability_lemma_v0.md` → `projects/structural-observability-theory/papers/lemmas/abstraction_error_and_navigability_lemma_v0.md` (R100)
- `docs/papers/mesh-coherence/mesh_coherence_paper_v0.md` → `projects/structural-observability-theory/papers/mesh-coherence/mesh_coherence_paper_v0.md` (R100)
- `docs/papers/navigability/navigability_paper_v0.md` → `projects/structural-observability-theory/papers/navigability/navigability_paper_v0.md` (R100)
- `docs/papers/post-sacrificial-systems/psst_paper_v0.md` → `projects/structural-observability-theory/papers/post-sacrificial-systems/psst_paper_v0.md` (R100)
- `docs/papers/projection-discipline/projection_discipline_paper_v0.md` → `projects/structural-observability-theory/papers/projection-discipline/projection_discipline_paper_v0.md` (R100)
- `docs/papers/structural-observability/structural-observability-and-the-problem-of-interpretation-in-complex-systems.md` → `projects/structural-observability-theory/papers/structural-observability/structural-observability-and-the-problem-of-interpretation-in-complex-systems.md` (R100)
- `docs/papers/structural-observability/structural-observability-for-complexity.md` → `projects/structural-observability-theory/papers/structural-observability/structural-observability-for-complexity.md` (R100)
- `docs/papers/structural-observability/structural-observability-framework-v1-2.md` → `projects/structural-observability-theory/papers/structural-observability/structural-observability-framework-v1-2.md` (R100)
- `docs/papers/structural-observability/structural-observability-research-program.md` → `projects/structural-observability-theory/papers/structural-observability/structural-observability-research-program.md` (R100)
- `docs/papers/structural-observability/structural-relativity-and-the-geometry-of-information-mutual-observability-fields-as-a-bridge-from-incompleteness-to-gen.md` → `projects/structural-observability-theory/papers/structural-observability/structural-relativity-and-the-geometry-of-information-mutual-observability-fields-as-a-bridge-from-incompleteness-to-gen.md` (R100)
- `docs/papers/structural-observability/structural-relativity-and-the-geometry-of-information.md` → `projects/structural-observability-theory/papers/structural-observability/structural-relativity-and-the-geometry-of-information.md` (R100)
- `docs/papers/structural-observability/structural_observability_paper_v0.md` → `projects/structural-observability-theory/papers/structural-observability/structural_observability_paper_v0.md` (R100)
- `docs/papers/structural-observability/the-genealogy-of-observability-failure.md` → `projects/structural-observability-theory/papers/structural-observability/the-genealogy-of-observability-failure.md` (R100)
- `docs/papers/structural-observability/the-quantified-fog-an-information-theoretic-primer-for-structural-observability.md` → `projects/structural-observability-theory/papers/structural-observability/the-quantified-fog-an-information-theoretic-primer-for-structural-observability.md` (R100)
- `docs/papers/theory/The Topology of Mutual Observability.pdf` → `projects/structural-observability-theory/papers/theory/The Topology of Mutual Observability.pdf` (R100)
- `docs/papers/theory/perceptual_shadows.pdf` → `projects/structural-observability-theory/papers/theory/perceptual_shadows.pdf` (R100)
- `docs/papers/theory/prereads/structural_observability.md` → `projects/structural-observability-theory/papers/theory/prereads/structural_observability.md` (R100)

## Deleted on fae308e (NOT lost; rollback brings these back)

- `"docs/papers/Structural Observability \342\200\224 Mathematical Foundations.md"`
- `assets/diagrams/Gemini_Generated_Image_3owtwh3owtwh3owt.png`
- `assets/diagrams/Gemini_Generated_Image_8cyu8z8cyu8z8cyu (1).png`
- `assets/diagrams/Gemini_Generated_Image_8cyu8z8cyu8z8cyu.png`
- `assets/diagrams/Gemini_Generated_Image_vae4pmvae4pmvae4.png`
- `assets/diagrams/Gemini_Generated_Image_vavvo5vavvo5vavv.png`
- `docs/README.md`
- `docs/_assets/diagrams/ifm-visual-diagram.html`
- `docs/archive/chamberlain-and-churchill.md`
- `docs/archive/interwar-paper-1-1.md`
- `docs/archive/mil-doctrine-2-word.md`
- `docs/archive/mil-doctrine-word.md`
- `docs/archive/military-innovation.md`
- `docs/frameworks/02-foundational-philosophy.md`
- `docs/papers/archive/inbox-demotions/20260120-031758/lemma_on_abstraction_error_and_navigability.md`
- `docs/papers/archive/inbox-demotions/20260120-031758/whitepaper_abstraction_mobility.md`
- `docs/papers/archive/inbox-demotions/20260120-031758/whitepaper_curvature_and_perceptual_shadows.md`
- `docs/papers/archive/inbox-demotions/20260120-031758/whitepaper_decision_string_theory.md`
- `docs/papers/archive/inbox-demotions/20260120-031758/whitepaper_integrated_forces_model_ifm.md`
- `docs/papers/archive/inbox-demotions/20260120-031758/whitepaper_mesh_coherence.md`
- `docs/papers/archive/inbox-demotions/20260120-031758/whitepaper_navigability.md`
- `docs/papers/archive/inbox-demotions/20260120-031758/whitepaper_post_sacrificial_systems_theory.md`
- `docs/papers/archive/inbox-demotions/20260120-031758/whitepaper_structural_observability.md`
- `docs/papers/bibliography/annotated-bibliography-rand-systems-analysis-and-the-computational-management-of-uncertainty.md`
- `docs/papers/org_curve_budgets_v2.md`
- `docs/papers/structural_observability_theory.md`
- `docs/reference/math/2025-07-21-Cayley-Hamilton.pdf`
- `docs/reference/math/2025-07-26-Fundamental-Theorem-of-Algebra.pdf`
- `docs/reference/math/2026-01-02-Polynomial-Approximation.pdf`
- `docs/reference/math/2026-01-09-Faa-Di-Bruno.pdf`
- `exploratory/README.md`
- `framework/README.md`
- `latex_working/README.md`
- `meta-historiography/README.md`
- `observability/README.md`
- `ops/README.md`
- `originals/README.md`
- `originals/ifm-visual-diagram.html`
- `originals/perceptual_shadows_with_genealogy_compiled_package.zip`
