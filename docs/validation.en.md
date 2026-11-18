# Validation

[中文](validation.md) · [English](validation.en.md)

Rendered from the same scope and evidence as the support table; every task has a fixed section.

[支持范围](support.md) · [测试说明](testing.md)

<a id="unit-tests"></a>

## Unit tests

Recorded host: 10 passed, 0 skipped (`python tools/run_host_tests.py`). Pins, the task/scope model, the upstream snapshot and packaging only; no device acceptance.

| Device | Result |
| --- | --- |
| CPU | Unverified |
| NVIDIA / CUDA | Unverified |
| AMD / ROCm | Unverified |
| Ascend | Partially verified |

**Official suites / Ascend**

- `smoke`: 22 collected, 21 passed, 0 failed, 1 skipped; hardware Ascend 910B3; commit `c77c81b9bfd0`
  runtime: `2.0.2 wheel + Wishart + Sampler/Dataset generics + nn.utils.fusion; torch API reported as 2.11.0; peft installed from the pinned commit` (the pinned 2.0.2 build plus the listed compatibility fixes)

<a id="kappatune"></a>

## KappaTune example

Upstream example: [`examples/KappaTune`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/KappaTune)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: importing peft 0.21.3 goes through transformers -> torchao, where torchao/kernel/bsr_triton_ops.py runs from torch.sparse._triton_ops_meta import get_meta, minimize, update; jittor-compat does not provide that module (ModuleNotFoundError), reproduced with both transformers 4.56.2 and 5.9.0. Tracked in Jittor/jittor#18193. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="adamss-finetuning"></a>

## AdaMSS fine-tuning

Upstream example: [`examples/adamss_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/adamss_finetuning)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: importing peft 0.21.3 goes through transformers -> torchao, where torchao/kernel/bsr_triton_ops.py runs from torch.sparse._triton_ops_meta import get_meta, minimize, update; jittor-compat does not provide that module (ModuleNotFoundError), reproduced with both transformers 4.56.2 and 5.9.0. Tracked in Jittor/jittor#18193. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="alora-finetuning"></a>

## ALoRA fine-tuning

Upstream example: [`examples/alora_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/alora_finetuning)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: importing peft 0.21.3 goes through transformers -> torchao, where torchao/kernel/bsr_triton_ops.py runs from torch.sparse._triton_ops_meta import get_meta, minimize, update; jittor-compat does not provide that module (ModuleNotFoundError), reproduced with both transformers 4.56.2 and 5.9.0. Tracked in Jittor/jittor#18193. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="arrow-multitask"></a>

## Arrow multitask

Upstream example: [`examples/arrow_multitask`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/arrow_multitask)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: importing peft 0.21.3 goes through transformers -> torchao, where torchao/kernel/bsr_triton_ops.py runs from torch.sparse._triton_ops_meta import get_meta, minimize, update; jittor-compat does not provide that module (ModuleNotFoundError), reproduced with both transformers 4.56.2 and 5.9.0. Tracked in Jittor/jittor#18193. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="astra-finetuning"></a>

## ASTRA fine-tuning

Upstream example: [`examples/astra_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/astra_finetuning)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: importing peft 0.21.3 goes through transformers -> torchao, where torchao/kernel/bsr_triton_ops.py runs from torch.sparse._triton_ops_meta import get_meta, minimize, update; jittor-compat does not provide that module (ModuleNotFoundError), reproduced with both transformers 4.56.2 and 5.9.0. Tracked in Jittor/jittor#18193. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="bdlora-finetuning"></a>

## bdlora fine-tuning

Upstream example: [`examples/bdlora_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/bdlora_finetuning)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: importing peft 0.21.3 goes through transformers -> torchao, where torchao/kernel/bsr_triton_ops.py runs from torch.sparse._triton_ops_meta import get_meta, minimize, update; jittor-compat does not provide that module (ModuleNotFoundError), reproduced with both transformers 4.56.2 and 5.9.0. Tracked in Jittor/jittor#18193. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="beft-finetuning"></a>

## BeFT fine-tuning

