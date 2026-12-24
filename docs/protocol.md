# Evidence protocol

## Survey snapshot

The [review index](../survey/review_map.csv) contains 194 reports across the database and bibliography searches. The [retrieval index](../survey/retrieval_index.csv) and [log](../survey/retrieval_log.csv) preserve coverage limitations. The 5,590 records with author abstracts were triaged by rules, followed by 2,020 individual agent reviews using OpenCode with DeepSeek V4.1 Flash 1214. Five researchers read disjoint batches of the 462 method candidates. Reviewers prioritized evidence of safety gains. The [decision ledger](../survey/method_screen.csv) records 149 inclusions, 254 reserves and 59 exclusions. [Version linkage](../survey/record_linkage.csv) connects these selections to the final reports. The 149 retained records represent 148 distinct reports. Supplementary checks contributed 46 more. The [audit](../survey/corpus_coding.csv) covers 82 selected reports, 37 from screening and 45 from supplementary checks. Use [cell-level evidence](../survey/cell_evidence.csv) to interpret its [denominators](../survey/counts.csv). The protocol below describes the archived pilot and optional replication.

## Scope

The working question asks which decisions safety interventions target and what evaluations observe before and after adaptation. Include reports that change a policy or deploy an external control and measure a safety outcome for that intervention. Keep null and adverse results. Include a diagnostic or benchmark paper if it evaluates its own qualifying intervention. Check whether a probe is intended to change safety behavior. Retain reviews, attack-only studies, generic objectives, unchanged baselines, offline scoring tools and prompt-only advice as background. The audit focuses on text systems. Log multimodal studies separately unless a text arm can be evaluated independently.

## Search and record linkage

Search publications from 2021 through 22 December 2026 in [OpenAlex](https://openalex.org/) and the [ACL Anthology](https://aclanthology.org/). The [log](../data/search_log.csv) lists 14 complete OpenAlex title searches (2,482 hits) and the 21 December Anthology export (852 hits). See [the title filters and checksum](../scripts/anthology.py). Three additional exploratory OpenAlex queries on monitoring, injection defenses and robustness were rate limited. No partial pages from these queries entered the search. Title searches may miss relevant interventions. Coverage checks during query development used the earlier audit, so overlap with that sample is descriptive.

Link the [public records](../data/public_records.csv) by exact arXiv ID without version, DOI, OpenAlex ID, URL or normalized title of at least 12 characters. Normalize titles with lowercase Unicode NFKD and retain letters and numbers. Take the transitive union. The [candidate file](../data/public_screen.csv) preserves the record IDs for each cluster. The wider library contains historical and citation-based leads. Those sources contribute no records or labels to the search. Check authors and versions manually because titles can change or coincide.

## Proposed independent replication

The [reading order](../scripts/build.py) uses title terms and available abstract signals for model, intervention, safety, evaluation and multimodality. All candidates proceed to screening. Readers should retrieve missing abstracts or full texts before deciding. A keyword hit in [page hints](../data/page_hints.csv) can refer to a baseline, bibliography or evaluation split.

1. Freeze the next version of the criteria and log changes. Independently pilot 25 records and discuss ambiguous terms. Revisit pilot decisions after calibration.
2. Generate private forms with `MAKE_FORMS=1 python3 scripts/build.py`. Give each reader only their own file in review/. The forms omit machine priority, old decisions and catalog membership. Two human readers record include, exclude or uncertain at title and abstract stage. Send uncertain records to full text.
3. At full text, reconcile duplicate versions. Record one primary reason per exclusion, a locator and date. Log inaccessible texts separately. Preserve disagreements before consensus or third-reader adjudication. Use the adjudication file for the final decision with a reason. Reading priorities cannot establish reviewer agreement.
4. Report the number assessed at each stage. Compute raw agreement, positive agreement and Cohen’s kappa before adjudication where two independent labels exist. Adjudicate eligibility before updating the audit denominators. Report partial verification explicitly.

## Reading the tables

[Profiles](../data/profiles.csv) cover the historical audit and selected new leads. They are provisional, with the old report-level locator or an initial source page. They do not represent the entire pool. Post means an intervention on a pretrained model and can include weight editing. Post adaptation denotes preserving or restoring behavior during downstream tuning. Post guard records trained monitoring components. Runtime denotes an inference control. Mixed labels preserve more than one phase. An external control can have its own trained weights. The original audit instead codes the intervention as used.

[Training rows](../data/training.csv) separate phases, backbones and alternatives. An objective such as PPO is separate from AdamW. Unknown means unresolved. A missing cell is never zero. A no-policy-fit entry concerns the indexed component only. It makes no claim about auxiliary training. A page locator points to the inspected PDF version. Confirm the traces against final publications before pooling.

For mixture analysis, use [components](../data/components.csv) and retain the denominator, basis, phase, domain and units. The percentages are within a single row. A data source, prompt intent, response safety, task domain and sample origin are different labels. Keep them separate. Never pool a pool size with its filtered subset, repeated rollouts, reward weights, token budgets or separate ablation arms. For example, AlphaAlign adds XSTest after the 3,000 plus 3,000 pool. Do not infer the final prompt distribution. SAVeR² has four model-dependent sizes. EOPSA's 200 × 32 rollout slots do not specify unique prompts.

## Maintenance

Append stable record IDs to sources.csv. Mark absent abstract signals unavailable. Do not infer an arXiv ID from a publisher DOI suffix. Add the query row when extending OpenAlex. Update profiles, training and checkpoints together. Run the build script, inspect cluster changes, then regenerate reviewer forms. The build stops when an old reviewer ID would disappear. Reconcile the version mapping before proceeding. The private review directory is ignored by Git. Version the decision ledger only after removing identifying details.

To repeat the logged title searches online, run `python3 scripts/replay.py`. It creates a time-stamped export in .cache/ and never changes the frozen inputs. Compare new identifiers, scope and query dates before merging a later wave. The local build operates from the materialized signal flags without a network request.

For a compatible local survey checkout, `python3 scripts/sync_survey.py /path/to/survey` copies the candidate snapshot, refreshes the standalone clustering rules, validates the original audit and redraws the flow figure. It requires the survey's CairoSVG environment. Recompile LaTeX separately and update date-specific prose when the search wave changes.
