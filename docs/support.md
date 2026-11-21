# 功能与芯片支持

[中文](support.md) · [English](support.en.md)

单测优先；其余按常用核心任务排序。状态只有在绑定当前 pin 的真实执行记录之后才会升级。

| 任务 | CPU | NVIDIA / CUDA | AMD / ROCm | Ascend |
| --- | --- | --- | --- | --- |
| [单测](testing.md) | 未验证 | 部分验证 | 未验证 | 已验证 |
| [KappaTune 示例](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/KappaTune) | 未验证 | 阻塞 | 不适用 | 阻塞 |
| [AdaMSS 微调](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/adamss_finetuning) | 未验证 | 阻塞 | 不适用 | 阻塞 |
| [ALoRA 微调](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/alora_finetuning) | 未验证 | 已验证 | 不适用 | 阻塞 |
| [Arrow 多任务](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/arrow_multitask) | 未验证 | 阻塞 | 不适用 | 阻塞 |
| [ASTRA 微调](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/astra_finetuning) | 未验证 | 阻塞 | 不适用 | 阻塞 |
| [bdlora 微调](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/bdlora_finetuning) | 未验证 | 阻塞 | 不适用 | 阻塞 |
| [BeFT 微调](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/beft_finetuning) | 未验证 | 已验证 | 不适用 | 阻塞 |
| [BOFT ControlNet 示例](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/boft_controlnet) | 未验证 | 阻塞 | 不适用 | 阻塞 |
| [BOFT DreamBooth 微调](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/boft_dreambooth) | 未验证 | 阻塞 | 不适用 | 阻塞 |
| [Cartridge 自学习](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/cartridge_self_study) | 未验证 | 阻塞 | 不适用 | 阻塞 |
| [因果语言建模](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/causal_language_modeling) | 未验证 | 已验证 | 不适用 | 阻塞 |
| [条件生成](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/conditional_generation) | 未验证 | 阻塞 | 不适用 | 阻塞 |
| [CorDA 微调](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/corda_finetuning) | 未验证 | 阻塞 | 不适用 | 阻塞 |
| [CPT 微调](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/cpt_finetuning) | 未验证 | 已验证 | 不适用 | 阻塞 |
| [DEFT DreamBooth 微调](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/deft_dreambooth) | 未验证 | 阻塞 | 不适用 | 阻塞 |
| [DEFT 微调](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/deft_finetuning) | 未验证 | 已验证 | 不适用 | 阻塞 |
| [DeLoRA 微调](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/delora_finetuning) | 未验证 | 阻塞 | 不适用 | 阻塞 |
| [DNA 语言模型](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/dna_language_models) | 未验证 | 阻塞 | 不适用 | 阻塞 |
| [DoRA 微调](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/dora_finetuning) | 未验证 | 已验证 | 不适用 | 阻塞 |
| [Ephemeral GPU offloading 示例](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/ephemeral_gpu_offloading) | 未验证 | 已验证 | 不适用 | 阻塞 |
| [EVA 微调](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/eva_finetuning) | 未验证 | 阻塞 | 不适用 | 阻塞 |
| [评估](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/evaluation) | 未验证 | 已验证 | 不适用 | 阻塞 |
| [特征提取](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/feature_extraction) | 未验证 | 已验证 | 不适用 | 阻塞 |
| [fp4 微调](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/fp4_finetuning) | 未验证 | 阻塞 | 不适用 | 阻塞 |
| [FROD 微调](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/frod_finetuning) | 未验证 | 阻塞 | 不适用 | 阻塞 |
| [GLoRA 微调](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/glora_finetuning) | 未验证 | 已验证 | 不适用 | 阻塞 |
| [GraLoRA 微调](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/gralora_finetuning) | 未验证 | 已验证 | 不适用 | 阻塞 |
| [HiRA 微调](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/hira_finetuning) | 未验证 | 已验证 | 不适用 | 阻塞 |
| [HRA DreamBooth 微调](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/hra_dreambooth) | 未验证 | 阻塞 | 不适用 | 阻塞 |
| [图像分类](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/image_classification) | 未验证 | 阻塞 | 不适用 | 阻塞 |
| [int8 训练](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/int8_training) | 未验证 | 阻塞 | 不适用 | 阻塞 |
| [KaSA 微调](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/kasa_finetuning) | 未验证 | 已验证 | 不适用 | 阻塞 |
| [Lily 微调](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/lily_finetuning) | 未验证 | 已验证 | 不适用 | 阻塞 |
| [LoftQ 微调](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/loftq_finetuning) | 未验证 | 阻塞 | 不适用 | 阻塞 |
| [LoRA DreamBooth 微调](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/lora_dreambooth) | 未验证 | 阻塞 | 不适用 | 阻塞 |
| [LoRA finetuning transformer engine 示例](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/lora_finetuning_transformer_engine) | 未验证 | 阻塞 | 不适用 | 阻塞 |
| [LoRA GA 微调](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/lora_ga_finetuning) | 未验证 | 阻塞 | 不适用 | 阻塞 |
| [LoRA-FA 微调](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/lorafa_finetune) | 未验证 | 阻塞 | 不适用 | 阻塞 |
| [MICA 微调](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/mica_finetuning) | 未验证 | 已验证 | 不适用 | 阻塞 |
| [MISS 微调](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/miss_finetuning) | 未验证 | 已验证 | 不适用 | 阻塞 |
| [MonteCLoRA 微调](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/monteclora_finetuning) | 未验证 | 阻塞 | 不适用 | 阻塞 |
| [多适配器](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/multi_adapter_examples) | 未验证 | 阻塞 | 不适用 | 阻塞 |
| [多层感知机](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/multilayer_perceptron) | 未验证 | 已验证 | 不适用 | 阻塞 |
| [OFT DreamBooth 微调](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/oft_dreambooth) | 未验证 | 阻塞 | 不适用 | 阻塞 |
| [OLoRA 微调](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/olora_finetuning) | 未验证 | 已验证 | 不适用 | 阻塞 |
| [orthogonal subspace learning 示例](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/orthogonal_subspace_learning) | 未验证 | 阻塞 | 不适用 | 阻塞 |
| [PaCA 微调](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/paca_finetuning) | 未验证 | 阻塞 | 不适用 | 阻塞 |
| [PEANUT 微调](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/peanut_finetuning) | 未验证 | 已验证 | 不适用 | 阻塞 |
| [PiSSA 微调](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/pissa_finetuning) | 未验证 | 已验证 | 不适用 | 阻塞 |
| [Poly 多适配器](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/poly) | 未验证 | 阻塞 | 不适用 | 阻塞 |
| [PSoft 微调](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/psoft_finetuning) | 未验证 | 阻塞 | 不适用 | 阻塞 |
| [PVERA 示例](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/pvera) | 未验证 | 阻塞 | 不适用 | 阻塞 |
| [QALoRA 微调](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/qalora_finetuning) | 未验证 | 阻塞 | 不适用 | 阻塞 |
| [RandLoRA 微调](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/randlora_finetuning) | 未验证 | 已验证 | 不适用 | 阻塞 |
| [RoAd 微调](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/road_finetuning) | 未验证 | 已验证 | 不适用 | 阻塞 |
| [语义分割](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/semantic_segmentation) | 未验证 | 阻塞 | 不适用 | 阻塞 |
| [序列分类](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/sequence_classification) | 未验证 | 已验证 | 不适用 | 阻塞 |
| [SFT](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/sft) | 未验证 | 已验证 | 不适用 | 阻塞 |
| [Shadow 微调](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/shadow_finetuning) | 未验证 | 已验证 | 不适用 | 阻塞 |
| [ShiRA 微调](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/shira_finetuning) | 未验证 | 阻塞 | 不适用 | 阻塞 |
| [Stable Diffusion](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/stable_diffusion) | 未验证 | 阻塞 | 不适用 | 阻塞 |
| [SuperTuning 微调](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/supertuning_finetuning) | 未验证 | 阻塞 | 不适用 | 阻塞 |
| [词元分类](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/token_classification) | 未验证 | 已验证 | 不适用 | 阻塞 |
| [UniLoRA 微调](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/unilora_finetuning) | 未验证 | 已验证 | 不适用 | 阻塞 |
| [WaveFT 微调](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/waveft_finetuning) | 未验证 | 已验证 | 不适用 | 阻塞 |
| [X-LoRA](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/xlora) | 未验证 | 阻塞 | 不适用 | 阻塞 |