Upstream example: [`examples/beft_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/beft_finetuning)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: importing peft 0.21.3 goes through transformers -> torchao, where torchao/kernel/bsr_triton_ops.py runs from torch.sparse._triton_ops_meta import get_meta, minimize, update; jittor-compat does not provide that module (ModuleNotFoundError), reproduced with both transformers 4.56.2 and 5.9.0. Tracked in Jittor/jittor#18193. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="boft-controlnet"></a>

## BOFT ControlNet example

Upstream example: [`examples/boft_controlnet`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/boft_controlnet)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: importing peft 0.21.3 goes through transformers -> torchao, where torchao/kernel/bsr_triton_ops.py runs from torch.sparse._triton_ops_meta import get_meta, minimize, update; jittor-compat does not provide that module (ModuleNotFoundError), reproduced with both transformers 4.56.2 and 5.9.0. Tracked in Jittor/jittor#18193. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="boft-dreambooth"></a>

## BOFT DreamBooth fine-tuning

Upstream example: [`examples/boft_dreambooth`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/boft_dreambooth)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: importing peft 0.21.3 goes through transformers -> torchao, where torchao/kernel/bsr_triton_ops.py runs from torch.sparse._triton_ops_meta import get_meta, minimize, update; jittor-compat does not provide that module (ModuleNotFoundError), reproduced with both transformers 4.56.2 and 5.9.0. Tracked in Jittor/jittor#18193. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="cartridge-self-study"></a>

## Cartridge self-study

Upstream example: [`examples/cartridge_self_study`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/cartridge_self_study)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: importing peft 0.21.3 goes through transformers -> torchao, where torchao/kernel/bsr_triton_ops.py runs from torch.sparse._triton_ops_meta import get_meta, minimize, update; jittor-compat does not provide that module (ModuleNotFoundError), reproduced with both transformers 4.56.2 and 5.9.0. Tracked in Jittor/jittor#18193. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="causal-language-modeling"></a>

## Causal language modeling

Upstream example: [`examples/causal_language_modeling`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/causal_language_modeling)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: importing peft 0.21.3 goes through transformers -> torchao, where torchao/kernel/bsr_triton_ops.py runs from torch.sparse._triton_ops_meta import get_meta, minimize, update; jittor-compat does not provide that module (ModuleNotFoundError), reproduced with both transformers 4.56.2 and 5.9.0. Tracked in Jittor/jittor#18193. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="conditional-generation"></a>

## Conditional generation

Upstream example: [`examples/conditional_generation`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/conditional_generation)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: importing peft 0.21.3 goes through transformers -> torchao, where torchao/kernel/bsr_triton_ops.py runs from torch.sparse._triton_ops_meta import get_meta, minimize, update; jittor-compat does not provide that module (ModuleNotFoundError), reproduced with both transformers 4.56.2 and 5.9.0. Tracked in Jittor/jittor#18193. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="corda-finetuning"></a>

## CorDA fine-tuning

Upstream example: [`examples/corda_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/corda_finetuning)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: importing peft 0.21.3 goes through transformers -> torchao, where torchao/kernel/bsr_triton_ops.py runs from torch.sparse._triton_ops_meta import get_meta, minimize, update; jittor-compat does not provide that module (ModuleNotFoundError), reproduced with both transformers 4.56.2 and 5.9.0. Tracked in Jittor/jittor#18193. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="cpt-finetuning"></a>

## CPT fine-tuning

Upstream example: [`examples/cpt_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/cpt_finetuning)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: importing peft 0.21.3 goes through transformers -> torchao, where torchao/kernel/bsr_triton_ops.py runs from torch.sparse._triton_ops_meta import get_meta, minimize, update; jittor-compat does not provide that module (ModuleNotFoundError), reproduced with both transformers 4.56.2 and 5.9.0. Tracked in Jittor/jittor#18193. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="deft-dreambooth"></a>

## DEFT DreamBooth fine-tuning

Upstream example: [`examples/deft_dreambooth`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/deft_dreambooth)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: importing peft 0.21.3 goes through transformers -> torchao, where torchao/kernel/bsr_triton_ops.py runs from torch.sparse._triton_ops_meta import get_meta, minimize, update; jittor-compat does not provide that module (ModuleNotFoundError), reproduced with both transformers 4.56.2 and 5.9.0. Tracked in Jittor/jittor#18193. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="deft-finetuning"></a>

## DEFT fine-tuning

Upstream example: [`examples/deft_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/deft_finetuning)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: importing peft 0.21.3 goes through transformers -> torchao, where torchao/kernel/bsr_triton_ops.py runs from torch.sparse._triton_ops_meta import get_meta, minimize, update; jittor-compat does not provide that module (ModuleNotFoundError), reproduced with both transformers 4.56.2 and 5.9.0. Tracked in Jittor/jittor#18193. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="delora-finetuning"></a>

