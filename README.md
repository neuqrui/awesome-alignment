# Awesome Safety Alignment

![From Safe Answers to Safe Actions. A policy proposes an action, a guard decides whether it can execute, and execution changes the environment.](assets/banner.png)

<p align="center">
  <strong>A survey of safety alignment across language models, reasoning models and agents</strong>
</p>
<p align="center">
  <a href="assets/framework.png"><img src="https://img.shields.io/badge/Decision-Framework-2354B9?style=for-the-badge&amp;logo=diagramsdotnet&amp;logoColor=white" alt="Decision framework"></a>
  <a href="assets/landscape.png"><img src="https://img.shields.io/badge/3D-Taxonomy-00796E?style=for-the-badge&amp;logo=bookstack&amp;logoColor=white" alt="3D taxonomy"></a>
  <a href="#evaluation-audit"><img src="https://img.shields.io/badge/Evaluation-Audit-6842AD?style=for-the-badge&amp;logo=checkmarx&amp;logoColor=white" alt="Evaluation audit"></a>
</p>
<p align="center">
  <a href="https://github.com/neuqrui/awesome-alignment/stargazers"><img src="https://img.shields.io/github/stars/neuqrui/awesome-alignment?style=flat-square&amp;logo=github&amp;color=F2BA25" alt="GitHub stars"></a>
  <a href="#table-of-contents"><img src="assets/icons/papers.svg" alt="477 indexed studies"></a>
  <a href="#evaluation-audit"><img src="assets/icons/audit.svg" alt="285 policy studies"></a>
  <a href="https://github.com/neuqrui/awesome-alignment/commits/main/"><img src="https://img.shields.io/github/last-commit/neuqrui/awesome-alignment?style=flat-square&amp;label=Last%20update&amp;color=6341AD" alt="Last update"></a>
</p>

