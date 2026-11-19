# Feature and hardware support

[中文](support.md) · [English](support.en.md)

Unit tests first, then the common core tasks. A state is upgraded only after a real run bound to the current pin.

| Task | CPU | NVIDIA / CUDA | AMD / ROCm | Ascend |
| --- | --- | --- | --- | --- |
| [Unit tests](testing.md) | Unverified | Partially verified | Unverified | Verified |
| [KappaTune example](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/KappaTune) | Unverified | Blocked | Not applicable | Blocked |
| [AdaMSS fine-tuning](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/adamss_finetuning) | Unverified | Blocked | Not applicable | Blocked |
| [ALoRA fine-tuning](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/alora_finetuning) | Unverified | Unverified | Not applicable | Blocked |
| [Arrow multitask](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/arrow_multitask) | Unverified | Blocked | Not applicable | Blocked |
| [ASTRA fine-tuning](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/astra_finetuning) | Unverified | Blocked | Not applicable | Blocked |
| [bdlora fine-tuning](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/bdlora_finetuning) | Unverified | Blocked | Not applicable | Blocked |
| [BeFT fine-tuning](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/beft_finetuning) | Unverified | Blocked | Not applicable | Blocked |
| [BOFT ControlNet example](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/boft_controlnet) | Unverified | Blocked | Not applicable | Blocked |
| [BOFT DreamBooth fine-tuning](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/boft_dreambooth) | Unverified | Blocked | Not applicable | Blocked |
| [Cartridge self-study](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/cartridge_self_study) | Unverified | Blocked | Not applicable | Blocked |
| [Causal language modeling](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/causal_language_modeling) | Unverified | Verified | Not applicable | Blocked |
| [Conditional generation](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/conditional_generation) | Unverified | Blocked | Not applicable | Blocked |
| [CorDA fine-tuning](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/corda_finetuning) | Unverified | Blocked | Not applicable | Blocked |
| [CPT fine-tuning](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/cpt_finetuning) | Unverified | Blocked | Not applicable | Blocked |
| [DEFT DreamBooth fine-tuning](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/deft_dreambooth) | Unverified | Blocked | Not applicable | Blocked |
| [DEFT fine-tuning](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/deft_finetuning) | Unverified | Unverified | Not applicable | Blocked |
| [DeLoRA fine-tuning](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/delora_finetuning) | Unverified | Unverified | Not applicable | Blocked |
| [DNA language models](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/dna_language_models) | Unverified | Blocked | Not applicable | Blocked |
| [DoRA fine-tuning](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/dora_finetuning) | Unverified | Blocked | Not applicable | Blocked |
| [Ephemeral GPU offloading example](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/ephemeral_gpu_offloading) | Unverified | Blocked | Not applicable | Blocked |
| [EVA fine-tuning](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/eva_finetuning) | Unverified | Blocked | Not applicable | Blocked |
| [Evaluation](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/evaluation) | Unverified | Blocked | Not applicable | Blocked |
| [Feature extraction](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/feature_extraction) | Unverified | Verified | Not applicable | Blocked |
| [fp4 fine-tuning](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/fp4_finetuning) | Unverified | Blocked | Not applicable | Blocked |
| [FROD fine-tuning](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/frod_finetuning) | Unverified | Unverified | Not applicable | Blocked |
| [GLoRA fine-tuning](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/glora_finetuning) | Unverified | Unverified | Not applicable | Blocked |
| [GraLoRA fine-tuning](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/gralora_finetuning) | Unverified | Unverified | Not applicable | Blocked |
| [HiRA fine-tuning](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/hira_finetuning) | Unverified | Unverified | Not applicable | Blocked |
| [HRA DreamBooth fine-tuning](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/hra_dreambooth) | Unverified | Blocked | Not applicable | Blocked |
| [Image classification](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/image_classification) | Unverified | Blocked | Not applicable | Blocked |
| [int8 training](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/int8_training) | Unverified | Blocked | Not applicable | Blocked |
| [KaSA fine-tuning](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/kasa_finetuning) | Unverified | Verified | Not applicable | Blocked |
| [Lily fine-tuning](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/lily_finetuning) | Unverified | Unverified | Not applicable | Blocked |
| [LoftQ fine-tuning](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/loftq_finetuning) | Unverified | Blocked | Not applicable | Blocked |
| [LoRA DreamBooth fine-tuning](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/lora_dreambooth) | Unverified | Blocked | Not applicable | Blocked |
| [LoRA finetuning transformer engine example](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/lora_finetuning_transformer_engine) | Unverified | Blocked | Not applicable | Blocked |
| [LoRA GA fine-tuning](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/lora_ga_finetuning) | Unverified | Blocked | Not applicable | Blocked |
| [LoRA-FA fine-tuning](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/lorafa_finetune) | Unverified | Blocked | Not applicable | Blocked |
| [MICA fine-tuning](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/mica_finetuning) | Unverified | Verified | Not applicable | Blocked |
| [MISS fine-tuning](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/miss_finetuning) | Unverified | Blocked | Not applicable | Blocked |
| [MonteCLoRA fine-tuning](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/monteclora_finetuning) | Unverified | Unverified | Not applicable | Blocked |
| [Multiple adapters](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/multi_adapter_examples) | Unverified | Blocked | Not applicable | Blocked |
| [Multilayer perceptron](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/multilayer_perceptron) | Unverified | Blocked | Not applicable | Blocked |
| [OFT DreamBooth fine-tuning](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/oft_dreambooth) | Unverified | Blocked | Not applicable | Blocked |
| [OLoRA fine-tuning](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/olora_finetuning) | Unverified | Blocked | Not applicable | Blocked |
| [orthogonal subspace learning example](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/orthogonal_subspace_learning) | Unverified | Blocked | Not applicable | Blocked |
| [PaCA fine-tuning](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/paca_finetuning) | Unverified | Blocked | Not applicable | Blocked |
| [PEANUT fine-tuning](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/peanut_finetuning) | Unverified | Unverified | Not applicable | Blocked |
| [PiSSA fine-tuning](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/pissa_finetuning) | Unverified | Blocked | Not applicable | Blocked |
| [Poly](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/poly) | Unverified | Blocked | Not applicable | Blocked |
| [PSoft fine-tuning](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/psoft_finetuning) | Unverified | Blocked | Not applicable | Blocked |
| [PVERA example](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/pvera) | Unverified | Blocked | Not applicable | Blocked |
| [QALoRA fine-tuning](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/qalora_finetuning) | Unverified | Blocked | Not applicable | Blocked |
| [RandLoRA fine-tuning](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/randlora_finetuning) | Unverified | Unverified | Not applicable | Blocked |
| [RoAd fine-tuning](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/road_finetuning) | Unverified | Unverified | Not applicable | Blocked |
| [Semantic segmentation](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/semantic_segmentation) | Unverified | Blocked | Not applicable | Blocked |
| [Sequence classification](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/sequence_classification) | Unverified | Verified | Not applicable | Blocked |
| [SFT](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/sft) | Unverified | Unverified | Not applicable | Blocked |
| [Shadow fine-tuning](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/shadow_finetuning) | Unverified | Verified | Not applicable | Blocked |
| [ShiRA fine-tuning](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/shira_finetuning) | Unverified | Blocked | Not applicable | Blocked |
| [Stable Diffusion](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/stable_diffusion) | Unverified | Blocked | Not applicable | Blocked |
| [SuperTuning fine-tuning](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/supertuning_finetuning) | Unverified | Unverified | Not applicable | Blocked |
| [Token classification](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/token_classification) | Unverified | Blocked | Not applicable | Blocked |
| [UniLoRA fine-tuning](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/unilora_finetuning) | Unverified | Verified | Not applicable | Blocked |
| [WaveFT fine-tuning](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/waveft_finetuning) | Unverified | Blocked | Not applicable | Blocked |
| [X-LoRA](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/xlora) | Unverified | Blocked | Not applicable | Blocked |