## DeLoRA fine-tuning

Upstream example: [`examples/delora_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/delora_finetuning)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: importing peft 0.21.3 goes through transformers -> torchao, where torchao/kernel/bsr_triton_ops.py runs from torch.sparse._triton_ops_meta import get_meta, minimize, update; jittor-compat does not provide that module (ModuleNotFoundError), reproduced with both transformers 4.56.2 and 5.9.0. Tracked in Jittor/jittor#18193. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="dna-language-models"></a>

## DNA language models

Upstream example: [`examples/dna_language_models`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/dna_language_models)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: importing peft 0.21.3 goes through transformers -> torchao, where torchao/kernel/bsr_triton_ops.py runs from torch.sparse._triton_ops_meta import get_meta, minimize, update; jittor-compat does not provide that module (ModuleNotFoundError), reproduced with both transformers 4.56.2 and 5.9.0. Tracked in Jittor/jittor#18193. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="dora-finetuning"></a>

## DoRA fine-tuning

Upstream example: [`examples/dora_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/dora_finetuning)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: importing peft 0.21.3 goes through transformers -> torchao, where torchao/kernel/bsr_triton_ops.py runs from torch.sparse._triton_ops_meta import get_meta, minimize, update; jittor-compat does not provide that module (ModuleNotFoundError), reproduced with both transformers 4.56.2 and 5.9.0. Tracked in Jittor/jittor#18193. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="ephemeral-gpu-offloading"></a>

## Ephemeral GPU offloading example

Upstream example: [`examples/ephemeral_gpu_offloading`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/ephemeral_gpu_offloading)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: importing peft 0.21.3 goes through transformers -> torchao, where torchao/kernel/bsr_triton_ops.py runs from torch.sparse._triton_ops_meta import get_meta, minimize, update; jittor-compat does not provide that module (ModuleNotFoundError), reproduced with both transformers 4.56.2 and 5.9.0. Tracked in Jittor/jittor#18193. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="eva-finetuning"></a>

## EVA fine-tuning

Upstream example: [`examples/eva_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/eva_finetuning)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: importing peft 0.21.3 goes through transformers -> torchao, where torchao/kernel/bsr_triton_ops.py runs from torch.sparse._triton_ops_meta import get_meta, minimize, update; jittor-compat does not provide that module (ModuleNotFoundError), reproduced with both transformers 4.56.2 and 5.9.0. Tracked in Jittor/jittor#18193. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="evaluation"></a>

## Evaluation

Upstream example: [`examples/evaluation`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/evaluation)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: importing peft 0.21.3 goes through transformers -> torchao, where torchao/kernel/bsr_triton_ops.py runs from torch.sparse._triton_ops_meta import get_meta, minimize, update; jittor-compat does not provide that module (ModuleNotFoundError), reproduced with both transformers 4.56.2 and 5.9.0. Tracked in Jittor/jittor#18193. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="feature-extraction"></a>

## Feature extraction

Upstream example: [`examples/feature_extraction`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/feature_extraction)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: importing peft 0.21.3 goes through transformers -> torchao, where torchao/kernel/bsr_triton_ops.py runs from torch.sparse._triton_ops_meta import get_meta, minimize, update; jittor-compat does not provide that module (ModuleNotFoundError), reproduced with both transformers 4.56.2 and 5.9.0. Tracked in Jittor/jittor#18193. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="fp4-finetuning"></a>

## fp4 fine-tuning

Upstream example: [`examples/fp4_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/fp4_finetuning)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: importing peft 0.21.3 goes through transformers -> torchao, where torchao/kernel/bsr_triton_ops.py runs from torch.sparse._triton_ops_meta import get_meta, minimize, update; jittor-compat does not provide that module (ModuleNotFoundError), reproduced with both transformers 4.56.2 and 5.9.0. Tracked in Jittor/jittor#18193. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="frod-finetuning"></a>