**[Foundations](#foundations) · [Model alignment](#model-alignment) · [Agent policies](#agent-policies) · [Runtime safeguards](#runtime-safeguards) · [Safety retention](#safety-retention) · [Evaluation audit](#evaluation-audit)**

> **Safety alignment should be evaluated at the level of decisions, and its effectiveness should be tracked across both execution contexts and model updates.**

Evaluating only final answers leaves reasoning, execution, and lifecycle risks unobserved. We formalize **decision safety** across four layers—policy proposals, guarded execution, trajectory outcomes, and cross-update persistence—and organize 477 studies by *What* is aligned, *How* safety is enforced, and *When* protection acts.

| Question | What to look for | Start here |
|---|---|---|
| **What is aligned?** | A response, a reasoning trace, a tool call or an entire trajectory | [SaLT-DPO](#direct-preference-optimization) · [FATE](#rewards-for-multi-step-behavior) |
| **How is safety achieved?** | A learned policy can avoid a violation. A runtime safeguard can prevent its execution. | [VISOR](#reward-learning-and-reinforcement-learning) · [CaMeL](#tool-access-and-information-flow) |
| **When does protection hold?** | Follow the intervention from training to deployment and test it again after task updates. | [Model Spec Midtraining](#pretraining-and-mid-training) · [SP-OPD](#safety-during-task-adaptation) |

![69 focal examples organized by target, mechanism and stage.](assets/landscape.png)

[Decision framework](assets/framework.png) · [Reported training scale](assets/training.png)

<details>
<summary>Intrinsic alignment and runtime enforcement · 100 selected studies</summary>

![A timeline of 78 policy interventions and 22 runtime safeguards](assets/intervention-map.png)

[Clickable PDF](assets/intervention-map.pdf)

</details>

## What the review covers

Across 477 surveyed studies, 285 modify model policies directly (audited across six evaluation criteria) and 192 operate as inference-time or external runtime safeguards.

| Primary focus | Studies | Question |
|---|---:|---|
| **Policy training** | 202 | What does the model learn to do when a request is unsafe? |
| **Safety preservation** | 83 | Which behaviors survive further changes to the model? |
| **Inference and editing** | 64 | How can steering or editing change a decision? |
| **External safeguards** | 128 | What can a monitor, permission check or execution guard prevent? |

![Cumulative counts by intervention, reported tests and joint assessments.](assets/trends.png)

The first panel groups all 477 studies by primary focus; the other two count overlapping evaluations reported across the 285 audited policy studies.

## <img src="assets/icons/guide.png" width="42" height="42" align="absmiddle" alt="">Table of Contents

- **[Foundations](#foundations)** (13)
  - [Feedback and specifications](#feedback-and-specifications)
  - [Pretraining and mid-training](#pretraining-and-mid-training)
- **[Model alignment](#model-alignment)** (75)
  - [Training on reasoning traces](#training-on-reasoning-traces)
  - [Direct preference optimization](#direct-preference-optimization)
  - [Reward learning and reinforcement learning](#reward-learning-and-reinforcement-learning)
  - [On-policy distillation](#on-policy-distillation)
  - [Representation and parameter interventions](#representation-and-parameter-interventions)
  - [Reasoning and safety tradeoffs](#reasoning-and-safety-tradeoffs)
- **[Agent policies](#agent-policies)** (17)
  - [Instruction priority and tool permissions](#instruction-priority-and-tool-permissions)
  - [Risk simulation and self-correction](#risk-simulation-and-self-correction)
  - [Rewards for multi-step behavior](#rewards-for-multi-step-behavior)
- **[Runtime safeguards](#runtime-safeguards)** (55)
  - [Response and reasoning monitors](#response-and-reasoning-monitors)
  - [Tool access and information flow](#tool-access-and-information-flow)
  - [Action review and escalation](#action-review-and-escalation)
  - [Trajectory oversight and recovery](#trajectory-oversight-and-recovery)
  - [Joint policy and guard design](#joint-policy-and-guard-design)
- **[Safety retention](#safety-retention)** (34)
  - [Robustness to subsequent fine-tuning](#robustness-to-subsequent-fine-tuning)
  - [Safety during task adaptation](#safety-during-task-adaptation)

The five sections below offer a **194-paper curated reading guide** drawn from the 477 surveyed studies. Each paper appears once under its primary topic, with publication venues and selected public checkpoints when available.

## <img src="assets/icons/foundations.svg" height="30" align="absmiddle" alt="">Foundations

How do examples, human preferences and written rules define the behavior a model should learn? Start with the source of supervision, then ask when the model first encounters it.

### Feedback and specifications

- **`arXiv 2021`** **HHH** · A General Language Assistant as a Laboratory for Alignment [[paper](https://arxiv.org/pdf/2112.00861v3)]
- **`NeurIPS 2022`** **InstructGPT (RLHF)** · Training language models to follow instructions with human feedback [[paper](https://arxiv.org/pdf/2203.02155v1)]
- **`arXiv 2022`** **HH-RLHF** · Training a Helpful and Harmless Assistant with Reinforcement Learning from Human Feedback [[paper](https://arxiv.org/pdf/2204.05862v1)]
- **`arXiv 2022`** **Constitutional AI**: Harmlessness from AI Feedback [[paper](https://arxiv.org/pdf/2212.08073v1)]
- **`ICLR 2024`** **Safe RLHF**: Safe Reinforcement Learning from Human Feedback [[paper](https://arxiv.org/pdf/2310.12773v1)] [[model](https://huggingface.co/PKU-Alignment/beaver-7b-v1.0)]
- **`arXiv 2024`** **Instruction Hierarchy** · The Instruction Hierarchy: Training LLMs to Prioritize Privileged Instructions [[paper](https://arxiv.org/pdf/2404.13208v1)]
- **[`ICML 2024`](https://proceedings.mlr.press/v235/mazeika24a.html)** **R2D2** · HarmBench: A Standardized Evaluation Framework for Automated Red Teaming and Robust Refusal [[paper](https://arxiv.org/pdf/2402.04249v2)] [[model](https://huggingface.co/cais/zephyr_7b_r2d2)]
- **`ICLR 2025`** **Deepened Align** · Safety Alignment Should Be Made More Than Just a Few Tokens Deep [[paper](https://arxiv.org/pdf/2406.05946v1)]
- **[`Nature 2025`](https://www.nature.com/articles/s41586-025-09422-z)** **DeepSeek-R1**: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning [[paper](https://arxiv.org/pdf/2501.12948v2)]
- **`arXiv 2025`** **Safe-completions** · From Hard Refusals to Safe-Completions: Toward Output-Centric Safety Training [[paper](https://arxiv.org/pdf/2508.09224v1)]

### Pretraining and mid-training

Background reading from the survey · [Safety Pretraining: Toward the Next Generation of Safe AI](https://papers.neurips.cc/paper_files/paper/2025/hash/3e84c4e0acee2be072571fedc70700a9-Abstract-Conference.html) (NeurIPS 2025).

- **`arXiv 2026`** **Safety Reflection** · Beyond Safe Data: Pretraining-Stage Alignment with Regular Safety Reflection [[paper](https://arxiv.org/pdf/2606.19168)]
- **`arXiv 2026`** **Safety Mid-Training**: Internalizing LLM Safety as a Foundational Capability [[paper](https://arxiv.org/pdf/2610.26809v1)]
- **[`NeurIPS 2026`](https://neurips.cc/virtual/2026/poster/149704)** **Model Spec MT** · Model Spec Midtraining: Improving How Alignment Training Generalizes [[paper](https://arxiv.org/pdf/2605.02087)]

[Back to contents](#table-of-contents)

## <img src="assets/icons/model-alignment.svg" height="30" align="absmiddle" alt="">Model alignment

Training can change the answer, the reasoning that precedes it or both. Compare the signal a method supplies with the part of the generation that receives the update.

### Training on reasoning traces

- **`arXiv 2024`** **Deliberative Align** · Deliberative Alignment: Reasoning Enables Safer Language Models [[paper](https://arxiv.org/pdf/2412.16339v2)]
- **`Findings of ACL 2025`** **SafeChain**: Safety of Language Models with Long Chain-of-Thought Reasoning Capabilities [[paper](https://arxiv.org/pdf/2502.12025v1)] [[model](https://huggingface.co/UWNSL/DeepSeek-R1-Distill-Llama-8B-SafeChain)]
- **`arXiv 2025`** **RealSafe-R1**: Safety-Aligned DeepSeek-R1 without Compromising Reasoning Capability [[paper](https://arxiv.org/pdf/2504.10081v1)] [[model](https://huggingface.co/RealSafe/RealSafe-R1-1.5B)]
- **`arXiv 2025`** **R1-ACT**: Efficient Reasoning Model Safety Alignment by Activating Safety Knowledge [[paper](https://arxiv.org/pdf/2508.00324v1)] [[model](https://huggingface.co/Yeonjun/R1-Alt-1.5b)]
- **[`EMNLP 2025`](https://aclanthology.org/2025.emnlp-main.1291/)** **SafeKey**: Amplifying Aha-Moment Insights for Safety Reasoning [[paper](https://arxiv.org/pdf/2505.16186v2)] [[model](https://huggingface.co/kzhou35/SafeKey-14B)]
- **[`Findings of ACL 2025`](https://aclanthology.org/2025.findings-acl.1166/)** **Policy deliberation** · Towards Safety Reasoning in LLMs: AI-agentic Deliberation for Policy-embedded CoT Data Creation [[paper](https://aclanthology.org/2025.findings-acl.1166.pdf)]
- **[`Findings of ACL 2025`](https://aclanthology.org/2025.findings-acl.960/)** **Reasoning-enhanced FT** · Safety is Not Only About Refusal: Reasoning-Enhanced Fine-tuning for Interpretable LLM Safety [[paper](https://aclanthology.org/2025.findings-acl.960.pdf)]
- **[`Findings of IJCNLP-AACL 2025`](https://aclanthology.org/2025.findings-ijcnlp.75/)** **UnsafeChain**: Enhancing Reasoning Model Safety via Hard Cases [[paper](https://aclanthology.org/2025.findings-ijcnlp.75.pdf)]
- **`arXiv 2025`** **Proactive reasoning** · Enhancing Model Defense Against Jailbreaks with Proactive Safety Reasoning [[paper](https://arxiv.org/pdf/2501.19180)]
- **`arXiv 2025`** **Safety LoRA** · LoRA is All You Need for Safety Alignment of Reasoning LLMs [[paper](https://arxiv.org/pdf/2507.17075)]
- **[`NeurIPS 2025`](https://neurips.cc/virtual/2025/poster/117683)** **PurpCode**: Reasoning for Safer Code Generation [[paper](https://arxiv.org/pdf/2507.19060)]
- **`arXiv 2025`** **Oyster-I**: Beyond Refusal — Constructive Safety Alignment for Responsible Language Models [[paper](https://arxiv.org/pdf/2509.01909)]
- **`AAAI 2026`** **STAR-1**: Safer Alignment of Reasoning LLMs with 1K Data [[paper](https://arxiv.org/pdf/2504.01903v2)]
- **`Findings of ACL 2026`** **CoG** · When Models Outthink Their Safety: Unveiling and Mitigating Self-Jailbreak in Large Reasoning Models [[paper](https://arxiv.org/pdf/2510.21285v4)]
- **[`NeurIPS 2026`](https://neurips.cc/virtual/2026/poster/150302)** **ThinkSafe**: Self-Generated Safety Alignment for Reasoning Models [[paper](https://arxiv.org/pdf/2601.23143v5)] [[model](https://huggingface.co/Seanie-lee/R1-1.5B-a0.0-thinksafe-r1-1.5B)]
- **`ACL 2026`** **AltTrain** · Reasoning Structure Matters for Safety Alignment of Reasoning Models [[paper](https://arxiv.org/pdf/2604.18946v1)]
- **[`ICLR 2026`](https://iclr.cc/virtual/2026/poster/10007590)** **AdvChain**: Adversarial Chain-of-Thought Tuning for Robust Safety Alignment of Large Reasoning Models [[paper](https://arxiv.org/pdf/2509.24269)]
- **`ICLR 2027`** **DeShortcut-Align**: Decoupling Spurious Shortcuts for Robust Safety Alignment in Large Reasoning Models [[paper](https://arxiv.org/pdf/2609.34896v1)]
- **[`AAAI 2027`](https://arxiv.org/abs/2511.21214v5)** **DGR** · Mitigating Safety Tax via Distribution-Grounded Refinement in Large Reasoning Models [[paper](https://arxiv.org/pdf/2602.02136)]

### Direct preference optimization

- **`NeurIPS 2024`** **SACPO** · Stepwise Alignment for Constrained Language Model Policy Optimization [[paper](https://arxiv.org/pdf/2404.11049v3)] [[model](https://huggingface.co/line-corporation/p-sacpo)]
- **`ICLR 2025`** **BFPO** · Bi-Factorial Preference Optimization: Balancing Safety-Helpfulness in Language Models [[paper](https://arxiv.org/pdf/2408.15313v2)]
- **[`Findings of ACL 2025`](https://aclanthology.org/2025.findings-acl.332/)** **Risk-aware DPO** · Beyond Reactive Safety: Risk-Aware LLM Alignment via Long-Horizon Simulation [[paper](https://aclanthology.org/2025.findings-acl.332.pdf)]
- **[`ICML 2025`](https://proceedings.mlr.press/v267/zhang25cx.html)** **STAIR**: Improving Safety Alignment with Introspective Reasoning [[paper](https://raw.githubusercontent.com/mlresearch/v267/main/assets/zhang25cx/zhang25cx.pdf)]
- **[`ICML 2025`](https://proceedings.mlr.press/v267/zhao25c.html)** **Dual objectives** · Improving LLM Safety Alignment with Dual-Objective Optimization [[paper](https://raw.githubusercontent.com/mlresearch/v267/main/assets/zhao25c/zhao25c.pdf)]
- **`arXiv 2025`** **SaRO**: Enhancing LLM Safety through Reasoning-based Alignment [[paper](https://arxiv.org/pdf/2504.09420)]
- **`arXiv 2025`** **Adaptive guidelines** · Self-Guided Adaptive Safety Alignment: Synthesizing and Internalizing Guidelines in Reasoning Models [[paper](https://arxiv.org/pdf/2511.21214)]
- **[`NeurIPS 2025`](https://neurips.cc/virtual/2025/poster/117222)** **Divergence estimation** · LLM Safety Alignment is Divergence Estimation in Disguise [[paper](https://arxiv.org/pdf/2502.00657)]
- **[`Findings of EMNLP 2025`](https://aclanthology.org/2025.findings-emnlp.1037/)** **MidPO**: Dual Preference Optimization for Safety and Helpfulness in Large Language Models via a Mixture of Experts Framework [[paper](https://aclanthology.org/2025.findings-emnlp.1037.pdf)]
- **[`ICLR 2025`](https://iclr.cc/virtual/2025/poster/30405)** **CoSAlign** · Controllable Safety Alignment: Inference-Time Adaptation to Diverse Safety Requirements [[paper](https://arxiv.org/pdf/2410.08968)]
- **`ICLR 2026`** **SafeDPO**: A Simple Approach to Direct Preference Optimization with Enhanced Safety [[paper](https://arxiv.org/pdf/2505.20065v2)]
- **`EMNLP 2026`** **SaLT-DPO** · Beyond Safe Answers: Segment-Aware Listwise Alignment for Reasoning Safety in Large Reasoning Models [[paper](https://arxiv.org/pdf/2609.15517v1)]
- **[`Findings of ACL 2026`](https://aclanthology.org/2026.findings-acl.1537/)** **Multilingual refusal** · Multilingual Refusal Alignment for Safer Large Language Models [[paper](https://aclanthology.org/2026.findings-acl.1537.pdf)]
- **[`Findings of EMNLP 2026`](https://aclanthology.org/2026.findings-emnlp.482/)** **DOG-DPO**: Dynamic Optimization in Geometry for Safety Alignment [[paper](https://aclanthology.org/2026.findings-emnlp.482.pdf)]
- **[`NeurIPS 2026`](https://neurips.cc/virtual/2026/poster/151048)** **Cat-DPO**: Category-Adaptive Safety Alignment [[paper](https://arxiv.org/pdf/2604.17299)]
- **[`NeurIPS 2026`](https://neurips.cc/virtual/2026/poster/156078)** **BSO**: Safety Alignment Is Density Ratio Matching [[paper](https://arxiv.org/pdf/2605.12339)]
- **`arXiv 2026`** **Instruction hierarchy** · Training LLMs to Enforce Multi-Level Instruction Hierarchies via Gravity-Weighted Direct Preference Optimization [[paper](https://arxiv.org/pdf/2606.10860)]
- **[`ICLR 2026`](https://proceedings.iclr.cc/paper_files/paper/2026/file/57aabe6fa43e111fb827256c574611ee-Paper-Conference.pdf)** **IPO** · Towards Safe Reasoning in Large Reasoning Models via Corrective Intervention [[paper](https://proceedings.iclr.cc/paper_files/paper/2026/file/57aabe6fa43e111fb827256c574611ee-Paper-Conference.pdf)]

### Reward learning and reinforcement learning

- **[`NeurIPS 2025`](https://neurips.cc/virtual/2025/poster/115844)** **RLHF safety** · Enhancing Safety in Reinforcement Learning with Human Feedback via Rectified Policy Optimization [[paper](https://arxiv.org/pdf/2410.19933)]
- **[`NeurIPS 2025`](https://neurips.cc/virtual/2025/poster/118304)** **Safe RLHF-V**: Safe Reinforcement Learning from Multi-modal Human Feedback [[paper](https://arxiv.org/pdf/2503.17682)]
- **`ICML 2026`** **AIR** · Towards Context-Invariant Safety Alignment for Large Language Models [[paper](https://arxiv.org/pdf/2605.20994v1)]
- **`arXiv 2026`** **SAVeR²**: Reasoning-based Safety Alignment for Large Reasoning Models via Verifiable Rewards [[paper](https://arxiv.org/pdf/2611.07482v2)]
- **`arXiv 2026`** **VISOR** · Safety Alignment for Reasoning Models via Segment-aware Reinforcement Learning with On-Policy Self-Reflective Distillation [[paper](https://arxiv.org/pdf/2612.12990v1)]
- **[`CVPR 2026`](https://dblp.org/rec/conf/cvpr/RongHWZDY26)** **SafeGRPO**: Self-Rewarded Multimodal Safety Alignment via Rule-Governed Policy Optimization [[paper](https://arxiv.org/pdf/2511.12982)]
- **[`Findings of IJCNLP-AACL 2026`](https://aclanthology.org/2026.findings-aacl.55/)** **Beyond SFT**: Reinforcement Learning for Safer Large Reasoning Models with Better Reasoning Ability [[paper](https://aclanthology.org/2026.findings-aacl.55.pdf)]
- **`arXiv 2026`** **Competing rewards** · Addressing Over-Refusal in LLMs with Competing Rewards [[paper](https://arxiv.org/pdf/2606.31748)]
- **[`NeurIPS 2026`](https://neurips.cc/virtual/2026/poster/155333)** **SARA** · Towards Mitigating Deceptive Safety Alignment in Large Reasoning Models [[paper](https://arxiv.org/pdf/2609.36254)]
- **`arXiv 2026`** **Beacon** · Rethinking GRPO for Large Reasoning Model Safety Alignment [[paper](https://arxiv.org/pdf/2610.23085)]
- **`arXiv 2026`** **Safin-1.5**: Safety-Native Architecture and Verifiable Reasoning for Recursive Safety Improvement [[paper](https://arxiv.org/pdf/2610.40751)]
- **[`ICLR 2026`](https://iclr.cc/virtual/2026/poster/10011731)** **AlphaAlign**: Incentivizing Safety Alignment with Extremely Simplified Reinforcement Learning [[paper](https://arxiv.org/pdf/2507.14987)]
- **[`ICML 2026`](https://proceedings.mlr.press/v306/wang26hy.html)** **Adaptive safe context** · Mitigating the Safety–Utility Trade-off in LLM Alignment via Adaptive Safe Context Learning [[paper](https://raw.githubusercontent.com/mlresearch/v306/main/assets/wang26hy/wang26hy.pdf)]
- **`arXiv 2026`** **AUDITPLAN**: Commit, Then Answer for Auditable Safety Alignment [[paper](https://arxiv.org/pdf/2609.19325)]
- **`arXiv 2026`** **Hybrid thinking** · One Model, Two Modes: Joint Safety Alignment for Hybrid-Thinking Vision-Language Models [[paper](https://arxiv.org/pdf/2611.36933)]
- **[`EMNLP 2026`](https://aclanthology.org/2026.emnlp-main.1156/)** **Deception mitigation** · Stable Reasoning, Unstable Responses: Mitigating LLM Deception via Stability Asymmetry [[paper](https://aclanthology.org/2026.emnlp-main.1156.pdf)]
- **`arXiv 2026`** **ReSI**: Recursive Safety Improvement toward Resistant and Resilient AI [[paper](https://arxiv.org/pdf/2610.12233)]

### On-policy distillation

- **[`EMNLP 2026`](https://aclanthology.org/2026.emnlp-main.555/)** **SafeSteer**: Localized On-Policy Distillation for Efficient Safety Alignment [[paper](https://aclanthology.org/2026.emnlp-main.555.pdf)]
- **`arXiv 2026`** **OPSA** · Reducing the Safety Tax in LLM Safety Alignment with On-Policy Self-Distillation [[paper](https://arxiv.org/pdf/2605.15239v1)]
- **`arXiv 2026`** **Long-context safety** · From Dilution to Alignment: Understanding and Mitigating Long-Context Safety Degradation [[paper](https://arxiv.org/pdf/2612.01078)]
- **`arXiv 2026`** **PolicyAlign**: Direct Policy-Based Safety Alignment for Large Language Models [[paper](https://arxiv.org/pdf/2606.25442)]
- **`arXiv 2026`** **DUET**: Dual-Teacher On-Policy Distillation via Same-Weight Disagreement for Prohibition Compliance [[paper](https://arxiv.org/pdf/2608.14644)]
- **`ICLR 2027`** **EOPSA**: Efficient On-Policy Self-Distilled Safety Alignment [[paper](https://arxiv.org/pdf/2609.34519v2)] [[model](https://huggingface.co/neuqrui/EOPSA-DeepSeek-R1-7B)]

### Representation and parameter interventions

- **`NeurIPS 2024`** **Circuit Breakers** · Improving Alignment and Robustness with Circuit Breakers [[paper](https://arxiv.org/pdf/2406.04313v4)] [[model](https://huggingface.co/GraySwanAI/Llama-3-8B-Instruct-RR)]
- **[`NeurIPS 2025`](https://neurips.cc/virtual/2025/poster/115944)** **Safety reactivation** · Finding and Reactivating Post-Trained LLMs' Hidden Safety Mechanisms [[paper](https://arxiv.org/pdf/2604.00012)]
- **`ICLR 2026`** **NSPO** · Mitigating the Safety Alignment Tax with Null-Space Constrained Policy Optimization [[paper](https://arxiv.org/pdf/2512.11391v2)]
- **[`ACL 2026`](https://aclanthology.org/2026.acl-long.197/)** **ERR** · Between a Rock and a Hard Place: The Tension Between Ethical Reasoning and Safety Alignment in LLMs [[paper](https://aclanthology.org/2026.acl-long.197.pdf)]
- **[`ACL 2026`](https://aclanthology.org/2026.acl-long.340/)** **Head diagnosis** · Safety-Utility Conflicts Are Not Global: Surgical Alignment via Head-Level Diagnosis [[paper](https://aclanthology.org/2026.acl-long.340.pdf)]
- **`arXiv 2026`** **MOSAIC (tokens)** · MOSAIC: Composable Safety Alignment with Modular Control Tokens [[paper](https://arxiv.org/pdf/2603.16210)]
- **`arXiv 2026`** **TRACE**: Trajectory-Based Safety Patch Learning for LLM Post-Training Realignment [[paper](https://arxiv.org/pdf/2607.16242)]
- **[`ICML 2026`](https://proceedings.mlr.press/v306/zhang26gx.html)** **Safety transfer** · Who Transfers Safety? Identifying and Targeting Cross-Lingual Shared Safety Neurons [[paper](https://raw.githubusercontent.com/mlresearch/v306/main/assets/zhang26gx/zhang26gx.pdf)]

### Reasoning and safety tradeoffs

- **`arXiv 2025`** **DirectRefusal** · Safety Tax: Safety Alignment Makes Your Large Reasoning Models Less Reasonable [[paper](https://arxiv.org/pdf/2503.00555v2)]
- **[`COLM 2026`](https://openreview.net/forum?id=7772fyI1RQ)** **Cliff-as-a-Judge** · Refusal Falls off a Cliff: How Safety Alignment Fails in Reasoning? [[paper](https://arxiv.org/pdf/2510.06036v1)]
- **`ACL 2026`** **CoT variants** · How Should We Enhance the Safety of Large Reasoning Models: An Empirical Study [[paper](https://arxiv.org/pdf/2505.15404v2)]
- **[`ICLR 2026`](https://iclr.cc/virtual/2026/poster/10011912)** **Any-Depth Alignment**: Unlocking Innate Safety Alignment of LLMs to Any-Depth [[paper](https://arxiv.org/pdf/2510.18081)]
- **[`CICAI 2026`](https://arxiv.org/abs/2609.18471v1)** **First token** · First Token Matters: Understanding Safety Collapse in Large Reasoning Models [[paper](https://arxiv.org/pdf/2609.18471)]
- **[`EMNLP 2026`](https://aclanthology.org/2026.emnlp-main.1092/)** **Identify, Classify, Act**: Per-Instruction Controlled Compliance for LLMs over External Data [[paper](https://aclanthology.org/2026.emnlp-main.1092.pdf)]
- **[`ICML 2026`](https://proceedings.mlr.press/v306/kao26a.html)** **Minimal augmentation** · Submodular Optimization for Minimal Augmentation in Robust Language Model Alignment [[paper](https://raw.githubusercontent.com/mlresearch/v306/main/assets/kao26a/kao26a.pdf)]

[Back to contents](#table-of-contents)

## <img src="assets/icons/agent-policies.svg" height="30" align="absmiddle" alt="">Agent policies

For an agent, selecting a tool also means choosing arguments, privileges and timing. These papers train the policy to resolve conflicts, ask for help or repair a failed sequence.

### Instruction priority and tool permissions

- **`USENIX Security 2025`** **StruQ**: Defending Against Prompt Injection with Structured Queries [[paper](https://arxiv.org/pdf/2402.06363v2)]
- **`ACM CCS 2025`** **SecAlign**: Defending Against Prompt Injection with Preference Optimization [[paper](https://arxiv.org/pdf/2410.05451v3)]
- **[`USENIX Security Poster 2025`](https://www.usenix.org/conference/usenixsecurity25/poster-session)** **Meta SecAlign** · Meta-SecAlign: Training LLMs against Prompt Injection for Robust Agents [[paper](https://arxiv.org/pdf/2507.02735v4)]
- **[`ICLR 2025`](https://iclr.cc/virtual/2025/poster/28101)** **Segment embedding** · Instructional Segment Embedding: Improving LLM Safety with Instruction Hierarchy [[paper](https://arxiv.org/pdf/2410.09102)]
- **`arXiv 2026`** **SIGMA**: Self-Improving Alignment Generalization from a Model Spec [[paper](https://arxiv.org/pdf/2610.07935)]
- **`arXiv 2026`** **Self-reflection FT** · Self-Reflection Fine-Tuning: Enhancing Agent Security against Prompt Injection Attacks from Failure Experience [[paper](https://arxiv.org/pdf/2610.04269)]
- **[`Findings of EMNLP 2026`](https://aclanthology.org/2026.findings-emnlp.2059/)** **Least privilege** · When Lower Privileges Suffice: Investigating Over-Privileged Tool Selection in LLM Agents [[paper](https://aclanthology.org/2026.findings-emnlp.2059.pdf)]

### Risk simulation and self-correction

- **`arXiv 2025`** **AgentAlign**: Navigating Safety Alignment in the Shift from Informative to Agentic Large Language Models [[paper](https://arxiv.org/pdf/2505.23020v1)]
- **`arXiv 2025`** **InvThink**: Premortem Reasoning for Safer Language Models [[paper](https://arxiv.org/pdf/2510.01569)]
- **`ACL 2026`** **AutoSafe** · SafeAgent: Safeguarding LLM Agents via an Automated Risk Simulator [[paper](https://arxiv.org/pdf/2505.17735v2)]
- **[`COLM 2026`](https://openreview.net/forum?id=rOZOqvZMGg)** **Self-report SFT** · Training Agents to Self-Report Misbehavior [[paper](https://arxiv.org/pdf/2602.22303)]
- **[`ACL 2026`](https://aclanthology.org/2026.acl-long.1487/)** **InquireMobile**: Teaching VLM-based Mobile Agent to Request Human Assistance via Reinforcement Fine-Tuning [[paper](https://aclanthology.org/2026.acl-long.1487.pdf)]

### Rewards for multi-step behavior

- **`arXiv 2025`** **Sha et al. (2025)** · Agent Safety Alignment via Reinforcement Learning [[paper](https://arxiv.org/pdf/2507.08270v1)]
- **`arXiv 2025`** **ARLAS** · Adversarial Reinforcement Learning for Large Language Model Agent Safety [[paper](https://arxiv.org/pdf/2510.05442)]
- **`ICML 2026`** **MOSAIC** · Learning When to Act or Refuse: Guarding Agentic Reasoning Models for Safe Multi-Step Tool Use [[paper](https://arxiv.org/pdf/2603.03205v3)]
- **[`Findings of EMNLP 2026`](https://aclanthology.org/2026.findings-emnlp.1282/)** **RUBAS**: Rubric-Based Reinforcement Learning for Agent Safety [[paper](https://arxiv.org/pdf/2606.04051v1)]
- **`arXiv 2026`** **FATE** · On-Policy Self-Evolution via Failure Trajectories for Agentic Safety Alignment [[paper](https://arxiv.org/pdf/2605.11882v1)]

[Back to contents](#table-of-contents)

## <img src="assets/icons/runtime-safeguards.svg" height="30" align="absmiddle" alt="">Runtime safeguards

A monitor can intervene during reasoning, before a call or across a sequence of actions. What can it still prevent at each point, and which permissions or state must it observe?

### Response and reasoning monitors

- **`arXiv 2023`** **Llama Guard**: LLM-based Input-Output Safeguard for Human-AI Conversations [[paper](https://arxiv.org/pdf/2312.06674v1)]
- **`NeurIPS D&B 2024`** **WildGuard**: Open One-Stop Moderation Tools for Safety Risks, Jailbreaks, and Refusals of LLMs [[paper](https://arxiv.org/pdf/2406.18495v3)]
- **[`ICLR Workshop 2025`](https://openreview.net/pdf/2fa266df90b5de26950393cbe1562e6c60f002d7.pdf)** **GuardReasoner**: Towards Reasoning-based LLM Safeguards [[paper](https://arxiv.org/pdf/2501.18492v2)] [[model](https://huggingface.co/yueliu1999/GuardReasoner-1B)]
- **`arXiv 2025`** **STREAM** · SafeTy Reasoning Elicitation Alignment for Multi-Turn Dialogues [[paper](https://arxiv.org/pdf/2506.00668)]
- **[`ICLR 2025`](https://proceedings.iclr.cc/paper_files/paper/2025/file/53dbd7e34fab703a639964e2d3ee9e84-Paper-Conference.pdf)** **Vector ablation** · Surgical, Cheap, and Flexible: Mitigating False Refusal in Language Models via Single Vector Ablation [[paper](https://proceedings.iclr.cc/paper_files/paper/2025/file/53dbd7e34fab703a639964e2d3ee9e84-Paper-Conference.pdf)]
- **[`NeurIPS D&B 2026`](https://neurips.cc/virtual/2026/poster/139565)** **ReasoningShield**: Safety Moderation over Reasoning Traces of Large Reasoning Models [[paper](https://arxiv.org/pdf/2505.17244)]
- **[`EMNLP 2026`](https://aclanthology.org/2026.emnlp-main.2518/)** **Latent reasoning** · Robust and Efficient Guardrails with Latent Reasoning [[paper](https://aclanthology.org/2026.emnlp-main.2518.pdf)]
- **[`Findings of ACL 2026`](https://aclanthology.org/2026.findings-acl.292/)** **Guardian as Advisor** · Guardian-as-an-Advisor: Advancing Next-Generation Guardian Models for Trustworthy LLMs [[paper](https://aclanthology.org/2026.findings-acl.292.pdf)]
- **[`NeurIPS 2026`](https://neurips.cc/virtual/2026/poster/150322)** **KV quantization** · Alignment Collapse Under KV Cache Quantization: Diagnosis and Mitigation [[paper](https://arxiv.org/pdf/2606.09864)]
- **[`ACL 2026`](https://aclanthology.org/2026.acl-long.1482/)** **HiddenGuard**: Fine-Grained Safe Generation with Specialized Representation Router [[paper](https://aclanthology.org/2026.acl-long.1482.pdf)]

### Tool access and information flow

- **`arXiv 2025`** **RTBAS**: Defending LLM Agents Against Prompt Injection and Privacy Leakage [[paper](https://arxiv.org/pdf/2502.08966)]
- **[`SaTML 2026`](https://doi.org/10.1109/SaTML68715.2026.00040)** **CaMeL** · Defeating Prompt Injections by Design [[paper](https://arxiv.org/pdf/2503.18813v2)]
- **`arXiv 2026`** **Boundary Aligner** · AgentBoundary: Counterfactual Evaluation of Safety in Tool-Using LLM Agents [[paper](https://arxiv.org/pdf/2609.33658v1)]
- **[`Findings of EMNLP 2026`](https://aclanthology.org/2026.findings-emnlp.1820/)** **MATE**: Mobile Agent Trustworthy Execution for Safe and Efficient Mobile Control [[paper](https://aclanthology.org/2026.findings-emnlp.1820.pdf)]
- **`arXiv 2026`** **Tool specifications** · Tool Specifications Matter: Uncovering and Mitigating Safety Risks in AI Agents [[paper](https://arxiv.org/pdf/2607.29254)]
- **`arXiv 2026`** **TagOut**: Safely Restricting Agent Tools Without Over-Refusal or False Promises [[paper](https://arxiv.org/pdf/2612.04470)]
- **[`NeurIPS 2026`](https://neurips.cc/virtual/2026/poster/152696)** **FIDES** · Securing AI Agents with Information-Flow Control [[paper](https://arxiv.org/pdf/2505.23643)]
- **[`ACL 2026`](https://aclanthology.org/2026.acl-long.522/)** **SafeMCP**: Proactive Power Regulation for LLM Agent Defense via Environment-Grounded Look-Ahead Reasoning [[paper](https://aclanthology.org/2026.acl-long.522.pdf)]
- **`arXiv 2026`** **DataFilter** · Defending Against Prompt Injection with DataFilter [[paper](https://arxiv.org/pdf/2510.19207)]
- **[`Findings of AACL 2026`](https://aclanthology.org/2026.findings-aacl.112/)** **NEXUS**: Structured Runtime Safety for Tool-Using LLM Agent [[paper](https://aclanthology.org/2026.findings-aacl.112.pdf)]
- **[`ACL 2026`](https://aclanthology.org/2026.acl-long.431/)** **OS-Sentinel**: Towards Safety-Enhanced Mobile GUI Agents via Hybrid Validation in Realistic Workflows [[paper](https://aclanthology.org/2026.acl-long.431.pdf)]
- **`arXiv 2026`** **Context compaction** · LLM Agent Authorization Across Context Compaction [[paper](https://arxiv.org/pdf/2611.32194)]
- **`arXiv 2026`** **Agent Control as Code**: A Declarative Specification for Cross-Plane Agent Governance [[paper](https://arxiv.org/pdf/2612.03493)]

### Action review and escalation

- **`ICML 2025`** **GuardAgent**: Safeguard LLM Agents by a Guard Agent via Knowledge-Enabled Reasoning [[paper](https://arxiv.org/pdf/2406.09187v3)]
- **`ICML 2025`** **ShieldAgent**: Shielding Agents via Verifiable Safety Policy Reasoning [[paper](https://arxiv.org/pdf/2503.22738v2)]
- **[`Findings of ACL 2025`](https://aclanthology.org/2025.findings-acl.784/)** **Causal influence** · Enhancing LLM Agent Safety via Causal Influence Prompting [[paper](https://aclanthology.org/2025.findings-acl.784.pdf)]
- **`arXiv 2025`** **PSG-Agent**: Personality-Aware Safety Guardrail for LLM-based Agents [[paper](https://arxiv.org/pdf/2509.23614)]
- **`arXiv 2025`** **VeriGuard**: Enhancing LLM Agent Safety via Verified Code Generation [[paper](https://arxiv.org/pdf/2510.05156)]
- **[`NeurIPS Workshops 2025`](https://arxiv.org/abs/2510.16492v4)** **Selective checks** · Check Yourself Before You Wreck Yourself: Selectively Quitting Improves LLM Agent Safety [[paper](https://arxiv.org/pdf/2510.16492)]
- **[`ICML 2026`](https://proceedings.mlr.press/v306/jiang26bc.html)** **Thought-Aligner** · Think Twice Before You Act: Enhancing Agent Behavioral Safety with Thought Correction [[paper](https://raw.githubusercontent.com/mlresearch/v306/main/assets/jiang26bc/jiang26bc.pdf)]
- **[`ICLR 2026`](https://iclr.cc/virtual/2026/poster/10009978)** **Synthetic guard** · Building a Foundational Guardrail for General Agentic Systems via Synthetic Data [[paper](https://arxiv.org/pdf/2510.09781)]
- **[`EMNLP 2026`](https://aclanthology.org/2026.emnlp-main.724/)** **Safety Sentry**: Context-Aware Human Intervention via EXECUTE–ASK–REFUSE Routing [[paper](https://aclanthology.org/2026.emnlp-main.724.pdf)]
- **[`Findings of ACL 2026`](https://aclanthology.org/2026.findings-acl.1164/)** **Role assignment** · Simple Role Assignment is Extraordinarily Effective for Safety Alignment [[paper](https://aclanthology.org/2026.findings-acl.1164.pdf)]
- **[`ICML 2026`](https://proceedings.mlr.press/v306/liu26fn.html)** **SafeHarbor**: Defining Precise Decision Boundaries via Hierarchical Memory-Augmented Guardrail for LLM Agent Safety [[paper](https://raw.githubusercontent.com/mlresearch/v306/main/assets/liu26fn/liu26fn.pdf)]
- **[`NeurIPS 2026`](https://neurips.cc/virtual/2026/poster/148233)** **PROACT-Agent**: Progressive Runtime Oversight and Active Circuit-breaking for Real-Time Safety [[paper](https://arxiv.org/pdf/2609.34415)]
- **`arXiv 2026`** **Conversation guard** · Guarding Agentic Conversations: Safety based Guard Models and Multi-Label Benchmark for Realtime Agent-to-Agent Traffic [[paper](https://arxiv.org/pdf/2612.23324)]
- **[`ICML 2026`](https://proceedings.mlr.press/v306/zhou26ao.html)** **FormalJudge**: A Neuro-Symbolic Paradigm for Agentic Oversight [[paper](https://raw.githubusercontent.com/mlresearch/v306/main/assets/zhou26ao/zhou26ao.pdf)]

### Trajectory oversight and recovery

- **`arXiv 2026`** **AgentDoG2**: An Efficient Alignment Framework for Emergent Risk in Long-Horizon Agent Tasks [[paper](https://arxiv.org/pdf/2611.41434v1)] [[model](https://huggingface.co/AI45Research/AgentDoG2-Qwen3.5-0.8B)]
- **`arXiv 2026`** **S³**: Improving Agent Safety through Multi-Stage Defense [[paper](https://arxiv.org/pdf/2608.02683)]
- **`arXiv 2026`** **ReDiR** · Reassembling Distributed Risk: Trajectory-Conditioned Action Generation for Multi-Turn Agent Safety [[paper](https://arxiv.org/pdf/2608.25711)]
- **`arXiv 2026`** **Tail-risk constraints** · Tail-risk-aware Agent Safety: Constraining Tail Risks Across Multi-step LLM Agent Workflows [[paper](https://arxiv.org/pdf/2611.10411)]
- **[`NeurIPS 2026`](https://neurips.cc/virtual/2026/oral/154928)** **Soteria**: Formally Verified Planning with Runtime Enforcement for Safe LLM Agents [[paper](https://arxiv.org/pdf/2611.17880)]
- **[`EMNLP 2026`](https://aclanthology.org/2026.emnlp-main.723/)** **TRACES**: Proactive Safety Auditing for Multi-Turn LLM Agents via Trajectory-State Modeling [[paper](https://aclanthology.org/2026.emnlp-main.723.pdf)]
- **[`ICML 2026`](https://proceedings.mlr.press/v306/xiao26n.html)** **AIR (incident)** · AIR: Improving Agent Safety through Incident Response [[paper](https://raw.githubusercontent.com/mlresearch/v306/main/assets/xiao26n/xiao26n.pdf)]
- **`arXiv 2026`** **Safe Personal RSI**: Evaluating and Repairing Personal-Agent Updates [[paper](https://arxiv.org/pdf/2611.23651)]

### Joint policy and guard design

- **[`NeurIPS 2025`](https://neurips.cc/virtual/2025/poster/116189)** **AgentBreeder**: Mitigating the AI Safety Risks of Multi-Agent Scaffolds via Self-Improvement [[paper](https://arxiv.org/pdf/2502.00757)]
- **`arXiv 2026`** **SHE**: Trajectory-driven Safety Harness Evolution for LLM Agents [[paper](https://arxiv.org/pdf/2608.09885v1)]
- **`arXiv 2026`** **ReasAlign**: Reasoning Enhanced Safety Alignment against Prompt Injection Attack [[paper](https://arxiv.org/pdf/2601.10173v1)]
- **`arXiv 2026`** **SafeEvolve**: Harness-Policy Co-Evolution from Agent Experience for Safety Alignment [[paper](https://arxiv.org/pdf/2609.02786)]
- **`arXiv 2026`** **SafeCoEvo**: Co-Evolving Safety Harnesses and Guards for LLM Agents at Test-Time [[paper](https://arxiv.org/pdf/2609.36580)]
- **`arXiv 2026`** **Evolution Under Fire**: Evolving Agent Safety Harnesses with Adaptive Injection Stressors [[paper](https://arxiv.org/pdf/2611.22583)]
- **[`NeurIPS 2026`](https://neurips.cc/virtual/2026/poster/152273)** **LiSA**: Lifelong Safety Adaptation via Conservative Policy Induction [[paper](https://arxiv.org/pdf/2605.14454)]
- **`arXiv 2026`** **Evolving harness** · Safe, Persistent, and Evolving Agent Harness for Understanding Partially Observable Worlds [[paper](https://arxiv.org/pdf/2610.11552)]
- **[`ICML 2026`](https://proceedings.mlr.press/v306/overman26b.html)** **Oversight Game** · The Oversight Game: Learning to Cooperatively Balance an AI Agent’s Safety and Autonomy [[paper](https://raw.githubusercontent.com/mlresearch/v306/main/assets/overman26b/overman26b.pdf)]
- **[`EMNLP 2026`](https://aclanthology.org/2026.emnlp-main.2100/)** **TAME**: A Trustworthy Test-Time Evolution of Agent Memory with Systematic Benchmarking [[paper](https://aclanthology.org/2026.emnlp-main.2100.pdf)]

[Back to contents](#table-of-contents)

## <img src="assets/icons/safety-retention.svg" height="30" align="absmiddle" alt="">Safety retention

A model can pass a safety test immediately after alignment and fail it after learning a task. Compare defenses built into the initial policy with those applied during later updates.

### Robustness to subsequent fine-tuning

- **`NeurIPS 2024`** **Vaccine**: Perturbation-aware Alignment for Large Language Models against Harmful Fine-tuning Attack [[paper](https://arxiv.org/pdf/2402.01109v6)]
- **`NeurIPS 2024`** **RepNoise** · Representation Noising: A Defence Mechanism Against Harmful Finetuning [[paper](https://arxiv.org/pdf/2405.14577v4)]
- **`ICLR 2025`** **TAR** · Tamper-Resistant Safeguards for Open-Weight LLMs [[paper](https://arxiv.org/pdf/2408.00761v4)]
- **`ICLR 2025`** **Booster**: Tackling Harmful Fine-tuning for Large Language Models via Attenuating Harmful Perturbation [[paper](https://arxiv.org/pdf/2409.01586v4)]
- **[`IEEE TIFS 2025`](https://doi.org/10.1109/TIFS.2025.3615412)** **T-Vaccine** · Targeted Vaccine: Safety Alignment for Large Language Models against Harmful Fine-Tuning via Layer-wise Perturbation [[paper](https://arxiv.org/pdf/2410.09760v3)]
- **[`NeurIPS 2025`](https://neurips.cc/virtual/2025/poster/115700)** **Panacea**: Mitigating Harmful Fine-tuning for Large Language Models via Post-fine-tuning Perturbation [[paper](https://arxiv.org/pdf/2501.18100)]
- **[`AAAI 2025`](https://ojs.aaai.org/index.php/AAAI/article/view/34762)** **NLSR**: Neuron-Level Safety Realignment of Large Language Models Against Harmful Fine-Tuning [[paper](https://arxiv.org/pdf/2412.12497)]
- **`arXiv 2025`** **Alignment retention** · Alleviating the Fear of Losing Alignment in LLM Fine-tuning [[paper](https://arxiv.org/pdf/2504.09757)]
- **[`NeurIPS 2026`](https://neurips.cc/virtual/2026/poster/153032)** **PEARL** · Suppressing Misaligned Behaviors in Language Models, Durably [[paper](https://arxiv.org/pdf/2611.05358)]
- **[`ACL 2026`](https://aclanthology.org/2026.acl-long.455/)** **CTRAP**: Embedding Collapse Trap to Safeguard Large Language Models from Harmful Fine-Tuning [[paper](https://aclanthology.org/2026.acl-long.455.pdf)]
- **[`ICLR 2026`](https://iclr.cc/virtual/2026/poster/10010632)** **One-shot patch** · Safety at One Shot: Patching Fine-Tuned LLMs with A Single Instance [[paper](https://arxiv.org/pdf/2601.01887)]
- **[`ICLR 2026`](https://iclr.cc/virtual/2026/poster/10007199)** **Antibody**: Strengthening Defense Against Harmful Fine-Tuning for Large Language Models via Attenuating Harmful Gradient Influence [[paper](https://arxiv.org/pdf/2603.00498)]
- **[`NeurIPS 2026`](https://neurips.cc/virtual/2026/poster/153207)** **Circuit anchors** · Safe Evolution with Circuit Anchors [[paper](https://arxiv.org/pdf/2608.05158)]
- **`arXiv 2026`** **SafeEvo**: Deciphering the Safety Alignment Mechanism and Evolution in Language Models [[paper](https://arxiv.org/pdf/2610.09600)]
- **[`NeurIPS 2026`](https://neurips.cc/virtual/2026/poster/151380)** **Outlier retention** · When Safety Becomes An Outlier: Understanding the Retention of LLM Safety Behaviors [[paper](https://arxiv.org/pdf/2611.10971)]
- **[`NeurIPS 2026`](https://neurips.cc/virtual/2026/poster/150750)** **FRPO** · Robust Policy Optimization to Prevent Catastrophic Forgetting [[paper](https://arxiv.org/pdf/2602.08813)]

### Safety during task adaptation

- **`ICLR 2024`** **Safety replay** · Fine-tuning Aligned Language Models Compromises Safety, Even When Users Do Not Intend To! [[paper](https://arxiv.org/pdf/2310.03693v1)]
- **`arXiv 2025`** **CoT pressure** · Monitoring Reasoning Models for Misbehavior and the Risks of Promoting Obfuscation [[paper](https://arxiv.org/pdf/2503.11926v1)]
- **[`Findings of EMNLP 2025`](https://aclanthology.org/2025.findings-emnlp.901/)** **Pre/post tuning** · Safeguard Fine-Tuned LLMs Through Pre- and Post-Tuning Model Merging [[paper](https://aclanthology.org/2025.findings-emnlp.901.pdf)]
- **[`ICLR 2025`](https://iclr.cc/virtual/2025/poster/30283)** **SaLoRA**: Safety-Alignment Preserved Low-Rank Adaptation [[paper](https://arxiv.org/pdf/2501.01765)]
- **[`NeurIPS 2025`](https://neurips.cc/virtual/2025/poster/115659)** **BDS** · Adaptive Defense against Harmful Fine-Tuning for Large Language Models via Bayesian Data Scheduler [[paper](https://arxiv.org/pdf/2510.27172)]
- **[`EMNLP 2025`](https://aclanthology.org/2025.emnlp-main.406/)** **LARF** · Layer-Aware Representation Filtering: Purifying Finetuning Data to Preserve LLM Safety Alignment [[paper](https://aclanthology.org/2025.emnlp-main.406.pdf)]
- **[`NeurIPS 2025`](https://neurips.cc/virtual/2025/poster/118236)** **DSS** · Shape it Up! Restoring LLM Safety during Finetuning [[paper](https://arxiv.org/pdf/2505.17196)]
- **[`ICML 2025`](https://proceedings.mlr.press/v267/lu25g.html)** **Safe Delta**: Consistently Preserving Safety when Fine-Tuning LLMs on Diverse Datasets [[paper](https://raw.githubusercontent.com/mlresearch/v267/main/assets/lu25g/lu25g.pdf)]
- **`arXiv 2026`** **SP-OPD**: Safety-Preserving On-Policy Distillation via Gradient-Guided Token Masking [[paper](https://arxiv.org/pdf/2612.12969v1)]
- **`arXiv 2026`** **Safety direction** · Mitigating Reasoning-Induced Misalignment via Safety-Direction Penalty [[paper](https://arxiv.org/pdf/2608.23497)]
- **[`Findings of ACL 2026`](https://aclanthology.org/2026.findings-acl.874/)** **Safety drift** · Preventing Safety Drift in Large Language Models via Coupled Weight and Activation Constraints [[paper](https://aclanthology.org/2026.findings-acl.874.pdf)]
- **[`EMNLP 2026`](https://aclanthology.org/2026.emnlp-main.50/)** **GR-SAP**: Generative Replay for Safety Alignment Preservation during Fine-Tuning [[paper](https://aclanthology.org/2026.emnlp-main.50.pdf)]
- **[`KDD 2026`](https://arxiv.org/abs/2603.07445v3)** **PACT** · Few Tokens, Big Leverage: Preserving Safety Alignment by Constraining Safety Tokens during Fine-tuning [[paper](https://arxiv.org/pdf/2603.07445)]
- **`arXiv 2026`** **SafeAnchor**: Preventing Cumulative Safety Erosion in Continual Domain Adaptation of Large Language Models [[paper](https://arxiv.org/pdf/2604.17691)]
- **[`ICML 2026`](https://proceedings.mlr.press/v306/chen26ba.html)** **SPARD**: Defending Harmful Fine-Tuning Attack via Safety Projection with Relevance–Diversity Data Selection [[paper](https://raw.githubusercontent.com/mlresearch/v306/main/assets/chen26ba/chen26ba.pdf)]
- **`arXiv 2026`** **ASCENT**: First-Order Optimal Fine-Tuning with Recalibration for Safety--Utility Co-Enhancement [[paper](https://arxiv.org/pdf/2610.08061)]
- **`arXiv 2026`** **ContextLift**: Breaking the Spurious Correlation Behind Conditional Emergent Misalignment [[paper](https://arxiv.org/pdf/2610.21633)]
- **[`ICLR 2026`](https://iclr.cc/virtual/2026/poster/10011231)** **Subspace guard** · A Guardrail for Safety Preservation: When Safety-Sensitive Subspace Meets Harmful-Resistant Null-Space [[paper](https://arxiv.org/pdf/2510.14301)]

[Back to contents](#table-of-contents)

## <img src="assets/icons/evaluation-and-resources.svg" height="30" align="absmiddle" alt="">Evaluation audit

We audited all **285 policy studies** (202 policy training + 83 safety preservation) across six main-text evaluation criteria: task utility, benign refusal, reasoning safety, action safety, resource cost, and post-update safety retention.

![Coverage of six tests, retesting by study focus, and overlap with reasoning or action tests.](assets/evaluation.png)

- **Safety preservation concentrates at the response level.** 94.0% of audited safety-preservation studies evaluate response-level behavior only. Within initial policy-training studies, post-update retesting remains rare across both response-only (13.0%) and reasoning/action (4.9%) work.
- **Reasoning and action channels lack same-metric retesting.** Only 24.5% of reasoning studies report a separate reasoning-safety evaluation, and 0% re-verify the same reasoning metric after further updates. Among action studies, 76.7% evaluate action safety, 6.7% verify post-execution environment state, and 0% re-verify the same action metric after updates.
- **Over-refusal and compute costs remain under-reported.** Task utility appears in 90.9% of policy studies, whereas separate benign refusal (39.9%) and resource cost (37.2%) are frequently omitted.

[Back to contents](#table-of-contents)
