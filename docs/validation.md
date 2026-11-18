# 验证记录

[中文](validation.md) · [English](validation.en.md)

与支持表由同一份范围和证据生成，每项任务有固定章节。

[支持范围](support.md) · [测试说明](testing.md)

<a id="unit-tests"></a>

## 单测

已记录 host：10 项通过、0 项跳过（`python tools/run_host_tests.py`）。仅 pin、任务/范围模型、上游快照与打包契约，不是设备验收。

| 设备 | 结果 |
| --- | --- |
| CPU | 未验证 |
| NVIDIA / CUDA | 未验证 |
| AMD / ROCm | 未验证 |
| Ascend | 未验证 |

<a id="kappatune"></a>

## KappaTune 示例

上游示例: [`examples/KappaTune`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/KappaTune)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| NVIDIA / CUDA | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |

<a id="adamss-finetuning"></a>

## AdaMSS 微调

上游示例: [`examples/adamss_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/adamss_finetuning)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| NVIDIA / CUDA | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |

<a id="alora-finetuning"></a>

## ALoRA 微调

上游示例: [`examples/alora_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/alora_finetuning)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| NVIDIA / CUDA | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |

<a id="arrow-multitask"></a>

## Arrow 多任务

上游示例: [`examples/arrow_multitask`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/arrow_multitask)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| NVIDIA / CUDA | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |

<a id="astra-finetuning"></a>

## ASTRA 微调

上游示例: [`examples/astra_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/astra_finetuning)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| NVIDIA / CUDA | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |

<a id="bdlora-finetuning"></a>

## bdlora 微调

上游示例: [`examples/bdlora_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/bdlora_finetuning)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| NVIDIA / CUDA | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |

<a id="beft-finetuning"></a>

## BeFT 微调

上游示例: [`examples/beft_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/beft_finetuning)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| NVIDIA / CUDA | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |

<a id="boft-controlnet"></a>

## BOFT ControlNet 示例

上游示例: [`examples/boft_controlnet`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/boft_controlnet)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| NVIDIA / CUDA | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |

<a id="boft-dreambooth"></a>

## BOFT DreamBooth 微调

上游示例: [`examples/boft_dreambooth`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/boft_dreambooth)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| NVIDIA / CUDA | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |

<a id="cartridge-self-study"></a>

## Cartridge 自学习

上游示例: [`examples/cartridge_self_study`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/cartridge_self_study)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| NVIDIA / CUDA | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |

<a id="causal-language-modeling"></a>

## 因果语言建模

上游示例: [`examples/causal_language_modeling`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/causal_language_modeling)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| NVIDIA / CUDA | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |

<a id="conditional-generation"></a>

## 条件生成

上游示例: [`examples/conditional_generation`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/conditional_generation)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| NVIDIA / CUDA | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |

<a id="corda-finetuning"></a>

## CorDA 微调

上游示例: [`examples/corda_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/corda_finetuning)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| NVIDIA / CUDA | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |

<a id="cpt-finetuning"></a>

## CPT 微调

上游示例: [`examples/cpt_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/cpt_finetuning)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| NVIDIA / CUDA | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |

<a id="deft-dreambooth"></a>

## DEFT DreamBooth 微调

上游示例: [`examples/deft_dreambooth`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/deft_dreambooth)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| NVIDIA / CUDA | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |

<a id="deft-finetuning"></a>

## DEFT 微调

上游示例: [`examples/deft_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/deft_finetuning)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| NVIDIA / CUDA | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |

<a id="delora-finetuning"></a>

## DeLoRA 微调

上游示例: [`examples/delora_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/delora_finetuning)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| NVIDIA / CUDA | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |

<a id="dna-language-models"></a>

## DNA 语言模型

上游示例: [`examples/dna_language_models`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/dna_language_models)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| NVIDIA / CUDA | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |

<a id="dora-finetuning"></a>

## DoRA 微调

上游示例: [`examples/dora_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/dora_finetuning)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| NVIDIA / CUDA | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |

<a id="ephemeral-gpu-offloading"></a>

## Ephemeral GPU offloading 示例