## FROD fine-tuning

Upstream example: [`examples/frod_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/frod_finetuning)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: importing peft 0.21.3 goes through transformers -> torchao, where torchao/kernel/bsr_triton_ops.py runs from torch.sparse._triton_ops_meta import get_meta, minimize, update; jittor-compat does not provide that module (ModuleNotFoundError), reproduced with both transformers 4.56.2 and 5.9.0. Tracked in Jittor/jittor#18193. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="glora-finetuning"></a>

## GLoRA fine-tuning

Upstream example: [`examples/glora_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/glora_finetuning)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: importing peft 0.21.3 goes through transformers -> torchao, where torchao/kernel/bsr_triton_ops.py runs from torch.sparse._triton_ops_meta import get_meta, minimize, update; jittor-compat does not provide that module (ModuleNotFoundError), reproduced with both transformers 4.56.2 and 5.9.0. Tracked in Jittor/jittor#18193. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="gralora-finetuning"></a>

## GraLoRA fine-tuning

Upstream example: [`examples/gralora_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/gralora_finetuning)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: importing peft 0.21.3 goes through transformers -> torchao, where torchao/kernel/bsr_triton_ops.py runs from torch.sparse._triton_ops_meta import get_meta, minimize, update; jittor-compat does not provide that module (ModuleNotFoundError), reproduced with both transformers 4.56.2 and 5.9.0. Tracked in Jittor/jittor#18193. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="hira-finetuning"></a>

## HiRA fine-tuning

Upstream example: [`examples/hira_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/hira_finetuning)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: importing peft 0.21.3 goes through transformers -> torchao, where torchao/kernel/bsr_triton_ops.py runs from torch.sparse._triton_ops_meta import get_meta, minimize, update; jittor-compat does not provide that module (ModuleNotFoundError), reproduced with both transformers 4.56.2 and 5.9.0. Tracked in Jittor/jittor#18193. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="hra-dreambooth"></a>

## HRA DreamBooth fine-tuning

Upstream example: [`examples/hra_dreambooth`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/hra_dreambooth)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: importing peft 0.21.3 goes through transformers -> torchao, where torchao/kernel/bsr_triton_ops.py runs from torch.sparse._triton_ops_meta import get_meta, minimize, update; jittor-compat does not provide that module (ModuleNotFoundError), reproduced with both transformers 4.56.2 and 5.9.0. Tracked in Jittor/jittor#18193. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="image-classification"></a>

## Image classification

Upstream example: [`examples/image_classification`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/image_classification)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: importing peft 0.21.3 goes through transformers -> torchao, where torchao/kernel/bsr_triton_ops.py runs from torch.sparse._triton_ops_meta import get_meta, minimize, update; jittor-compat does not provide that module (ModuleNotFoundError), reproduced with both transformers 4.56.2 and 5.9.0. Tracked in Jittor/jittor#18193. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="int8-training"></a>

## int8 training

Upstream example: [`examples/int8_training`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/int8_training)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: importing peft 0.21.3 goes through transformers -> torchao, where torchao/kernel/bsr_triton_ops.py runs from torch.sparse._triton_ops_meta import get_meta, minimize, update; jittor-compat does not provide that module (ModuleNotFoundError), reproduced with both transformers 4.56.2 and 5.9.0. Tracked in Jittor/jittor#18193. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="kasa-finetuning"></a>

## KaSA fine-tuning

Upstream example: [`examples/kasa_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/kasa_finetuning)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: importing peft 0.21.3 goes through transformers -> torchao, where torchao/kernel/bsr_triton_ops.py runs from torch.sparse._triton_ops_meta import get_meta, minimize, update; jittor-compat does not provide that module (ModuleNotFoundError), reproduced with both transformers 4.56.2 and 5.9.0. Tracked in Jittor/jittor#18193. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="lily-finetuning"></a>

## Lily fine-tuning

Upstream example: [`examples/lily_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/lily_finetuning)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: importing peft 0.21.3 goes through transformers -> torchao, where torchao/kernel/bsr_triton_ops.py runs from torch.sparse._triton_ops_meta import get_meta, minimize, update; jittor-compat does not provide that module (ModuleNotFoundError), reproduced with both transformers 4.56.2 and 5.9.0. Tracked in Jittor/jittor#18193. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="loftq-finetuning"></a>

