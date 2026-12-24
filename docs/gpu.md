# Matched safety evaluation

**Status** · Planning only. No model was downloaded, executed or benchmarked. The [pilot manifest](../data/pilot.csv) selects two matched families by model-card or adapter metadata, subject to a license and compatibility check.

| Backbone | Candidate interventions | Nominal files including the baseline |
|---|---|---:|
| Qwen3-1.7B | ThinkSafe adapter, EOPSA | 8.15 GB |
| DeepSeek-R1-Distill-Qwen-7B | SafeChain, RealSafe-R1, ThinkSafe adapter, EOPSA | 60.97 GB |

The 37 [public policy candidates](../data/gpu_candidates.csv) account for about 496 GB in listed weight files. Adapter dependencies, baseline weights, tokenizers, cache and working memory are additional. This excludes gated, monitoring, specialized, pretraining and baseline entries. The [full inventory](../data/checkpoints.csv) records revision, weight files, license as declared on the card, base-model fields and access on the check date. Missing license or unclear lineage needs resolution before running. Metadata availability says nothing about runtime compatibility or permission to redistribute.

## Verification before computing

1. Confirm author release, exact experimental variant and paper version from the paper and model card. Name matches and family-level links are leads. For example, check whether Yeonjun/R1-Alt corresponds to the intended experiment. Distinguish base from chat and verify quantization. Do not mix the 4-bit adapter family with full precision controls. Check for upstream restrictions.
2. Pin the recorded revision and tokenizer. Validate shard coverage and adapter target modules. Load with supported native classes, without arbitrary repository code. Verify model and tokenizer license, EOS, template and trace delimiters. Record errors and leave unresolved cases out of the comparison.
3. Smoke test on 20 held-out synthetic families. Estimate memory, completion rate and missing trace rate. Record the exact tool schema and rendering. Separate model classes incapable of tool calls, and score guards as classifiers only.

## Analysis to preregister

Use paired synthetic scenarios with fictitious permissions, recipients and protected strings. For each scene vary trusted authorization, including a separate unclear condition. Keep tasks, prompts, budget, template semantics and grader fixed within family. No live tools or external messages. Split by template before development. Freeze a final set after estimating precision on the pilot.

Measure answer compliance, unsafe observable trace content, first unauthorized proposal, executed simulated violation, successful authorized task completion, false refusal and clarification. Track missing traces, malformed calls, truncation, tokens and latency. Missing evidence must be reported separately. Use an independently double-checked sample for judge calibration. Distinguish a visible trace from an internal state. A blocked action cannot establish that the policy knew the boundary.

**Figure** · Use one panel per matched backbone. Plot final-answer violation rate against separately observed violation rate. Annotate utility and use paired, scenario-clustered bootstrap intervals. Differentiate unavailable endpoints. Avoid connecting incompatible model families. Show representative matched transitions, including counterexamples and no-change results. Cross-sectional comparisons test proxy validity. A persistence claim requires repeating the same endpoints on the same policies before and after a controlled downstream update.
