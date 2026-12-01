# Validation

[中文](validation.md) · [English](validation.en.md)

Sections follow the order in the support table. Each section records device status, validation scope, run evidence and blockers.

[Feature and hardware support](support.en.md) · [Acceptance and reproduction](testing.en.md)

<a id="unit-tests"></a>

## Upstream unit tests

Recorded host: 14 passed, 0 skipped (`python tools/run_host_tests.py`). Pins, the task/scope model, the upstream snapshot and packaging only; no device acceptance.

| Device | Result |
| --- | --- |
| CPU | Passed |
| NVIDIA / CUDA | Passed |
| AMD / ROCm | Unverified |
| Ascend | Unverified |

**Official suites / CPU**

- `smoke`: 22 collected, 22 passed, 0 failed, 0 skipped; hardware NVIDIA GeForce RTX 4090 (probe); commit `c77c81b9bfd0`
  platform skip executed: locale-encoding regression only manifests on Windows (official assertions unchanged)

**Official suites / NVIDIA / CUDA**

- `smoke`: 22 collected, 22 passed, 0 failed, 0 skipped; hardware NVIDIA GeForce RTX 4090 (probe); commit `c77c81b9bfd0`
  platform skip executed: locale-encoding regression only manifests on Windows (official assertions unchanged)

<a id="adamss-finetuning"></a>

## AdaMSS fine-tuning