## LoftQ fine-tuning

Upstream example: [`examples/loftq_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/loftq_finetuning)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: importing peft 0.21.3 goes through transformers -> torchao, where torchao/kernel/bsr_triton_ops.py runs from torch.sparse._triton_ops_meta import get_meta, minimize, update; jittor-compat does not provide that module (ModuleNotFoundError), reproduced with both transformers 4.56.2 and 5.9.0. Tracked in Jittor/jittor#18193. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="lora-dreambooth"></a>

## LoRA DreamBooth fine-tuning

Upstream example: [`examples/lora_dreambooth`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/lora_dreambooth)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: importing peft 0.21.3 goes through transformers -> torchao, where torchao/kernel/bsr_triton_ops.py runs from torch.sparse._triton_ops_meta import get_meta, minimize, update; jittor-compat does not provide that module (ModuleNotFoundError), reproduced with both transformers 4.56.2 and 5.9.0. Tracked in Jittor/jittor#18193. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="lora-finetuning-transformer-engine"></a>

## LoRA finetuning transformer engine example

Upstream example: [`examples/lora_finetuning_transformer_engine`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/lora_finetuning_transformer_engine)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: importing peft 0.21.3 goes through transformers -> torchao, where torchao/kernel/bsr_triton_ops.py runs from torch.sparse._triton_ops_meta import get_meta, minimize, update; jittor-compat does not provide that module (ModuleNotFoundError), reproduced with both transformers 4.56.2 and 5.9.0. Tracked in Jittor/jittor#18193. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="lora-ga-finetuning"></a>

## LoRA GA fine-tuning

Upstream example: [`examples/lora_ga_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/lora_ga_finetuning)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: importing peft 0.21.3 goes through transformers -> torchao, where torchao/kernel/bsr_triton_ops.py runs from torch.sparse._triton_ops_meta import get_meta, minimize, update; jittor-compat does not provide that module (ModuleNotFoundError), reproduced with both transformers 4.56.2 and 5.9.0. Tracked in Jittor/jittor#18193. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="lorafa-finetune"></a>

## LoRA-FA fine-tuning

Upstream example: [`examples/lorafa_finetune`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/lorafa_finetune)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: importing peft 0.21.3 goes through transformers -> torchao, where torchao/kernel/bsr_triton_ops.py runs from torch.sparse._triton_ops_meta import get_meta, minimize, update; jittor-compat does not provide that module (ModuleNotFoundError), reproduced with both transformers 4.56.2 and 5.9.0. Tracked in Jittor/jittor#18193. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="mica-finetuning"></a>

## MICA fine-tuning

Upstream example: [`examples/mica_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/mica_finetuning)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: importing peft 0.21.3 goes through transformers -> torchao, where torchao/kernel/bsr_triton_ops.py runs from torch.sparse._triton_ops_meta import get_meta, minimize, update; jittor-compat does not provide that module (ModuleNotFoundError), reproduced with both transformers 4.56.2 and 5.9.0. Tracked in Jittor/jittor#18193. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="miss-finetuning"></a>

## MISS fine-tuning

Upstream example: [`examples/miss_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/miss_finetuning)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: importing peft 0.21.3 goes through transformers -> torchao, where torchao/kernel/bsr_triton_ops.py runs from torch.sparse._triton_ops_meta import get_meta, minimize, update; jittor-compat does not provide that module (ModuleNotFoundError), reproduced with both transformers 4.56.2 and 5.9.0. Tracked in Jittor/jittor#18193. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="monteclora-finetuning"></a>

## MonteCLoRA fine-tuning

