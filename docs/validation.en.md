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

<a id="alora-finetuning"></a>

## ALoRA fine-tuning

Upstream example: [`examples/alora_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/alora_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | The upstream ALoRA script completed two training steps on one RTX 4090 and saved the adapter using tiny-random-LlamaForCausalLM and a 24-row local training fixture. The upstream model_inference entry point generated with the same adapter and CUDA as the default device. The model, input tokens and generated tokens were on CUDA. Both phases recorded zero backend fallback attempts. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | The official aLoRA script on the pinned framework stopped in Trainer because torch.npu.manual_seed_all was missing. Candidate b3eb2b387c31ae591d7846750be8107ce3f06919 corrected masked row assignment on Ascend. With tiny Llama and four synthetic training samples, the official FP16 configuration reported a NaN gradient norm, saved and reloaded the adapter, and exceeded the 160-second limit during default generation. A local script copy using FP32, no warmup, and a three-token generation limit completed one optimizer step, adapter save and reload, and generation with zero CPU fallback and exit status 0. A native torch_npu control using the same Transformers, Accelerate, and Datasets versions generated the same three-token text. The two runtimes reported different gradient norms. The native FP16 control exited at its first optimizer step because Adam.step rejected the grad_scaler argument. |

See `example:alora-finetuning:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="beft-finetuning"></a>

## BeFT fine-tuning

Upstream example: [`examples/beft_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/beft_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | The stock BEFT script ran on the locked Jittor revision and one RTX 4090 with mT0-small and Financial PhraseBank all-agree. One epoch covered 500 training examples in 63 batches and all 159 validation examples in 20 batches. Eval loss was 0.76252, all 24 trainable tensors were finite, and JT_NO_FUSE=1 gave zero backend fallbacks. Slurm 195716. [Validation evidence](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7045986920) |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | An offline run of the original BEFT script on the pinned framework exited at the first dataset load because Financial PhraseBank was absent from the local cache. Candidate 4952e8ee2e43d18ebe8201e2322e5fe754622baf ran a local script copy with a randomly initialized tiny MT5 checkpoint and 15 synthetic sentences. On one Ascend 910B3 it completed two updates and evaluation. Native torch_npu passed with the same checkpoint, split and training settings. Both confirmed NPU parameter placement. Candidate and native training losses were 23.8275 and 23.8453, and evaluation losses were 25.7028 and 25.6819. A follow-up used the example's mt0-small checkpoint (8116a34237e19160ec003147e758f065876d95f0) and Financial PhraseBank config 5768 (c9e6cd6b3a367dd6a5b9043745ecc2c8b292571b), both verified by SHA-256. A script copy using local assets and a fixed split seed completed 63 updates on 500 training samples and evaluated 159 validation samples on the same candidate. Training and evaluation losses were 2.2429 and 0.7806. Native torch_npu completed all batches on the same split with losses 2.3068 and 0.7989. Both runs retained the script's default random training batch order. A separate run with batch shuffling disabled gave training losses of 2.3173 and 2.3276 and evaluation losses of 0.8310 and 0.8381 for candidate and native runtimes, respectively. After skipping random initialization before loading, the pinned framework failed on the first training batch when the missing ACL unary/conj variant triggered a fallback error. |

See `example:beft-finetuning:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="causal-language-modeling"></a>

## Causal language modeling

Upstream example: [`examples/causal_language_modeling`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/causal_language_modeling)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | Pinned Jittor ran the three BLOOMZ-560m and RAFT Twitter Complaints notebooks on an RTX 4090. Prefix, Prompt and LayerNorm Tuning each completed 50 epochs and 350 training batches. The notebooks use the training split for validation. Each saved and reloaded a finite adapter and generated locally. Data mapping read the original cached Parquet files in the training process, with zero CUDA fallback. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Running official peft_lora_clm_accelerate_ds_zero3_offload.py in the pinned Jittor environment on Ascend 910B3 exited with status 1. The missing torch.npu.manual_seed_all raised AttributeError. |

See `example:causal-language-modeling:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="cpt-finetuning"></a>

## CPT fine-tuning

Upstream example: [`examples/cpt_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/cpt_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | The unchanged CPT notebook completed all 11 code cells on one RTX 4090. The original BLOOM-1b7 and SST-2 recipe ran five epochs and 500 training steps. The notebook's quick_review setting evaluated the first 100 validation examples with 88.0% accuracy. Zero backend fallback attempts were recorded. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | An offline check of asset loading from cpt_train_and_inference.ipynb in the pinned Jittor environment on Ascend 910B3 could not load the tokenizer for bigscience/bloom-1b7 from the local cache. |

See `example:cpt-finetuning:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="deft-finetuning"></a>

## DEFT fine-tuning

Upstream example: [`examples/deft_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/deft_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | The official DEFT script completed one epoch, 4 reported steps, and 4 optimizer updates on an RTX 4090 with tiny Llama and a synthetic 56-train/8-test fixture. The adapter tensors were finite and the reported training loss was 10.3965, with zero backend fallback. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | The official DEFT script ran on one Ascend 910B3 with local candidate 39c0109549ae437356ba073c5b1a008674506bf3. With q_proj in a two-layer tiny Llama, four synthetic training records and two validation records, it completed one epoch and one optimizer step, saving the adapter and RNG checkpoint. Backend fallback was forbidden and the exit status was 0. Validation of the pinned integration build remains pending. |

See `example:deft-finetuning:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="dora-finetuning"></a>

## DoRA fine-tuning

Upstream example: [`examples/dora_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/dora_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | The official non-quantized DoRA script completed one epoch with tiny Llama and 56 synthetic training rows on an RTX 4090 with DoRA and FP16 enabled. The loss scaler skipped one of four steps after an initial gradient overflow, then completed three finite optimizer updates. All six adapter tensors were finite, both zero-initialized B weights changed, and CUDA fallback was zero. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Candidate d241a7b9f ran the official DoRA script on one Ascend 910B3. With q_proj in a two-layer tiny Llama and four synthetic samples, it completed one optimizer step and saved the adapter, with backend fallback forbidden and exit status 0. Validation against the integration pin is pending. |

See `example:dora-finetuning:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="ephemeral-gpu-offloading"></a>

## Ephemeral GPU offloading example

Upstream example: [`examples/ephemeral_gpu_offloading`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/ephemeral_gpu_offloading)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | The exact framework lock f0e862552 completed the original load_with_dora.py --ephemeral_gpu_offload entrypoint with the official Hermes-2-Pro-Mistral-7B and DoRA weights on one RTX 4090. Jittor and native Torch each ran 224 CUDA norms, returned the loaded parameters to CPU residency and matched all 672 adapter tensors elementwise. Jittor recorded zero backend fallbacks. The exact-lock PEFT load took 10,812 seconds. The earlier one-hour job timed out during CPU initialization. Jobs 197163 and 197044. [Validation record](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7063564845) |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | In the pinned Jittor environment on Ascend 910B3, official load_with_dora.py exited with status 1 during offline loading because required files for NousResearch/Hermes-2-Pro-Mistral-7B were absent from the local cache. |

See `example:ephemeral-gpu-offloading:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="evaluation"></a>

## Evaluation

Upstream example: [`examples/evaluation`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/evaluation)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | Locked Jittor completed the local BERT evaluation workflow on one RTX 4090. The run explicitly selected the bert-base-cased tokenizer's [CLS] prefix (ID 101) and the canonical offline identifier stanfordnlp/imdb for the same IMDb dataset. It evaluated all 10,042 HellaSwag records before training and again after local adapter reload, and ran five epochs and 3,910 updates over all 25,000 IMDb training and 25,000 evaluation records. IMDb accuracy was 92.456% (native Torch 92.532%). After reload, HellaSwag raw accuracy was 24.9950% and length-normalized accuracy was 24.7660%. All 50 adapter tensors were finite and Jittor recorded zero CUDA fallback attempts. The stock implicit prefix failed on native Torch and both Jittor builds because the tokenizer lacks EOS. Jobs 196447 and 196448. [Full paired evidence](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7056396368) [Implicit prefix reproduction](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7055134197) |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | An offline check of asset loading from lora-lm-eval.ipynb in the pinned Jittor environment on Ascend 910B3 could not load the config for bert-base-cased from the local cache. |

See `example:evaluation:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="feature-extraction"></a>

## Feature extraction

Upstream example: [`examples/feature_extraction`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/feature_extraction)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | The official semantic search script's default full-parameter branch ran on pinned Jittor and an RTX 4090 with tiny BERT and cached Amazon ESCI. It completed two steps and validation with ROC AUC 0.5580. Saved tensors were finite, 85 changed from initialization, and fallback was zero. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | An offline run of official peft_lora_embedding_semantic_search.py in the pinned Jittor environment on Ascend 910B3 exited with status 1 while loading intfloat/e5-large-v2. The required model config or tokenizer files were absent from the local cache. |

See `example:feature-extraction:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="glora-finetuning"></a>

## GLoRA fine-tuning

Upstream example: [`examples/glora_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/glora_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | The official GLoRA script completed one epoch, 52 reported steps, and 52 optimizer updates on an RTX 4090 with tiny Llama and a synthetic 56-train/8-test fixture. The adapter tensors were finite and the reported training loss was 10.4070, with zero backend fallback. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | On Ascend 910B3, the official script targeted q_proj in a two-layer tiny Llama with four local synthetic records. With device seeding supplied, it completed training and evaluation, then checkpointing stopped at missing torch.npu.random.get_rng_state. Applying the NPU RNG API changes from candidate 9bbffeff19a6fa8bb2c345f4d07c123bfafd3325 to the pinned runtime completed two training steps, evaluation, checkpoint save and adapter reload with zero fallback and exit status 0. |

See `example:glora-finetuning:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="gralora-finetuning"></a>

## GraLoRA fine-tuning

Upstream example: [`examples/gralora_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/gralora_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | The official GraLoRA script completed one four-step epoch on an RTX 4090 with tiny Llama and a synthetic 56-train/8-test fixture. The adapter tensors were finite, zero-initialized parameters changed, and training loss was 10.3964, with zero backend fallback. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | The official GraLoRA script ran on one Ascend 910B3 with the attention and matmul changes from local candidate 112755ab1a41ab5153521ba081bf25e3b8610560. With q_proj in a two-layer tiny Llama, four synthetic training records and two validation records, it completed one epoch and one optimizer step, saving the adapter and RNG checkpoint. Backend fallback was forbidden and the exit status was 0. Validation of the pinned integration build remains pending. |

See `example:gralora-finetuning:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="hira-finetuning"></a>

## HiRA fine-tuning

Upstream example: [`examples/hira_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/hira_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | The official HiRA script completed one epoch, 52 reported steps, and 52 optimizer updates on an RTX 4090 with tiny Llama and a synthetic 56-train/8-test fixture. The adapter tensors were finite and the reported training loss was 10.4070, with zero backend fallback. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | The official HiRA script loaded the model and tokenized the data on the pinned framework, then exited with status 1 because Transformers Trainer initialization requires torch.npu.manual_seed_all. Candidate 3aab00449f221dfe5924fa739a11e98fab68c23d used q_proj in a two-layer tiny Llama and four synthetic samples on one Ascend 910B3. It completed two optimization steps, evaluation, adapter save and reload with zero CPU fallback and exit status 0. |

See `example:hira-finetuning:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="kasa-finetuning"></a>

## KaSA fine-tuning

Upstream example: [`examples/kasa_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/kasa_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | The upstream KaSA script completed two training steps and saved the adapter on one RTX 4090 with tiny-random-LlamaForCausalLM and the first 1% of the IMDB training split. Training loss was 10.3671 with zero backend fallback attempts. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | The original upstream script ran on one Ascend 910B3 with local candidate 3aab00449f221dfe5924fa739a11e98fab68c23d, TRL 1.2.0, a two-layer tiny Llama, and four synthetic samples. With gradient checkpointing disabled, it completed two updates and saved the adapter with zero CPU fallback. With the same training arguments, the pinned runtime exited with status 1 during Trainer initialization because torch.npu.manual_seed_all was missing. With the default configuration, the candidate hit an unimplemented non-reentrant checkpoint during its first forward pass. |

See `example:kasa-finetuning:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="lily-finetuning"></a>

## Lily fine-tuning

Upstream example: [`examples/lily_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/lily_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | The official Lily script completed one epoch, 4 reported steps, and 3 optimizer updates on an RTX 4090 with tiny Llama and a synthetic 56-train/8-test fixture. The adapter tensors were finite and the reported training loss was 10.3964, with zero backend fallback. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | The official Lily script ran on one Ascend 910B3 with local candidate 112755ab1a41ab5153521ba081bf25e3b8610560. With q_proj in a two-layer tiny Llama, four synthetic training records and two validation records, it completed one epoch and one optimizer step, saving the adapter and RNG checkpoint. Backend fallback was forbidden and the exit status was 0. Validation of the pinned integration build remains pending. |

See `example:lily-finetuning:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="mica-finetuning"></a>

## MICA fine-tuning

Upstream example: [`examples/mica_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/mica_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | The upstream MICA script completed two training steps and saved the adapter on one RTX 4090 with tiny-random-LlamaForCausalLM and the first 1% of the IMDB training split. Training loss was 10.3525 with zero backend fallback attempts. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | The original upstream script ran on one Ascend 910B3 with local candidate 3aab00449f221dfe5924fa739a11e98fab68c23d, TRL 1.2.0, a two-layer tiny Llama, and four synthetic samples. With gradient checkpointing disabled, it completed two updates and saved the adapter. MiCA used the framework's host NumPy callback for SVD initialization. With the same training arguments, the pinned runtime exited with status 1 during Trainer initialization because torch.npu.manual_seed_all was missing. With the default configuration, the candidate hit an unimplemented non-reentrant checkpoint during its first forward pass. With NumPy SVD disabled on candidate d1876c79328d1c4c6f223a2b5632035cc8a7b739, the original script still reached the host SVD callback during adapter initialization. A local copy explicitly loaded the model onto npu:0 and disabled gradient checkpointing. With NumPy SVD disabled, it completed device-side initialization, two updates, and adapter save. |

See `example:mica-finetuning:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="miss-finetuning"></a>

## MISS fine-tuning

Upstream example: [`examples/miss_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/miss_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | The stock MiSS script ran on locked Jittor and one RTX 4090 with Qwen2.5-0.5B, all 250 IMDb train[:1%] examples, and sequence length 128. One epoch completed 63 updates and 31,265 tokens. The script saved 168 finite, nonzero adapter tensors. Training loss was 3.27265 with zero backend fallback. Slurm 195786. [Validation evidence](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7046966379) |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | The original upstream script ran on one Ascend 910B3 with local candidate 3aab00449f221dfe5924fa739a11e98fab68c23d, TRL 1.2.0, a two-layer tiny Llama, and four synthetic samples. With gradient checkpointing disabled, it completed two updates and saved the adapter with zero CPU fallback. With the same training arguments, the pinned runtime exited with status 1 during Trainer initialization because torch.npu.manual_seed_all was missing. |

See `example:miss-finetuning:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="multilayer-perceptron"></a>

## Multilayer perceptron

Upstream example: [`examples/multilayer_perceptron`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/multilayer_perceptron)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | Locked Jittor completed the stock MLP's local training, LoRA export, and reload on an RTX 4090. The original hidden width of 2,000 and 800/200 data split were used. The base and LoRA stages each ran 30 epochs and 390 optimizer updates. Four frozen parameters were unchanged and all six adapter tensors changed and stayed finite. Replaying the same base and adapter in native Torch matched all 2,000 outputs from 1,000 inputs exactly, with zero Jittor CUDA fallbacks. Authenticated Hub publishing and deletion remain outside this verified scope. Jobs 196425 and 196446. [Paired evidence](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7055104813) |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Passed | Used the official notebook's synthetic data and MLP for one epoch of training and evaluation each for the baseline and LoRA models on one Ascend 910B3. Replaced the Hub cells with a local adapter save and reload, then verified matching predictions on Ascend with zero CPU fallback. |

See `example:multilayer-perceptron:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

See `example:multilayer-perceptron:ascend` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="olora-finetuning"></a>

## OLoRA fine-tuning

Upstream example: [`examples/olora_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/olora_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | The exact lock completed the stock OPT-350M FP16 local training and save on one RTX 4090 using the public device_map=cuda:0 and data_path options with all official Alpaca-cleaned records. It used 51,744 training and 16 evaluation rows, batch size 16, maximum sequence length 256, one epoch, and 3,234 updates. All 388 post-QR frozen parameters remained unchanged and all 96 adapter tensors changed and stayed finite. There were zero CUDA fallback attempts. The stock automatic device choice leaves the model on CPU. The tested offline data path used the same full official JSON. Job 196688. [Complete evidence](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7057660131) Native Torch and the same exact lock reloaded this adapter and matched all 16 next-token choices on the original held-out prompts. Across 804,352 logits, maximum absolute error was 0.03437614 with zero CUDA fallback attempts. Jobs 196768 and 196769. [Same-checkpoint replay](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7057796402) |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Local candidate f1b442c10 ran the official OLoRA script on one Ascend 910B3. With q_proj in a two-layer tiny Llama and four synthetic samples, it completed QR initialization, two optimizer steps, evaluation and adapter export. Backend fallback was forbidden and the exit status was 0. That run used the host NumPy QR callback for initialization. Candidate ae41af2d8366510e10cc50f2454bcb2cfc34ae3d ran the unmodified script on the same Ascend device with --device_map npu:0 and float32. With NumPy QR and backend fallback disabled, it completed two optimizer steps, evaluation and export. Native torch_npu passed with the same model, data, seed and dependency versions. The saved adapter B @ A updates for the two q_proj layers differed by at most 1.65e-6, and evaluation loss differed by 1.91e-6. On the pinned framework, the official script exited with status 1 while freezing base model parameters because the parameters were no longer leaves. |

See `example:olora-finetuning:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="peanut-finetuning"></a>

## PEANUT fine-tuning

Upstream example: [`examples/peanut_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/peanut_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | The official Peanut script completed one epoch, 4 reported steps, and 3 optimizer updates on an RTX 4090 with tiny Llama and a synthetic 56-train/8-test fixture. The adapter tensors were finite and the reported training loss was 10.3964, with zero backend fallback. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | The official PEANuT script ran on one Ascend 910B3 with the attention and matmul changes from local candidate 112755ab1a41ab5153521ba081bf25e3b8610560. With q_proj in a two-layer tiny Llama, four synthetic training records and two validation records, it completed one epoch and one optimizer step, saving the adapter and RNG checkpoint. Backend fallback was forbidden and the exit status was 0. Validation of the pinned integration build remains pending. |

See `example:peanut-finetuning:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="pissa-finetuning"></a>

## PiSSA fine-tuning

Upstream example: [`examples/pissa_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/pissa_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | Stock PiSSA ran with default PiSSA initialization and Qwen2.5-0.5B on locked Jittor and one RTX 4090. One epoch over all 250 IMDb train[:1%] examples at sequence length 128 completed 63 updates and 31,265 tokens. It saved 336 finite, nonzero adapter tensors with a training loss of 3.30957 and zero backend fallback. Slurm 195809. [Validation evidence](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7047071209) |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | The original upstream script ran on one Ascend 910B3 with local candidate 3aab00449f221dfe5924fa739a11e98fab68c23d, TRL 1.2.0, a two-layer tiny Llama, and four synthetic samples. With gradient checkpointing disabled, it completed two updates and saved the adapter. The earlier initialization used NumPy SVD on the host. Candidate dcd52b631bf3f352c9f5df5ccff027b8d3def662 adds device-side diagonal matrix construction. A local copy loaded the model explicitly on the NPU and disabled gradient checkpointing. With NumPy SVD blocked, device-side initialization, two updates, and adapter save completed. With the same training arguments, the pinned runtime exited with status 1 during Trainer initialization because torch.npu.manual_seed_all was missing. |

See `example:pissa-finetuning:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="randlora-finetuning"></a>

## RandLoRA fine-tuning

Upstream example: [`examples/randlora_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/randlora_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | The official RandLoRA script completed one four-step epoch on an RTX 4090 with tiny Llama and a synthetic 56-train/8-test fixture. The adapter tensors were finite, zero-initialized parameters changed, and training loss was 10.3965, with zero backend fallback. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | The official RandLoRA example ran on one Ascend 910B3 with local candidate 112755ab1a41ab5153521ba081bf25e3b8610560. It targeted q_proj in a two-layer tiny Llama, completed one epoch with four local synthetic training records, and saved the adapter. Backend fallback was forbidden and the exit status was 0. Validation against the integration pin is pending. |

See `example:randlora-finetuning:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="road-finetuning"></a>

## RoAd fine-tuning

Upstream example: [`examples/road_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/road_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | On the pinned Jittor version and an RTX 4090, the original RoAD script completed one epoch, four reported steps, and three optimizer updates using the byte-verified OPT-125M safetensors conversion and synthetic 56-train/8-test inputs. The adapter and optimizer tensors were finite. Training loss was 5.7132, and backend fallback was zero. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | The official RoAd example ran on one Ascend 910B3 with local candidate 112755ab1a41ab5153521ba081bf25e3b8610560. It targeted up_proj in a two-layer tiny Llama, completed one epoch with four local synthetic training records, and saved the adapter. Backend fallback was forbidden and the exit status was 0. Validation against the integration pin is pending. |

See `example:road-finetuning:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="sequence-classification"></a>

## Sequence classification

Upstream example: [`examples/sequence_classification`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/sequence_classification)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | The original Accelerate P-Tuning classification script ran on pinned Jittor and RTX 4090 with tiny BERT and full GLUE MRPC. It completed one epoch with 459 training and 51 validation batches, F1 0.8122, and accuracy 0.6838. The saved prompt adapter and classifier tensors were finite, with zero backend fallback. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | An offline check of asset loading from Prompt_Tuning.ipynb in the pinned Jittor environment on Ascend 910B3 could not load the tokenizer for roberta-large from the local cache. |

See `example:sequence-classification:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="sft"></a>

## SFT

Upstream example: [`examples/sft`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/sft)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | The unchanged PEFT/TRL SFT script ran on pinned Jittor and RTX 4090. Using tiny-random-GPT2, LoRA on c_attn and the complete 9,846-row Guanaco training split, it completed one epoch, 9,846 optimizer updates and 1,243,461 training tokens. Training loss was 6.8121. The adapter and Adam moment tensors were finite, with zero backend fallback. Slurm 194682. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Running official train.py --help in the pinned Jittor environment on Ascend 910B3 exited with status 1. The missing trl raised ModuleNotFoundError. |

See `example:sft:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="shadow-finetuning"></a>

## Shadow fine-tuning

Upstream example: [`examples/shadow_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/shadow_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | The original Shadow script ran on pinned Jittor and an RTX 4090 with tiny GPT-2. It completed two steps, saved and locally reloaded the adapter, ran shadow-only generation, and saved the standalone model. Both checkpoints were finite, with zero backend fallback. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Passed | On Ascend 910B3, the official script completed two training steps, adapter reload, generation and standalone shadow save with synthetic tiny GPT-2 and the built-in text. The run forbade backend fallback, disabled automatic graph replay and exited with status 0. The run with automatic graph replay enabled hit SIGSEGV in aclmdlRIDestroy after saving artifacts. |

See `example:shadow-finetuning:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

See `example:shadow-finetuning:ascend` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="token-classification"></a>

## Token classification

Upstream example: [`examples/token_classification`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/token_classification)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | On the pinned Jittor version, the upstream BERT LoRA NER notebook ran on an RTX 4090 with the complete CoNLL-2003 dataset. Five epochs and 2195 steps finished with validation F1 0.9143. The saved adapter was finite, reloaded locally, and produced a CUDA entity prediction. Hub login and upload were skipped. Backend fallback was zero. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | An offline check of asset loading from peft_lora_ner.ipynb in the pinned Jittor environment on Ascend 910B3 could not load the dataset for conll2003 from the local cache. |

See `example:token-classification:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="unilora-finetuning"></a>

## UniLoRA fine-tuning

Upstream example: [`examples/unilora_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/unilora_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | The upstream UniLoRA script completed two training steps and saved the adapter on one RTX 4090 with tiny-random-LlamaForCausalLM and the first 1% of the IMDB training split. Training loss was 10.3525 with zero backend fallback attempts. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | The original upstream script ran on one Ascend 910B3 with local candidate 3aab00449f221dfe5924fa739a11e98fab68c23d, TRL 1.2.0, a two-layer tiny Llama, and four synthetic samples. With gradient checkpointing disabled, it completed two updates and saved the adapter with zero CPU fallback. With the same training arguments, the pinned runtime exited with status 1 during Trainer initialization because torch.npu.manual_seed_all was missing. With the default configuration, the candidate hit an unimplemented non-reentrant checkpoint during its first forward pass. |

See `example:unilora-finetuning:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="waveft-finetuning"></a>

## WaveFT fine-tuning

Upstream example: [`examples/waveft_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/waveft_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Passed | Stock WaveFT ran on locked Jittor and one RTX 4090 with OPT-125M and the full Alpaca-cleaned dataset. The default inverse wavelet transform ran in FP32 across all 51,744 train and 16 validation examples. The run completed 3,234 updates and seven evaluations, saved 24 finite adapter tensors, and reported loss 1.534 with zero backend fallback. Slurm 195875. [Validation evidence](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7048733984) |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Local candidate ec3a986547e03c6508aba7b05da9ba6a8b93fa3c ran the official WaveFT script on one Ascend 910B3. With q_proj in a two-layer tiny Llama and four synthetic samples, it completed two optimizer steps, evaluation and adapter export. Inverse wavelet reconstruction used Ascend transposed convolution, with fallback forbidden and exit status 0. Validation against the integration pin is pending. |

See `example:waveft-finetuning:cuda` in [support/results.json](../support/results.json) (written by `python tools/run_upstream_tests.py`).

<a id="kappatune"></a>

## KappaTune example

Upstream example: [`examples/KappaTune`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/KappaTune)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | The original script requires full Mixtral-8x7B-Instruct with bitsandbytes NF4 and BF16 compute. Its public config was retrieved and confirms eight experts. The checked cache lacks the full weights, and CUDA quantized loading and training remain pending. [Prerequisite evidence](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7084882601) |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | An offline run of official experiments_kappatune_peft.py in the pinned Jittor environment on Ascend 910B3 exited with status 1 while loading Mixtral-8x7B-Instruct-v0.1. The required model config or tokenizer files were absent from the local cache. |

<a id="adamss-finetuning"></a>

## AdaMSS fine-tuning

Upstream example: [`examples/adamss_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/adamss_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | With the documented AdaMSS dependencies, the combined Jittor candidate completed two full MRPC epochs, 918 updates and 408 validation examples through the stock GLUE script on one RTX 4090. Jittor and native PyTorch both reached 68.38% accuracy and F1 0.8122. ASA stopped 472 adapter parameters at step 460 and eight continued to step 918 in both. All 508 saved tensors were finite, 24 fixed bases were unchanged across epochs, and Jittor recorded zero backend fallbacks. Slurm 195530 and 195411. [Validation evidence](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7043591720) |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | In the pinned Jittor environment on Ascend 910B3, official test_adamss_quick.py exited with status 1 during offline loading because required files for uoft-cs/cifar10 were absent from the local cache. |

<a id="arrow-multitask"></a>

## Arrow multitask

Upstream example: [`examples/arrow_multitask`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/arrow_multitask)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | The exact lock lacks torch.library.define at bitsandbytes registration. The extension candidate completed three stock routes on RTX 4090. Over all 299 ARC-Challenge examples, candidate accuracy was 44.1472% and native accuracy was 43.8127%, with 297 identical predictions. At matched batch size 4, all 3,270 Arrow BoolQ examples yielded 79.6636% candidate and 80.4281% native accuracy, with 3,193 identical predictions. At matched batch size 8, all 10,042 GKS HellaSwag examples yielded 73.8797% candidate and 73.8000% native accuracy, with 9,935 identical predictions. The original NF4 base and weights were retained. Arrow loaded ten task adapters and GKS loaded the same ten plus three general adapters. Jittor recorded zero CUDA fallback attempts. Jobs 196549, 196565, and 196602. [Full paired evidence](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7056645304) |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | An offline run of official arrow_phi3_mini.py in the pinned Jittor environment on Ascend 910B3 exited with status 1 while loading microsoft/Phi-3-mini-4k-instruct. The required model config or tokenizer files were absent from the local cache. |

<a id="astra-finetuning"></a>

## ASTRA fine-tuning

Upstream example: [`examples/astra_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/astra_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Native Qwen2.5-0.5B completed preprocessing on 256 WikiText-2 calibration records and ran 256 updates on 1,024 official MetaMathQA records, saving 336 finite adapter tensors. The lock placed all 494,032,768 parameters on CPU with the stock device_map="auto" request. A smaller replay showed that the map selected GPU 0 and that locked and integrated Jittor omitted the Tensor.to(device=0) move. The keyword fix placed all parameters on CUDA through the stock auto loader and completed all 256 calibration records. All 336 adapter tensors and 290 residual tensors were finite, with zero CUDA fallbacks. [Complete preprocessing](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7052921264) Fine-tuning on the lock with the native initializer completed all 1,024 selected records and 256 updates. All 336 adapter tensors changed and remained finite. Jittor and native losses were 0.2298 and 0.2299, respectively, with zero Jittor fallbacks. [Complete fine-tuning](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7053196416) [Device diagnosis](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7052698654) [Fine-tuning replay](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7052567870) With explicit CUDA placement on the original lock, preprocessing completed the same 256 calibration records and saved 336 finite adapter tensors and 291 finite residual entries with zero fallback attempts. The extra lm_head.weight entry exactly duplicated the embedding weight. Slurm job 196190. [Explicit CUDA on the lock](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7053591247) With the same Jittor CUDA-preprocessed input, both runtimes completed 256 fine-tuning updates on 1,024 MetaMathQA records. All 336 adapter tensors changed and remained finite. Training losses were 0.2299 on native and 0.2298 on Jittor, with zero Jittor fallbacks. Slurm jobs 196216 and 196217. [Paired fine-tuning from the Jittor initializer](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7054488278) Both runtimes also reloaded the same fitted Jittor adapter and residual model on CUDA. All 16 greedy continuation token IDs matched for one fixed prompt, with zero Jittor fallbacks. Jobs 196372 and 196373. [Paired checkpoint replay](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7054760983) Mainline Jittor adf3cd45 placed all 494,032,768 base model parameters on an RTX 4090 through stock Astra's device_map="auto". Both sides started from the same Astra initializer, checked both batches of tokens, labels and masks elementwise, and performed two optimizer updates. Both losses were within tolerance. The full logits differed by at most 0.15625 and 0.50390625 respectively. Of 8,798,208 adapter gradient elements per step, 500,541 and 549,066 exceeded tolerance. The updated parameters had 99,153 and 108,333 elements outside tolerance. Frozen weights stayed identical, both sides saved their adapters, and Jittor recorded zero CUDA fallbacks. Slurm job 199680. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | On one Ascend 910B3, the pinned framework ran the official preprocessing script with tiny Llama and four synthetic calibration samples and saved the residual model and initial adapter. The script used automatic model placement. The training script hit a tokenizer subprocess failure even at num_proc=1. With serial tokenization in a local copy, the pinned framework reached Trainer initialization and failed because torch.npu.manual_seed_all was absent. Candidate 4952e8ee2e43d18ebe8201e2322e5fe754622baf completed preprocessing with explicit NPU placement. Instrumentation confirmed that all 14 eigh calls received NPU tensors and evaluated through the host NumPy callback. The serial script copy then completed two updates and saved the adapter. Native torch_npu completed the same workflow. Both logged training loss 10.76. The 14 residual matrices merged with the initial adapter differed from the native control by at most 1.53e-5. |

<a id="bdlora-finetuning"></a>

## bdlora fine-tuning

Upstream example: [`examples/bdlora_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/bdlora_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | The stock BD-LoRA notebook uses meta-llama/Llama-3.2-1B (4e20de36), nblocks=2, rank 96, IMDb train[:1%], and ten training updates. The official checkpoint uses manually approved access. The available public cache lacks the weights, and the anonymous request for the stock config returned 403. The stock training and two-block serving workflow still need device validation. [Official model](https://huggingface.co/meta-llama/Llama-3.2-1B) |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | An offline check of asset loading from bdlora_peft_demo.ipynb in the pinned Jittor environment on Ascend 910B3 could not load the config for meta-llama/Llama-3.2-1B from the local cache. |

<a id="boft-controlnet"></a>

## BOFT ControlNet example

Upstream example: [`examples/boft_controlnet`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/boft_controlnet)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | The stock BOFT ControlNet training command accepted --help in an isolated native environment. Two verified Parquet shards from Control-CelebA-HQ a89037e45136 supplied four training and two test rows. The original CPU preprocessing produced 512×512 image and conditioning tensors with 77 tokens per record using the verified SD2.1 mirror tokenizer. [Data and environment evidence](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7086642886) Native PyTorch and Jittor 10ba0dd8 with the existing BOFT indexing and placement patch completed two 512×512 FP32 updates on RTX 4090 with the full SD2.1 mirror bb2154823665. Both saved 192 UNet and 16 ControlNet tensors. Text conditioning and loss met tolerance in both steps. UNet predictions exceeded tolerance in both steps, as did 92 and 173 gradient tensors and 95 updated tensors per step. Jittor recorded zero CUDA fallbacks. Job 199395. [Two-step CUDA comparison](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7087454176) With the archived first-step operands and all 192 initial adapter tensors, native PyTorch exactly reproduced the prediction, and Jittor reproduced its first-step maximum difference of 1.21e-4. A convolution probe measured FP32 FMA, with zero CUDA fallbacks. conv_in matched elementwise. The first sampled boundary outside tolerance was down_blocks.0 at 4.89e-5. Job 199411. [Forward block localization](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7087739561) The 43-point prefix trace first exceeded tolerance at time_proj, with one of 320 elements outside tolerance and a maximum difference of 5.83e-5. Time embedding, input convolution, sampled residuals and the first attention group met tolerance. The second self-attention group's Q, K and V projections had 13, 28 and 2 elements outside tolerance. The downsampled block output had 10 out-of-tolerance elements, a maximum difference of 5.03e-5 and zero CUDA fallbacks. Job 199420. [Down block localization](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7088041379) The RTX 4090 control replaced Jittor time_proj with the matching native CUDA output and sampled the same 43 sites in the same order. The time projection matched exactly. The second self-attention group's Q, K and V counts outside tolerance went from 13, 28 and 2 to 10, 21 and 1. The down-block output count went from ten to nine and the maximum difference from 5.03e-5 to 4.82e-5. Both ran the single-factor CUDA path after the optional FBD extension failed to load. Jittor recorded zero backend fallbacks. Job 199444. The follow-up RTX 4090 comparison aligned the timestep projection and checked all 192 initial tensors and the frozen projection weights. With each runtime's own activation, Q, K and V had 8, 19 and 1 elements outside tolerance. With identical native activations, each BOFT projection and its base linear layer matched exactly over 1,310,720 elements. The extension-load cache limited the Jittor FBD build to one attempt. Jittor recorded zero backend fallbacks. Job 199483. The framework candidate based on 10ba0dd82 with the BOFT indexing and placement patches replayed the first spatial block's saved inputs and weights in FP32 on an RTX 4090. Convolution plus the zero guidance signal agreed elementwise. With identical inputs, GroupNorm's maximum absolute difference across 1,310,720 elements was 7.15e-7, with every element inside tolerance and zero CUDA fallback attempts. Slurm job 199518. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | In the pinned Jittor environment on Ascend 910B3, official train_controlnet.py exited with status 1 while importing huggingface_hub.HfFolder. |

<a id="boft-dreambooth"></a>

## BOFT DreamBooth fine-tuning

Upstream example: [`examples/boft_dreambooth`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/boft_dreambooth)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | With the documented Transformers 4.54.0, Diffusers 0.34.0 and Accelerate 1.9.0 stack, the locked framework stopped at CompileConfig while importing the original BOFT DreamBooth entrypoint's dependencies. The trace identified the earlier missing torch.fx._pytree module during DynamicCache registration. Backporting the existing compatibility change from framework PR #18069 let the same imports and a deterministic CUDA Conv2d probe pass on RTX 4090 with zero fallbacks. The full fixture uses the documented SD1.5 option and six official backpack images. The native TensorBoard attempt generated all 200 prior images and halted at tracker initialization. Jobs 197665, 197667 and 197677. [Import diagnosis and replay](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7076945997) The three-step 512×512 SD1.5 UNet comparison uses identical prepared denoising inputs, targets and initial trainable parameters. Native Torch completed three steps on RTX 4090 and recorded gradients and optimizer updates for all 288 trainable tensors. The FX pytree candidate verified exact equality of the 288 initial tensors and stopped at a CUDA dimension error in the first BOFT dropout's integer-indexed store, with zero fallback attempts. Job 198698. [Three-step comparison](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7077696827) With both indexed assignment and block-diagonal placement fixes, the combined candidate completed three SD1.5 UNet training steps on RTX 4090 with matched denoising inputs and all 288 initial parameters equal. VAE and text conditioning come from native Torch. There were zero backend fallbacks. With rtol=1e-3 and atol=1e-5 the loss and all gradients met tolerance, with maximum gradient error 6.52e-6. Forward outputs and updated parameters exceeded tolerance, with maximum absolute errors 1.374e-3 and 5.91e-5 respectively. Job 198790. [Three-step combined replay](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7078290911) With TF32 explicitly disabled for convolution and matmul on both sides, the same two-fix candidate passed the three-step numerical comparison on RTX 4090 with a 512×512 UNet profile. The cuDNN probe selected CUDNN_FMA_MATH and the run recorded zero fallback. Maximum absolute errors were 7.69e-6 for forward, 2.98e-8 for loss, 6.65e-8 for gradients and 3.73e-6 for updated parameters. All checked tensors met rtol=1e-3 and atol=1e-5. Job 198820. [Matched-precision replay](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7078639733) |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | In the pinned Jittor environment on Ascend 910B3, official train_dreambooth.py exited with status 1 while importing huggingface_hub.Repository. |

<a id="cartridge-self-study"></a>

## Cartridge self-study

Upstream example: [`examples/cartridge_self_study`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/cartridge_self_study)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Using the public Cartridge paper and the default Qwen2.5-0.5B-Instruct source, native Torch generated all 256 records on RTX 4090 with the default Transformers backend. It completed all 1,000 distillation updates from that JSONL and saved a changed finite cartridge tensor. The exact Jittor lock loaded under device_map=auto but the hardware audit found model parameters off CUDA. The integer Tensor.to device-setter candidate completed all 256 generated samples. It reloaded the same native-trained adapter and produced the same 100 greedy tokens for the documented example question, with zero CUDA fallback attempts. It completed all 1,000 distillation updates on the same 256-record JSONL as native Torch. All 100 recorded losses were finite. It exported a changed finite 256×6,144 cartridge tensor and recorded zero CUDA fallback attempts. Native Torch and Jittor reloaded this Jittor-trained tensor and generated the same 100 greedy tokens. The integrated candidate's own 256 synthesized records also completed all 1,000 updates. The resulting adapter reloaded on both CUDA runtimes and produced 100 identical greedy tokens, with maximum first-step logit error 0.02734375. The single integer-device Tensor.to backport to the lock also completed all 256 generation records and all 1,000 updates on the shared native JSONL, with zero CUDA fallback attempts. Jobs 196572–196576, 196600, and 196601. [Native control and lock reproduction](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7056633188) Candidate synthesis and replay jobs 196573, 196622, and 196623. [Synthesis and shared adapter replay](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7056785798) Jobs 196576 and 196668–196670. [Distillation and reload](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7057088404)  Jobs 196600, 196601, 196670, 196714, and 196715. [End-to-end pipeline](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7057388915) |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | In the pinned Jittor environment on Ascend 910B3, official arxiv_synthesize.py exited with status 1 and FileNotFoundError for its default input, data/cartridges.tex. |

<a id="conditional-generation"></a>

## Conditional generation

Upstream example: [`examples/conditional_generation`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/conditional_generation)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | The stock AdaLoRA sequence-to-sequence entry used official BART-base weights and Twitter Financial News Sentiment. Native PyTorch completed eight epochs, 8,592 updates, and evaluation on 955 samples on one RTX 4090. It saved 288 adapter tensors and reloaded them for generation. Serial preprocessing with Datasets 3.6.0 let locked Jittor f0e862552 enter training, then kthvalue in the rank allocator failed when cub_argsort saw mixed devices. This result covers the AdaLoRA entry in the directory. Jobs 195962, 195965, 195972, and 195973. [Validation record](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7050462939) With the CUDA argsort and boolean-list indexing changes, the integrated candidate completed eight epochs, 8,592 updates, 955 validation records, and saved 288 finite tensors with zero CUDA fallbacks. Jittor and native PyTorch reloaded the same saved adapter on CUDA and generated identical token IDs. The stock CPU generation at the end of the script failed in the reshape for a rank-zero matrix product. [CUDA reload](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7053241880) Jobs 196100 and 196234. [Save and reload record](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7053147140) The batched zero-width matmul candidate replayed the final CPU generation path with the same checkpoint. Both runtimes verified 288 finite tensors and two rank-zero layers and generated identical token IDs. Jittor fallback attempts were zero. Slurm jobs 196240 and 196267. [Paired CPU reload](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7053559519) |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | An offline run of official peft_adalora_seq2seq.py in the pinned Jittor environment on Ascend 910B3 exited with status 1 while loading data. The local cache did not contain zeroshot/twitter-financial-news-sentiment. |

<a id="corda-finetuning"></a>

## CorDA fine-tuning

Upstream example: [`examples/corda_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/corda_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Stock CorDA used Qwen2.5-0.5B and the default 256 WikiText-2 calibration examples. Locked Jittor and integrated 10ba0dd82 both stop on RTX 4090 because the CUDA backend lacks deterministic-algorithm policy. Native PyTorch completed decomposition and residual-model reload with 336 finite adapter tensors and 290 finite residual tensors. The original and reloaded models agreed on 254 of 256 last-token top-1 predictions. Slurm 195951, 195952, 195956 and 195957. [Validation evidence](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7049418060) |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | With torch.dist available, candidate 03d8be31feb723e5f5c6e159767e02acc1d5d2c1 ran official CorDA preprocessing on one Ascend 910B3 with tiny Llama and four synthetic calibration samples, saving the residual model and initial adapter. The native torch_npu control with the same model, synthetic calibration inputs, and dependency versions also completed preprocessing and saved both outputs. The original training script hit a tokenizer subprocess segmentation fault with Datasets 5.2.0 even at num_proc=1. A local copy omitting num_proc from Dataset.map completed two updates on four synthetic instructions and saved the trained adapter. Native torch_npu completed the same two updates and save with serial tokenization. Both logs reported a training loss of 10.76. Preprocessing and serial training both exited with status 0. That run used host NumPy for covariance inversion and SVD. On candidate ae41af2d8366510e10cc50f2454bcb2cfc34ae3d, instrumentation showed that the original preprocessing script with device_map=auto passed CPU tensors to both operations. A local copy loading the model explicitly on the NPU completed preprocessing and saved both outputs with NumPy SVD disabled. All 14 covariance inversions still called NumPy. A follow-up experiment on candidate 4952e8ee2e43d18ebe8201e2322e5fe754622baf reconstructed the inverses of the damped covariance matrices using device SVD. It completed all 14 inversions and saved both outputs with NumPy inv, pinv and SVD disabled. Across 14 layers, the residual weights merged with the initial adapter differed from native torch_npu preprocessing by at most 5.73e-5. The serial-tokenization script copy trained those outputs for two updates, saved the adapter and reported a training loss of 10.76. The pinned framework also completed the four calibration forwards before raising AttributeError at the covariance inverse check because torch.dist was missing. |

<a id="deft-dreambooth"></a>

## DEFT DreamBooth fine-tuning

Upstream example: [`examples/deft_dreambooth`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/deft_dreambooth)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | The stock DeFT DreamBooth entry used full SD1.5 and the upstream backpack images for two 512×512 FP32 updates on RTX 4090 with rank 8, alpha 16 and QR. Both runtimes prepared the real CUDA operands and matched them and the targets for comparison. Jittor 10ba0dd8 used synchronous execution and TensorBoardX. Forward, loss, all 128 gradients and updates, and all 128 saved adapter tensors met tolerance. All 686 frozen tensors stayed unchanged, with zero CUDA fallbacks. The only late private module came from Torchvision's ROIAlign import. Job 199317. [Two-step comparison](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7085409663) The upstream script trained both UNet and text-encoder adapters for two updates using the full SD2.1 Base mirror 4e63672c0310 with rank 8, alpha 16 and QR decomposition. All ten forward, loss, gradient and parameter-update comparisons between Jittor 10ba0dd8 and native PyTorch met tolerance, as did the 128 saved UNet and 92 text-encoder adapter tensors. All 1,058 frozen tensors stayed unchanged. The notebook code reloaded each runtime's saved adapters in fresh processes, used matched initial latents for 51 PNDM updates at the original 50-step setting, and produced 512×512 RGB images. The two images had PSNR 72.72 dB. Jittor recorded zero CUDA fallbacks in training and inference. Job 199360. [SD2.1 training and inference comparison](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7086400324) |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | In the pinned Jittor environment on Ascend 910B3, official train_dreambooth.py exited with status 1 during offline loading because required files for stabilityai/stable-diffusion-2-1-base were absent from the local cache. |

<a id="delora-finetuning"></a>

## DeLoRA fine-tuning

Upstream example: [`examples/delora_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/delora_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | With the pinned Jittor version on an RTX 4090, the original DeLoRA script ran one epoch and four reported steps with tiny Llama and a local fixture and saved TensorBoard events and an adapter. There were zero backend fallbacks. Six of eight saved adapter tensors contain NaN, so training still needs validation. With the L2 zero-norm gradient fix on `0ab80932e`, the same recipe completed with all eight adapter tensors finite, updated delora_B weights, and zero backend fallback. Canonical Jittor 10ba0dd82 and native Torch completed three matched updates on RTX 4090 with Qwen2.5-0.5B, the official Guanaco data, sequence length 512, rank 32 and module dropout set to zero. All 144 gradients and updated tensors per step were finite with zero Jittor fallbacks. Replaying the native effective token counts reduced the first loss error from 1.091 to 0.001450. The 48 initial weight norms had a maximum difference of 0.03125 and the bfloat16 logits and gradients exceeded tolerance across the three steps. Job 198849. [Matched-normalization three-step replay](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7078823253) A three-step layer trace matched all 291 frozen weights and the first seven traced outputs exactly. The first observed difference appeared at the first attention output projection. The RTX 4090 replay with real first-step Q/K/V localized the discrepancy to bfloat16 attention, with maximum forward error 9.77e-4 and 653 values outside tolerance. Explicit K/V repetition produced the same forward difference. The FP32 control's output and three input gradients met the probe tolerance. Jittor recorded zero fallbacks. Jobs 198879 and 198902. [Layer trace and attention reproduction](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7079141318) With MATH attention selected in both runtimes, the framework candidate reduces shared K/V head gradients in FP32 before casting back to BF16. The real activation replay reduced the out-of-tolerance K/V gradient counts from 921 and 3,178 to zero, and the forward and Q gradient met tolerance. The full model took three steps per runtime on the same GPU with identical batches, loss token counts and initial adapter state, with zero Jittor fallbacks. The first loss met tolerance, while logits, gradients and updates exceeded it, as did the losses at steps two and three. Jobs 198928 and 198934. [Three-step comparison](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7079527862) [Framework fix](https://github.com/Jittor/jittor/pull/18261) |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | The official DeLoRA script ran on one Ascend 910B3 with local candidate 39c0109549ae437356ba073c5b1a008674506bf3. With q_proj in a two-layer tiny Llama, four synthetic training records and two validation records, it completed one epoch and one optimizer step, saving the adapter and RNG checkpoint. Backend fallback was forbidden and the exit status was 0. Validation of the pinned integration build remains pending. |

<a id="dna-language-models"></a>

## DNA language models

Upstream example: [`examples/dna_language_models`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/dna_language_models)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: with the compat surface from Jittor/jittor#18190, torchao, transformers and peft all import. The 66 official examples still need to run one by one on device with their training scripts (most need a dataset and a base model); only the upstream smoke suite is recorded so far (21 passed / 1 skipped, see the unit row). |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | In the pinned Jittor environment on Ascend 910B3, an offline configuration check using the model and revision from dna_lm.ipynb found no cached configuration for the downstream_species_lm revision of gagneurlab/SpeciesLM. The check ended at model configuration. |

<a id="eva-finetuning"></a>

## EVA fine-tuning

Upstream example: [`examples/eva_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/eva_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | The single-process and multi-accelerator examples use Llama-3.1-8B and Llama-2-7b-hf, respectively. Anonymous config requests returned gated HTTP 403 for both, and neither checkpoint is in the checked cache. Both CUDA entrypoints require access to their documented weights. [Prerequisite evidence](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7084882601) |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | In the pinned Jittor environment on Ascend 910B3, official eva_finetuning.py exited with status 1 during offline loading because required files for meta-llama/Llama-3.1-8B were absent from the local cache. |

<a id="fp4-finetuning"></a>

## fp4 fine-tuning

Upstream example: [`examples/fp4_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/fp4_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Native PyTorch and the Jittor candidate used the official OPT-350M and 2,508 English Quotes records on an RTX 4090. Both completed the stock 20 NF4 double-quantized updates and 50 generated tokens with 146 CUDA NF4 layers, 20 finite loss and gradient-norm observations, and 240 finite saved adapter tensors. The independently trained adapters generated different token sequences. Jittor recorded zero fallbacks. The candidate uses the integer-device, operator-registration and submodule-replacement changes plus process-local version comparison and XPU build flag diagnostics. The framework lock lacks torch.library.define. Slurm jobs 196280 and 196309. [Paired verification](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7054362218) The complete framework-only replay used the same recipe. Both runtimes completed 20 updates, preserved 388 frozen parameters, and changed all 240 finite adapter tensors. A shared Jittor adapter reloaded under NF4 on CUDA and generated the same 50 greedy tokens. First-step logits had a maximum absolute difference of 0.015625 and Jittor recorded zero fallback attempts. Jobs 196366, 196367, 196444, and 196445. [Frozen parameter verification](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7054977422) [Shared checkpoint reload](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7055104796) |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | An offline run of official finetune_fp4_opt_bnb_peft.py in the pinned Jittor environment on Ascend 910B3 exited with status 1 while loading facebook/opt-350m. The required model config or tokenizer files were absent from the local cache. |

<a id="frod-finetuning"></a>

## FROD fine-tuning

Upstream example: [`examples/frod_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/frod_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | The original FRoD SST-2 script on the locked framework stopped at missing sparse COO coalesce on RTX 4090, job 194680. The framework candidate with Jittor #18217 and #18220 completed all 67,349 training examples, 16,838 optimizer steps and 872 validation examples with zero backend fallbacks, job 194760. The original FRoD image script used the official CLIP and full Stanford Cars data. Native Torch on RTX 4090 completed 384 updates over 8,144 training images and four evaluations over 8,041 images, with final accuracy 38.60%. All 144 diagonal or sparse factor tensors changed and all 164 saved tensors were finite. Locked Jittor rejected torch.load(map_location='meta') during the CLIP weight metadata scan before GPU training. Jobs 197150 and 197176. [Image workflow and loader evidence](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7061294309) The combined meta loader, Boolean indexing and COO candidate completed the original FRoD image workflow using CLIP, 8,144 training images, 8,041 evaluation images per pass and 384 updates. Independently trained Jittor and native Torch reached 44.57% and 38.60% final accuracy. All 144 FRoD factors changed, and all 164 saved tensors were finite. Jittor recorded zero CUDA fallbacks. Job 197214. [Full image validation](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7062275268) |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | An offline run of official frod_text_classification.py in the pinned Jittor environment on Ascend 910B3 exited with status 1 while loading data. The local cache did not contain nyu-mll/glue. |

<a id="hra-dreambooth"></a>

## HRA DreamBooth fine-tuning

Upstream example: [`examples/hra_dreambooth`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/hra_dreambooth)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | The bounded stock HRA training run used the upstream backpack image, SD1.5, 128×128, rank eight and two updates. Native Torch on RTX 4090 saved 128 finite FP32 adapter tensors. The FP16 run stopped during gradient unscaling. The exact lock stopped at safe-global registration with optional TorchAO present and at the Transformers 4.55.0 CompileConfig import in the recipe environment. Canonical 10ba0dd82 reached the first training batch and failed a CUDA VAE encoder storage invariant with fusion enabled or disabled. The isolated encoder used the published weights and identical CUDA pixel data, returned finite 1×4×16×16 latents in native Torch and reproduced the Jittor assertion with zero fallbacks. The full SD2.1 recipe has a separate scope. Jobs 197432, 197437, 197444, 197449, 197492 and 197517. [Validation record](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7063949041) A no-grad guard allowed the frozen VAE to encode on CUDA, and the existing triangular solver passed the rank-eight HRA forward and gradient comparison. The combined candidate reached the UNet and reproduced the executor assertion before its first update. The isolated transformer block completed both directions on paired fixed inputs, with maximum output and gradient differences of 1.19e-6 and 6.05e-9. The original first downsampling block with published UNet weights reproduced the assertion and the native control returned 16 finite, nonzero adapter gradients. Jobs 197527, 197616, 197617, 197637 and 197652. [Framework reproduction](https://github.com/Jittor/jittor/issues/18257#issuecomment-7065844344) The combination of a frozen-VAE guard, rank-eight CUDA triangular solve and both automatic submission thresholds set to zero completed the two-step SD1.5 recipe on RTX 4090 with the upstream single backpack photo at 128×128. It saved 128 finite adapter tensors with zero fallback. The isolated downsampling block also completed with only asynchronous execution disabled, keeping the 128/64 thresholds. Maximum output and gradient differences versus native Torch were 0.002147 and 3.30e-5. Jobs 197661 and 197670. [Scheduling validation](https://github.com/Jittor/jittor/issues/18257#issuecomment-7076861485) With the same frozen VAE and CUDA solver candidates, the full two-step recipe also completed on RTX 4090 with asynchronous execution disabled and the 128/64 thresholds retained. All 128 saved tensors were finite, their shapes matched the native control and the audit reported zero fallbacks. Job 198617. [Full synchronous-scheduling replay](https://github.com/Jittor/jittor/issues/18257#issuecomment-7077099152) The SD2.1 checkpoint was pinned to bb2154823665 and all 13 files were verified. Both runs on RTX 4090 used the same class prior, 512×512 inputs, rank 8 and two FP32 updates. The Jittor 10ba0dd82 diagnostic used no_grad for the frozen VAE, a temporary CUDA triangular-solve binding, and synchronous execution with the 128/64 thresholds preserved. All 1,274 frozen tensors stayed unchanged and there were zero CUDA fallbacks. Both losses met tolerance. The gradient tensors outside tolerance numbered 25/160 and 131/160, and updated parameter tensors numbered 151/160 and 160/160. The saved adapter maximum absolute difference was 0.01873 (rtol=1e-3, atol=1e-5). Each side reloaded its own 160 adapter tensors and ran 50 denoising updates from identical initial latents to produce a 768×768 RGB image. The Jittor inference used zero fallbacks. The maximum pixel difference was 225, and the largest absolute latent difference across the denoising trace was 2.4835. Image PSNR was 27.69 dB. Job 199422. A standalone FP32 AdamW replay on RTX 4090 reused all 160 initial tensors and both native gradients from job 199422. The gradient norms matched exactly on Jittor 10ba0dd82 and native PyTorch. Every updated tensor met tolerance at both steps, with a maximum absolute difference of 5.96e-8 and zero CUDA fallbacks. Job 199435. The RTX 4090 UNet forwards fixed the initial weights for step one and the native first-step weights for step two. Against PyTorch under the same standalone conditions, Jittor had 38 and 20 of 32,768 output elements outside tolerance. Restoring the native first-step weights reduced the maximum difference against the original second training forward from 1.45e-2 to 1.81e-4. Among 14 sampled sites, time_proj met tolerance and the first failing site was down_blocks.0. The hooks changed the Jittor output, so that location applies to the instrumented run. There were zero CUDA fallbacks. Job 199480. Mainline Jittor adf3cd45e with the `torch.linalg.solve_triangular` candidate patch matched native PyTorch for the isolated FP32 forward and both input gradients of the rank-eight HRA system. Maximum absolute differences were 2.38e-7 on CPU and 1.19e-7 on RTX 4090, with zero CUDA fallbacks. Slurm job 199535. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | In the pinned Jittor environment on Ascend 910B3, official train_dreambooth.py exited with status 1 while importing huggingface_hub.Repository. |

<a id="image-classification"></a>

## Image classification

Upstream example: [`examples/image_classification`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/image_classification)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Native RTX 4090 controls completed local training and adapter reload for both image-classification notebooks. Beans used the original PoolFormer checkpoint and training cells after correcting the hf-hub: model reference. It completed 10 epochs, 330 updates and 133 validation images. Reload matched every logit and classified 129/133 correctly. Locked Jittor lacks torch.fx.Tracer. On integrated Jittor 10ba0dd82 the classifier copy stayed on CPU during model migration. Food101 used the fixed Transformers ViT query/value names with batch size 128, completed five epochs and 45 updates, and classified 479/500 correctly after reload in each of FP16 and FP32. Hub actions are outside the local replay. [Beans results](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7052217270) [Food101 results](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7052426227) With the named Sequential child fix, both the integrated candidate and the lock candidate with FX and GroupNorm ports completed ten Beans epochs and 330 updates. Validation accuracy was 129/133 in each case. Each reload reproduced every validation logit within its own runtime with zero CUDA fallbacks. The integrated Food101 runs encountered CUDA OOM at per-device batch sizes 128, 32 and 8.  The complete batch-8, gradient-accumulation-64 replay synchronized after each Jittor microbatch and kept the effective batch size at 512. Jittor and native PyTorch completed 45 updates and all 500 validation images, classified 477 and 480 correctly after reload, respectively, and each reproduced its own pre-save logits. Jittor recorded zero fallbacks. Jobs 196201 and 196208. [Paired Food101 results](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7052994363) [Beans candidates](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7052722311) [Framework fix](https://github.com/Jittor/jittor/pull/18239) |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | An offline check of asset loading from image_classification_peft_lora.ipynb in the pinned Jittor environment on Ascend 910B3 could not load the dataset for food101 from the local cache. |

<a id="int8-training"></a>

## int8 training

Upstream example: [`examples/int8_training`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/int8_training)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Native Torch and the Jittor candidate used identical inputs and bitsandbytes 0.50.2 on an RTX 4090. Real CUDA INT8 rowwise packed values, scales, and restored arrays matched elementwise with zero fallbacks. Slurm jobs 196303 and 196347. The latest probe used the candidate framework version tuple and XPU flag APIs directly. The full INT8 training examples remain to be verified. [Kernel pairing](https://github.com/Jittor/jittor/pull/18242#issuecomment-7054400100) The native FLAN-T5-large INT8 notebook completed 1,074 updates with 8,588 training and 955 validation records on an RTX 4090. Hashes of 384 frozen INT8 base weights stayed unchanged, and all 288 updated adapter tensors were finite. Generation worked with the trained adapter and with the stock public adapter reload. Local export replaced the authenticated Hub publish cell. Jittor loaded the same 384 INT8 CUDA weights and ran the first forward. The first backward stopped when activation checkpoint replay lost the frozen Int8Params CB attribute. A standalone CUDA probe reproduced the same subtype-metadata defect. [Checkpoint replay reproduction](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7054690520) Slurm jobs 196352 and 196353. [Complete native local workflow](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7054592173) With checkpoint fix #18245, the combined Jittor candidate completed the same FLAN-T5-large INT8 workflow, 1,074 updates and 955 validation records. All 384 frozen INT8 weights stayed unchanged and all 288 exported adapter tensors changed and were finite. The trained and original public adapters matched native generation, and reloading the same Jittor export under INT8 CUDA yielded identical tokens on both runtimes with zero fallbacks. Jobs 196431, 196530, and 196531. [Complete Jittor comparison](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7055892403) The stock OPT-6.7B INT8 notebook's native RTX 4090 control used all 2,508 English Quotes, FP16, microbatch four and accumulation four. It completed 200 updates with zero AMP skips, 192 unchanged CUDA INT8 weights and 128 finite changed adapter tensors, and generated 30 tokens after local reload. Matched Jittor completed seven updates before a 256 MiB allocation failed during checkpointed backward, with zero CUDA fallbacks. Jobs 196835, 196846 and 196908. [Measured OPT workflow](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7058493859) Synchronizing microbatches at four times four still led to OOM after step seven. At effective batch 16, physical microbatches of two and one reached 25 and 26 trainer steps. The last failure was a 256 MiB allocation for the 4096 × 16384 INT8 weight's FP32 dequantization during checkpointed backward, with zero CUDA fallbacks. Jobs 196908, 196932 and 196966. [Memory boundary and native controls](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7059340674) Both full batch-four candidate runs completed seven updates. The framework memory candidate failed on a 54 MiB FP32 activation, and chunked dequantization ran out of memory on an 8 MiB FP16 matmul output. Jobs 197077 and 197035. Job 197151 retains the complete data, effective batch 16 and 200-step target with chunking and a physical microbatch of one. [Full workload evidence](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7060940294) The combined candidate with tiled attention from #18256 and bitsandbytes compatibility fixes completed 200 OPT-6.7B optimizer updates on RTX 4090 with the official model and all 2,508 records. The paired native control used the same microbatch of one and accumulation of 16. Both processed 3,196 microbatches, recorded zero AMP skips and generated the same 30 tokens after their respective adapter reloads. Final losses were 1.8513 in Jittor and 1.8108 in native Torch. CUDA peaks were 17.51 and 13.50 GiB, respectively. Jittor recorded zero fallbacks. Jobs 197327 and 197421. [Matched full replay](https://github.com/Jittor/jittor/pull/18256#issuecomment-7063772205) |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | An offline check of asset loading from Finetune_flan_t5_large_bnb_peft.ipynb in the pinned Jittor environment on Ascend 910B3 could not load the config for google/flan-t5-large from the local cache. |

<a id="loftq-finetuning"></a>

## LoftQ fine-tuning

Upstream example: [`examples/loftq_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/loftq_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | The exact lock f0e862552 and the integrated parent 10ba0dd82 lack torch.library.define during bitsandbytes 0.50.2 registration. The Jittor compatibility candidate and native PyTorch ran the stock quantize_save_load.py using the full BERT base uncased checkpoint, 4-bit NF4, rank 16 and one iteration on RTX 4090. Each run performed NF4 quantization and SVD for 37 CUDA weight matrices and saved 76 finite adapter tensors. Across 24,679 sampled positions, dequantized weights matched exactly and the maximum correction error was 2.92e-6. The Jittor run recorded zero fallbacks. Llama and GSM8K training has a separate validation scope. Jobs 197390, 197391, 197392 and 197398. [Validation record](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7063020841) |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | An offline run of official quantize_save_load.py in the pinned Jittor environment on Ascend 910B3 exited with status 1 while loading TinyLlama-1.1B-Chat-v1.0. The required model config or tokenizer files were absent from the local cache. |

<a id="lora-dreambooth"></a>

## LoRA DreamBooth fine-tuning

Upstream example: [`examples/lora_dreambooth`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/lora_dreambooth)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | On an RTX 4090 with candidate fixes on Jittor 0ab80932e, the unchanged LoRA DreamBooth training script completed two FP16 steps using the full SD1.5 weights and the single 512×512 backpack PNG supplied by the PEFT HRA example. All 128 adapter tensors were finite, with 64 nonzero LoRA B tensors. The upstream notebook's single-adapter loader ran with the safety checker enabled and produced a 512×512 RGB PNG after 50 denoising steps. Both runs recorded zero backend fallback. The pinned framework and multi-adapter notebook sequence remain unverified. Slurm 194640 and 194645. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | In the pinned Jittor environment on Ascend 910B3, official train_dreambooth.py exited with status 1 during offline loading because required files for stabilityai/stable-diffusion-2-1 were absent from the local cache. |

<a id="lora-finetuning-transformer-engine"></a>

## LoRA finetuning transformer engine example

Upstream example: [`examples/lora_finetuning_transformer_engine`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/lora_finetuning_transformer_engine)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: with the compat surface from Jittor/jittor#18190, torchao, transformers and peft all import. The 66 official examples still need to run one by one on device with their training scripts (most need a dataset and a base model); only the upstream smoke suite is recorded so far (21 passed / 1 skipped, see the unit row). |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Official lora_finetuning_te.py on pinned Jittor and Ascend 910B3 exited with status 1. The default nvidia/esm2_t6_8M_UR50D checkpoint requested --trust_remote_code and raised ValueError before loading. |

<a id="lora-ga-finetuning"></a>

## LoRA GA fine-tuning

Upstream example: [`examples/lora_ga_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/lora_ga_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Locked Jittor f0e86255 on RTX 4090 fails because Conv1D lacks register_full_backward_hook in the stock GPT-2 and WikiText-2 example (Slurm 195741). The framework PR #18233 candidate completed gradient estimation, three training epochs, validation, and saving at sequence length 512. Batch sizes 16 and 8 completed 6,885 and 13,770 updates. Each final adapter has 24 finite tensors and matches its best checkpoint with zero backend fallback. Slurm 195737 and 195746. [Validation evidence](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7047925773) |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Ran the pinned upstream LoRA-GA script with local tiny GPT-2 and synthetic text. Both the pinned framework and candidate 3aab00449f221dfe5924fa739a11e98fab68c23d loaded the model and tokenized the dataset, then exited with status 1 during gradient estimation because Conv1D lacks register_full_backward_hook. |

<a id="lorafa-finetune"></a>

## LoRA-FA fine-tuning

Upstream example: [`examples/lorafa_finetune`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/lorafa_finetune)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Stock LoRA-FA trained on one RTX 4090 with official OPT-125M and the complete MetaMathQA-40K corpus. The Jittor named-state candidate 4dde6c4e5 and native PyTorch each completed three epochs and 6,750 updates. All 36 A tensors stayed frozen and all 36 B tensors changed and were saved. Training losses were 2.685 and 2.683, respectively. Jittor recorded zero fallback attempts. The framework lock f0e862552 raised a KeyError for a named state entry at the first optimizer update. The separate resume verification required PEFT to place restored moments on their parameter devices. Jobs 195963, 195964, and 195988. [Full training](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7051787168) [Resume verification](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7051352279) Integrated Jittor plus #18236 paired three short updates with full OPT-125M BF16 and MetaMathQA-40K on RTX 4090, with dropout disabled on both sides. All 232 frozen tensors remained unchanged, and each step produced 36 named states. The B updates met tolerance, while logits, gradients and moments had out-of-tolerance values. Replaying one real q_proj with the same three archived gradients kept the B updates and both moments within tolerance, with a maximum moment difference of 5.82e-11 and zero Jittor fallbacks. Jobs 199174 and 199205. [Three-step replay](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7082738669) The first-step trace found FP32 promotion of the BF16 word embedding with padding, with first LayerNorm error 8.90e-3. The padding dtype candidate kept the real archived OPT inputs in BF16 and reduced the same prefix error to 2.38e-7. Shared Q/K/V and mask replay met tolerance with MATH attention. With MATH selected in both runtimes, the three-update replay kept all 232 frozen tensors unchanged and all losses and B updates met tolerance. Logits, gradients, and moments still had out-of-tolerance elements, with zero CUDA fallbacks. Jobs 199227, 199244 and 199250. [First-step trace](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7083159692) [Fix and three-update replay](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7083578850) The embedding dtype fix is under framework review. [Jittor #18263](https://github.com/Jittor/jittor/pull/18263) |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | The official script used --lorafa, a two-layer tiny Llama, and five synthetic samples. The pinned framework lacks torch.npu.manual_seed_all during Trainer initialization. Candidate 4130227f8e1394db9156e6a108f94cea48c9e043 completed two optimizer steps and saved the adapter and checkpoint on one Ascend 910B3. Reloading the checkpoint verified both named optimizer states. Instrumentation confirmed four 2×2 pseudoinverses ran through a host NumPy callback. The native torch_npu control with the same model, data, and dependency versions also completed two updates and adapter save. Enabling Trainer checkpoint resume in a local copy reproduced a device mismatch on the first resumed update in both runtimes. The named optimizer state was on the CPU and the gradient was on the NPU. Candidate dcd52b631bf3f352c9f5df5ccff027b8d3def662 used device-side SVD for the pseudoinverse. The same script completed two updates and saved the adapter and optimizer checkpoint with NumPy SVD and pseudoinverse entry points disabled. |

<a id="monteclora-finetuning"></a>

## MonteCLoRA fine-tuning

Upstream example: [`examples/monteclora_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/monteclora_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | The locked framework hit a scalar lgamma defect in the stock MRPC example on an RTX 4090, job 194674. With scalar Gamma, CUDA Gamma sampling, Wishart and refill placement fixed, Jittor candidate 59c31065c plus the scalar Gamma fix completed all 917 updates of the full MRPC training epoch and saved an adapter. On the same 408 validation examples, Jittor reached 82.11% accuracy and F1 0.8708, and native Torch reached 81.13% accuracy and F1 0.8684. Both saved 148 finite adapter tensors. Jittor recorded zero backend fallbacks. Slurm 195336 and 195317. [Validation evidence](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7041074366) |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | In the pinned Jittor environment on Ascend 910B3, two attempts to run official sequence_classification_finetune_monteclora.py timed out after 100 seconds before training with status 124. A separate offline check could not load its default roberta-base tokenizer from the local cache. |

<a id="multi-adapter-examples"></a>

## Multiple adapters

Upstream example: [`examples/multi_adapter_examples`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/multi_adapter_examples)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | The stock TinyLlama 1.1B TIES notebook used the public base weights and norobots, adcopy, and SQL adapters. Transformers 5.5.3 failed to load the stock tokenizer on either runtime because the adapter repo lacks a model config.json. With Transformers 4.56.2 and bitsandbytes 0.50.2, both runtimes completed the original 4-bit merge and all three generations on an RTX 4090. All 314 exported tensors were finite with a maximum absolute difference of 7.45e-9. The first-step top token agreed on all three prompts. Sampled continuation lengths differed. The combined candidate with Jittor #18244 repeated the full workflow through the framework version and XPU flag APIs. Its 314-tensor adapter file SHA-256 and all three first-step logit arrays exactly matched the earlier Jittor diagnostic, with zero fallbacks. Slurm job 196356. [Framework candidate replay](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7054712052) The FP16 controls also completed. Jobs 196276, 196277, 196278, and 196296. [Paired 4-bit run](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7054193210) [FP16 controls](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7053803395) |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | An offline check of asset loading from Lora_Merging.ipynb in the pinned Jittor environment on Ascend 910B3 could not load the adapter_config.json for smangrul/tinyllama_lora_norobots from the local cache. |

<a id="oft-dreambooth"></a>

## OFT DreamBooth fine-tuning

Upstream example: [`examples/oft_dreambooth`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/oft_dreambooth)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | The stock OFT DreamBooth route used full SD1.5 and upstream backpack images for two 512×512 FP32 updates on RTX 4090 with OFT block size 32. Both runtimes prepared real CUDA operands and aligned the prepared operands and targets for comparison. Jittor 10ba0dd8 used synchronous execution and TensorBoardX. Forward, loss, all 64 gradients, updates, and all 64 saved adapter tensors met tolerance, with 686 frozen tensors unchanged and zero CUDA fallbacks. The strict namespace audit reported one late private torch._dynamo.utils addition and no replacements. Job 199316. [Paired numerical and runtime evidence](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7085119769) A separate import trace located this addition in Torchvision's ROIAlign import. [Import trace](https://github.com/JittorEcosystem/jittor-torchvision/pull/26#issuecomment-7085374921) The upstream script trained both UNet and text-encoder adapters for two updates using the full SD2.1 Base mirror 4e63672c0310. All ten forward, loss, gradient and parameter-update comparisons between Jittor 10ba0dd8 and native PyTorch met tolerance, as did the 64 saved UNet and 46 text-encoder adapter tensors. All 1,058 frozen tensors stayed unchanged. The notebook code reloaded each runtime's saved adapters in fresh processes, used matched initial latents for 51 PNDM updates at the original 50-step setting, and produced 512×512 RGB images. The two images had PSNR 61.88 dB. Jittor recorded zero CUDA fallbacks in training and inference. Job 199330. [SD2.1 training and inference comparison](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7085947833) |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | In the pinned Jittor environment on Ascend 910B3, official train_dreambooth.py exited with status 1 during offline loading because required files for stabilityai/stable-diffusion-2-1 were absent from the local cache. |

<a id="orthogonal-subspace-learning"></a>

## orthogonal subspace learning example

Upstream example: [`examples/orthogonal_subspace_learning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/orthogonal_subspace_learning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | The default Llama-3.1-8B-Instruct weights require access. The unmodified script's public Qwen2.5-0.5B-Instruct profile completed two epochs each on ScienceQA, NumGLUE and FOMC under native Torch on RTX 4090. It completed 64, 64 and 22 updates and saved 504 finite tensors. Locked Jittor f0e862552 with the same script and inputs failed to put all model parameters on CUDA before the first training step. Jobs 196982 and 196985. With device_map=auto and the placement fix, all parameters resided on CUDA. The first ScienceQA forward failed on a 24 MiB adapter concatenation allocation, with zero CUDA fallback attempts. Job 197008. The candidate retained effective batch 32 with microbatch one and accumulation 32 and completed two epochs for each of the three tasks plus all six evaluations. It completed 64, 64 and 22 updates. Final accuracies were 65.0%, 14.5% and 28.77%. All 504 adapter tensors were finite, with zero CUDA fallbacks. Job 197039. [Complete candidate run](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7060083719) [Measured memory failure](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7059607115) [Native control](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7059340674) [Locked device failure](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7059420758) The candidate repeated all 150 updates and independently reloaded the identical checkpoint under native Torch in the same allocation. All 504 CUDA adapter tensors were exact on RTX 4090, and both runtimes recorded 64.0%, 15.5% and 28.77% accuracy. The ScienceQA losses were 6.6879 and 5.9461 and the NumGLUE losses were 9.1922 and 8.5723. These loss differences remain under investigation. Jittor recorded zero CUDA fallbacks. Job 197097. [Same-checkpoint results](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7060417562) A trace matched all 69 input fingerprints in the three final evaluations. The loss differences are present in the forward logits. Each engine's reported batch loss matched recalculation from its own logits within 0.00158. Job 197131. [Per-batch trace](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7060940294) The base parameters, buffers and embeddings matched for five original evaluation batches. The BF16 difference first appeared in the first attention projections. FP32 eager token loss differed by at most 3.01e-5. Disabling Jittor fusion did not change its BF16 outputs. Disabling reduced-precision BF16 reduction in native Torch made all three projections of one ScienceQA batch match Jittor exactly. [Precision trace](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7061358119)  A three-way run reused one checkpoint and all 69 fingerprint-matched batches. ScienceQA loss changed from 6.6907 in memory to 5.8970 after a fresh Jittor reload. Native Torch reload yielded 5.9282. Across the three tasks, the two reloads differed in aggregate loss by at most 0.0312. The 290 base parameters and 504 initial factors had identical hashes within Jittor before and after reload, and both phases recorded zero CUDA fallbacks. Job 197274 extended the comparison from 197097. [Three-way reload evidence](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7061839790) The full follow-up measured a retained Accelerate BF16 autocast wrapper on the trained model. The independent reloads ran with autocast disabled. Temporarily removing the wrapper reduced the maximum aggregate loss gap between the original Jittor model and its reload to 0.0044 with all 69 input fingerprints matched. The 290 base parameters, 504 initial factors and 504 trained adapter tensors had identical hashes within Jittor before and after reload. The largest aggregate loss difference of the independent reloads was 0.0635. Job 197294. [Matched evaluation precision](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7062122570) |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | An offline run of official osf_continual_learning.py in the pinned Jittor environment on Ascend 910B3 exited with status 1 while loading meta-llama/Llama-3.1-8B-Instruct. The required model config or tokenizer files were absent from the local cache. |

<a id="paca-finetuning"></a>

## PaCA fine-tuning

Upstream example: [`examples/paca_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/paca_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | On pinned Jittor and an RTX 4090, Transformers 4.56.2 rejected the original float warmup_steps value, and newer Transformers required torch.library.triton_op during import. A downstream candidate used warmup_ratio for the same 10% schedule and checked available hook tables. With tiny Llama and a local fixture, it completed two optimizer updates, both delta tensors became nonzero, all four saved tensors were finite, and fallback was zero. The same candidate on locked Jittor used full Qwen2.5-0.5B and official Guanaco for three matched BF16 steps on RTX 4090. All 168 adapter tensors and their selected columns and all 290 initial frozen weights matched. Native frozen weights stayed unchanged, while at least eight changed on locked Jittor. The isolated Parameter.data restore left 14,336 selected values changed on the lock, and integrated Jittor 10ba0dd8 restored them exactly. The separate integrated mm(out_dtype) reproduction had 10,863 values outside tolerance on the BF16 fallback and zero after widening before multiplication. Jittor recorded zero CUDA fallbacks. Jobs 198992, 199005, 199007, 199018 and 199028. [Three-step evidence and reproductions](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7080246303) The integrated runtime with the CUDA mm(out_dtype) candidate repeated the same three steps and both sides kept all 290 frozen tensors unchanged. The last two losses met tolerance. All three logits and gradient comparisons and both nonzero-learning-rate updates exceeded it. No CUDA fallbacks. Job 199036. [Integrated replay](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7080544389) |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Candidate d241a7b9f ran the official PaCA script on one Ascend 910B3. With q_proj in a two-layer tiny Llama and four synthetic samples, it completed one optimizer step and saved the adapter, with backend fallback forbidden and exit status 0. Validation against the integration pin is pending. |

<a id="poly"></a>

## Poly

Upstream example: [`examples/poly`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/poly)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | The notebook selects SuperGLUE's test split. In all twelve verified official Parquet files for the four tasks, every public test label was -1. The stock indexing maps it to one fixed answer per task, leaving zero ground-truth labels for the 400 selected test examples. Each validation split has enough genuine labels for a corrected comparison. The native control keeps the stock flan-t5-xl checkpoint, 4,000 training and 400 evaluation records, and eight epochs, using the labeled split. Job 196664. [Dataset evidence](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7057075944)  Both the stock FP32 and BF16 native RTX 4090 runs prepared the complete 4,000/400 records and encountered CUDA OOM in the first training batch. BF16 activation checkpointing is under verification with the same checkpoint, records, sequence length, batch size, and epochs. Jobs 196664, 196695, and 196713. Activation recomputation lost the router's task_ids in the first backward pass. Native BF16 started the complete training by retaining effective batch eight with microbatch two and accumulation four. Matched Jittor prepared all 4,000/400 records, then mixed CUDA logits with CPU uniform noise in RelaxedBernoulli in its first training batch. The independent RTX 4090 repro included RelaxedOneHotCategorical. The Torch adapter's default placement scope was identified and is being corrected. Jobs 196713, 196760, 196834, 196898, and 196916. [Sampling reproduction](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7058493859) The RTX 4090 native control retained effective batch eight, completed all eight epochs and 4,000 updates, and evaluated the 400 labeled rows each epoch. Final accuracy was 80.0%, all 432 adapter tensors were finite, and local reload generated output. With the RelaxedBernoulli placement fix, Jittor completed all 4,000 updates and eight evaluations. Final accuracy was 80.0%. All 432 adapter tensors were finite. Local reload generated the same [0, 71, 1] token sequence as native Torch, with zero CUDA fallback attempts. [Complete Jittor run](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7060940294) Jobs 196760 and 196924. [Full native run and candidate](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7059340674) [Framework fix](https://github.com/Jittor/jittor/pull/18252) |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | An offline check of asset loading from peft_poly_seq2seq_with_generate.ipynb in the pinned Jittor environment on Ascend 910B3 could not load the tokenizer for google/flan-t5-xl from the local cache. |

<a id="psoft-finetuning"></a>

## PSoft fine-tuning

Upstream example: [`examples/psoft_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/psoft_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Locked Jittor f0e86255 rejects a CPU/CUDA setitem in Module.to while moving PSoft adapters to the base layer's CUDA device (Slurm 195813). Integrated Jittor 10ba0dd82 and native PyTorch both completed 63 updates and 31,265 tokens on all 250 examples of the stock IMDb train[:1%] slice with Qwen2.5-0.5B. The integrated run saved 144 finite tensors with zero backend fallback. Slurm 195815 and 195812. [Validation evidence](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7047311628) Porting only the buffer-view rebinding change from 24464d88d completed the same 63 updates on RTX 4090, saved 144 finite tensors, and recorded zero CUDA fallback attempts. Native and patched Jittor reloaded the same Jittor-trained adapter and matched all eight greedy next-token IDs on held-out IMDb reviews. The maximum absolute error across 1,215,488 logits was 0.00322342. Jobs 196577, 196594, and 196596. [Training and shared reload](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7056532782) |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | The pinned framework exited during Trainer initialization because torch.npu.manual_seed_all was missing. Candidate f22015a061489625fe551161326456745aac3baa corrected CPU-to-NPU migration of a non-persistent buffer view. With TRL 1.2.0, a two-layer tiny Llama, four synthetic samples, and gradient checkpointing disabled, the official PSoft script completed two updates and saved the adapter on one Ascend 910B3 with zero CPU fallback and exit status 0. |

<a id="pvera"></a>

## PVERA example

Upstream example: [`examples/pvera`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/pvera)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Locked Jittor f0e86255 lacks torch.nn.LazyLinear when the stock PVeRA example imports. A candidate based on 10ba0dd82 with LazyLinear and Tensor.mode trained DINOv2-base on all 1,034 Beans training images in 33 batches on an RTX 4090. It saved and reloaded the weights and produced a confidence interval from 16 predictions with zero backend fallback. The native control selected the same class. The paired interval values are recorded in the evidence. Slurm 195882, 195924 and 195881. [Validation evidence](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7048930496) |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Running official confidence_interval_generation.py in the pinned Jittor environment on Ascend 910B3 exited with status 1. The missing torch.nn.LazyLinear raised ImportError. |

<a id="qalora-finetuning"></a>

## QALoRA fine-tuning

Upstream example: [`examples/qalora_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/qalora_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | The public config for the documented TheBloke Llama-2-7B-GPTQ was retrieved and declares 4-bit GPTQ with group size 128. The checked cache lacks its weights and the isolated native environment lacks GPTQModel, AutoGPTQ, and Optimum. Physical CUDA GPTQ loading and training remain pending. [Prerequisite evidence](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7084882601) |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | In the pinned Jittor environment on Ascend 910B3, official qalora_gptq_finetuning.py exited with status 1 during offline loading because required files for TheBloke/Llama-2-7b-GPTQ were absent from the local cache. |

<a id="semantic-segmentation"></a>

## Semantic segmentation

Upstream example: [`examples/semantic_segmentation`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/semantic_segmentation)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | The stock SegFormer q_proj/v_proj target names differ from the model's query/value modules. Using the eight actual query and eight actual value modules preserved the first 150 MIT ADE20K source images and the 135/15 split. Native Torch, the lock backport of factory-grad, nearest-exact, and antialias fixes, and the integrated antialias candidate each completed 50 epochs and 1,700 CUDA updates, preserved 189 frozen tensors, changed 64 finite adapter tensors, and reproduced logits exactly on local reload in the same runtime. The original NumPy metric returned mean IoU 0.00022316, 0.00027417, and 0.00012271, respectively. Both Jittor candidates explicitly ran the NumPy metric on CPU. The exact current lock still requires framework fixes. Reloading the same integrated Jittor-trained adapter on both RTX 4090 runtimes agreed on 272,316 of 273,280 pixels. The largest absolute logit difference was 0.218732, with zero Jittor CUDA fallback attempts. Jobs 196474, 196567, 196568, 196578, and 196579. [Full training and reload](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7056436010) With the resize placement correction, the same trained candidate adapter evaluated all 15 validation images. The unwrapped NumPy metric under active CUDA added zero CUDA memory and matched all 303 values from an explicit CPU-scoped replay, with zero fallback attempts. Job 196603. [Stock metric replay](https://github.com/Jittor/jittor/pull/18247#issuecomment-7056661629) |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | An offline check of asset loading from semantic_segmentation_peft_lora.ipynb in the pinned Jittor environment on Ascend 910B3 could not load the dataset for scene_parse_150 from the local cache. |

<a id="shira-finetuning"></a>

## ShiRA fine-tuning

Upstream example: [`examples/shira_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/shira_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Locked Jittor f0e86255 on RTX 4090 lacks the base Linear _forward_hooks table on the first ShiRA training forward. The framework PR #18224 candidate and native PyTorch both used stock OPT-125M and all 51,744 train and 16 validation Alpaca-cleaned examples. Each completed 3,234 updates, evaluation, saving and adapter reload. Each saved 48 finite tensors, and the candidate recorded zero backend fallback. Slurm 195873, 195894 and 195872. [Validation evidence](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7048607011) |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | The official script hit a missing torch.npu.manual_seed_all while setting the seed on the pinned framework. Local candidate 3aab00449f221dfe5924fa739a11e98fab68c23d ran on one Ascend 910B3 with a two-layer tiny Llama and four synthetic samples, completing two optimizer steps, evaluation, and adapter save and reload with both the default and example-defined random masks. Both runs had zero CPU fallback. |

<a id="stable-diffusion"></a>

## Stable Diffusion

Upstream example: [`examples/stable_diffusion`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/stable_diffusion)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked |  The stock LoHa script used full SD1.5, six upstream backpack images and resolution 512 on RTX 4090. Native PyTorch completed three TensorBoard-profile updates, and Jittor 10ba0dd8 stopped at SummaryWriter. Offline WandB reached the real VAE encode on Jittor and reproduced the storage assertion. With the frozen VAE under no-grad and Jittor synchronous scheduling, both runtimes completed three FP32 updates on the same archived operands. Forward, loss, gradients and updates met tolerance. All 686 frozen tensors were unchanged, with zero CUDA fallbacks. Jobs 199261, 199269 and 199274. [Matched LoHa replay](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7084203647) Under the same controls, the LoKr three-step forward, loss, gradients and updates met tolerance, and the 834 finite saved adapter tensors matched in names and shapes. With optional TensorBoardX 2.6.4, the stock LoHa TensorBoard option completed one update and emitted actual loss and learning-rate events. Both Jittor runs recorded zero CUDA fallbacks. Jobs 199302 and 199306. [LoKr and TensorBoard replay](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7084654032) |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | In the pinned Jittor environment on Ascend 910B3, official inc_flux_lora_hpu.py exited with status 1 while importing neural_compressor. |

<a id="supertuning-finetuning"></a>

## SuperTuning fine-tuning

Upstream example: [`examples/supertuning_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/supertuning_finetuning)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | The stock SuperTuning script stopped on the locked framework and integrated commit 10ba0dd8 while accessing Linear hook tables during its first training forward. With the framework hook-table fix, the unchanged script completed one epoch and four updates with the same tiny Llama and local fixture on one RTX 4090. All four adapter tensors and six optimizer tensors were finite, with zero backend fallbacks. Slurm jobs 195075 and 195090. The combined module-hook and versioned state-dict snapshot 71c31c46 passed 51 regressions in job 195143 and reproduced all four optimizer updates and a byte-identical adapter. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | With module hook tables exposed in local candidate 53e6172fe9b9b3db2583fcefd499caea3610920f, the official Super-Tuning script completed one epoch on one Ascend 910B3 with a two-layer tiny Llama, q_proj and four synthetic training records. It saved the adapter and RNG checkpoint with fallback forbidden and exit status 0. Validation against the integration pin is pending. |

<a id="xlora"></a>

## X-LoRA

Upstream example: [`examples/xlora`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/xlora)

| Device | Result | Scope and limitations |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | The original example relies on Mistral.rs. The pinned entry leaves the base model, X-LoRA model, and ordering file as placeholders. The isolated native run exited on line 1 because mistralrs was unavailable. Inference with concrete Mistral.rs inputs remains pending. [Prerequisite evidence](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7084882601) |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Blocked | Running official xlora_inference_mistralrs.py in the pinned Jittor environment on Ascend 910B3 exited with status 1. The missing mistralrs raised ModuleNotFoundError. |
