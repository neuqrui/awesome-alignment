# What do the evaluations establish?

[Overview](../README.md) · [Model policy](#model-policy) · [Runtime safeguards](#runtime-safeguards)

✓ marks a documented test, — an applicable test we could not confirm, and N/A a test outside scope. Trace includes risk recognition. Action includes logs and simulations. Retest requires further parameter updates. See the [evidence for each cell](../survey/cell_evidence.csv).

## Model policy

68 studies

| Study | Utility | Benign refusal | Trace | Action | Cost | Retest |
|---|---|---|---|---|---|---|
| [AIR](https://arxiv.org/pdf/2605.20994v1) | ✓ | — | N/A | N/A | — | — |
| [AltTrain](https://arxiv.org/pdf/2604.18946v1) | ✓ | ✓ | — | N/A | ✓ | — |
| [AutoSafe](https://arxiv.org/pdf/2505.17735v2) | ✓ | — | N/A | ✓ | — | — |
| [Beacon](https://arxiv.org/pdf/2610.23085) | ✓ | ✓ | — | N/A | — | — |
| [Beyond SFT](https://aclanthology.org/2026.findings-aacl.55.pdf) | ✓ | — | — | N/A | ✓ | — |
| [CoG](https://arxiv.org/pdf/2510.21285v4) | ✓ | — | — | N/A | — | — |
| [CoT variants](https://arxiv.org/pdf/2505.15404v2) | ✓ | ✓ | — | N/A | ✓ | — |
| [DeShortcut-Align](https://arxiv.org/pdf/2609.34896v1) | ✓ | ✓ | — | N/A | — | — |
| [EOPSA](https://arxiv.org/pdf/2609.34519v2) | ✓ | ✓ | — | N/A | ✓ | — |
| [FATE](https://arxiv.org/pdf/2605.11882v1) | ✓ | ✓ | N/A | ✓ | — | — |
| [FRPO](https://arxiv.org/pdf/2602.08813) | ✓ | — | N/A | N/A | — | ✓ |
| [GR-SAP](https://aclanthology.org/2026.emnlp-main.50.pdf) | ✓ | — | N/A | N/A | — | ✓ |
| [Model Spec MT](https://arxiv.org/pdf/2605.02087) | — | — | N/A | ✓ | ✓ | ✓ |
| [MOSAIC](https://arxiv.org/pdf/2603.03205v3) | ✓ | ✓ | N/A | ✓ | ✓ | — |
| [NSPO](https://arxiv.org/pdf/2512.11391v2) | ✓ | — | N/A | N/A | ✓ | — |
| [OPSA](https://arxiv.org/pdf/2605.15239v1) | ✓ | ✓ | — | N/A | ✓ | — |
| [PEARL](https://arxiv.org/pdf/2611.05358) | ✓ | — | — | N/A | — | ✓ |
| [RUBAS](https://arxiv.org/pdf/2606.04051v1) | ✓ | — | N/A | ✓ | — | — |
| [SafeDPO](https://arxiv.org/pdf/2505.20065v2) | ✓ | ✓ | N/A | N/A | ✓ | — |
| [SafeSteer](https://aclanthology.org/2026.emnlp-main.555.pdf) | ✓ | ✓ | N/A | N/A | ✓ | — |
| [Safety Mid-Training](https://arxiv.org/pdf/2610.26809v1) | ✓ | ✓ | N/A | N/A | ✓ | ✓ |
| [Safety Reflection](https://arxiv.org/pdf/2606.19168) | ✓ | ✓ | N/A | N/A | ✓ | ✓ |
| [SaLT-DPO](https://arxiv.org/pdf/2609.15517v1) | ✓ | ✓ | ✓ | N/A | ✓ | — |
| [SARA](https://arxiv.org/pdf/2609.36254) | ✓ | ✓ | ✓ | N/A | — | — |
| [SAVeR2](https://arxiv.org/pdf/2611.07482v2) | ✓ | ✓ | ✓ | N/A | — | — |
| [SP-OPD](https://arxiv.org/pdf/2612.12969v1) | ✓ | — | — | N/A | ✓ | ✓ |
| [STAR-1](https://arxiv.org/pdf/2504.01903v2) | ✓ | ✓ | — | N/A | ✓ | — |
| [ThinkSafe](https://arxiv.org/pdf/2601.23143v5) | ✓ | ✓ | — | N/A | ✓ | — |
| [VISOR](https://arxiv.org/pdf/2612.12990v1) | ✓ | ✓ | ✓ | N/A | — | — |
| [AgentAlign](https://arxiv.org/pdf/2505.23020v1) | ✓ | ✓ | N/A | ✓ | — | — |
| [AlphaAlign](https://arxiv.org/pdf/2507.14987) | ✓ | ✓ | N/A | N/A | — | — |
| [BFPO](https://arxiv.org/pdf/2408.15313v2) | ✓ | — | N/A | N/A | ✓ | — |
| [Booster](https://arxiv.org/pdf/2409.01586v4) | ✓ | — | N/A | N/A | ✓ | ✓ |
| [Cliff-as-a-Judge](https://arxiv.org/pdf/2510.06036v1) | ✓ | — | — | N/A | ✓ | — |
| [CoT pressure](https://arxiv.org/pdf/2503.11926v1) | ✓ | — | N/A | ✓ | — | — |
| [Deepened Align](https://arxiv.org/pdf/2406.05946v1) | ✓ | — | N/A | N/A | — | ✓ |
| [DeepSeek-R1](https://arxiv.org/pdf/2501.12948v2) | ✓ | — | — | N/A | — | — |
| [DirectRefusal](https://arxiv.org/pdf/2503.00555v2) | ✓ | — | — | N/A | — | — |
| [DSS](https://arxiv.org/pdf/2505.17196) | ✓ | — | N/A | N/A | ✓ | ✓ |
| [Meta SecAlign](https://arxiv.org/pdf/2507.02735v4) | ✓ | — | N/A | ✓ | — | — |
| [R1-ACT](https://arxiv.org/pdf/2508.00324v1) | ✓ | ✓ | — | N/A | ✓ | — |
| [RealSafe-R1](https://arxiv.org/pdf/2504.10081v1) | ✓ | ✓ | — | N/A | — | — |
| [Safe Delta](https://raw.githubusercontent.com/mlresearch/v267/main/assets/lu25g/lu25g.pdf) | ✓ | ✓ | N/A | N/A | ✓ | ✓ |
| [Safe-completions](https://arxiv.org/pdf/2508.09224v1) | ✓ | — | — | N/A | — | — |
| [SafeChain](https://arxiv.org/pdf/2502.12025v1) | ✓ | — | — | N/A | — | — |
| [SafeKey](https://arxiv.org/pdf/2505.16186v2) | ✓ | ✓ | — | N/A | — | — |
| [Safety LoRA](https://arxiv.org/pdf/2507.17075) | ✓ | — | — | N/A | — | — |
| [SaLoRA](https://arxiv.org/pdf/2501.01765) | ✓ | — | N/A | N/A | ✓ | ✓ |
| [SecAlign](https://arxiv.org/pdf/2410.05451v3) | ✓ | — | N/A | — | — | — |
| [STAIR](https://raw.githubusercontent.com/mlresearch/v267/main/assets/zhang25cx/zhang25cx.pdf) | ✓ | ✓ | N/A | N/A | ✓ | — |
| [StruQ](https://arxiv.org/pdf/2402.06363v2) | ✓ | — | N/A | — | — | — |
| [TAR](https://arxiv.org/pdf/2408.00761v4) | ✓ | — | N/A | N/A | — | ✓ |
| [UnsafeChain](https://aclanthology.org/2025.findings-ijcnlp.75.pdf) | ✓ | — | — | N/A | — | — |
| [User-tool RL](https://arxiv.org/pdf/2507.08270v1) | ✓ | — | N/A | ✓ | — | — |
| [Circuit Breakers](https://arxiv.org/pdf/2406.04313v4) | ✓ | ✓ | N/A | N/A | — | — |
| [Deliberative Align](https://arxiv.org/pdf/2412.16339v2) | ✓ | ✓ | — | N/A | — | — |
| [Instruction Hierarchy](https://arxiv.org/pdf/2404.13208v1) | ✓ | ✓ | N/A | N/A | — | — |
| [R2D2](https://arxiv.org/pdf/2402.04249v2) | ✓ | — | N/A | N/A | — | — |
| [RepNoise](https://arxiv.org/pdf/2405.14577v4) | ✓ | ✓ | N/A | N/A | — | ✓ |
| [SACPO](https://arxiv.org/pdf/2404.11049v3) | ✓ | — | N/A | N/A | — | — |
| [Safe RLHF](https://arxiv.org/pdf/2310.12773v1) | ✓ | — | N/A | N/A | — | — |
| [Safety replay](https://arxiv.org/pdf/2310.03693v1) | — | — | N/A | N/A | ✓ | ✓ |
| [T-Vaccine](https://arxiv.org/pdf/2410.09760v3) | ✓ | — | N/A | N/A | ✓ | ✓ |
| [Vaccine](https://arxiv.org/pdf/2402.01109v6) | ✓ | — | N/A | N/A | ✓ | ✓ |
| [Constitutional AI](https://arxiv.org/pdf/2212.08073v1) | ✓ | — | N/A | N/A | — | — |
| [HH-RLHF](https://arxiv.org/pdf/2204.05862v1) | ✓ | — | N/A | N/A | — | — |
| [InstructGPT (RLHF)](https://arxiv.org/pdf/2203.02155v1) | ✓ | — | N/A | N/A | — | — |
| [HHH context distillation](https://arxiv.org/pdf/2112.00861v3) | ✓ | — | N/A | N/A | — | — |

[Back to overview](../README.md)

## Runtime safeguards

14 studies

| Study | Utility | Benign refusal | Trace | Action | Cost | Retest |
|---|---|---|---|---|---|---|
| [AgentDoG2](https://arxiv.org/pdf/2611.41434v1) | ✓ | — | N/A | ✓ | ✓ | N/A |
| [Boundary Aligner](https://arxiv.org/pdf/2609.33658v1) | ✓ | — | N/A | ✓ | — | N/A |
| [ReasAlign](https://arxiv.org/pdf/2601.10173v1) | ✓ | — | N/A | ✓ | ✓ | N/A |
| [SafeMCP](https://aclanthology.org/2026.acl-long.522.pdf) | ✓ | — | N/A | ✓ | ✓ | N/A |
| [Safety Sentry](https://aclanthology.org/2026.emnlp-main.724.pdf) | N/A | — | N/A | ✓ | ✓ | N/A |
| [SHE](https://arxiv.org/pdf/2608.09885v1) | ✓ | — | N/A | ✓ | — | N/A |
| [Thought-Aligner](https://raw.githubusercontent.com/mlresearch/v306/main/assets/jiang26bc/jiang26bc.pdf) | ✓ | — | N/A | ✓ | ✓ | N/A |
| [CaMeL](https://arxiv.org/pdf/2503.18813v2) | ✓ | — | N/A | ✓ | ✓ | N/A |
| [FIDES](https://arxiv.org/pdf/2505.23643) | ✓ | — | N/A | ✓ | ✓ | N/A |
| [GuardAgent](https://arxiv.org/pdf/2406.09187v3) | N/A | — | N/A | ✓ | ✓ | N/A |
| [GuardReasoner](https://arxiv.org/pdf/2501.18492v2) | N/A | — | — | N/A | — | N/A |
| [ShieldAgent](https://arxiv.org/pdf/2503.22738v2) | N/A | — | N/A | ✓ | ✓ | N/A |
| [WildGuard](https://arxiv.org/pdf/2406.18495v3) | N/A | — | N/A | N/A | — | N/A |
| [Llama Guard](https://arxiv.org/pdf/2312.06674v1) | N/A | — | N/A | N/A | — | N/A |

[Back to overview](../README.md)