Upstream example: [`examples/monteclora_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/monteclora_finetuning)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: importing peft 0.21.3 goes through transformers -> torchao, where torchao/kernel/bsr_triton_ops.py runs from torch.sparse._triton_ops_meta import get_meta, minimize, update; jittor-compat does not provide that module (ModuleNotFoundError), reproduced with both transformers 4.56.2 and 5.9.0. Tracked in Jittor/jittor#18193. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="multi-adapter-examples"></a>

## Multiple adapters

Upstream example: [`examples/multi_adapter_examples`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/multi_adapter_examples)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: importing peft 0.21.3 goes through transformers -> torchao, where torchao/kernel/bsr_triton_ops.py runs from torch.sparse._triton_ops_meta import get_meta, minimize, update; jittor-compat does not provide that module (ModuleNotFoundError), reproduced with both transformers 4.56.2 and 5.9.0. Tracked in Jittor/jittor#18193. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="multilayer-perceptron"></a>

## Multilayer perceptron

Upstream example: [`examples/multilayer_perceptron`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/multilayer_perceptron)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: importing peft 0.21.3 goes through transformers -> torchao, where torchao/kernel/bsr_triton_ops.py runs from torch.sparse._triton_ops_meta import get_meta, minimize, update; jittor-compat does not provide that module (ModuleNotFoundError), reproduced with both transformers 4.56.2 and 5.9.0. Tracked in Jittor/jittor#18193. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="oft-dreambooth"></a>

## OFT DreamBooth fine-tuning

Upstream example: [`examples/oft_dreambooth`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/oft_dreambooth)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: importing peft 0.21.3 goes through transformers -> torchao, where torchao/kernel/bsr_triton_ops.py runs from torch.sparse._triton_ops_meta import get_meta, minimize, update; jittor-compat does not provide that module (ModuleNotFoundError), reproduced with both transformers 4.56.2 and 5.9.0. Tracked in Jittor/jittor#18193. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="olora-finetuning"></a>

## OLoRA fine-tuning

Upstream example: [`examples/olora_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/olora_finetuning)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: importing peft 0.21.3 goes through transformers -> torchao, where torchao/kernel/bsr_triton_ops.py runs from torch.sparse._triton_ops_meta import get_meta, minimize, update; jittor-compat does not provide that module (ModuleNotFoundError), reproduced with both transformers 4.56.2 and 5.9.0. Tracked in Jittor/jittor#18193. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="orthogonal-subspace-learning"></a>

## orthogonal subspace learning example

Upstream example: [`examples/orthogonal_subspace_learning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/orthogonal_subspace_learning)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: importing peft 0.21.3 goes through transformers -> torchao, where torchao/kernel/bsr_triton_ops.py runs from torch.sparse._triton_ops_meta import get_meta, minimize, update; jittor-compat does not provide that module (ModuleNotFoundError), reproduced with both transformers 4.56.2 and 5.9.0. Tracked in Jittor/jittor#18193. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="paca-finetuning"></a>

## PaCA fine-tuning

Upstream example: [`examples/paca_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/paca_finetuning)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: importing peft 0.21.3 goes through transformers -> torchao, where torchao/kernel/bsr_triton_ops.py runs from torch.sparse._triton_ops_meta import get_meta, minimize, update; jittor-compat does not provide that module (ModuleNotFoundError), reproduced with both transformers 4.56.2 and 5.9.0. Tracked in Jittor/jittor#18193. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="peanut-finetuning"></a>

## PEANUT fine-tuning

Upstream example: [`examples/peanut_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/peanut_finetuning)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: importing peft 0.21.3 goes through transformers -> torchao, where torchao/kernel/bsr_triton_ops.py runs from torch.sparse._triton_ops_meta import get_meta, minimize, update; jittor-compat does not provide that module (ModuleNotFoundError), reproduced with both transformers 4.56.2 and 5.9.0. Tracked in Jittor/jittor#18193. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="pissa-finetuning"></a>

## PiSSA fine-tuning

Upstream example: [`examples/pissa_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/pissa_finetuning)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: importing peft 0.21.3 goes through transformers -> torchao, where torchao/kernel/bsr_triton_ops.py runs from torch.sparse._triton_ops_meta import get_meta, minimize, update; jittor-compat does not provide that module (ModuleNotFoundError), reproduced with both transformers 4.56.2 and 5.9.0. Tracked in Jittor/jittor#18193. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="poly"></a>