上游示例: [`examples/ephemeral_gpu_offloading`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/ephemeral_gpu_offloading)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| NVIDIA / CUDA | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |

<a id="eva-finetuning"></a>

## EVA 微调

上游示例: [`examples/eva_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/eva_finetuning)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| NVIDIA / CUDA | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |

<a id="evaluation"></a>

## 评估

上游示例: [`examples/evaluation`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/evaluation)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| NVIDIA / CUDA | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |

<a id="feature-extraction"></a>

## 特征提取

上游示例: [`examples/feature_extraction`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/feature_extraction)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| NVIDIA / CUDA | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |

<a id="fp4-finetuning"></a>

## fp4 微调

上游示例: [`examples/fp4_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/fp4_finetuning)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| NVIDIA / CUDA | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |

<a id="frod-finetuning"></a>

## FROD 微调

上游示例: [`examples/frod_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/frod_finetuning)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| NVIDIA / CUDA | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |

<a id="glora-finetuning"></a>

## GLoRA 微调

上游示例: [`examples/glora_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/glora_finetuning)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| NVIDIA / CUDA | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |

<a id="gralora-finetuning"></a>

## GraLoRA 微调

上游示例: [`examples/gralora_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/gralora_finetuning)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| NVIDIA / CUDA | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |

<a id="hira-finetuning"></a>

## HiRA 微调

上游示例: [`examples/hira_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/hira_finetuning)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| NVIDIA / CUDA | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |

<a id="hra-dreambooth"></a>

## HRA DreamBooth 微调

上游示例: [`examples/hra_dreambooth`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/hra_dreambooth)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| NVIDIA / CUDA | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |

<a id="image-classification"></a>

## 图像分类

上游示例: [`examples/image_classification`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/image_classification)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| NVIDIA / CUDA | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |

<a id="int8-training"></a>

## int8 训练

上游示例: [`examples/int8_training`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/int8_training)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| NVIDIA / CUDA | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |

<a id="kasa-finetuning"></a>

## KaSA 微调

上游示例: [`examples/kasa_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/kasa_finetuning)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| NVIDIA / CUDA | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |

<a id="lily-finetuning"></a>

## Lily 微调

上游示例: [`examples/lily_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/lily_finetuning)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| NVIDIA / CUDA | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |

<a id="loftq-finetuning"></a>

## LoftQ 微调

上游示例: [`examples/loftq_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/loftq_finetuning)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| NVIDIA / CUDA | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |

<a id="lora-dreambooth"></a>

## LoRA DreamBooth 微调

上游示例: [`examples/lora_dreambooth`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/lora_dreambooth)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| NVIDIA / CUDA | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |

<a id="lora-finetuning-transformer-engine"></a>

## LoRA finetuning transformer engine 示例

上游示例: [`examples/lora_finetuning_transformer_engine`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/lora_finetuning_transformer_engine)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| NVIDIA / CUDA | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |

<a id="lora-ga-finetuning"></a>

## LoRA GA 微调

上游示例: [`examples/lora_ga_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/lora_ga_finetuning)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| NVIDIA / CUDA | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |

<a id="lorafa-finetune"></a>

## LoRA-FA 微调

上游示例: [`examples/lorafa_finetune`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/lorafa_finetune)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| NVIDIA / CUDA | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |

<a id="mica-finetuning"></a>

## MICA 微调

上游示例: [`examples/mica_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/mica_finetuning)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| NVIDIA / CUDA | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |

<a id="miss-finetuning"></a>

## MISS 微调

上游示例: [`examples/miss_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/miss_finetuning)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| NVIDIA / CUDA | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |

<a id="monteclora-finetuning"></a>

## MonteCLoRA 微调

上游示例: [`examples/monteclora_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/monteclora_finetuning)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| NVIDIA / CUDA | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |

<a id="multi-adapter-examples"></a>

## 多适配器

上游示例: [`examples/multi_adapter_examples`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/multi_adapter_examples)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| NVIDIA / CUDA | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |

<a id="multilayer-perceptron"></a>

## 多层感知机

上游示例: [`examples/multilayer_perceptron`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/multilayer_perceptron)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| NVIDIA / CUDA | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |

<a id="oft-dreambooth"></a>

## OFT DreamBooth 微调

上游示例: [`examples/oft_dreambooth`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/oft_dreambooth)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| NVIDIA / CUDA | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |

<a id="olora-finetuning"></a>

## OLoRA 微调

上游示例: [`examples/olora_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/olora_finetuning)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| NVIDIA / CUDA | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |

<a id="orthogonal-subspace-learning"></a>

## orthogonal subspace learning 示例

上游示例: [`examples/orthogonal_subspace_learning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/orthogonal_subspace_learning)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| NVIDIA / CUDA | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |

<a id="paca-finetuning"></a>

## PaCA 微调

上游示例: [`examples/paca_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/paca_finetuning)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| NVIDIA / CUDA | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |

<a id="peanut-finetuning"></a>

## PEANUT 微调

上游示例: [`examples/peanut_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/peanut_finetuning)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| NVIDIA / CUDA | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |

<a id="pissa-finetuning"></a>

## PiSSA 微调

上游示例: [`examples/pissa_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/pissa_finetuning)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| NVIDIA / CUDA | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |

<a id="poly"></a>

## Poly 多适配器

上游示例: [`examples/poly`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/poly)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| NVIDIA / CUDA | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |

<a id="psoft-finetuning"></a>

## PSoft 微调

上游示例: [`examples/psoft_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/psoft_finetuning)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| NVIDIA / CUDA | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |

<a id="pvera"></a>

## PVERA 示例

上游示例: [`examples/pvera`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/pvera)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| NVIDIA / CUDA | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |

<a id="qalora-finetuning"></a>

## QALoRA 微调

上游示例: [`examples/qalora_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/qalora_finetuning)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| NVIDIA / CUDA | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |

<a id="randlora-finetuning"></a>

## RandLoRA 微调

上游示例: [`examples/randlora_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/randlora_finetuning)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| NVIDIA / CUDA | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |

<a id="road-finetuning"></a>

## RoAd 微调

上游示例: [`examples/road_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/road_finetuning)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| NVIDIA / CUDA | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |

<a id="semantic-segmentation"></a>

## 语义分割

上游示例: [`examples/semantic_segmentation`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/semantic_segmentation)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| NVIDIA / CUDA | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |

<a id="sequence-classification"></a>

## 序列分类

上游示例: [`examples/sequence_classification`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/sequence_classification)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| NVIDIA / CUDA | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |

<a id="sft"></a>

## SFT

上游示例: [`examples/sft`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/sft)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| NVIDIA / CUDA | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |

<a id="shadow-finetuning"></a>

## Shadow 微调

上游示例: [`examples/shadow_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/shadow_finetuning)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| NVIDIA / CUDA | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |

<a id="shira-finetuning"></a>

## ShiRA 微调

上游示例: [`examples/shira_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/shira_finetuning)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| NVIDIA / CUDA | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |

<a id="stable-diffusion"></a>

## Stable Diffusion

上游示例: [`examples/stable_diffusion`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/stable_diffusion)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| NVIDIA / CUDA | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |

<a id="supertuning-finetuning"></a>

## SuperTuning 微调

上游示例: [`examples/supertuning_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/supertuning_finetuning)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| NVIDIA / CUDA | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |

<a id="token-classification"></a>

## 词元分类

上游示例: [`examples/token_classification`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/token_classification)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| NVIDIA / CUDA | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |

<a id="unilora-finetuning"></a>

## UniLoRA 微调

上游示例: [`examples/unilora_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/unilora_finetuning)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| NVIDIA / CUDA | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |

<a id="waveft-finetuning"></a>

## WaveFT 微调

上游示例: [`examples/waveft_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/waveft_finetuning)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| NVIDIA / CUDA | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |

<a id="xlora"></a>

## X-LoRA

上游示例: [`examples/xlora`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/xlora)

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| NVIDIA / CUDA | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | peft v0.21.3 在导入时加载 `torch.distributions.wishart.Wishart`（MonteCLoRA），compat 尚未实现该分布，`import peft` 即失败 |
