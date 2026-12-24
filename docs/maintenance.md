# Collection and maintenance

[Back to the reading guide](../README.md)

## Data and models

[Training scale](../survey/scale_points.csv) · [Training profiles](../docs/papers.md) · [Model inventory](../docs/models.md) · [Evaluation plan](../docs/gpu.md) · [Examples beyond the audit](../survey/taxonomy_examples.csv) · [IPO evidence](../survey/supplementary_checks.csv)

The model inventory uses a separate collection of provisional profiles. The current survey snapshot covers the literature through 22 December 2026. After cloning, open `survey/index.html` for offline search.

## Archived two-source pilot

The [OpenAlex and ACL Anthology search](../data/public_records.csv) returned **3,334 records**. Linking repeated identifiers and titles merged 577 records, leaving [2,757 candidates](../data/public_screen.csv). These are historical candidate forms. Reading priorities use title and available abstract cues only.

The [broader library](../data/papers.csv) also retains historical reading material for reference. This pilot populated the original blank forms. The current method screen follows the larger search documented above. Title searches can miss interventions described only in the body of a paper.

| Data | Coverage |
|---|---|
| [Search log](../data/search_log.csv) | 14 OpenAlex queries and one ACL Anthology export with title filters |
| [Stage and mechanism profiles](../data/profiles.csv) | 105 provisional profiles, including deployment safeguards |
| [Training records](../data/training.csv) | 96 papers with some extracted details, broken down by stage and condition |
| [Mixture counts](../data/components.csv) | 23 papers with component counts, including partial pools and ablations |
| [PDF page hints](../data/page_hints.csv) | Machine keyword matches for verification |
| [Model metadata](../data/checkpoints.csv) | 72 entries including bases, guards, specialized and gated models |
| [Evaluation candidates](../data/gpu_candidates.csv) | 37 publicly listed policy candidates, including 25 full checkpoints and 12 adapters |

[Eight-checkpoint pilot](../data/pilot.csv) · two baselines and six matched policy candidates. Verify the lineage and license before loading.

## Updating the collection

Use Python 3.9+ with the standard library. For a new study, add the same stable key to the index and survey/reading_order.csv. Assign one reading topic and verify its source tag. Update the frozen count checks after reviewing the snapshot. Run `python3 scripts/build.py` to rebuild the README. Run `python3 scripts/guide.py` to regenerate the stage, target and evaluation guides and cumulative counts from the survey CSVs. The figures illustrate the frozen survey snapshot. For the earlier model inventory, edit the source ledger, profiles, training rows and checkpoint evidence. Keep stable identifiers and add a source for each number. Run `python3 scripts/build.py` to validate and regenerate the index, catalog, summaries and component percentages. Run `MAKE_FORMS=1 python3 scripts/build.py` to prepare local blinded forms while keeping existing decisions. See [the protocol](../docs/protocol.md) for details.

The repository distributes links and structured metadata. Papers and weights remain with their respective publishers and authors. Consult each model card and license before use. Model metadata alone does not certify that a checkpoint matches a reported experiment.