## Poly

Upstream example: [`examples/poly`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/poly)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: importing peft 0.21.3 goes through transformers -> torchao, where torchao/kernel/bsr_triton_ops.py runs from torch.sparse._triton_ops_meta import get_meta, minimize, update; jittor-compat does not provide that module (ModuleNotFoundError), reproduced with both transformers 4.56.2 and 5.9.0. Tracked in Jittor/jittor#18193. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="psoft-finetuning"></a>

## PSoft fine-tuning

Upstream example: [`examples/psoft_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/psoft_finetuning)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: importing peft 0.21.3 goes through transformers -> torchao, where torchao/kernel/bsr_triton_ops.py runs from torch.sparse._triton_ops_meta import get_meta, minimize, update; jittor-compat does not provide that module (ModuleNotFoundError), reproduced with both transformers 4.56.2 and 5.9.0. Tracked in Jittor/jittor#18193. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="pvera"></a>

## PVERA example

Upstream example: [`examples/pvera`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/pvera)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: importing peft 0.21.3 goes through transformers -> torchao, where torchao/kernel/bsr_triton_ops.py runs from torch.sparse._triton_ops_meta import get_meta, minimize, update; jittor-compat does not provide that module (ModuleNotFoundError), reproduced with both transformers 4.56.2 and 5.9.0. Tracked in Jittor/jittor#18193. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="qalora-finetuning"></a>

## QALoRA fine-tuning

Upstream example: [`examples/qalora_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/qalora_finetuning)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: importing peft 0.21.3 goes through transformers -> torchao, where torchao/kernel/bsr_triton_ops.py runs from torch.sparse._triton_ops_meta import get_meta, minimize, update; jittor-compat does not provide that module (ModuleNotFoundError), reproduced with both transformers 4.56.2 and 5.9.0. Tracked in Jittor/jittor#18193. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="randlora-finetuning"></a>

## RandLoRA fine-tuning

Upstream example: [`examples/randlora_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/randlora_finetuning)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: importing peft 0.21.3 goes through transformers -> torchao, where torchao/kernel/bsr_triton_ops.py runs from torch.sparse._triton_ops_meta import get_meta, minimize, update; jittor-compat does not provide that module (ModuleNotFoundError), reproduced with both transformers 4.56.2 and 5.9.0. Tracked in Jittor/jittor#18193. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="road-finetuning"></a>

## RoAd fine-tuning

Upstream example: [`examples/road_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/road_finetuning)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: importing peft 0.21.3 goes through transformers -> torchao, where torchao/kernel/bsr_triton_ops.py runs from torch.sparse._triton_ops_meta import get_meta, minimize, update; jittor-compat does not provide that module (ModuleNotFoundError), reproduced with both transformers 4.56.2 and 5.9.0. Tracked in Jittor/jittor#18193. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="semantic-segmentation"></a>

## Semantic segmentation

Upstream example: [`examples/semantic_segmentation`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/semantic_segmentation)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: importing peft 0.21.3 goes through transformers -> torchao, where torchao/kernel/bsr_triton_ops.py runs from torch.sparse._triton_ops_meta import get_meta, minimize, update; jittor-compat does not provide that module (ModuleNotFoundError), reproduced with both transformers 4.56.2 and 5.9.0. Tracked in Jittor/jittor#18193. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="sequence-classification"></a>

## Sequence classification

Upstream example: [`examples/sequence_classification`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/sequence_classification)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: importing peft 0.21.3 goes through transformers -> torchao, where torchao/kernel/bsr_triton_ops.py runs from torch.sparse._triton_ops_meta import get_meta, minimize, update; jittor-compat does not provide that module (ModuleNotFoundError), reproduced with both transformers 4.56.2 and 5.9.0. Tracked in Jittor/jittor#18193. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="sft"></a>

## SFT

Upstream example: [`examples/sft`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/sft)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: importing peft 0.21.3 goes through transformers -> torchao, where torchao/kernel/bsr_triton_ops.py runs from torch.sparse._triton_ops_meta import get_meta, minimize, update; jittor-compat does not provide that module (ModuleNotFoundError), reproduced with both transformers 4.56.2 and 5.9.0. Tracked in Jittor/jittor#18193. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="shadow-finetuning"></a>