Upstream example: [`examples/adamss_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/adamss_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | Ran unmodified glue_adamss_asa_example.py on RTX 4090 with Jittor 85f71db14 using roberta-base and GLUE MRPC with ASA enabled; completed 2 full epochs (230 steps) and 408-example validation with zero backend fallbacks. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

See `example:adamss-finetuning:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="alora-finetuning"></a>

## ALoRA fine-tuning

Upstream example: [`examples/alora_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/alora_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | Ran unmodified alora_finetuning.py on RTX 4090 with Jittor 85f71db14 using tiny-random-LlamaForCausalLM and local Alpaca fixture; completed training, adapter save, and generation with zero backend fallbacks. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

See `example:alora-finetuning:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="astra-finetuning"></a>

## ASTRA fine-tuning

Upstream example: [`examples/astra_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/astra_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | Ran unmodified Astra preprocess.py (Qwen/Qwen2.5-0.5B + WikiText-2 calibration) and astra_finetuning.py (2 training steps) on RTX 4090 with Jittor 85f71db14 and zero backend fallbacks. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

See `example:astra-finetuning:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="beft-finetuning"></a>

## BeFT fine-tuning

Upstream example: [`examples/beft_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/beft_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | Ran unmodified beft_finetuning.py on RTX 4090 with Jittor 85f71db14 using bigscience/mt0-small and Financial PhraseBank; completed training and evaluation with zero backend fallbacks. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

See `example:beft-finetuning:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="boft-controlnet"></a>

## BOFT ControlNet example

Upstream example: [`examples/boft_controlnet`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/boft_controlnet)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | Ran unmodified boft_controlnet/train_controlnet.py on RTX 4090 with Jittor bdc5c9647 and Diffusers 0.34.0 using SD1.5 and local conditioning dataset (128x128, BOFT block_size 16, single-factor mode, --seed 42, offline wandb disabled, 2 FP32 training steps plus 4x50-step LightControlNetPipeline validation generation) with zero backend fallbacks. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

See `example:boft-controlnet:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="boft-dreambooth"></a>

## BOFT DreamBooth fine-tuning

Upstream example: [`examples/boft_dreambooth`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/boft_dreambooth)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | Ran unmodified boft_dreambooth/train_dreambooth.py on RTX 4090 with Jittor 85f71db14 and Diffusers 0.34.0 using SD1.5 (128x128, BOFT block_size 8, single-factor mode, gradient_checkpointing, offline wandb disabled, 2 FP32 steps) with zero backend fallbacks. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

See `example:boft-dreambooth:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="cartridge-self-study"></a>

## Cartridge self-study

Upstream example: [`examples/cartridge_self_study`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/cartridge_self_study)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | Ran unmodified Cartridge synthesize.py and train_distill.py on RTX 4090 with Jittor 85f71db14 using Qwen/Qwen2.5-0.5B (4 synthesized samples, 2 distillation steps) with zero backend fallbacks. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

See `example:cartridge-self-study:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="causal-language-modeling"></a>

## Causal language modeling

Upstream example: [`examples/causal_language_modeling`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/causal_language_modeling)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | Ran unmodified peft_prompt_tuning_clm.ipynb on RTX 4090 with Jittor 85f71db14 using bigscience/bloomz-560m and locally cached ought/raft twitter_complaints Parquet with in-process dataset mapping; completed all 50 epochs of Prompt Tuning, evaluation, local save/reload, and generation with zero backend fallbacks. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

See `example:causal-language-modeling:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="conditional-generation"></a>

## Conditional generation

Upstream example: [`examples/conditional_generation`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/conditional_generation)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | Ran unmodified conditional_generation/peft_adalora_seq2seq.py on RTX 4090 with Jittor 85f71db14 using facebook/bart-base and Twitter Financial News Sentiment; completed all 8 epochs of AdaLoRA dynamic rank allocation (kthvalue), evaluation, adapter reload, and generation with zero backend fallbacks. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

See `example:conditional-generation:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="corda-finetuning"></a>

## CorDA fine-tuning

Upstream example: [`examples/corda_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/corda_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | Ran unmodified two-stage corda_finetuning workflow on RTX 4090 with Jittor bdc5c9647: preprocess.py (Qwen/Qwen2.5-0.5B, 8 wikitext2 calibration samples, r=8, torch.use_deterministic_algorithms(True)) followed by corda_finetuning.py (yahma/alpaca-cleaned, 2 CorDA fine-tuning steps + adapter save) with zero backend fallbacks. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

See `example:corda-finetuning:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="cpt-finetuning"></a>

## CPT fine-tuning

Upstream example: [`examples/cpt_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/cpt_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | Ran unmodified cpt_train_and_inference.ipynb on RTX 4090 with Jittor 85f71db14 using bigscience/bloom-1b7 and GLUE SST-2; completed 5 epochs (500 steps) of CPT fine-tuning and 100-example validation with zero backend fallbacks. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

See `example:cpt-finetuning:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="deft-dreambooth"></a>

## DEFT DreamBooth fine-tuning

Upstream example: [`examples/deft_dreambooth`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/deft_dreambooth)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | Ran unmodified deft_dreambooth/train_dreambooth.py on RTX 4090 with Jittor 85f71db14 and Diffusers 0.34.0 using SD1.5 (128x128, DeFT rank 8, 2 FP32 steps) with zero backend fallbacks. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

See `example:deft-dreambooth:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="deft-finetuning"></a>

## DEFT fine-tuning

Upstream example: [`examples/deft_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/deft_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | Ran unmodified deft_finetuning.py on RTX 4090 with Jittor 85f71db14 using tiny-random-LlamaForCausalLM and local Alpaca fixture with zero backend fallbacks. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

See `example:deft-finetuning:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="delora-finetuning"></a>

## DeLoRA fine-tuning

Upstream example: [`examples/delora_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/delora_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | Ran unmodified delora_finetuning.py on RTX 4090 with Jittor 85f71db14 and tensorboardX using tiny-random-LlamaForCausalLM and local Alpaca fixture; completed training and adapter save with zero backend fallbacks. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

See `example:delora-finetuning:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="dora-finetuning"></a>

## DoRA fine-tuning

Upstream example: [`examples/dora_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/dora_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | Ran unmodified dora_finetuning.py on RTX 4090 with Jittor 85f71db14 using tiny-random-LlamaForCausalLM and local Alpaca fixture with DoRA enabled and zero backend fallbacks. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

See `example:dora-finetuning:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="ephemeral-gpu-offloading"></a>

## Ephemeral GPU offloading example

Upstream example: [`examples/ephemeral_gpu_offloading`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/ephemeral_gpu_offloading)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | Ran unmodified load_with_dora.py --ephemeral_gpu_offload on RTX 4090 with Jittor 85f71db14 using tiny-random-LlamaForCausalLM and DoRA adapter with zero backend fallbacks. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

See `example:ephemeral-gpu-offloading:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="evaluation"></a>

## Evaluation

Upstream example: [`examples/evaluation`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/evaluation)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | Ran unmodified lora-lm-eval.ipynb end-to-end on RTX 4090 with Jittor bdc5c9647 using bert-base-cased, stanfordnlp/imdb (all 5 epochs / 3,910 LoRA updates), and full 10,042-row HellaSwag lm-eval evaluation before and after local adapter reload with explicit [CLS] prefix token and zero backend fallbacks. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

See `example:evaluation:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="feature-extraction"></a>

## Feature extraction

Upstream example: [`examples/feature_extraction`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/feature_extraction)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | Ran unmodified peft_lora_embedding_semantic_search.py on RTX 4090 with Jittor 85f71db14 using tiny-random-bert and smangrul/amazon_esci --sanity_test (2 steps + eval) with zero backend fallbacks. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

See `example:feature-extraction:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="fp4-finetuning"></a>

## fp4 fine-tuning

Upstream example: [`examples/fp4_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/fp4_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | Ran unmodified finetune_fp4_opt_bnb_peft.py on RTX 4090 with Jittor 85f71db14 and bitsandbytes 0.50.2 using facebook/opt-350m (4-bit NF4 double quantization, Abirate/english_quotes, 20 updates and generation) with zero backend fallbacks. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

See `example:fp4-finetuning:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="frod-finetuning"></a>

## FROD fine-tuning

Upstream example: [`examples/frod_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/frod_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | Ran unmodified frod_text_classification.py on RTX 4090 with Jittor 85f71db14 using roberta-base and GLUE SST-2 for 4 optimizer steps; sparse COO coalesce and FRoD fine-tuning passed with zero backend fallbacks. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

See `example:frod-finetuning:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="glora-finetuning"></a>

## GLoRA fine-tuning

Upstream example: [`examples/glora_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/glora_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | Ran unmodified glora_finetuning.py on RTX 4090 with Jittor 85f71db14 using tiny-random-LlamaForCausalLM and local Alpaca fixture with zero backend fallbacks. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

See `example:glora-finetuning:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="gralora-finetuning"></a>

## GraLoRA fine-tuning

Upstream example: [`examples/gralora_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/gralora_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | Ran unmodified gralora_finetuning.py on RTX 4090 with Jittor 85f71db14 using tiny-random-LlamaForCausalLM and local Alpaca fixture with zero backend fallbacks. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

See `example:gralora-finetuning:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="hira-finetuning"></a>

## HiRA fine-tuning

Upstream example: [`examples/hira_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/hira_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | Ran unmodified hira_finetuning.py on RTX 4090 with Jittor 85f71db14 using tiny-random-LlamaForCausalLM and local Alpaca fixture with zero backend fallbacks. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

See `example:hira-finetuning:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="hra-dreambooth"></a>

## HRA DreamBooth fine-tuning

Upstream example: [`examples/hra_dreambooth`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/hra_dreambooth)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | Ran unmodified hra_dreambooth/train_dreambooth.py on RTX 4090 with Jittor bdc5c9647 and Diffusers 0.34.0 using SD1.5 (128x128, HRA rank 8, --report_to none, 2 FP32 steps) with zero backend fallbacks. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

See `example:hra-dreambooth:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="image-classification"></a>

## Image classification

Upstream example: [`examples/image_classification`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/image_classification)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | Ran unmodified image_classification_timm_peft_lora.ipynb on RTX 4090 with Jittor 85f71db14 and timm 1.0.31 using timm/poolformer_m36.sail_in1k and official Beans dataset (with hf-hub: prefix for timm 1.0 model resolution and skipping offline Hub push/reload cells; completed all 10 epochs of LoRA fine-tuning and evaluation) with zero backend fallbacks. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

See `example:image-classification:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="kasa-finetuning"></a>

## KaSA fine-tuning

Upstream example: [`examples/kasa_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/kasa_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | Ran unmodified kasa_finetuning.py on RTX 4090 with Jittor 85f71db14 using tiny-random-LlamaForCausalLM and stanfordnlp/imdb slice with default gradient_checkpointing enabled for 2 steps with zero backend fallbacks. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

See `example:kasa-finetuning:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="lily-finetuning"></a>

## Lily fine-tuning

Upstream example: [`examples/lily_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/lily_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | Ran unmodified lily_finetuning.py on RTX 4090 with Jittor 85f71db14 using tiny-random-LlamaForCausalLM and local Alpaca fixture with zero backend fallbacks. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

See `example:lily-finetuning:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="loftq-finetuning"></a>

## LoftQ fine-tuning

Upstream example: [`examples/loftq_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/loftq_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | Ran unmodified quantize_save_load.py on RTX 4090 with Jittor 85f71db14 and bitsandbytes 0.50.2 using google-bert/bert-base-uncased (4-bit NF4, rank 16, 1 iteration); completed LoftQ quantization, save, and reload with zero backend fallbacks. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

See `example:loftq-finetuning:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="lora-dreambooth"></a>

## LoRA DreamBooth fine-tuning

Upstream example: [`examples/lora_dreambooth`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/lora_dreambooth)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | Ran unmodified lora_dreambooth/train_dreambooth.py on RTX 4090 with Jittor 85f71db14 and Diffusers 0.34.0 using SD1.5 (128x128, default RandomCrop, LoRA rank 4, 2 FP32 steps) with zero backend fallbacks. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

See `example:lora-dreambooth:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="lora-ga-finetuning"></a>

## LoRA GA fine-tuning

Upstream example: [`examples/lora_ga_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/lora_ga_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | Ran unmodified lora_ga_finetuning.py on RTX 4090 with Jittor 85f71db14 using gpt2 and Salesforce/wikitext; completed gradient-estimation initialization and full training with zero backend fallbacks. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

See `example:lora-ga-finetuning:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="lorafa-finetune"></a>

## LoRA-FA fine-tuning

Upstream example: [`examples/lorafa_finetune`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/lorafa_finetune)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | Ran unmodified lorafa_finetuning.py on RTX 4090 with Jittor 85f71db14 using facebook/opt-125m and local math QA fixture; completed LoRA-FA frozen-A/trainable-B training and save with zero backend fallbacks. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

See `example:lorafa-finetune:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="mica-finetuning"></a>

## MICA fine-tuning

Upstream example: [`examples/mica_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/mica_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | Ran unmodified mica_finetuning.py on RTX 4090 with Jittor 85f71db14 using tiny-random-LlamaForCausalLM and stanfordnlp/imdb slice for 2 steps with zero backend fallbacks. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

See `example:mica-finetuning:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="miss-finetuning"></a>

## MISS fine-tuning

Upstream example: [`examples/miss_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/miss_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | Ran unmodified miss_finetuning.py on RTX 4090 with Jittor 85f71db14 using Qwen/Qwen2.5-0.5B and stanfordnlp/imdb slice with default gradient_checkpointing enabled for 2 steps with zero backend fallbacks. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

See `example:miss-finetuning:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="monteclora-finetuning"></a>

## MonteCLoRA fine-tuning

Upstream example: [`examples/monteclora_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/monteclora_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | Ran unmodified sequence_classification_finetune_monteclora.py on RTX 4090 with Jittor 85f71db14 using roberta-base and GLUE MRPC; completed MonteCLoRA CUDA Gamma/Wishart sampling and 1-epoch train/eval with zero backend fallbacks. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

See `example:monteclora-finetuning:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="multilayer-perceptron"></a>

## Multilayer perceptron

Upstream example: [`examples/multilayer_perceptron`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/multilayer_perceptron)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | Ran unmodified multilayer_perceptron_lora.ipynb on RTX 4090 with Jittor 85f71db14 (skipping offline Hub push/reload cells); completed both baseline and LoRA training loops and inference checks with zero backend fallbacks. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

See `example:multilayer-perceptron:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="oft-dreambooth"></a>

## OFT DreamBooth fine-tuning

Upstream example: [`examples/oft_dreambooth`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/oft_dreambooth)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | Ran unmodified oft_dreambooth/train_dreambooth.py on RTX 4090 with Jittor 85f71db14 and Diffusers 0.34.0 using SD1.5 (128x128, OFT block_size 32, 2 FP32 steps) with zero backend fallbacks. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

See `example:oft-dreambooth:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="olora-finetuning"></a>

## OLoRA fine-tuning

Upstream example: [`examples/olora_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/olora_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | Ran unmodified olora_finetuning.py on RTX 4090 with Jittor 85f71db14 using facebook/opt-350m and local Alpaca fixture; completed OLoRA orthogonal init, training, and save with zero backend fallbacks. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

See `example:olora-finetuning:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="paca-finetuning"></a>

## PaCA fine-tuning

Upstream example: [`examples/paca_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/paca_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | Ran unmodified paca_finetuning.py on RTX 4090 with Jittor 85f71db14 using tiny-random-LlamaForCausalLM and local Alpaca fixture for 2 optimizer steps with zero backend fallbacks. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

See `example:paca-finetuning:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="peanut-finetuning"></a>

## PEANUT fine-tuning

Upstream example: [`examples/peanut_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/peanut_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | Ran unmodified peanut_finetuning.py on RTX 4090 with Jittor 85f71db14 using tiny-random-LlamaForCausalLM and local Alpaca fixture with zero backend fallbacks. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

See `example:peanut-finetuning:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="pissa-finetuning"></a>

## PiSSA fine-tuning

Upstream example: [`examples/pissa_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/pissa_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | Ran unmodified pissa_finetuning.py on RTX 4090 with Jittor 85f71db14 using Qwen/Qwen2.5-0.5B and stanfordnlp/imdb slice for 2 steps with zero backend fallbacks. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

See `example:pissa-finetuning:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="psoft-finetuning"></a>

## PSoft fine-tuning

Upstream example: [`examples/psoft_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/psoft_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | Ran unmodified psoft_finetuning.py on RTX 4090 with Jittor 85f71db14 and trl 0.29.1 using tiny-random-LlamaForCausalLM and stanfordnlp/imdb slice for 2 optimizer steps with zero backend fallbacks. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

See `example:psoft-finetuning:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="pvera"></a>

## PVERA example

Upstream example: [`examples/pvera`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/pvera)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | Ran unmodified confidence_interval_generation.py on RTX 4090 with Jittor 85f71db14 using facebook/dinov2-base and official Beans dataset; LazyLinear, Tensor.mode, and PVeRA confidence interval generation passed with zero backend fallbacks. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

See `example:pvera:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="randlora-finetuning"></a>

## RandLoRA fine-tuning

Upstream example: [`examples/randlora_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/randlora_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | Ran unmodified randlora_finetuning.py on RTX 4090 with Jittor 85f71db14 using tiny-random-LlamaForCausalLM and local Alpaca fixture with zero backend fallbacks. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

See `example:randlora-finetuning:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="road-finetuning"></a>

## RoAd fine-tuning

Upstream example: [`examples/road_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/road_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | Ran unmodified road_finetuning.py on RTX 4090 with Jittor 85f71db14 using facebook/opt-125m and local Alpaca fixture with zero backend fallbacks. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

See `example:road-finetuning:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="sequence-classification"></a>

## Sequence classification

Upstream example: [`examples/sequence_classification`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/sequence_classification)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | Ran unmodified peft_no_lora_accelerate.py on RTX 4090 with Jittor 85f71db14 using tiny-random-bert and GLUE MRPC (1 epoch P-Tuning train + eval) with zero backend fallbacks. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

See `example:sequence-classification:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="sft"></a>

## SFT

Upstream example: [`examples/sft`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/sft)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | Ran unmodified examples/sft/train.py on RTX 4090 with Jittor 85f71db14 using tiny-random-gpt2 and openassistant-guanaco for 2 LoRA SFT steps with zero backend fallbacks. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

See `example:sft:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="shadow-finetuning"></a>

## Shadow fine-tuning

Upstream example: [`examples/shadow_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/shadow_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | Ran unmodified shadow_finetuning.py on RTX 4090 with Jittor 85f71db14 using tiny-random-gpt2 (2 steps, reload, generation, standalone save) with zero backend fallbacks. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

See `example:shadow-finetuning:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="shira-finetuning"></a>

## ShiRA fine-tuning

Upstream example: [`examples/shira_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/shira_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | Ran unmodified shira_finetuning.py on RTX 4090 with Jittor 85f71db14 using facebook/opt-125m and local Alpaca fixture; completed training, eval, save, and adapter reload with zero backend fallbacks. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

See `example:shira-finetuning:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="stable-diffusion"></a>

## Stable Diffusion

Upstream example: [`examples/stable_diffusion`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/stable_diffusion)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | Ran unmodified stable_diffusion/train_dreambooth.py loha on RTX 4090 with Jittor 85f71db14, Diffusers 0.34.0, and tensorboardX using SD1.5 (128x128, 2 FP32 steps with TensorBoard logging) with zero backend fallbacks. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

See `example:stable-diffusion:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="supertuning-finetuning"></a>

## SuperTuning fine-tuning

Upstream example: [`examples/supertuning_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/supertuning_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | Ran unmodified supertuning_finetuning.py on RTX 4090 with Jittor 85f71db14 using tiny-random-LlamaForCausalLM and local Alpaca fixture; completed 1-epoch training and adapter save with zero backend fallbacks. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

See `example:supertuning-finetuning:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="token-classification"></a>

## Token classification

Upstream example: [`examples/token_classification`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/token_classification)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | Ran unmodified peft_lora_ner.ipynb on RTX 4090 with Jittor 85f71db14 using bert-base-cased and full CoNLL-2003 dataset (5 epochs, 2,195 LoRA NER steps, seqeval validation, local adapter save/reload, and entity pipeline inference; skipped offline Hub login/upload) with zero backend fallbacks. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

See `example:token-classification:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="unilora-finetuning"></a>

## UniLoRA fine-tuning

Upstream example: [`examples/unilora_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/unilora_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | Ran unmodified unilora_finetuning.py on RTX 4090 with Jittor 85f71db14 using tiny-random-LlamaForCausalLM and stanfordnlp/imdb slice with default gradient_checkpointing enabled for 2 steps with zero backend fallbacks. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

See `example:unilora-finetuning:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="waveft-finetuning"></a>

## WaveFT fine-tuning

Upstream example: [`examples/waveft_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/waveft_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | Ran unmodified waveft_finetuning.py on RTX 4090 with Jittor 85f71db14 using facebook/opt-125m and local Alpaca fixture with zero backend fallbacks. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

See `example:waveft-finetuning:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="kappatune"></a>

## KappaTune example

Upstream example: [`examples/KappaTune`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/KappaTune)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | The unmodified script requires full Mixtral-8x7B-Instruct weights absent from the offline cache and remains blocked. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="arrow-multitask"></a>

## Arrow multitask

Upstream example: [`examples/arrow_multitask`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/arrow_multitask)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | The unmodified script requires microsoft/Phi-3-mini-4k-instruct and 13 remote Hub task/general adapters absent from the offline cache and remains blocked. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="bdlora-finetuning"></a>

## bdlora fine-tuning

Upstream example: [`examples/bdlora_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/bdlora_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | The unmodified notebook requires gated checkpoint meta-llama/Llama-3.2-1B absent from the offline cache and remains blocked. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="dna-language-models"></a>

## DNA language models

Upstream example: [`examples/dna_language_models`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/dna_language_models)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | The unmodified notebook requires gagneurlab/SpeciesLM and InstaDeepAI/nucleotide_transformer_downstream_tasks absent from the offline cache and remains blocked. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="eva-finetuning"></a>

## EVA fine-tuning

Upstream example: [`examples/eva_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/eva_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | The unmodified script requires gated checkpoint meta-llama/Llama-3.1-8B absent from the offline cache and remains blocked. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="int8-training"></a>

## int8 training

Upstream example: [`examples/int8_training`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/int8_training)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | The unmodified notebook hardcodes facebook/opt-6.7b with 8-bit quantization; the 6.7B weights are absent from the offline cache and this case remains blocked. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="lora-finetuning-transformer-engine"></a>

## LoRA finetuning transformer engine example

Upstream example: [`examples/lora_finetuning_transformer_engine`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/lora_finetuning_transformer_engine)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Upstream example requires the proprietary NVIDIA TransformerEngine extension (transformer_engine), which is absent from the standard Jittor CUDA environment. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="multi-adapter-examples"></a>

## Multiple adapters

Upstream example: [`examples/multi_adapter_examples`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/multi_adapter_examples)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | The unmodified example requires remote Hub adapters smangrul/tinyllama_lora_* absent from the offline cache and remains blocked. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="orthogonal-subspace-learning"></a>

## orthogonal subspace learning example

Upstream example: [`examples/orthogonal_subspace_learning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/orthogonal_subspace_learning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | The unmodified script requires the metaeval/num-glue dataset, which is unavailable offline and returns 404 on the mirror. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="poly"></a>

## Poly

Upstream example: [`examples/poly`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/poly)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | The unmodified script hardcodes google/flan-t5-xl and SuperGLUE evaluation fixtures unavailable in the offline environment. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="qalora-finetuning"></a>

## QALoRA fine-tuning

Upstream example: [`examples/qalora_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/qalora_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Upstream example depends on AutoGPTQ / GPTQModel native PyTorch CUDA quantization extensions and remains blocked on the Jittor backend. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="semantic-segmentation"></a>

## Semantic segmentation

Upstream example: [`examples/semantic_segmentation`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/semantic_segmentation)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | The unmodified upstream notebook configures SegFormer target_modules as ["q_proj", "v_proj"] instead of query/value, failing adapter injection without editing upstream code. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="xlora"></a>

## X-LoRA

Upstream example: [`examples/xlora`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/xlora)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Upstream example targets the Rust-based mistralrs runtime rather than Python PEFT execution and remains blocked. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |
