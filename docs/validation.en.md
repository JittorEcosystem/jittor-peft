# Validation

[中文](validation.md) · [English](validation.en.md)

Sections follow the order in the support table. Each section records device status, validation scope, run evidence and blockers.

[Feature and hardware support](support.en.md) · [Acceptance and reproduction](testing.en.md)

<a id="unit-tests"></a>

## Upstream unit tests

Recorded host: 10 passed, 0 skipped (`python tools/run_host_tests.py`). Pins, the task/scope model, the upstream snapshot and packaging only; no device acceptance.

| Device | Result |
| --- | --- |
| CPU | Unverified |
| NVIDIA / CUDA | Partially verified |
| AMD / ROCm | Unverified |
| Ascend | Passed |

**Official suites / NVIDIA / CUDA**

- `smoke`: 22 collected, 21 passed, 0 failed, 1 skipped; hardware NVIDIA GeForce RTX 4090; commit `c77c81b9bfd0`

**Official suites / Ascend**

- `smoke`: 22 collected, 22 passed, 0 failed, 0 skipped; hardware Ascend 910B3 (probe); commit `c77c81b9bfd0`
  platform skip executed: locale-encoding regression only manifests on Windows (official assertions unchanged)

<a id="causal-language-modeling"></a>

## Causal language modeling

Upstream example: [`examples/causal_language_modeling`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/causal_language_modeling)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | official suite peft_ln_tuning_clm.ipynb,peft_prefix_tuning_clm.ipynb,peft_prompt_tuning_clm.ipynb |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Measured on Ascend 910B3: peft 0.21.4.dev0 and the official smoke suite (22/22) run; the 66 official examples are individual training recipes that each need a specific base model and dataset (e.g. roberta-large + GLUE, SD checkpoints), and most are Colab notebooks with pip-install / push_to_hub network cells, so they cannot run end-to-end on this host. |

See `causal-language-modeling:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="deft-finetuning"></a>

## DEFT fine-tuning

Upstream example: [`examples/deft_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/deft_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | official suite deft_finetuning.py |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | The official DEFT script ran on one Ascend 910B3 with local candidate 39c0109549ae437356ba073c5b1a008674506bf3. With q_proj in a two-layer tiny Llama, four synthetic training records and two validation records, it completed one epoch and one optimizer step, saving the adapter and RNG checkpoint. Backend fallback was forbidden and the exit status was 0. Validation of the pinned integration build remains pending. |

See `deft-finetuning:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="delora-finetuning"></a>

## DeLoRA fine-tuning

Upstream example: [`examples/delora_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/delora_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | official suite delora_finetuning.py |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | The official DeLoRA script ran on one Ascend 910B3 with local candidate 39c0109549ae437356ba073c5b1a008674506bf3. With q_proj in a two-layer tiny Llama, four synthetic training records and two validation records, it completed one epoch and one optimizer step, saving the adapter and RNG checkpoint. Backend fallback was forbidden and the exit status was 0. Validation of the pinned integration build remains pending. |

See `delora-finetuning:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="feature-extraction"></a>

## Feature extraction

Upstream example: [`examples/feature_extraction`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/feature_extraction)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | official suite examples/feature_extraction/peft_lora_embedding_semantic_search.py |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Measured on Ascend 910B3: peft 0.21.4.dev0 and the official smoke suite (22/22) run; the 66 official examples are individual training recipes that each need a specific base model and dataset (e.g. roberta-large + GLUE, SD checkpoints), and most are Colab notebooks with pip-install / push_to_hub network cells, so they cannot run end-to-end on this host. |

See `feature-extraction:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="frod-finetuning"></a>

## FROD fine-tuning

Upstream example: [`examples/frod_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/frod_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | official suite frod_text_classification.py |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Measured on Ascend 910B3: peft 0.21.4.dev0 and the official smoke suite (22/22) run; the 66 official examples are individual training recipes that each need a specific base model and dataset (e.g. roberta-large + GLUE, SD checkpoints), and most are Colab notebooks with pip-install / push_to_hub network cells, so they cannot run end-to-end on this host. |

See `frod-finetuning:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="glora-finetuning"></a>

## GLoRA fine-tuning

Upstream example: [`examples/glora_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/glora_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | official suite glora_finetuning.py |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | On Ascend 910B3, the official script targeted q_proj in a two-layer tiny Llama with four local synthetic records. With device seeding supplied, it completed training and evaluation, then checkpointing stopped at missing torch.npu.random.get_rng_state. Applying the NPU RNG API changes from candidate 9bbffeff19a6fa8bb2c345f4d07c123bfafd3325 to the pinned runtime completed two training steps, evaluation, checkpoint save and adapter reload with zero fallback and exit status 0. |

See `glora-finetuning:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="gralora-finetuning"></a>

## GraLoRA fine-tuning

Upstream example: [`examples/gralora_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/gralora_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | official suite gralora_finetuning.py |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | The official GraLoRA script ran on one Ascend 910B3 with the attention and matmul changes from local candidate 112755ab1a41ab5153521ba081bf25e3b8610560. With q_proj in a two-layer tiny Llama, four synthetic training records and two validation records, it completed one epoch and one optimizer step, saving the adapter and RNG checkpoint. Backend fallback was forbidden and the exit status was 0. Validation of the pinned integration build remains pending. |

See `gralora-finetuning:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="hira-finetuning"></a>

## HiRA fine-tuning

Upstream example: [`examples/hira_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/hira_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | official suite hira_finetuning.py |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | The official HiRA script loaded the model and tokenized the data on the pinned framework, then exited with status 1 because Transformers Trainer initialization requires torch.npu.manual_seed_all. Candidate 3aab00449f221dfe5924fa739a11e98fab68c23d used q_proj in a two-layer tiny Llama and four synthetic samples on one Ascend 910B3. It completed two optimization steps, evaluation, adapter save and reload with zero CPU fallback and exit status 0. |

See `hira-finetuning:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="lily-finetuning"></a>

## Lily fine-tuning

Upstream example: [`examples/lily_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/lily_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | official suite lily_finetuning.py |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | The official Lily script ran on one Ascend 910B3 with local candidate 112755ab1a41ab5153521ba081bf25e3b8610560. With q_proj in a two-layer tiny Llama, four synthetic training records and two validation records, it completed one epoch and one optimizer step, saving the adapter and RNG checkpoint. Backend fallback was forbidden and the exit status was 0. Validation of the pinned integration build remains pending. |

See `lily-finetuning:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="monteclora-finetuning"></a>

## MonteCLoRA fine-tuning

Upstream example: [`examples/monteclora_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/monteclora_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | official suite sequence_classification_finetune_monteclora.py |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Measured on Ascend 910B3: peft 0.21.4.dev0 and the official smoke suite (22/22) run; the 66 official examples are individual training recipes that each need a specific base model and dataset (e.g. roberta-large + GLUE, SD checkpoints), and most are Colab notebooks with pip-install / push_to_hub network cells, so they cannot run end-to-end on this host. |

See `monteclora-finetuning:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="multilayer-perceptron"></a>

## Multilayer perceptron

Upstream example: [`examples/multilayer_perceptron`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/multilayer_perceptron)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: the first 16 notebook cells (including the LoRA training and parameter checks) all run; the last cell pulls `BenjaminB/peft-lora-with-custom-model` from the Hub for the round-trip check, which needs HF write credentials and a public artifact (ValueError: Can't find 'adapter_config.json'). |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Passed | Used the official notebook's synthetic data and MLP for one epoch of training and evaluation each for the baseline and LoRA models on one Ascend 910B3. Replaced the Hub cells with a local adapter save and reload, then verified matching predictions on Ascend with zero CPU fallback. |

See `example:multilayer-perceptron:ascend` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="peanut-finetuning"></a>

## PEANUT fine-tuning

Upstream example: [`examples/peanut_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/peanut_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | official suite peanut_finetuning.py |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | The official PEANuT script ran on one Ascend 910B3 with the attention and matmul changes from local candidate 112755ab1a41ab5153521ba081bf25e3b8610560. With q_proj in a two-layer tiny Llama, four synthetic training records and two validation records, it completed one epoch and one optimizer step, saving the adapter and RNG checkpoint. Backend fallback was forbidden and the exit status was 0. Validation of the pinned integration build remains pending. |

See `peanut-finetuning:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="randlora-finetuning"></a>

## RandLoRA fine-tuning

Upstream example: [`examples/randlora_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/randlora_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | official suite randlora_finetuning.py |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | The official RandLoRA example ran on one Ascend 910B3 with local candidate 112755ab1a41ab5153521ba081bf25e3b8610560. It targeted q_proj in a two-layer tiny Llama, completed one epoch with four local synthetic training records, and saved the adapter. Backend fallback was forbidden and the exit status was 0. Validation against the integration pin is pending. |

See `randlora-finetuning:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="road-finetuning"></a>

## RoAd fine-tuning

Upstream example: [`examples/road_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/road_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | official suite road_finetuning.py |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | The official RoAd example ran on one Ascend 910B3 with local candidate 112755ab1a41ab5153521ba081bf25e3b8610560. It targeted up_proj in a two-layer tiny Llama, completed one epoch with four local synthetic training records, and saved the adapter. Backend fallback was forbidden and the exit status was 0. Validation against the integration pin is pending. |

See `road-finetuning:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="sequence-classification"></a>

## Sequence classification

Upstream example: [`examples/sequence_classification`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/sequence_classification)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | official suite examples/sequence_classification/peft_no_lora_accelerate.py |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Measured on Ascend 910B3: peft 0.21.4.dev0 and the official smoke suite (22/22) run; the 66 official examples are individual training recipes that each need a specific base model and dataset (e.g. roberta-large + GLUE, SD checkpoints), and most are Colab notebooks with pip-install / push_to_hub network cells, so they cannot run end-to-end on this host. |

See `sequence-classification:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="sft"></a>

## SFT

Upstream example: [`examples/sft`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/sft)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | official suite train.py |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Measured on Ascend 910B3: peft 0.21.4.dev0 and the official smoke suite (22/22) run; the 66 official examples are individual training recipes that each need a specific base model and dataset (e.g. roberta-large + GLUE, SD checkpoints), and most are Colab notebooks with pip-install / push_to_hub network cells, so they cannot run end-to-end on this host. |

See `sft:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="shadow-finetuning"></a>

## Shadow fine-tuning

Upstream example: [`examples/shadow_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/shadow_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | official suite shadow_finetuning.py |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Passed | On Ascend 910B3, the official script completed two training steps, adapter reload, generation and standalone shadow save with synthetic tiny GPT-2 and the built-in text. The run forbade backend fallback, disabled automatic graph replay and exited with status 0. The run with automatic graph replay enabled hit SIGSEGV in aclmdlRIDestroy after saving artifacts. |

See `shadow-finetuning:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

See `example:shadow-finetuning:ascend` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="supertuning-finetuning"></a>

## SuperTuning fine-tuning

Upstream example: [`examples/supertuning_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/supertuning_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | official suite supertuning_finetuning.py |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | With module hook tables exposed in local candidate 53e6172fe9b9b3db2583fcefd499caea3610920f, the official Super-Tuning script completed one epoch on one Ascend 910B3 with a two-layer tiny Llama, q_proj and four synthetic training records. It saved the adapter and RNG checkpoint with fallback forbidden and exit status 0. Validation against the integration pin is pending. |

See `supertuning-finetuning:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="kappatune"></a>

## KappaTune example

Upstream example: [`examples/KappaTune`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/KappaTune)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: with the compat surface from Jittor/jittor#18190, torchao, transformers and peft all import. The 66 official examples still need to run one by one on device with their training scripts (most need a dataset and a base model); only the upstream smoke suite is recorded so far (21 passed / 1 skipped, see the unit row). |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Measured on Ascend 910B3: peft 0.21.4.dev0 and the official smoke suite (22/22) run; the 66 official examples are individual training recipes that each need a specific base model and dataset (e.g. roberta-large + GLUE, SD checkpoints), and most are Colab notebooks with pip-install / push_to_hub network cells, so they cannot run end-to-end on this host. |

<a id="adamss-finetuning"></a>

## AdaMSS fine-tuning

Upstream example: [`examples/adamss_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/adamss_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: with the compat surface from Jittor/jittor#18190, torchao, transformers and peft all import. The 66 official examples still need to run one by one on device with their training scripts (most need a dataset and a base model); only the upstream smoke suite is recorded so far (21 passed / 1 skipped, see the unit row). |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Measured on Ascend 910B3: peft 0.21.4.dev0 and the official smoke suite (22/22) run; the 66 official examples are individual training recipes that each need a specific base model and dataset (e.g. roberta-large + GLUE, SD checkpoints), and most are Colab notebooks with pip-install / push_to_hub network cells, so they cannot run end-to-end on this host. |

<a id="alora-finetuning"></a>

## ALoRA fine-tuning

Upstream example: [`examples/alora_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/alora_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: with the compat surface from Jittor/jittor#18190, torchao, transformers and peft all import. The 66 official examples still need to run one by one on device with their training scripts (most need a dataset and a base model); only the upstream smoke suite is recorded so far (21 passed / 1 skipped, see the unit row). |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | The official aLoRA script on the pinned framework stopped in Trainer because torch.npu.manual_seed_all was missing. Candidate b3eb2b387c31ae591d7846750be8107ce3f06919 corrected masked row assignment on Ascend. With tiny Llama and four synthetic training samples, the official FP16 configuration reported a NaN gradient norm, saved and reloaded the adapter, and exceeded the 160-second limit during default generation. A local script copy using FP32, no warmup, and a three-token generation limit completed one optimizer step, adapter save and reload, and generation with zero CPU fallback and exit status 0. A native torch_npu control using the same Transformers, Accelerate, and Datasets versions generated the same three-token text. The two runtimes reported different gradient norms. The native FP16 control exited at its first optimizer step because Adam.step rejected the grad_scaler argument. |

<a id="arrow-multitask"></a>

## Arrow multitask

Upstream example: [`examples/arrow_multitask`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/arrow_multitask)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: with the compat surface from Jittor/jittor#18190, torchao, transformers and peft all import. The 66 official examples still need to run one by one on device with their training scripts (most need a dataset and a base model); only the upstream smoke suite is recorded so far (21 passed / 1 skipped, see the unit row). |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Measured on Ascend 910B3: peft 0.21.4.dev0 and the official smoke suite (22/22) run; the 66 official examples are individual training recipes that each need a specific base model and dataset (e.g. roberta-large + GLUE, SD checkpoints), and most are Colab notebooks with pip-install / push_to_hub network cells, so they cannot run end-to-end on this host. |

<a id="astra-finetuning"></a>

## ASTRA fine-tuning

Upstream example: [`examples/astra_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/astra_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: with the compat surface from Jittor/jittor#18190, torchao, transformers and peft all import. The 66 official examples still need to run one by one on device with their training scripts (most need a dataset and a base model); only the upstream smoke suite is recorded so far (21 passed / 1 skipped, see the unit row). |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | On one Ascend 910B3, the pinned framework ran the official preprocessing script with tiny Llama and four synthetic calibration samples and saved the residual model and initial adapter. The script used automatic model placement. The training script hit a tokenizer subprocess failure even at num_proc=1. With serial tokenization in a local copy, the pinned framework reached Trainer initialization and failed because torch.npu.manual_seed_all was absent. Candidate 4952e8ee2e43d18ebe8201e2322e5fe754622baf completed preprocessing with explicit NPU placement. Instrumentation confirmed that all 14 eigh calls received NPU tensors and evaluated through the host NumPy callback. The serial script copy then completed two updates and saved the adapter. Native torch_npu completed the same workflow. Both logged training loss 10.76. The 14 residual matrices merged with the initial adapter differed from the native control by at most 1.53e-5. |

<a id="bdlora-finetuning"></a>

## bdlora fine-tuning

Upstream example: [`examples/bdlora_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/bdlora_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: with the compat surface from Jittor/jittor#18190, torchao, transformers and peft all import. The 66 official examples still need to run one by one on device with their training scripts (most need a dataset and a base model); only the upstream smoke suite is recorded so far (21 passed / 1 skipped, see the unit row). |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Measured on Ascend 910B3: peft 0.21.4.dev0 and the official smoke suite (22/22) run; the 66 official examples are individual training recipes that each need a specific base model and dataset (e.g. roberta-large + GLUE, SD checkpoints), and most are Colab notebooks with pip-install / push_to_hub network cells, so they cannot run end-to-end on this host. |

<a id="beft-finetuning"></a>

## BeFT fine-tuning

Upstream example: [`examples/beft_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/beft_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: with the compat surface from Jittor/jittor#18190, torchao, transformers and peft all import. The 66 official examples still need to run one by one on device with their training scripts (most need a dataset and a base model); only the upstream smoke suite is recorded so far (21 passed / 1 skipped, see the unit row). |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | An offline run of the original BEFT script on the pinned framework exited at the first dataset load because Financial PhraseBank was absent from the local cache. Candidate 4952e8ee2e43d18ebe8201e2322e5fe754622baf ran a local script copy with a randomly initialized tiny MT5 checkpoint and 15 synthetic sentences. On one Ascend 910B3 it completed two updates and evaluation. Native torch_npu passed with the same checkpoint, split and training settings. Both confirmed NPU parameter placement. Candidate and native training losses were 23.8275 and 23.8453, and evaluation losses were 25.7028 and 25.6819. A follow-up used the example's mt0-small checkpoint (8116a34237e19160ec003147e758f065876d95f0) and Financial PhraseBank config 5768 (c9e6cd6b3a367dd6a5b9043745ecc2c8b292571b), both verified by SHA-256. A script copy using local assets and a fixed split seed completed 63 updates on 500 training samples and evaluated 159 validation samples on the same candidate. Training and evaluation losses were 2.2429 and 0.7806. Native torch_npu completed all batches on the same split with losses 2.3068 and 0.7989. Both runs retained the script's default random training batch order. A separate run with batch shuffling disabled gave training losses of 2.3173 and 2.3276 and evaluation losses of 0.8310 and 0.8381 for candidate and native runtimes, respectively. After skipping random initialization before loading, the pinned framework failed on the first training batch when the missing ACL unary/conj variant triggered a fallback error. |

<a id="boft-controlnet"></a>

## BOFT ControlNet example

Upstream example: [`examples/boft_controlnet`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/boft_controlnet)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: with the compat surface from Jittor/jittor#18190, torchao, transformers and peft all import. The 66 official examples still need to run one by one on device with their training scripts (most need a dataset and a base model); only the upstream smoke suite is recorded so far (21 passed / 1 skipped, see the unit row). |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Measured on Ascend 910B3: peft 0.21.4.dev0 and the official smoke suite (22/22) run; the 66 official examples are individual training recipes that each need a specific base model and dataset (e.g. roberta-large + GLUE, SD checkpoints), and most are Colab notebooks with pip-install / push_to_hub network cells, so they cannot run end-to-end on this host. |

<a id="boft-dreambooth"></a>

## BOFT DreamBooth fine-tuning

Upstream example: [`examples/boft_dreambooth`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/boft_dreambooth)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: with the compat surface from Jittor/jittor#18190, torchao, transformers and peft all import. The 66 official examples still need to run one by one on device with their training scripts (most need a dataset and a base model); only the upstream smoke suite is recorded so far (21 passed / 1 skipped, see the unit row). |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Measured on Ascend 910B3: peft 0.21.4.dev0 and the official smoke suite (22/22) run; the 66 official examples are individual training recipes that each need a specific base model and dataset (e.g. roberta-large + GLUE, SD checkpoints), and most are Colab notebooks with pip-install / push_to_hub network cells, so they cannot run end-to-end on this host. |

<a id="cartridge-self-study"></a>

## Cartridge self-study

Upstream example: [`examples/cartridge_self_study`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/cartridge_self_study)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: with the compat surface from Jittor/jittor#18190, torchao, transformers and peft all import. The 66 official examples still need to run one by one on device with their training scripts (most need a dataset and a base model); only the upstream smoke suite is recorded so far (21 passed / 1 skipped, see the unit row). |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Measured on Ascend 910B3: peft 0.21.4.dev0 and the official smoke suite (22/22) run; the 66 official examples are individual training recipes that each need a specific base model and dataset (e.g. roberta-large + GLUE, SD checkpoints), and most are Colab notebooks with pip-install / push_to_hub network cells, so they cannot run end-to-end on this host. |

<a id="conditional-generation"></a>

## Conditional generation

Upstream example: [`examples/conditional_generation`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/conditional_generation)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: with the compat surface from Jittor/jittor#18190, torchao, transformers and peft all import. The 66 official examples still need to run one by one on device with their training scripts (most need a dataset and a base model); only the upstream smoke suite is recorded so far (21 passed / 1 skipped, see the unit row). |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Measured on Ascend 910B3: peft 0.21.4.dev0 and the official smoke suite (22/22) run; the 66 official examples are individual training recipes that each need a specific base model and dataset (e.g. roberta-large + GLUE, SD checkpoints), and most are Colab notebooks with pip-install / push_to_hub network cells, so they cannot run end-to-end on this host. |

<a id="corda-finetuning"></a>

## CorDA fine-tuning

Upstream example: [`examples/corda_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/corda_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: with the compat surface from Jittor/jittor#18190, torchao, transformers and peft all import. The 66 official examples still need to run one by one on device with their training scripts (most need a dataset and a base model); only the upstream smoke suite is recorded so far (21 passed / 1 skipped, see the unit row). |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | With torch.dist available, candidate 03d8be31feb723e5f5c6e159767e02acc1d5d2c1 ran official CorDA preprocessing on one Ascend 910B3 with tiny Llama and four synthetic calibration samples, saving the residual model and initial adapter. The native torch_npu control with the same model, synthetic calibration inputs, and dependency versions also completed preprocessing and saved both outputs. The original training script hit a tokenizer subprocess segmentation fault with Datasets 5.2.0 even at num_proc=1. A local copy omitting num_proc from Dataset.map completed two updates on four synthetic instructions and saved the trained adapter. Native torch_npu completed the same two updates and save with serial tokenization. Both logs reported a training loss of 10.76. Preprocessing and serial training both exited with status 0. That run used host NumPy for covariance inversion and SVD. On candidate ae41af2d8366510e10cc50f2454bcb2cfc34ae3d, instrumentation showed that the original preprocessing script with device_map=auto passed CPU tensors to both operations. A local copy loading the model explicitly on the NPU completed preprocessing and saved both outputs with NumPy SVD disabled. All 14 covariance inversions still called NumPy. A follow-up experiment on candidate 4952e8ee2e43d18ebe8201e2322e5fe754622baf reconstructed the inverses of the damped covariance matrices using device SVD. It completed all 14 inversions and saved both outputs with NumPy inv, pinv and SVD disabled. Across 14 layers, the residual weights merged with the initial adapter differed from native torch_npu preprocessing by at most 5.73e-5. The serial-tokenization script copy trained those outputs for two updates, saved the adapter and reported a training loss of 10.76. The pinned framework also completed the four calibration forwards before raising AttributeError at the covariance inverse check because torch.dist was missing. |

<a id="cpt-finetuning"></a>

## CPT fine-tuning

Upstream example: [`examples/cpt_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/cpt_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: with the compat surface from Jittor/jittor#18190, torchao, transformers and peft all import. The 66 official examples still need to run one by one on device with their training scripts (most need a dataset and a base model); only the upstream smoke suite is recorded so far (21 passed / 1 skipped, see the unit row). |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Measured on Ascend 910B3: peft 0.21.4.dev0 and the official smoke suite (22/22) run; the 66 official examples are individual training recipes that each need a specific base model and dataset (e.g. roberta-large + GLUE, SD checkpoints), and most are Colab notebooks with pip-install / push_to_hub network cells, so they cannot run end-to-end on this host. |

<a id="deft-dreambooth"></a>

## DEFT DreamBooth fine-tuning

Upstream example: [`examples/deft_dreambooth`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/deft_dreambooth)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: with the compat surface from Jittor/jittor#18190, torchao, transformers and peft all import. The 66 official examples still need to run one by one on device with their training scripts (most need a dataset and a base model); only the upstream smoke suite is recorded so far (21 passed / 1 skipped, see the unit row). |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Measured on Ascend 910B3: peft 0.21.4.dev0 and the official smoke suite (22/22) run; the 66 official examples are individual training recipes that each need a specific base model and dataset (e.g. roberta-large + GLUE, SD checkpoints), and most are Colab notebooks with pip-install / push_to_hub network cells, so they cannot run end-to-end on this host. |

<a id="dna-language-models"></a>

## DNA language models

Upstream example: [`examples/dna_language_models`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/dna_language_models)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: with the compat surface from Jittor/jittor#18190, torchao, transformers and peft all import. The 66 official examples still need to run one by one on device with their training scripts (most need a dataset and a base model); only the upstream smoke suite is recorded so far (21 passed / 1 skipped, see the unit row). |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Measured on Ascend 910B3: peft 0.21.4.dev0 and the official smoke suite (22/22) run; the 66 official examples are individual training recipes that each need a specific base model and dataset (e.g. roberta-large + GLUE, SD checkpoints), and most are Colab notebooks with pip-install / push_to_hub network cells, so they cannot run end-to-end on this host. |

<a id="dora-finetuning"></a>

## DoRA fine-tuning

Upstream example: [`examples/dora_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/dora_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: with the compat surface from Jittor/jittor#18190, torchao, transformers and peft all import. The 66 official examples still need to run one by one on device with their training scripts (most need a dataset and a base model); only the upstream smoke suite is recorded so far (21 passed / 1 skipped, see the unit row). |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Candidate d241a7b9f ran the official DoRA script on one Ascend 910B3. With q_proj in a two-layer tiny Llama and four synthetic samples, it completed one optimizer step and saved the adapter, with backend fallback forbidden and exit status 0. Validation against the integration pin is pending. |

<a id="ephemeral-gpu-offloading"></a>

## Ephemeral GPU offloading example

Upstream example: [`examples/ephemeral_gpu_offloading`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/ephemeral_gpu_offloading)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: with the compat surface from Jittor/jittor#18190, torchao, transformers and peft all import. The 66 official examples still need to run one by one on device with their training scripts (most need a dataset and a base model); only the upstream smoke suite is recorded so far (21 passed / 1 skipped, see the unit row). |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Measured on Ascend 910B3: peft 0.21.4.dev0 and the official smoke suite (22/22) run; the 66 official examples are individual training recipes that each need a specific base model and dataset (e.g. roberta-large + GLUE, SD checkpoints), and most are Colab notebooks with pip-install / push_to_hub network cells, so they cannot run end-to-end on this host. |

<a id="eva-finetuning"></a>

## EVA fine-tuning

Upstream example: [`examples/eva_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/eva_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: with the compat surface from Jittor/jittor#18190, torchao, transformers and peft all import. The 66 official examples still need to run one by one on device with their training scripts (most need a dataset and a base model); only the upstream smoke suite is recorded so far (21 passed / 1 skipped, see the unit row). |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Measured on Ascend 910B3: peft 0.21.4.dev0 and the official smoke suite (22/22) run; the 66 official examples are individual training recipes that each need a specific base model and dataset (e.g. roberta-large + GLUE, SD checkpoints), and most are Colab notebooks with pip-install / push_to_hub network cells, so they cannot run end-to-end on this host. |

<a id="evaluation"></a>

## Evaluation

Upstream example: [`examples/evaluation`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/evaluation)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: with the compat surface from Jittor/jittor#18190, torchao, transformers and peft all import. The 66 official examples still need to run one by one on device with their training scripts (most need a dataset and a base model); only the upstream smoke suite is recorded so far (21 passed / 1 skipped, see the unit row). |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Measured on Ascend 910B3: peft 0.21.4.dev0 and the official smoke suite (22/22) run; the 66 official examples are individual training recipes that each need a specific base model and dataset (e.g. roberta-large + GLUE, SD checkpoints), and most are Colab notebooks with pip-install / push_to_hub network cells, so they cannot run end-to-end on this host. |

<a id="fp4-finetuning"></a>

## fp4 fine-tuning

Upstream example: [`examples/fp4_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/fp4_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: with the compat surface from Jittor/jittor#18190, torchao, transformers and peft all import. The 66 official examples still need to run one by one on device with their training scripts (most need a dataset and a base model); only the upstream smoke suite is recorded so far (21 passed / 1 skipped, see the unit row). |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Measured on Ascend 910B3: peft 0.21.4.dev0 and the official smoke suite (22/22) run; the 66 official examples are individual training recipes that each need a specific base model and dataset (e.g. roberta-large + GLUE, SD checkpoints), and most are Colab notebooks with pip-install / push_to_hub network cells, so they cannot run end-to-end on this host. |

<a id="hra-dreambooth"></a>

## HRA DreamBooth fine-tuning

Upstream example: [`examples/hra_dreambooth`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/hra_dreambooth)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: with the compat surface from Jittor/jittor#18190, torchao, transformers and peft all import. The 66 official examples still need to run one by one on device with their training scripts (most need a dataset and a base model); only the upstream smoke suite is recorded so far (21 passed / 1 skipped, see the unit row). |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Measured on Ascend 910B3: peft 0.21.4.dev0 and the official smoke suite (22/22) run; the 66 official examples are individual training recipes that each need a specific base model and dataset (e.g. roberta-large + GLUE, SD checkpoints), and most are Colab notebooks with pip-install / push_to_hub network cells, so they cannot run end-to-end on this host. |

<a id="image-classification"></a>

## Image classification

Upstream example: [`examples/image_classification`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/image_classification)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: with the compat surface from Jittor/jittor#18190, torchao, transformers and peft all import. The 66 official examples still need to run one by one on device with their training scripts (most need a dataset and a base model); only the upstream smoke suite is recorded so far (21 passed / 1 skipped, see the unit row). |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Measured on Ascend 910B3: peft 0.21.4.dev0 and the official smoke suite (22/22) run; the 66 official examples are individual training recipes that each need a specific base model and dataset (e.g. roberta-large + GLUE, SD checkpoints), and most are Colab notebooks with pip-install / push_to_hub network cells, so they cannot run end-to-end on this host. |

<a id="int8-training"></a>

## int8 training

Upstream example: [`examples/int8_training`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/int8_training)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: with the compat surface from Jittor/jittor#18190, torchao, transformers and peft all import. The 66 official examples still need to run one by one on device with their training scripts (most need a dataset and a base model); only the upstream smoke suite is recorded so far (21 passed / 1 skipped, see the unit row). |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Measured on Ascend 910B3: peft 0.21.4.dev0 and the official smoke suite (22/22) run; the 66 official examples are individual training recipes that each need a specific base model and dataset (e.g. roberta-large + GLUE, SD checkpoints), and most are Colab notebooks with pip-install / push_to_hub network cells, so they cannot run end-to-end on this host. |

<a id="kasa-finetuning"></a>

## KaSA fine-tuning

Upstream example: [`examples/kasa_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/kasa_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: with the compat surface from Jittor/jittor#18190, torchao, transformers and peft all import. The 66 official examples still need to run one by one on device with their training scripts (most need a dataset and a base model); only the upstream smoke suite is recorded so far (21 passed / 1 skipped, see the unit row). |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | The original upstream script ran on one Ascend 910B3 with local candidate 3aab00449f221dfe5924fa739a11e98fab68c23d, TRL 1.2.0, a two-layer tiny Llama, and four synthetic samples. With gradient checkpointing disabled, it completed two updates and saved the adapter with zero CPU fallback. With the same training arguments, the pinned runtime exited with status 1 during Trainer initialization because torch.npu.manual_seed_all was missing. With the default configuration, the candidate hit an unimplemented non-reentrant checkpoint during its first forward pass. |

<a id="loftq-finetuning"></a>

## LoftQ fine-tuning

Upstream example: [`examples/loftq_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/loftq_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: with the compat surface from Jittor/jittor#18190, torchao, transformers and peft all import. The 66 official examples still need to run one by one on device with their training scripts (most need a dataset and a base model); only the upstream smoke suite is recorded so far (21 passed / 1 skipped, see the unit row). |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Measured on Ascend 910B3: peft 0.21.4.dev0 and the official smoke suite (22/22) run; the 66 official examples are individual training recipes that each need a specific base model and dataset (e.g. roberta-large + GLUE, SD checkpoints), and most are Colab notebooks with pip-install / push_to_hub network cells, so they cannot run end-to-end on this host. |

<a id="lora-dreambooth"></a>

## LoRA DreamBooth fine-tuning

Upstream example: [`examples/lora_dreambooth`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/lora_dreambooth)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: with the compat surface from Jittor/jittor#18190, torchao, transformers and peft all import. The 66 official examples still need to run one by one on device with their training scripts (most need a dataset and a base model); only the upstream smoke suite is recorded so far (21 passed / 1 skipped, see the unit row). |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Measured on Ascend 910B3: peft 0.21.4.dev0 and the official smoke suite (22/22) run; the 66 official examples are individual training recipes that each need a specific base model and dataset (e.g. roberta-large + GLUE, SD checkpoints), and most are Colab notebooks with pip-install / push_to_hub network cells, so they cannot run end-to-end on this host. |

<a id="lora-finetuning-transformer-engine"></a>

## LoRA finetuning transformer engine example

Upstream example: [`examples/lora_finetuning_transformer_engine`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/lora_finetuning_transformer_engine)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: with the compat surface from Jittor/jittor#18190, torchao, transformers and peft all import. The 66 official examples still need to run one by one on device with their training scripts (most need a dataset and a base model); only the upstream smoke suite is recorded so far (21 passed / 1 skipped, see the unit row). |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Measured on Ascend 910B3: peft 0.21.4.dev0 and the official smoke suite (22/22) run; the 66 official examples are individual training recipes that each need a specific base model and dataset (e.g. roberta-large + GLUE, SD checkpoints), and most are Colab notebooks with pip-install / push_to_hub network cells, so they cannot run end-to-end on this host. |

<a id="lora-ga-finetuning"></a>

## LoRA GA fine-tuning

Upstream example: [`examples/lora_ga_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/lora_ga_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: with the compat surface from Jittor/jittor#18190, torchao, transformers and peft all import. The 66 official examples still need to run one by one on device with their training scripts (most need a dataset and a base model); only the upstream smoke suite is recorded so far (21 passed / 1 skipped, see the unit row). |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Ran the pinned upstream LoRA-GA script with local tiny GPT-2 and synthetic text. Both the pinned framework and candidate 3aab00449f221dfe5924fa739a11e98fab68c23d loaded the model and tokenized the dataset, then exited with status 1 during gradient estimation because Conv1D lacks register_full_backward_hook. |

<a id="lorafa-finetune"></a>

## LoRA-FA fine-tuning

Upstream example: [`examples/lorafa_finetune`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/lorafa_finetune)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: with the compat surface from Jittor/jittor#18190, torchao, transformers and peft all import. The 66 official examples still need to run one by one on device with their training scripts (most need a dataset and a base model); only the upstream smoke suite is recorded so far (21 passed / 1 skipped, see the unit row). |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | The official script used --lorafa, a two-layer tiny Llama, and five synthetic samples. The pinned framework lacks torch.npu.manual_seed_all during Trainer initialization. Candidate 4130227f8e1394db9156e6a108f94cea48c9e043 completed two optimizer steps and saved the adapter and checkpoint on one Ascend 910B3. Reloading the checkpoint verified both named optimizer states. Instrumentation confirmed four 2×2 pseudoinverses ran through a host NumPy callback. The native torch_npu control with the same model, data, and dependency versions also completed two updates and adapter save. Enabling Trainer checkpoint resume in a local copy reproduced a device mismatch on the first resumed update in both runtimes. The named optimizer state was on the CPU and the gradient was on the NPU. Candidate dcd52b631bf3f352c9f5df5ccff027b8d3def662 used device-side SVD for the pseudoinverse. The same script completed two updates and saved the adapter and optimizer checkpoint with NumPy SVD and pseudoinverse entry points disabled. |

<a id="mica-finetuning"></a>

## MICA fine-tuning

Upstream example: [`examples/mica_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/mica_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: with the compat surface from Jittor/jittor#18190, torchao, transformers and peft all import. The 66 official examples still need to run one by one on device with their training scripts (most need a dataset and a base model); only the upstream smoke suite is recorded so far (21 passed / 1 skipped, see the unit row). |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | The original upstream script ran on one Ascend 910B3 with local candidate 3aab00449f221dfe5924fa739a11e98fab68c23d, TRL 1.2.0, a two-layer tiny Llama, and four synthetic samples. With gradient checkpointing disabled, it completed two updates and saved the adapter. MiCA used the framework's host NumPy callback for SVD initialization. With the same training arguments, the pinned runtime exited with status 1 during Trainer initialization because torch.npu.manual_seed_all was missing. With the default configuration, the candidate hit an unimplemented non-reentrant checkpoint during its first forward pass. With NumPy SVD disabled on candidate d1876c79328d1c4c6f223a2b5632035cc8a7b739, the original script still reached the host SVD callback during adapter initialization. A local copy explicitly loaded the model onto npu:0 and disabled gradient checkpointing. With NumPy SVD disabled, it completed device-side initialization, two updates, and adapter save. |

<a id="miss-finetuning"></a>

## MISS fine-tuning

Upstream example: [`examples/miss_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/miss_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: with the compat surface from Jittor/jittor#18190, torchao, transformers and peft all import. The 66 official examples still need to run one by one on device with their training scripts (most need a dataset and a base model); only the upstream smoke suite is recorded so far (21 passed / 1 skipped, see the unit row). |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | The original upstream script ran on one Ascend 910B3 with local candidate 3aab00449f221dfe5924fa739a11e98fab68c23d, TRL 1.2.0, a two-layer tiny Llama, and four synthetic samples. With gradient checkpointing disabled, it completed two updates and saved the adapter with zero CPU fallback. With the same training arguments, the pinned runtime exited with status 1 during Trainer initialization because torch.npu.manual_seed_all was missing. |

<a id="multi-adapter-examples"></a>

## Multiple adapters

Upstream example: [`examples/multi_adapter_examples`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/multi_adapter_examples)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: with the compat surface from Jittor/jittor#18190, torchao, transformers and peft all import. The 66 official examples still need to run one by one on device with their training scripts (most need a dataset and a base model); only the upstream smoke suite is recorded so far (21 passed / 1 skipped, see the unit row). |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Measured on Ascend 910B3: peft 0.21.4.dev0 and the official smoke suite (22/22) run; the 66 official examples are individual training recipes that each need a specific base model and dataset (e.g. roberta-large + GLUE, SD checkpoints), and most are Colab notebooks with pip-install / push_to_hub network cells, so they cannot run end-to-end on this host. |

<a id="oft-dreambooth"></a>

## OFT DreamBooth fine-tuning

Upstream example: [`examples/oft_dreambooth`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/oft_dreambooth)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: with the compat surface from Jittor/jittor#18190, torchao, transformers and peft all import. The 66 official examples still need to run one by one on device with their training scripts (most need a dataset and a base model); only the upstream smoke suite is recorded so far (21 passed / 1 skipped, see the unit row). |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Measured on Ascend 910B3: peft 0.21.4.dev0 and the official smoke suite (22/22) run; the 66 official examples are individual training recipes that each need a specific base model and dataset (e.g. roberta-large + GLUE, SD checkpoints), and most are Colab notebooks with pip-install / push_to_hub network cells, so they cannot run end-to-end on this host. |

<a id="olora-finetuning"></a>

## OLoRA fine-tuning

Upstream example: [`examples/olora_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/olora_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: with the compat surface from Jittor/jittor#18190, torchao, transformers and peft all import. The 66 official examples still need to run one by one on device with their training scripts (most need a dataset and a base model); only the upstream smoke suite is recorded so far (21 passed / 1 skipped, see the unit row). |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Local candidate f1b442c10 ran the official OLoRA script on one Ascend 910B3. With q_proj in a two-layer tiny Llama and four synthetic samples, it completed QR initialization, two optimizer steps, evaluation and adapter export. Backend fallback was forbidden and the exit status was 0. That run used the host NumPy QR callback for initialization. Candidate ae41af2d8366510e10cc50f2454bcb2cfc34ae3d ran the unmodified script on the same Ascend device with --device_map npu:0 and float32. With NumPy QR and backend fallback disabled, it completed two optimizer steps, evaluation and export. Native torch_npu passed with the same model, data, seed and dependency versions. The saved adapter B @ A updates for the two q_proj layers differed by at most 1.65e-6, and evaluation loss differed by 1.91e-6. On the pinned framework, the official script exited with status 1 while freezing base model parameters because the parameters were no longer leaves. |

<a id="orthogonal-subspace-learning"></a>

## orthogonal subspace learning example

Upstream example: [`examples/orthogonal_subspace_learning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/orthogonal_subspace_learning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: with the compat surface from Jittor/jittor#18190, torchao, transformers and peft all import. The 66 official examples still need to run one by one on device with their training scripts (most need a dataset and a base model); only the upstream smoke suite is recorded so far (21 passed / 1 skipped, see the unit row). |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Measured on Ascend 910B3: peft 0.21.4.dev0 and the official smoke suite (22/22) run; the 66 official examples are individual training recipes that each need a specific base model and dataset (e.g. roberta-large + GLUE, SD checkpoints), and most are Colab notebooks with pip-install / push_to_hub network cells, so they cannot run end-to-end on this host. |

<a id="paca-finetuning"></a>

## PaCA fine-tuning

Upstream example: [`examples/paca_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/paca_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: with the compat surface from Jittor/jittor#18190, torchao, transformers and peft all import. The 66 official examples still need to run one by one on device with their training scripts (most need a dataset and a base model); only the upstream smoke suite is recorded so far (21 passed / 1 skipped, see the unit row). |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Candidate d241a7b9f ran the official PaCA script on one Ascend 910B3. With q_proj in a two-layer tiny Llama and four synthetic samples, it completed one optimizer step and saved the adapter, with backend fallback forbidden and exit status 0. Validation against the integration pin is pending. |

<a id="pissa-finetuning"></a>

## PiSSA fine-tuning

Upstream example: [`examples/pissa_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/pissa_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: with the compat surface from Jittor/jittor#18190, torchao, transformers and peft all import. The 66 official examples still need to run one by one on device with their training scripts (most need a dataset and a base model); only the upstream smoke suite is recorded so far (21 passed / 1 skipped, see the unit row). |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | The original upstream script ran on one Ascend 910B3 with local candidate 3aab00449f221dfe5924fa739a11e98fab68c23d, TRL 1.2.0, a two-layer tiny Llama, and four synthetic samples. With gradient checkpointing disabled, it completed two updates and saved the adapter. The earlier initialization used NumPy SVD on the host. Candidate dcd52b631bf3f352c9f5df5ccff027b8d3def662 adds device-side diagonal matrix construction. A local copy loaded the model explicitly on the NPU and disabled gradient checkpointing. With NumPy SVD blocked, device-side initialization, two updates, and adapter save completed. With the same training arguments, the pinned runtime exited with status 1 during Trainer initialization because torch.npu.manual_seed_all was missing. |

<a id="poly"></a>

## Poly

Upstream example: [`examples/poly`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/poly)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: with the compat surface from Jittor/jittor#18190, torchao, transformers and peft all import. The 66 official examples still need to run one by one on device with their training scripts (most need a dataset and a base model); only the upstream smoke suite is recorded so far (21 passed / 1 skipped, see the unit row). |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Measured on Ascend 910B3: peft 0.21.4.dev0 and the official smoke suite (22/22) run; the 66 official examples are individual training recipes that each need a specific base model and dataset (e.g. roberta-large + GLUE, SD checkpoints), and most are Colab notebooks with pip-install / push_to_hub network cells, so they cannot run end-to-end on this host. |

<a id="psoft-finetuning"></a>

## PSoft fine-tuning

Upstream example: [`examples/psoft_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/psoft_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: with the compat surface from Jittor/jittor#18190, torchao, transformers and peft all import. The 66 official examples still need to run one by one on device with their training scripts (most need a dataset and a base model); only the upstream smoke suite is recorded so far (21 passed / 1 skipped, see the unit row). |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | The pinned framework exited during Trainer initialization because torch.npu.manual_seed_all was missing. Candidate f22015a061489625fe551161326456745aac3baa corrected CPU-to-NPU migration of a non-persistent buffer view. With TRL 1.2.0, a two-layer tiny Llama, four synthetic samples, and gradient checkpointing disabled, the official PSoft script completed two updates and saved the adapter on one Ascend 910B3 with zero CPU fallback and exit status 0. |

<a id="pvera"></a>

## PVERA example

Upstream example: [`examples/pvera`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/pvera)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: with the compat surface from Jittor/jittor#18190, torchao, transformers and peft all import. The 66 official examples still need to run one by one on device with their training scripts (most need a dataset and a base model); only the upstream smoke suite is recorded so far (21 passed / 1 skipped, see the unit row). |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Measured on Ascend 910B3: peft 0.21.4.dev0 and the official smoke suite (22/22) run; the 66 official examples are individual training recipes that each need a specific base model and dataset (e.g. roberta-large + GLUE, SD checkpoints), and most are Colab notebooks with pip-install / push_to_hub network cells, so they cannot run end-to-end on this host. |

<a id="qalora-finetuning"></a>

## QALoRA fine-tuning

Upstream example: [`examples/qalora_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/qalora_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: with the compat surface from Jittor/jittor#18190, torchao, transformers and peft all import. The 66 official examples still need to run one by one on device with their training scripts (most need a dataset and a base model); only the upstream smoke suite is recorded so far (21 passed / 1 skipped, see the unit row). |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Measured on Ascend 910B3: peft 0.21.4.dev0 and the official smoke suite (22/22) run; the 66 official examples are individual training recipes that each need a specific base model and dataset (e.g. roberta-large + GLUE, SD checkpoints), and most are Colab notebooks with pip-install / push_to_hub network cells, so they cannot run end-to-end on this host. |

<a id="semantic-segmentation"></a>

## Semantic segmentation

Upstream example: [`examples/semantic_segmentation`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/semantic_segmentation)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: with the compat surface from Jittor/jittor#18190, torchao, transformers and peft all import. The 66 official examples still need to run one by one on device with their training scripts (most need a dataset and a base model); only the upstream smoke suite is recorded so far (21 passed / 1 skipped, see the unit row). |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Measured on Ascend 910B3: peft 0.21.4.dev0 and the official smoke suite (22/22) run; the 66 official examples are individual training recipes that each need a specific base model and dataset (e.g. roberta-large + GLUE, SD checkpoints), and most are Colab notebooks with pip-install / push_to_hub network cells, so they cannot run end-to-end on this host. |

<a id="shira-finetuning"></a>

## ShiRA fine-tuning

Upstream example: [`examples/shira_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/shira_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: with the compat surface from Jittor/jittor#18190, torchao, transformers and peft all import. The 66 official examples still need to run one by one on device with their training scripts (most need a dataset and a base model); only the upstream smoke suite is recorded so far (21 passed / 1 skipped, see the unit row). |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | The official script hit a missing torch.npu.manual_seed_all while setting the seed on the pinned framework. Local candidate 3aab00449f221dfe5924fa739a11e98fab68c23d ran on one Ascend 910B3 with a two-layer tiny Llama and four synthetic samples, completing two optimizer steps, evaluation, and adapter save and reload with both the default and example-defined random masks. Both runs had zero CPU fallback. |

<a id="stable-diffusion"></a>

## Stable Diffusion

Upstream example: [`examples/stable_diffusion`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/stable_diffusion)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: with the compat surface from Jittor/jittor#18190, torchao, transformers and peft all import. The 66 official examples still need to run one by one on device with their training scripts (most need a dataset and a base model); only the upstream smoke suite is recorded so far (21 passed / 1 skipped, see the unit row). |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Measured on Ascend 910B3: peft 0.21.4.dev0 and the official smoke suite (22/22) run; the 66 official examples are individual training recipes that each need a specific base model and dataset (e.g. roberta-large + GLUE, SD checkpoints), and most are Colab notebooks with pip-install / push_to_hub network cells, so they cannot run end-to-end on this host. |

<a id="token-classification"></a>

## Token classification

Upstream example: [`examples/token_classification`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/token_classification)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: with the compat surface from Jittor/jittor#18190, torchao, transformers and peft all import. The 66 official examples still need to run one by one on device with their training scripts (most need a dataset and a base model); only the upstream smoke suite is recorded so far (21 passed / 1 skipped, see the unit row). |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Measured on Ascend 910B3: peft 0.21.4.dev0 and the official smoke suite (22/22) run; the 66 official examples are individual training recipes that each need a specific base model and dataset (e.g. roberta-large + GLUE, SD checkpoints), and most are Colab notebooks with pip-install / push_to_hub network cells, so they cannot run end-to-end on this host. |

<a id="unilora-finetuning"></a>

## UniLoRA fine-tuning

Upstream example: [`examples/unilora_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/unilora_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: with the compat surface from Jittor/jittor#18190, torchao, transformers and peft all import. The 66 official examples still need to run one by one on device with their training scripts (most need a dataset and a base model); only the upstream smoke suite is recorded so far (21 passed / 1 skipped, see the unit row). |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | The original upstream script ran on one Ascend 910B3 with local candidate 3aab00449f221dfe5924fa739a11e98fab68c23d, TRL 1.2.0, a two-layer tiny Llama, and four synthetic samples. With gradient checkpointing disabled, it completed two updates and saved the adapter with zero CPU fallback. With the same training arguments, the pinned runtime exited with status 1 during Trainer initialization because torch.npu.manual_seed_all was missing. With the default configuration, the candidate hit an unimplemented non-reentrant checkpoint during its first forward pass. |

<a id="waveft-finetuning"></a>

## WaveFT fine-tuning

Upstream example: [`examples/waveft_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/waveft_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: with the compat surface from Jittor/jittor#18190, torchao, transformers and peft all import. The 66 official examples still need to run one by one on device with their training scripts (most need a dataset and a base model); only the upstream smoke suite is recorded so far (21 passed / 1 skipped, see the unit row). |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Local candidate ec3a986547e03c6508aba7b05da9ba6a8b93fa3c ran the official WaveFT script on one Ascend 910B3. With q_proj in a two-layer tiny Llama and four synthetic samples, it completed two optimizer steps, evaluation and adapter export. Inverse wavelet reconstruction used Ascend transposed convolution, with fallback forbidden and exit status 0. Validation against the integration pin is pending. |

<a id="xlora"></a>

## X-LoRA

Upstream example: [`examples/xlora`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/xlora)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: with the compat surface from Jittor/jittor#18190, torchao, transformers and peft all import. The 66 official examples still need to run one by one on device with their training scripts (most need a dataset and a base model); only the upstream smoke suite is recorded so far (21 passed / 1 skipped, see the unit row). |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Measured on Ascend 910B3: peft 0.21.4.dev0 and the official smoke suite (22/22) run; the 66 official examples are individual training recipes that each need a specific base model and dataset (e.g. roberta-large + GLUE, SD checkpoints), and most are Colab notebooks with pip-install / push_to_hub network cells, so they cannot run end-to-end on this host. |