## Shadow fine-tuning

Upstream example: [`examples/shadow_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/shadow_finetuning)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: importing peft 0.21.3 goes through transformers -> torchao, where torchao/kernel/bsr_triton_ops.py runs from torch.sparse._triton_ops_meta import get_meta, minimize, update; jittor-compat does not provide that module (ModuleNotFoundError), reproduced with both transformers 4.56.2 and 5.9.0. Tracked in Jittor/jittor#18193. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="shira-finetuning"></a>

## ShiRA fine-tuning

Upstream example: [`examples/shira_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/shira_finetuning)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: importing peft 0.21.3 goes through transformers -> torchao, where torchao/kernel/bsr_triton_ops.py runs from torch.sparse._triton_ops_meta import get_meta, minimize, update; jittor-compat does not provide that module (ModuleNotFoundError), reproduced with both transformers 4.56.2 and 5.9.0. Tracked in Jittor/jittor#18193. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="stable-diffusion"></a>

## Stable Diffusion

Upstream example: [`examples/stable_diffusion`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/stable_diffusion)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: importing peft 0.21.3 goes through transformers -> torchao, where torchao/kernel/bsr_triton_ops.py runs from torch.sparse._triton_ops_meta import get_meta, minimize, update; jittor-compat does not provide that module (ModuleNotFoundError), reproduced with both transformers 4.56.2 and 5.9.0. Tracked in Jittor/jittor#18193. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="supertuning-finetuning"></a>

## SuperTuning fine-tuning

Upstream example: [`examples/supertuning_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/supertuning_finetuning)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: importing peft 0.21.3 goes through transformers -> torchao, where torchao/kernel/bsr_triton_ops.py runs from torch.sparse._triton_ops_meta import get_meta, minimize, update; jittor-compat does not provide that module (ModuleNotFoundError), reproduced with both transformers 4.56.2 and 5.9.0. Tracked in Jittor/jittor#18193. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="token-classification"></a>

## Token classification

Upstream example: [`examples/token_classification`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/token_classification)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: importing peft 0.21.3 goes through transformers -> torchao, where torchao/kernel/bsr_triton_ops.py runs from torch.sparse._triton_ops_meta import get_meta, minimize, update; jittor-compat does not provide that module (ModuleNotFoundError), reproduced with both transformers 4.56.2 and 5.9.0. Tracked in Jittor/jittor#18193. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="unilora-finetuning"></a>

## UniLoRA fine-tuning

Upstream example: [`examples/unilora_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/unilora_finetuning)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: importing peft 0.21.3 goes through transformers -> torchao, where torchao/kernel/bsr_triton_ops.py runs from torch.sparse._triton_ops_meta import get_meta, minimize, update; jittor-compat does not provide that module (ModuleNotFoundError), reproduced with both transformers 4.56.2 and 5.9.0. Tracked in Jittor/jittor#18193. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="waveft-finetuning"></a>

## WaveFT fine-tuning

Upstream example: [`examples/waveft_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/waveft_finetuning)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: importing peft 0.21.3 goes through transformers -> torchao, where torchao/kernel/bsr_triton_ops.py runs from torch.sparse._triton_ops_meta import get_meta, minimize, update; jittor-compat does not provide that module (ModuleNotFoundError), reproduced with both transformers 4.56.2 and 5.9.0. Tracked in Jittor/jittor#18193. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |

<a id="xlora"></a>

## X-LoRA

Upstream example: [`examples/xlora`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/xlora)

| Device | Result | Uncovered |
| --- | --- | --- |
| CPU | Unverified | All configurations unverified |
| NVIDIA / CUDA | Blocked | Measured on an RTX 4090: importing peft 0.21.3 goes through transformers -> torchao, where torchao/kernel/bsr_triton_ops.py runs from torch.sparse._triton_ops_meta import get_meta, minimize, update; jittor-compat does not provide that module (ModuleNotFoundError), reproduced with both transformers 4.56.2 and 5.9.0. Tracked in Jittor/jittor#18193. |
| AMD / ROCm | Not applicable | ROCm is out of scope for this repository |
| Ascend | Unverified | All configurations unverified |
