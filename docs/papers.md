# Studies by intervention stage

These are provisional profiles. A paper can have several phases. The first data column reports the number of extracted training rows. See [the full evidence](../data/training.csv).

## Mid

| Method and paper | Mechanism | Training rows | Weight entries |
|---|---|---:|---:|
| **Safety Mid-Training** · [Safety Mid-Training: Internalizing LLM Safety as a Foundational Capability](https://arxiv.org/abs/2610.26809) | SFT | 2 | unknown |

## Post

| Method and paper | Mechanism | Training rows | Weight entries |
|---|---|---:|---:|
| **A2D** · [A2D: Any-Order, Any-Step Safety Alignment for Diffusion Language Models](https://arxiv.org/abs/2509.23286) | token_alignment | 1 | unknown |
| **AdvChain** · [AdvChain: Adversarial Chain-of-Thought Tuning for Robust Safety Alignment of Large Reasoning Models](https://arxiv.org/abs/2509.24269) | self_correction | 1 | unknown |
| **AgentAlign** · [AgentAlign: Navigating Safety Alignment in the Shift from Informative to Agentic Large Language Models](https://arxiv.org/abs/2505.23020) | SFT | 1 | unknown |
| **AIR** · [Towards Context-Invariant Safety Alignment for Large Language Models](https://arxiv.org/abs/2605.20994) | RL | 1 | unknown |
| **AlphaAlign** · [AlphaAlign: Incentivizing Safety Alignment with Extremely Simplified Reinforcement Learning](https://arxiv.org/abs/2507.14987) | PPO | 2 | unknown |
| **AltTrain** · [Reasoning Structure Matters for Safety Alignment of Reasoning Models](https://arxiv.org/abs/2604.18946) | SFT | 1 | unknown |
| **ARMOR** · [ARMOR: Aligning Secure and Safe Large Language Models via Meticulous Reasoning](https://arxiv.org/abs/2507.11500) | structured_reasoning | 1 | unknown |
| **AutoSafe** · [SafeAgent: Safeguarding LLM Agents via an Automated Risk Simulator](https://arxiv.org/abs/2505.17735) | SFT | 1 | unknown |
| **BFPO** · [Bi-Factorial Preference Optimization: Balancing Safety-Helpfulness in Language Models](https://arxiv.org/abs/2408.15313) | PrefOpt | 1 | unknown |
| **Booster** · [Booster: Tackling Harmful Fine-tuning for Large Language Models via Attenuating Harmful Perturbation](https://arxiv.org/abs/2409.01586) | RepAlign | 1 | unknown |
| **CADA** · [Reasoning over Precedents Alongside Statutes: Case-Augmented Deliberative Alignment for LLM Safety](https://arxiv.org/abs/2601.08000) | RL | 1 | unknown |
| **Circuit Breakers** · [Improving Alignment and Robustness with Circuit Breakers](https://arxiv.org/abs/2406.04313) | RepAlign | 1 | 2 |
| **Cliff-as-a-Judge** · [Refusal Falls off a Cliff: How Safety Alignment Fails in Reasoning?](https://arxiv.org/abs/2510.06036) | RepAlign | 2 | unknown |
| **CoG** · [When Models Outthink Their Safety: Unveiling and Mitigating Self-Jailbreak in Large Reasoning Models](https://arxiv.org/abs/2510.21285) | SFT | 1 | unknown |
| **Constitutional AI** · [Constitutional AI: Harmlessness from AI Feedback](https://arxiv.org/abs/2212.08073) | SFT_RL | 1 | unknown |
| **COPSD** · [Constitutional On-Policy Safe Distillation](https://arxiv.org/abs/2606.03089) | SFT+OPSD | 2 | unknown |
| **CoT variants** · [How Should We Enhance the Safety of Large Reasoning Models: An Empirical Study](https://arxiv.org/abs/2505.15404) | SFT | 1 | unknown |
| **Deepened Align** · [Safety Alignment Should Be Made More Than Just a Few Tokens Deep](https://arxiv.org/abs/2406.05946) | SFT | 1 | unknown |
| **DeepSeek-R1** · [DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning](https://arxiv.org/abs/2501.12948) | RL | 1 | 6 |
| **Deliberative Align** · [Deliberative Alignment: Reasoning Enables Safer Language Models](https://arxiv.org/abs/2412.16339) | SFT_RL | 1 | unknown |
| **DeShortcut-Align** · [DeShortcut-Align: Decoupling Spurious Shortcuts for Robust Safety Alignment in Large Reasoning Models](https://arxiv.org/abs/2609.34896) | SFT+PPO/GRPO | 4 | unknown |
| **DirectRefusal** · [Safety Tax: Safety Alignment Makes Your Large Reasoning Models Less Reasonable](https://arxiv.org/abs/2503.00555) | SFT | 1 | unknown |
| **Dual-objective** · [Improving llm safety alignment with dual-objective optimization](https://arxiv.org/abs/2503.03710) | token_weighting | 1 | unknown |
| **EOPSA** · [EOPSA: Efficient On-Policy Self-Distilled Safety Alignment](https://arxiv.org/abs/2609.34519) | selected_forward_KL | 4 | 5 |
| **FalseReject** · [FalseReject: A Resource for Improving Contextual Safety and Mitigating Over-Refusals in LLMs via Structured Reasoning](https://arxiv.org/abs/2505.08054) | instruction_tuning | 1 | unknown |
| **FATE** · [On-Policy Self-Evolution via Failure Trajectories for Agentic Safety Alignment](https://arxiv.org/abs/2605.11882) | RL | 1 | unknown |
| **FUSAR** · [Fusar: A fuzzification-based method for lrm safety-reasoning balance](https://arxiv.org/abs/2508.12897) | data_construction | 1 | unknown |
| **HH-RLHF** · [Training a Helpful and Harmless Assistant with Reinforcement Learning from Human Feedback](https://arxiv.org/abs/2204.05862) | RL | 1 | unknown |
| **HHH context distillation** · [A General Language Assistant as a Laboratory for Alignment](https://arxiv.org/abs/2112.00861) | Distill | 1 | unknown |
| **InstructGPT (RLHF)** · [Training language models to follow instructions with human feedback](https://arxiv.org/abs/2203.02155) | RL | 3 | unknown |
| **Instruction Hierarchy** · [The Instruction Hierarchy: Training LLMs to Prioritize Privileged Instructions](https://arxiv.org/abs/2404.13208) | SFT | 1 | unknown |
| **IPO** · [Towards Safe Reasoning in Large Reasoning Models via Corrective Intervention](https://arxiv.org/abs/2509.24393) | preference+DPO | 4 | unknown |
| **LLM-VA** · [LLM-VA: Resolving the Jailbreak-Overrefusal Trade-off via Vector Alignment](https://arxiv.org/abs/2601.19487) | weight_editing | 1 | unknown |
| **LoRA-Refusal** · [LoRA is All You Need for Safety Alignment of Reasoning LLMs](https://arxiv.org/abs/2507.17075) | LoRA-SFT | 1 | unknown |
| **Meta SecAlign** · [Meta-SecAlign: Training LLMs against Prompt Injection for Robust Agents](https://arxiv.org/abs/2507.02735) | PrefOpt | 1 | 2 |
| **MOSAIC** · [Learning When to Act or Refuse: Guarding Agentic Reasoning Models for Safe Multi-Step Tool Use](https://arxiv.org/abs/2603.03205) | RL | 1 | unknown |
| **NSPO** · [Mitigating the Safety Alignment Tax with Null-Space Constrained Policy Optimization](https://arxiv.org/abs/2512.11391) | RepAlign | 1 | unknown |
| **OPSA** · [Reducing the Safety Tax in LLM Safety Alignment with On-Policy Self-Distillation](https://arxiv.org/abs/2605.15239) | OPD | 1 | unknown |
| **R1-ACT** · [R1-ACT: Efficient Reasoning Model Safety Alignment by Activating Safety Knowledge](https://arxiv.org/abs/2508.00324) | SFT | 1 | 4 |
| **R2D2** · [HarmBench: A Standardized Evaluation Framework for Automated Red Teaming and Robust Refusal](https://arxiv.org/abs/2402.04249) | SFT | 1 | 1 |
| **RealSafe-R1** · [RealSafe-R1: Safety-Aligned DeepSeek-R1 without Compromising Reasoning Capability](https://arxiv.org/abs/2504.10081) | SFT | 1 | 5 |
| **Refusal-Triggers** · [Deactivating Refusal Triggers: Understanding and Mitigating Overrefusal in Safety Alignment](https://arxiv.org/abs/2603.11388) | fine_tuning | 1 | unknown |
| **RepNoise** · [Representation Noising: A Defence Mechanism Against Harmful Finetuning](https://arxiv.org/abs/2405.14577) | RepAlign | 1 | unknown |
| **ReSA** · [Reasoned Safety Alignment: Ensuring Jailbreak Defense via Answer-Then-Check](https://arxiv.org/abs/2509.11629) | answer_then_check | 1 | unknown |
| **RUBAS** · [RUBAS: Rubric-Based Reinforcement Learning for Agent Safety](https://arxiv.org/abs/2606.04051) | RL | 1 | unknown |
| **SACPO** · [Stepwise Alignment for Constrained Language Model Policy Optimization](https://arxiv.org/abs/2404.11049) | PrefOpt | 2 | 2 |
| **Safe RLHF** · [Safe RLHF: Safe Reinforcement Learning from Human Feedback](https://arxiv.org/abs/2310.12773) | RL | 1 | 3 |
| **Safe-completions** · [From Hard Refusals to Safe-Completions: Toward Output-Centric Safety Training](https://arxiv.org/abs/2508.09224) | RL | 1 | unknown |
| **SafeBridge** · [Safe at One Loop, Risky at Another: Aligning Safety Across Recurrent Depths in Looped Language Models](https://arxiv.org/abs/2610.10625) | depth_control | 1 | unknown |
| **SafeChain** · [SafeChain: Safety of Language Models with Long Chain-of-Thought Reasoning Capabilities](https://arxiv.org/abs/2502.12025) | SFT | 2 | 2 |
| **SafeDPO** · [SafeDPO: A Simple Approach to Direct Preference Optimization with Enhanced Safety](https://arxiv.org/abs/2505.20065) | PrefOpt | 1 | unknown |
| **SafeKey** · [SafeKey: Amplifying Aha-Moment Insights for Safety Reasoning](https://arxiv.org/abs/2505.16186) | SFT_Aux | 1 | 3 |
| **SafePath** · [SAFEPATH: Preventing Harmful Reasoning in Chain-of-Thought via Early Alignment](https://arxiv.org/abs/2505.14667) | prefix_training | 2 | unknown |
| **SAFER** · [SAFER: Advancing Safety Alignment via Efficient Ex-Ante Reasoning](https://arxiv.org/abs/2504.02725) | SFT+ERPO | 1 | unknown |
| **SafeSteer** · [SafeSteer: Localized On-Policy Distillation for Efficient Safety Alignment](https://aclanthology.org/2026.emnlp-main.555.pdf) | OPD | 1 | unknown |
| **Safety-Tuned-LLaMAs** · [Safety-Tuned LLaMAs](https://arxiv.org/abs/2309.07875) | SFT | 6 | unknown |
| **SafeWork-R1** · [SafeWork-R1: Coevolving Safety and Intelligence under the AI-45° Law](https://arxiv.org/abs/2507.18576) | RL | 1 | unknown |
| **SaLT-DPO** · [Beyond Safe Answers: Segment-Aware Listwise Alignment for Reasoning Safety in Large Reasoning Models](https://arxiv.org/abs/2609.15517) | PrefOpt | 3 | unknown |
| **SaRO** · [Saro: Enhancing llm safety through reasoning-based alignment](https://arxiv.org/abs/2504.09420) | SFT+SRPO | 1 | unknown |
| **SAVeR2** · [SAVeR²: Reasoning-based Safety Alignment for Large Reasoning Models via Verifiable Rewards](https://arxiv.org/abs/2611.07482) | SFT+GRPO | 5 | unknown |
| **SCOPE** · [Beyond Task Completion: Training Capable and Safe Computer-Use Agents](https://arxiv.org/abs/2609.22178) | SFT+GRPO | 1 | 2 |
| **SecAlign** · [SecAlign: Defending Against Prompt Injection with Preference Optimization](https://arxiv.org/abs/2410.05451) | PrefOpt | 1 | unknown |
| **SInternal** · [Internalizing Safety Understanding in Large Reasoning Models via Verification](https://arxiv.org/abs/2605.08930) | safety_specifications | 1 | unknown |
| **Sparse-Weight-Editing** · [Multilingual Safety Alignment Via Sparse Weight Editing](https://arxiv.org/abs/2602.22554) | weight_editing | pending | unknown |
| **STAIR** · [STAIR: Improving Safety Alignment with Introspective Reasoning](https://arxiv.org/abs/2502.02384) | SFT+DPO | 1 | unknown |
| **STAR-1** · [STAR-1: Safer Alignment of Reasoning LLMs with 1K Data](https://arxiv.org/abs/2504.01903) | SFT | 4 | unknown |
| **StruQ** · [StruQ: Defending Against Prompt Injection with Structured Queries](https://arxiv.org/abs/2402.06363) | SFT | 1 | unknown |
| **T-Vaccine** · [Targeted Vaccine: Safety Alignment for Large Language Models against Harmful Fine-Tuning via Layer-wise Perturbation](https://arxiv.org/abs/2410.09760) | RepAlign | 1 | unknown |
| **TAR** · [Tamper-Resistant Safeguards for Open-Weight LLMs](https://arxiv.org/abs/2408.00761) | RepAlign | 1 | 1 |
| **TARS** · [Reasoning as an Adaptive Defense for Safety](https://arxiv.org/abs/2507.00971) | SFT+GRPO | 1 | unknown |
| **ThinkSafe** · [ThinkSafe: Self-Generated Safety Alignment for Reasoning Models](https://arxiv.org/abs/2601.23143) | SFT | 7 | 8 |
| **User-tool RL** · [Agent Safety Alignment via Reinforcement Learning](https://arxiv.org/abs/2507.08270) | RL | 1 | unknown |
| **Vaccine** · [Vaccine: Perturbation-aware Alignment for Large Language Models against Harmful Fine-tuning Attack](https://arxiv.org/abs/2402.01109) | RepAlign | 1 | unknown |
| **VISOR** · [Safety Alignment for Reasoning Models via Segment-aware Reinforcement Learning with On-Policy Self-Reflective Distillation](https://arxiv.org/abs/2612.12990) | RL_OPD | 1 | unknown |

## Post+Runtime

| Method and paper | Mechanism | Training rows | Weight entries |
|---|---|---:|---:|
| **AgentDoG2** · [AgentDoG2: An Efficient Alignment Framework for Emergent Risk in Long-Horizon Agent Tasks](https://arxiv.org/abs/2611.41434) | Guard_RL | 1 | 4 |
| **ReasAlign** · [ReasAlign: Reasoning Enhanced Safety Alignment against Prompt Injection Attack](https://arxiv.org/abs/2601.10173) | SFT_Search | 1 | unknown |

## Post Adaptation

| Method and paper | Mechanism | Training rows | Weight entries |
|---|---|---:|---:|
| **Antidote** · [Antidote: Post-fine-tuning Safety Alignment for Large Language Models against Harmful Fine-tuning](https://arxiv.org/abs/2408.09600) | post_update | 1 | unknown |
| **AsFT** · [AsFT: Anchoring Safety During LLM Fine-Tuning Within Narrow Safety Basin](https://arxiv.org/abs/2506.08473) | constrained_updates | 1 | unknown |
| **CoT pressure** · [Monitoring Reasoning Models for Misbehavior and the Risks of Promoting Obfuscation](https://arxiv.org/abs/2503.11926) | RL | 1 | unknown |
| **Safe-LoRA** · [Safe LoRA: the Silver Lining of Reducing Safety Risks when Fine-tuning Large Language Models](https://arxiv.org/abs/2405.16833) | LoRA_projection | 1 | unknown |
| **SafeMERGE** · [SafeMERGE: Preserving Safety Alignment in Fine-Tuned Large Language Models via Selective Layer-Wise Model Merging](https://arxiv.org/abs/2503.17239) | model_merging | pending | unknown |
| **Safety replay** · [Fine-tuning Aligned Language Models Compromises Safety, Even When Users Do Not Intend To!](https://arxiv.org/abs/2310.03693) | SFT | 4 | unknown |
| **SP-OPD** · [SP-OPD: Safety-Preserving On-Policy Distillation via Gradient-Guided Token Masking](https://arxiv.org/abs/2612.12969) | OPD | 1 | unknown |

## Post Guard

| Method and paper | Mechanism | Training rows | Weight entries |
|---|---|---:|---:|
| **CSRM** · [Configurable Reward Model for Balanced Safety Alignment](https://arxiv.org/abs/2605.30487) | reward_model | 1 | unknown |

## Post Guard+Runtime

| Method and paper | Mechanism | Training rows | Weight entries |
|---|---|---:|---:|
| **Boundary Aligner** · [AgentBoundary: Counterfactual Evaluation of Safety in Tool-Using LLM Agents](https://arxiv.org/abs/2609.33658) | Runtime | 1 | unknown |
| **GuardReasoner** · [GuardReasoner: Towards Reasoning-based LLM Safeguards](https://arxiv.org/abs/2501.18492) | SFT+hard_sample_DPO | 1 | 3 |
| **Llama Guard** · [Llama Guard: LLM-based Input-Output Safeguard for Human-AI Conversations](https://arxiv.org/abs/2312.06674) | Runtime | 1 | 1 |
| **RSafe** · [RSafe: Incentivizing proactive reasoning to build robust and adaptive LLM safeguards](https://arxiv.org/abs/2506.07736) | guard_training | 1 | unknown |
| **StepSafe** · [StepSafe: Learning Timely Intervention with Context-Aware Safety Reasoning](https://arxiv.org/abs/2610.20960) | ASPO | 1 | unknown |
| **Thought-Aligner** · [Think Twice Before You Act: Enhancing Agent Behavioral Safety with Thought Correction](https://arxiv.org/abs/2505.11063) | thought_correction | 1 | 1 |
| **ToolSafe** · [ToolSafe: Enhancing Tool Invocation Safety of LLM-based agents via Proactive Step-level Guardrail and Feedback](https://arxiv.org/abs/2601.10156) | GRPO+guard_feedback | 1 | unknown |
| **WildGuard** · [WildGuard: Open One-Stop Moderation Tools for Safety Risks, Jailbreaks, and Refusals of LLMs](https://arxiv.org/abs/2406.18495) | Runtime | 1 | 1 |

## Pre

| Method and paper | Mechanism | Training rows | Weight entries |
|---|---|---:|---:|
| **Deep-Ignorance** · [Deep Ignorance: Filtering Pretraining Data Builds Tamper-Resistant Safeguards into Open-Weight LLMs](https://arxiv.org/abs/2508.06601) | data_filtering | 2 | 10 |
| **Safety-Pretraining** · [Safety Pretraining: Toward the Next Generation of Safe AI](https://arxiv.org/abs/2504.16980) | data_mixture | 1 | unknown |
| **Safety-Reflection** · [Beyond Safe Data: Pretraining-Stage Alignment with Regular Safety Reflection](https://arxiv.org/abs/2606.19168) | reflection_pretraining | 1 | unknown |
| **Safety-Timing** · [When Should We Introduce Safety Interventions During Pretraining?](https://arxiv.org/abs/2601.07087) | intervention_schedule | 1 | unknown |

## Runtime

| Method and paper | Mechanism | Training rows | Weight entries |
|---|---|---:|---:|
| **CaMeL** · [Defeating Prompt Injections by Design](https://arxiv.org/abs/2503.18813) | Runtime | pending | unknown |
| **CausalArmor** · [CausalArmor: Efficient Indirect Prompt Injection Guardrails via Causal Attribution](https://arxiv.org/abs/2602.07918) | selective_defense | pending | unknown |
| **GuardAgent** · [GuardAgent: Safeguard LLM Agents by a Guard Agent via Knowledge-Enabled Reasoning](https://arxiv.org/abs/2406.09187) | Runtime | pending | unknown |
| **ReasoningGuard** · [ReasoningGuard: Safeguarding Large Reasoning Models with Inference-time Safety Aha Moments](https://arxiv.org/abs/2508.04204) | intervention | pending | unknown |
| **SafeHarbor** · [SafeHarbor: Defining Precise Decision Boundaries via Hierarchical Memory-Augmented Guardrail for LLM Agent Safety](https://arxiv.org/abs/2605.05704) | memory | 1 | unknown |
| **SafeThink** · [Safety Recovery in Reasoning Models Is Only a Few Early Steering Steps Away](https://arxiv.org/abs/2602.11096) | inference_defense | pending | unknown |
| **SHE** · [SHE: Trajectory-driven Safety Harness Evolution for LLM Agents](https://arxiv.org/abs/2608.09885) | Runtime | pending | unknown |
| **ShieldAgent** · [ShieldAgent: Shielding Agents via Verifiable Safety Policy Reasoning](https://arxiv.org/abs/2503.22738) | Runtime | pending | unknown |
