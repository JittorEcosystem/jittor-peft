# 验证记录

[中文](validation.md) · [English](validation.en.md)

章节顺序与支持表一致。每节列出设备状态、验证范围、运行证据和阻塞原因。

[功能与芯片支持](support.md) · [验收与复现方法](testing.md)

<a id="unit-tests"></a>

## 上游单测

已记录 host：10 项通过、0 项跳过（`python tools/run_host_tests.py`）。仅 pin、任务/范围模型、上游快照与打包契约，不是设备验收。

| 设备 | 结果 |
| --- | --- |
| CPU | 未验证 |
| NVIDIA / CUDA | 部分验证 |
| AMD / ROCm | 未验证 |
| Ascend | 通过 |

**官方套件 / NVIDIA / CUDA**

- `smoke`：采集 22、通过 21、失败 0、跳过 1；硬件 NVIDIA GeForce RTX 4090；commit `c77c81b9bfd0`

**官方套件 / Ascend**

- `smoke`：采集 22、通过 22、失败 0、跳过 0；硬件 Ascend 910B3 (probe)；commit `c77c81b9bfd0`
  已显式运行平台 skip：locale-encoding regression only manifests on Windows（官方断言原样执行）

<a id="causal-language-modeling"></a>

## 因果语言建模

上游示例: [`examples/causal_language_modeling`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/causal_language_modeling)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | official suite peft_ln_tuning_clm.ipynb,peft_prefix_tuning_clm.ipynb,peft_prompt_tuning_clm.ipynb |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | Ascend 910B3 实测：peft 0.21.4.dev0 与官方 smoke 套件（22/22）可运行；66 个官方示例是各自的训练配方，均需特定的基座模型与数据集（如 roberta-large+GLUE、SD checkpoint），多数为 Colab notebook 且包含 pip install / push_to_hub 等联网单元，无法在本机端到端执行。 |

运行记录见 [support/results.json](../support/results.json) 中的 `causal-language-modeling:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="deft-finetuning"></a>

## DEFT 微调

上游示例: [`examples/deft_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/deft_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | official suite deft_finetuning.py |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 本地候选 39c0109549ae437356ba073c5b1a008674506bf3 在 1 张 Ascend 910B3 上运行官方 DEFT 脚本。使用两层 tiny Llama 的 q_proj、4 条合成训练记录和 2 条验证记录，完成一轮训练和一次优化更新，保存适配器与随机状态检查点。禁止后端回退，退出码为 0。集成固定版本的验收仍待完成。 |

运行记录见 [support/results.json](../support/results.json) 中的 `deft-finetuning:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="delora-finetuning"></a>

## DeLoRA 微调

上游示例: [`examples/delora_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/delora_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | official suite delora_finetuning.py |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 本地候选 39c0109549ae437356ba073c5b1a008674506bf3 在 1 张 Ascend 910B3 上运行官方 DeLoRA 脚本。使用两层 tiny Llama 的 q_proj、4 条合成训练记录和 2 条验证记录，完成一轮训练和一次优化更新，保存适配器与随机状态检查点。禁止后端回退，退出码为 0。集成固定版本的验收仍待完成。 |

运行记录见 [support/results.json](../support/results.json) 中的 `delora-finetuning:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="feature-extraction"></a>

## 特征提取

上游示例: [`examples/feature_extraction`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/feature_extraction)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | official suite examples/feature_extraction/peft_lora_embedding_semantic_search.py |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | Ascend 910B3 实测：peft 0.21.4.dev0 与官方 smoke 套件（22/22）可运行；66 个官方示例是各自的训练配方，均需特定的基座模型与数据集（如 roberta-large+GLUE、SD checkpoint），多数为 Colab notebook 且包含 pip install / push_to_hub 等联网单元，无法在本机端到端执行。 |

运行记录见 [support/results.json](../support/results.json) 中的 `feature-extraction:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="frod-finetuning"></a>

## FROD 微调

上游示例: [`examples/frod_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/frod_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | official suite frod_text_classification.py |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | Ascend 910B3 实测：peft 0.21.4.dev0 与官方 smoke 套件（22/22）可运行；66 个官方示例是各自的训练配方，均需特定的基座模型与数据集（如 roberta-large+GLUE、SD checkpoint），多数为 Colab notebook 且包含 pip install / push_to_hub 等联网单元，无法在本机端到端执行。 |

运行记录见 [support/results.json](../support/results.json) 中的 `frod-finetuning:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="glora-finetuning"></a>

## GLoRA 微调

上游示例: [`examples/glora_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/glora_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | official suite glora_finetuning.py |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 在 Ascend 910B3 上，用两层 tiny Llama 的 q_proj 和四条本地合成记录运行官方脚本。加入设置种子的接口后，训练和评估完成，Trainer 写检查点时缺少 torch.npu.random.get_rng_state。将候选提交 9bbffeff19a6fa8bb2c345f4d07c123bfafd3325 的 NPU 随机状态接口应用到固定运行时后，以零回退完成两步训练、评估、保存检查点及重载适配器，退出码为 0。 |

运行记录见 [support/results.json](../support/results.json) 中的 `glora-finetuning:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="gralora-finetuning"></a>

## GraLoRA 微调

上游示例: [`examples/gralora_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/gralora_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | official suite gralora_finetuning.py |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 本地候选 112755ab1a41ab5153521ba081bf25e3b8610560 的注意力和矩阵乘修复 在 1 张 Ascend 910B3 上运行官方 GraLoRA 脚本。使用两层 tiny Llama 的 q_proj、4 条合成训练记录和 2 条验证记录，完成一轮训练和一次优化更新，保存适配器与随机状态检查点。禁止后端回退，退出码为 0。集成固定版本的验收仍待完成。 |

运行记录见 [support/results.json](../support/results.json) 中的 `gralora-finetuning:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="hira-finetuning"></a>

## HiRA 微调

上游示例: [`examples/hira_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/hira_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | official suite hira_finetuning.py |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 官方 HiRA 脚本在固定框架版本上完成模型加载和数据分词，随后 Transformers Trainer 初始化因缺少 torch.npu.manual_seed_all 停止，退出码为 1。候选 3aab00449f221dfe5924fa739a11e98fab68c23d 在单张 Ascend 910B3 上用两层 tiny Llama 的 q_proj 和四条合成样本完成两次优化更新、评估、适配器保存和重载，CPU 回退为零，退出码为 0。 |

运行记录见 [support/results.json](../support/results.json) 中的 `hira-finetuning:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="lily-finetuning"></a>

## Lily 微调

上游示例: [`examples/lily_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/lily_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | official suite lily_finetuning.py |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 本地候选 112755ab1a41ab5153521ba081bf25e3b8610560 在 1 张 Ascend 910B3 上运行官方 Lily 脚本。使用两层 tiny Llama 的 q_proj、4 条合成训练记录和 2 条验证记录，完成一轮训练和一次优化更新，保存适配器与随机状态检查点。禁止后端回退，退出码为 0。集成固定版本的验收仍待完成。 |

运行记录见 [support/results.json](../support/results.json) 中的 `lily-finetuning:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="monteclora-finetuning"></a>

## MonteCLoRA 微调

上游示例: [`examples/monteclora_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/monteclora_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | official suite sequence_classification_finetune_monteclora.py |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | Ascend 910B3 实测：peft 0.21.4.dev0 与官方 smoke 套件（22/22）可运行；66 个官方示例是各自的训练配方，均需特定的基座模型与数据集（如 roberta-large+GLUE、SD checkpoint），多数为 Colab notebook 且包含 pip install / push_to_hub 等联网单元，无法在本机端到端执行。 |

运行记录见 [support/results.json](../support/results.json) 中的 `monteclora-finetuning:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="multilayer-perceptron"></a>

## 多层感知机

上游示例: [`examples/multilayer_perceptron`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/multilayer_perceptron)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | RTX 4090 实测：notebook 前 16 个单元（含 LoRA 训练与参数检查）全部执行成功；最后一个单元从 Hub 拉取 `BenjaminB/peft-lora-with-custom-model` 做往返校验，需要 HF 写凭据与公开产物，本环境无法提供（ValueError: Can't find 'adapter_config.json'）。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 通过 | 使用官方 notebook 的自带合成数据和 MLP，在单张 Ascend 910B3 分别完成基线和 LoRA 的一轮训练与评估。把 Hub 单元替换为本地适配器保存和重载，确认两次预测在 Ascend 上一致，CPU 回退为零。 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:multilayer-perceptron:ascend`（`python tools/run_upstream_tests.py` 生成）。

<a id="peanut-finetuning"></a>

## PEANUT 微调

上游示例: [`examples/peanut_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/peanut_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | official suite peanut_finetuning.py |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 本地候选 112755ab1a41ab5153521ba081bf25e3b8610560 的注意力和矩阵乘修复 在 1 张 Ascend 910B3 上运行官方 PEANuT 脚本。使用两层 tiny Llama 的 q_proj、4 条合成训练记录和 2 条验证记录，完成一轮训练和一次优化更新，保存适配器与随机状态检查点。禁止后端回退，退出码为 0。集成固定版本的验收仍待完成。 |

运行记录见 [support/results.json](../support/results.json) 中的 `peanut-finetuning:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="randlora-finetuning"></a>

## RandLoRA 微调

上游示例: [`examples/randlora_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/randlora_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | official suite randlora_finetuning.py |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 使用本地候选 112755ab1a41ab5153521ba081bf25e3b8610560 在 1 张 Ascend 910B3 上运行官方 RandLoRA 示例。两层 tiny Llama 针对 q_proj，使用 4 条本地合成训练记录，完成一轮训练并保存适配器。禁止后端回退，退出码为 0。集成固定版本的验收仍待完成。 |

运行记录见 [support/results.json](../support/results.json) 中的 `randlora-finetuning:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="road-finetuning"></a>

## RoAd 微调

上游示例: [`examples/road_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/road_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | official suite road_finetuning.py |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 使用本地候选 112755ab1a41ab5153521ba081bf25e3b8610560 在 1 张 Ascend 910B3 上运行官方 RoAd 示例。两层 tiny Llama 针对 up_proj，使用 4 条本地合成训练记录，完成一轮训练并保存适配器。禁止后端回退，退出码为 0。集成固定版本的验收仍待完成。 |

运行记录见 [support/results.json](../support/results.json) 中的 `road-finetuning:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="sequence-classification"></a>

## 序列分类

上游示例: [`examples/sequence_classification`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/sequence_classification)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | official suite examples/sequence_classification/peft_no_lora_accelerate.py |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | Ascend 910B3 实测：peft 0.21.4.dev0 与官方 smoke 套件（22/22）可运行；66 个官方示例是各自的训练配方，均需特定的基座模型与数据集（如 roberta-large+GLUE、SD checkpoint），多数为 Colab notebook 且包含 pip install / push_to_hub 等联网单元，无法在本机端到端执行。 |

运行记录见 [support/results.json](../support/results.json) 中的 `sequence-classification:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="sft"></a>

## SFT

上游示例: [`examples/sft`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/sft)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | official suite train.py |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | Ascend 910B3 实测：peft 0.21.4.dev0 与官方 smoke 套件（22/22）可运行；66 个官方示例是各自的训练配方，均需特定的基座模型与数据集（如 roberta-large+GLUE、SD checkpoint），多数为 Colab notebook 且包含 pip install / push_to_hub 等联网单元，无法在本机端到端执行。 |

运行记录见 [support/results.json](../support/results.json) 中的 `sft:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="shadow-finetuning"></a>

## Shadow 微调

上游示例: [`examples/shadow_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/shadow_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | official suite shadow_finetuning.py |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 通过 | Ascend 910B3 上用合成 tiny GPT-2 和示例内置文本完成两步训练、适配器重载、生成和独立 shadow 模型保存。启用零回退策略，关闭自动图回放，退出码为 0。启用自动图回放的对照在写出产物后于 aclmdlRIDestroy 触发 SIGSEGV。 |

运行记录见 [support/results.json](../support/results.json) 中的 `shadow-finetuning:cuda`（`python tools/run_upstream_tests.py` 生成）。

运行记录见 [support/results.json](../support/results.json) 中的 `example:shadow-finetuning:ascend`（`python tools/run_upstream_tests.py` 生成）。

<a id="supertuning-finetuning"></a>

## SuperTuning 微调

上游示例: [`examples/supertuning_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/supertuning_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | official suite supertuning_finetuning.py |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 本地候选 53e6172fe9b9b3db2583fcefd499caea3610920f 发布模块钩子表后，官方 Super-Tuning 脚本在 1 张 Ascend 910B3 上使用两层 tiny Llama、q_proj 和 4 条合成训练记录完成一轮训练，保存了适配器与随机状态检查点。禁止后端回退，退出码为 0。集成固定版本的验收仍待完成。 |

运行记录见 [support/results.json](../support/results.json) 中的 `supertuning-finetuning:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="kappatune"></a>

## KappaTune 示例

上游示例: [`examples/KappaTune`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/KappaTune)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | RTX 4090 实测：补齐 Jittor/jittor#18190 的兼容面后，torchao、transformers 与 peft 的导入都能完成；66 个官方示例仍需要在设备上按各自的训练脚本逐个执行（多数需要数据集与基座模型），当前仅完成上游 smoke 套件（21 passed/1 skipped，见单测行）。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | Ascend 910B3 实测：peft 0.21.4.dev0 与官方 smoke 套件（22/22）可运行；66 个官方示例是各自的训练配方，均需特定的基座模型与数据集（如 roberta-large+GLUE、SD checkpoint），多数为 Colab notebook 且包含 pip install / push_to_hub 等联网单元，无法在本机端到端执行。 |

<a id="adamss-finetuning"></a>

## AdaMSS 微调

上游示例: [`examples/adamss_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/adamss_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | RTX 4090 实测：补齐 Jittor/jittor#18190 的兼容面后，torchao、transformers 与 peft 的导入都能完成；66 个官方示例仍需要在设备上按各自的训练脚本逐个执行（多数需要数据集与基座模型），当前仅完成上游 smoke 套件（21 passed/1 skipped，见单测行）。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | Ascend 910B3 实测：peft 0.21.4.dev0 与官方 smoke 套件（22/22）可运行；66 个官方示例是各自的训练配方，均需特定的基座模型与数据集（如 roberta-large+GLUE、SD checkpoint），多数为 Colab notebook 且包含 pip install / push_to_hub 等联网单元，无法在本机端到端执行。 |

<a id="alora-finetuning"></a>

## ALoRA 微调

上游示例: [`examples/alora_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/alora_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | RTX 4090 实测：补齐 Jittor/jittor#18190 的兼容面后，torchao、transformers 与 peft 的导入都能完成；66 个官方示例仍需要在设备上按各自的训练脚本逐个执行（多数需要数据集与基座模型），当前仅完成上游 smoke 套件（21 passed/1 skipped，见单测行）。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 官方 aLoRA 脚本在固定框架版本上因 Trainer 缺少 torch.npu.manual_seed_all 退出。候选 b3eb2b387c31ae591d7846750be8107ce3f06919 修复了 Ascend 行掩码赋值。使用 tiny Llama 和四条合成训练样本时，官方 FP16 配置的梯度范数为 NaN，保存并重载适配器后，默认生成在 160 秒时限内未结束。将本地脚本改为 FP32、取消预热并限制为生成 3 个 token 后，完成一次优化更新、适配器保存和重载以及生成，CPU 回退为零，退出码为 0。配齐相同 Transformers、Accelerate 和 Datasets 版本的原生 torch_npu 对照生成了相同的三 token 文本，两侧梯度范数不同。原生 FP16 对照在首次优化更新因 Adam.step 不接受 grad_scaler 参数退出。 |

<a id="arrow-multitask"></a>

## Arrow 多任务

上游示例: [`examples/arrow_multitask`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/arrow_multitask)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | RTX 4090 实测：补齐 Jittor/jittor#18190 的兼容面后，torchao、transformers 与 peft 的导入都能完成；66 个官方示例仍需要在设备上按各自的训练脚本逐个执行（多数需要数据集与基座模型），当前仅完成上游 smoke 套件（21 passed/1 skipped，见单测行）。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | Ascend 910B3 实测：peft 0.21.4.dev0 与官方 smoke 套件（22/22）可运行；66 个官方示例是各自的训练配方，均需特定的基座模型与数据集（如 roberta-large+GLUE、SD checkpoint），多数为 Colab notebook 且包含 pip install / push_to_hub 等联网单元，无法在本机端到端执行。 |

<a id="astra-finetuning"></a>

## ASTRA 微调

上游示例: [`examples/astra_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/astra_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | RTX 4090 实测：补齐 Jittor/jittor#18190 的兼容面后，torchao、transformers 与 peft 的导入都能完成；66 个官方示例仍需要在设备上按各自的训练脚本逐个执行（多数需要数据集与基座模型），当前仅完成上游 smoke 套件（21 passed/1 skipped，见单测行）。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 在单张 Ascend 910B3 上，固定框架使用 tiny Llama 和四条合成校准样本运行官方预处理脚本，保存了残差模型和初始适配器。脚本默认自动放置模型。固定框架运行训练脚本时，即使 num_proc=1，分词子进程也会退出。用本地副本串行分词后，固定框架在 Trainer 初始化时缺少 torch.npu.manual_seed_all。候选 4952e8ee2e43d18ebe8201e2322e5fe754622baf 使用显式 NPU 放置完成预处理，插桩确认 14 次 eigh 的输入位于 NPU，分解全部通过主机 NumPy 回调。随后使用串行分词副本完成两次更新和适配器保存。原生 torch_npu 完成同样的流程，两侧训练损失均为 10.76。合并初始适配器与残差权重后，14 个矩阵与原生对照的最大绝对差为 1.53e-5。 |

<a id="bdlora-finetuning"></a>

## bdlora 微调

上游示例: [`examples/bdlora_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/bdlora_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | RTX 4090 实测：补齐 Jittor/jittor#18190 的兼容面后，torchao、transformers 与 peft 的导入都能完成；66 个官方示例仍需要在设备上按各自的训练脚本逐个执行（多数需要数据集与基座模型），当前仅完成上游 smoke 套件（21 passed/1 skipped，见单测行）。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | Ascend 910B3 实测：peft 0.21.4.dev0 与官方 smoke 套件（22/22）可运行；66 个官方示例是各自的训练配方，均需特定的基座模型与数据集（如 roberta-large+GLUE、SD checkpoint），多数为 Colab notebook 且包含 pip install / push_to_hub 等联网单元，无法在本机端到端执行。 |

<a id="beft-finetuning"></a>

## BeFT 微调

上游示例: [`examples/beft_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/beft_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | RTX 4090 实测：补齐 Jittor/jittor#18190 的兼容面后，torchao、transformers 与 peft 的导入都能完成；66 个官方示例仍需要在设备上按各自的训练脚本逐个执行（多数需要数据集与基座模型），当前仅完成上游 smoke 套件（21 passed/1 skipped，见单测行）。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 固定框架离线运行原始 BEFT 脚本时，首个数据集加载调用因缺少本地 Financial PhraseBank 缓存而退出。候选 4952e8ee2e43d18ebe8201e2322e5fe754622baf 用本地脚本副本、随机初始化的 tiny MT5 和 15 条合成语句，在单张 Ascend 910B3 上完成两次更新和一次评估。相同权重、分割和训练配置的原生 torch_npu 对照也通过。两侧均确认参数位于 NPU。候选与原生训练损失分别为 23.8275 和 23.8453，评估损失分别为 25.7028 和 25.6819。随后使用原示例的 mt0-small（8116a34237e19160ec003147e758f065876d95f0）和 Financial PhraseBank 5768 配置（c9e6cd6b3a367dd6a5b9043745ecc2c8b292571b）。两项文件经 SHA-256 校验。脚本副本使用本地资产并固定数据划分种子，在同一候选上完成 500 条训练样本的 63 次更新和 159 条验证样本的评估，训练和评估损失为 2.2429 和 0.7806。原生 torch_npu 使用同一数据划分完成全部批次，损失为 2.3068 和 0.7989。两次运行保留脚本的默认训练批次随机顺序。另一次关闭批次洗牌的对拍中，候选与原生训练损失分别为 2.3173 和 2.3276，评估损失分别为 0.8310 和 0.8381。固定框架跳过加载前的随机初始化后，首个训练批次因 ACL 缺少 unary/conj 变体触发回退错误。 |

<a id="boft-controlnet"></a>

## BOFT ControlNet 示例

上游示例: [`examples/boft_controlnet`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/boft_controlnet)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | RTX 4090 实测：补齐 Jittor/jittor#18190 的兼容面后，torchao、transformers 与 peft 的导入都能完成；66 个官方示例仍需要在设备上按各自的训练脚本逐个执行（多数需要数据集与基座模型），当前仅完成上游 smoke 套件（21 passed/1 skipped，见单测行）。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | Ascend 910B3 实测：peft 0.21.4.dev0 与官方 smoke 套件（22/22）可运行；66 个官方示例是各自的训练配方，均需特定的基座模型与数据集（如 roberta-large+GLUE、SD checkpoint），多数为 Colab notebook 且包含 pip install / push_to_hub 等联网单元，无法在本机端到端执行。 |

<a id="boft-dreambooth"></a>

## BOFT DreamBooth 微调

上游示例: [`examples/boft_dreambooth`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/boft_dreambooth)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | RTX 4090 实测：补齐 Jittor/jittor#18190 的兼容面后，torchao、transformers 与 peft 的导入都能完成；66 个官方示例仍需要在设备上按各自的训练脚本逐个执行（多数需要数据集与基座模型），当前仅完成上游 smoke 套件（21 passed/1 skipped，见单测行）。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | Ascend 910B3 实测：peft 0.21.4.dev0 与官方 smoke 套件（22/22）可运行；66 个官方示例是各自的训练配方，均需特定的基座模型与数据集（如 roberta-large+GLUE、SD checkpoint），多数为 Colab notebook 且包含 pip install / push_to_hub 等联网单元，无法在本机端到端执行。 |

<a id="cartridge-self-study"></a>

## Cartridge 自学习

上游示例: [`examples/cartridge_self_study`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/cartridge_self_study)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | RTX 4090 实测：补齐 Jittor/jittor#18190 的兼容面后，torchao、transformers 与 peft 的导入都能完成；66 个官方示例仍需要在设备上按各自的训练脚本逐个执行（多数需要数据集与基座模型），当前仅完成上游 smoke 套件（21 passed/1 skipped，见单测行）。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | Ascend 910B3 实测：peft 0.21.4.dev0 与官方 smoke 套件（22/22）可运行；66 个官方示例是各自的训练配方，均需特定的基座模型与数据集（如 roberta-large+GLUE、SD checkpoint），多数为 Colab notebook 且包含 pip install / push_to_hub 等联网单元，无法在本机端到端执行。 |

<a id="conditional-generation"></a>

## 条件生成

上游示例: [`examples/conditional_generation`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/conditional_generation)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | RTX 4090 实测：补齐 Jittor/jittor#18190 的兼容面后，torchao、transformers 与 peft 的导入都能完成；66 个官方示例仍需要在设备上按各自的训练脚本逐个执行（多数需要数据集与基座模型），当前仅完成上游 smoke 套件（21 passed/1 skipped，见单测行）。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | Ascend 910B3 实测：peft 0.21.4.dev0 与官方 smoke 套件（22/22）可运行；66 个官方示例是各自的训练配方，均需特定的基座模型与数据集（如 roberta-large+GLUE、SD checkpoint），多数为 Colab notebook 且包含 pip install / push_to_hub 等联网单元，无法在本机端到端执行。 |

<a id="corda-finetuning"></a>

## CorDA 微调

上游示例: [`examples/corda_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/corda_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | RTX 4090 实测：补齐 Jittor/jittor#18190 的兼容面后，torchao、transformers 与 peft 的导入都能完成；66 个官方示例仍需要在设备上按各自的训练脚本逐个执行（多数需要数据集与基座模型），当前仅完成上游 smoke 套件（21 passed/1 skipped，见单测行）。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 候选 03d8be31feb723e5f5c6e159767e02acc1d5d2c1 补齐 torch.dist 后，在单张 Ascend 910B3 上使用 tiny Llama 和四条合成校准样本完成官方 CorDA 预处理，保存残差模型和初始适配器。使用相同模型、合成校准输入和依赖版本的原生 torch_npu 对照也完成了预处理和保存。原始训练脚本使用 Datasets 5.2.0 时，即使 num_proc=1，分词子进程仍发生段错误。本地副本省略 Dataset.map 的 num_proc 参数后，以四条合成指令完成两次更新并保存适配器。原生 torch_npu 使用同一串行配置也完成两次更新和保存，两侧日志报告的训练损失均为 10.76。预处理和串行训练均退出码为 0。该次协方差矩阵求逆和 SVD 使用主机 NumPy。候选 ae41af2d8366510e10cc50f2454bcb2cfc34ae3d 的原版预处理脚本使用 device_map=auto 时，实测求逆和 SVD 的输入均在 CPU。本地副本显式将模型加载到 NPU 后，禁用 NumPy SVD 仍可完成预处理和保存。14 次协方差矩阵求逆仍调用 NumPy。后续在候选 4952e8ee2e43d18ebe8201e2322e5fe754622baf 上，实验入口用设备端 SVD 重构这些加阻尼的协方差逆矩阵，封住 NumPy 的 inv、pinv 和 SVD 后完成了 14 次求逆和保存。14 层的残差权重与初始适配器合并后，与原生 torch_npu 预处理结果的最大绝对差为 5.73e-5。使用该产物和串行分词的脚本副本完成两次更新并保存适配器，日志训练损失为 10.76。固定版本也完成了四条校准样本的前向，随后在协方差逆检查中触发 AttributeError，缺少 torch.dist。 |

<a id="cpt-finetuning"></a>

## CPT 微调

上游示例: [`examples/cpt_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/cpt_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | RTX 4090 实测：补齐 Jittor/jittor#18190 的兼容面后，torchao、transformers 与 peft 的导入都能完成；66 个官方示例仍需要在设备上按各自的训练脚本逐个执行（多数需要数据集与基座模型），当前仅完成上游 smoke 套件（21 passed/1 skipped，见单测行）。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | Ascend 910B3 实测：peft 0.21.4.dev0 与官方 smoke 套件（22/22）可运行；66 个官方示例是各自的训练配方，均需特定的基座模型与数据集（如 roberta-large+GLUE、SD checkpoint），多数为 Colab notebook 且包含 pip install / push_to_hub 等联网单元，无法在本机端到端执行。 |

<a id="deft-dreambooth"></a>

## DEFT DreamBooth 微调

上游示例: [`examples/deft_dreambooth`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/deft_dreambooth)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | RTX 4090 实测：补齐 Jittor/jittor#18190 的兼容面后，torchao、transformers 与 peft 的导入都能完成；66 个官方示例仍需要在设备上按各自的训练脚本逐个执行（多数需要数据集与基座模型），当前仅完成上游 smoke 套件（21 passed/1 skipped，见单测行）。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | Ascend 910B3 实测：peft 0.21.4.dev0 与官方 smoke 套件（22/22）可运行；66 个官方示例是各自的训练配方，均需特定的基座模型与数据集（如 roberta-large+GLUE、SD checkpoint），多数为 Colab notebook 且包含 pip install / push_to_hub 等联网单元，无法在本机端到端执行。 |

<a id="dna-language-models"></a>

## DNA 语言模型

上游示例: [`examples/dna_language_models`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/dna_language_models)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | RTX 4090 实测：补齐 Jittor/jittor#18190 的兼容面后，torchao、transformers 与 peft 的导入都能完成；66 个官方示例仍需要在设备上按各自的训练脚本逐个执行（多数需要数据集与基座模型），当前仅完成上游 smoke 套件（21 passed/1 skipped，见单测行）。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | Ascend 910B3 实测：peft 0.21.4.dev0 与官方 smoke 套件（22/22）可运行；66 个官方示例是各自的训练配方，均需特定的基座模型与数据集（如 roberta-large+GLUE、SD checkpoint），多数为 Colab notebook 且包含 pip install / push_to_hub 等联网单元，无法在本机端到端执行。 |

<a id="dora-finetuning"></a>

## DoRA 微调

上游示例: [`examples/dora_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/dora_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | RTX 4090 实测：补齐 Jittor/jittor#18190 的兼容面后，torchao、transformers 与 peft 的导入都能完成；66 个官方示例仍需要在设备上按各自的训练脚本逐个执行（多数需要数据集与基座模型），当前仅完成上游 smoke 套件（21 passed/1 skipped，见单测行）。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 候选 d241a7b9f 在单张 Ascend 910B3 运行官方 DoRA 脚本。使用两层 tiny Llama 的 q_proj 和四条合成样本，完成一次优化更新及适配器保存，禁止后端回退，退出码为 0。固定集成版本仍待复验。 |

<a id="ephemeral-gpu-offloading"></a>

## Ephemeral GPU offloading 示例

上游示例: [`examples/ephemeral_gpu_offloading`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/ephemeral_gpu_offloading)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | RTX 4090 实测：补齐 Jittor/jittor#18190 的兼容面后，torchao、transformers 与 peft 的导入都能完成；66 个官方示例仍需要在设备上按各自的训练脚本逐个执行（多数需要数据集与基座模型），当前仅完成上游 smoke 套件（21 passed/1 skipped，见单测行）。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | Ascend 910B3 实测：peft 0.21.4.dev0 与官方 smoke 套件（22/22）可运行；66 个官方示例是各自的训练配方，均需特定的基座模型与数据集（如 roberta-large+GLUE、SD checkpoint），多数为 Colab notebook 且包含 pip install / push_to_hub 等联网单元，无法在本机端到端执行。 |

<a id="eva-finetuning"></a>

## EVA 微调

上游示例: [`examples/eva_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/eva_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | RTX 4090 实测：补齐 Jittor/jittor#18190 的兼容面后，torchao、transformers 与 peft 的导入都能完成；66 个官方示例仍需要在设备上按各自的训练脚本逐个执行（多数需要数据集与基座模型），当前仅完成上游 smoke 套件（21 passed/1 skipped，见单测行）。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | Ascend 910B3 实测：peft 0.21.4.dev0 与官方 smoke 套件（22/22）可运行；66 个官方示例是各自的训练配方，均需特定的基座模型与数据集（如 roberta-large+GLUE、SD checkpoint），多数为 Colab notebook 且包含 pip install / push_to_hub 等联网单元，无法在本机端到端执行。 |

<a id="evaluation"></a>

## 评估

上游示例: [`examples/evaluation`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/evaluation)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | RTX 4090 实测：补齐 Jittor/jittor#18190 的兼容面后，torchao、transformers 与 peft 的导入都能完成；66 个官方示例仍需要在设备上按各自的训练脚本逐个执行（多数需要数据集与基座模型），当前仅完成上游 smoke 套件（21 passed/1 skipped，见单测行）。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | Ascend 910B3 实测：peft 0.21.4.dev0 与官方 smoke 套件（22/22）可运行；66 个官方示例是各自的训练配方，均需特定的基座模型与数据集（如 roberta-large+GLUE、SD checkpoint），多数为 Colab notebook 且包含 pip install / push_to_hub 等联网单元，无法在本机端到端执行。 |

<a id="fp4-finetuning"></a>

## fp4 微调

上游示例: [`examples/fp4_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/fp4_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | RTX 4090 实测：补齐 Jittor/jittor#18190 的兼容面后，torchao、transformers 与 peft 的导入都能完成；66 个官方示例仍需要在设备上按各自的训练脚本逐个执行（多数需要数据集与基座模型），当前仅完成上游 smoke 套件（21 passed/1 skipped，见单测行）。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | Ascend 910B3 实测：peft 0.21.4.dev0 与官方 smoke 套件（22/22）可运行；66 个官方示例是各自的训练配方，均需特定的基座模型与数据集（如 roberta-large+GLUE、SD checkpoint），多数为 Colab notebook 且包含 pip install / push_to_hub 等联网单元，无法在本机端到端执行。 |

<a id="hra-dreambooth"></a>

## HRA DreamBooth 微调

上游示例: [`examples/hra_dreambooth`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/hra_dreambooth)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | RTX 4090 实测：补齐 Jittor/jittor#18190 的兼容面后，torchao、transformers 与 peft 的导入都能完成；66 个官方示例仍需要在设备上按各自的训练脚本逐个执行（多数需要数据集与基座模型），当前仅完成上游 smoke 套件（21 passed/1 skipped，见单测行）。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | Ascend 910B3 实测：peft 0.21.4.dev0 与官方 smoke 套件（22/22）可运行；66 个官方示例是各自的训练配方，均需特定的基座模型与数据集（如 roberta-large+GLUE、SD checkpoint），多数为 Colab notebook 且包含 pip install / push_to_hub 等联网单元，无法在本机端到端执行。 |

<a id="image-classification"></a>

## 图像分类

上游示例: [`examples/image_classification`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/image_classification)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | RTX 4090 实测：补齐 Jittor/jittor#18190 的兼容面后，torchao、transformers 与 peft 的导入都能完成；66 个官方示例仍需要在设备上按各自的训练脚本逐个执行（多数需要数据集与基座模型），当前仅完成上游 smoke 套件（21 passed/1 skipped，见单测行）。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | Ascend 910B3 实测：peft 0.21.4.dev0 与官方 smoke 套件（22/22）可运行；66 个官方示例是各自的训练配方，均需特定的基座模型与数据集（如 roberta-large+GLUE、SD checkpoint），多数为 Colab notebook 且包含 pip install / push_to_hub 等联网单元，无法在本机端到端执行。 |

<a id="int8-training"></a>

## int8 训练

上游示例: [`examples/int8_training`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/int8_training)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | RTX 4090 实测：补齐 Jittor/jittor#18190 的兼容面后，torchao、transformers 与 peft 的导入都能完成；66 个官方示例仍需要在设备上按各自的训练脚本逐个执行（多数需要数据集与基座模型），当前仅完成上游 smoke 套件（21 passed/1 skipped，见单测行）。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | Ascend 910B3 实测：peft 0.21.4.dev0 与官方 smoke 套件（22/22）可运行；66 个官方示例是各自的训练配方，均需特定的基座模型与数据集（如 roberta-large+GLUE、SD checkpoint），多数为 Colab notebook 且包含 pip install / push_to_hub 等联网单元，无法在本机端到端执行。 |

<a id="kasa-finetuning"></a>

## KaSA 微调

上游示例: [`examples/kasa_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/kasa_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | RTX 4090 实测：补齐 Jittor/jittor#18190 的兼容面后，torchao、transformers 与 peft 的导入都能完成；66 个官方示例仍需要在设备上按各自的训练脚本逐个执行（多数需要数据集与基座模型），当前仅完成上游 smoke 套件（21 passed/1 skipped，见单测行）。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 本地候选 3aab00449f221dfe5924fa739a11e98fab68c23d 在单张 Ascend 910B3 上使用 TRL 1.2.0、两层 tiny Llama 和四条合成样本，关闭梯度检查点后，原始上游训练脚本完成两次更新并保存适配器，CPU 回退为零。固定版本使用相同训练参数时，Trainer 初始化因缺少 torch.npu.manual_seed_all 退出，退出码为 1。候选版本使用默认配置时在首次前向触发非重入梯度检查点未实现错误。 |

<a id="loftq-finetuning"></a>

## LoftQ 微调

上游示例: [`examples/loftq_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/loftq_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | RTX 4090 实测：补齐 Jittor/jittor#18190 的兼容面后，torchao、transformers 与 peft 的导入都能完成；66 个官方示例仍需要在设备上按各自的训练脚本逐个执行（多数需要数据集与基座模型），当前仅完成上游 smoke 套件（21 passed/1 skipped，见单测行）。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | Ascend 910B3 实测：peft 0.21.4.dev0 与官方 smoke 套件（22/22）可运行；66 个官方示例是各自的训练配方，均需特定的基座模型与数据集（如 roberta-large+GLUE、SD checkpoint），多数为 Colab notebook 且包含 pip install / push_to_hub 等联网单元，无法在本机端到端执行。 |

<a id="lora-dreambooth"></a>

## LoRA DreamBooth 微调

上游示例: [`examples/lora_dreambooth`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/lora_dreambooth)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | RTX 4090 实测：补齐 Jittor/jittor#18190 的兼容面后，torchao、transformers 与 peft 的导入都能完成；66 个官方示例仍需要在设备上按各自的训练脚本逐个执行（多数需要数据集与基座模型），当前仅完成上游 smoke 套件（21 passed/1 skipped，见单测行）。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | Ascend 910B3 实测：peft 0.21.4.dev0 与官方 smoke 套件（22/22）可运行；66 个官方示例是各自的训练配方，均需特定的基座模型与数据集（如 roberta-large+GLUE、SD checkpoint），多数为 Colab notebook 且包含 pip install / push_to_hub 等联网单元，无法在本机端到端执行。 |

<a id="lora-finetuning-transformer-engine"></a>

## LoRA finetuning transformer engine 示例

上游示例: [`examples/lora_finetuning_transformer_engine`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/lora_finetuning_transformer_engine)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | RTX 4090 实测：补齐 Jittor/jittor#18190 的兼容面后，torchao、transformers 与 peft 的导入都能完成；66 个官方示例仍需要在设备上按各自的训练脚本逐个执行（多数需要数据集与基座模型），当前仅完成上游 smoke 套件（21 passed/1 skipped，见单测行）。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | Ascend 910B3 实测：peft 0.21.4.dev0 与官方 smoke 套件（22/22）可运行；66 个官方示例是各自的训练配方，均需特定的基座模型与数据集（如 roberta-large+GLUE、SD checkpoint），多数为 Colab notebook 且包含 pip install / push_to_hub 等联网单元，无法在本机端到端执行。 |

<a id="lora-ga-finetuning"></a>

## LoRA GA 微调

上游示例: [`examples/lora_ga_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/lora_ga_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | RTX 4090 实测：补齐 Jittor/jittor#18190 的兼容面后，torchao、transformers 与 peft 的导入都能完成；66 个官方示例仍需要在设备上按各自的训练脚本逐个执行（多数需要数据集与基座模型），当前仅完成上游 smoke 套件（21 passed/1 skipped，见单测行）。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 使用本地 tiny GPT-2 和合成文本运行固定上游的 LoRA-GA 脚本。固定框架版本与候选 3aab00449f221dfe5924fa739a11e98fab68c23d 均完成模型加载和数据分词，随后在梯度估计阶段因 Conv1D 缺少 register_full_backward_hook 停止，退出码均为 1。 |

<a id="lorafa-finetune"></a>

## LoRA-FA 微调

上游示例: [`examples/lorafa_finetune`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/lorafa_finetune)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | RTX 4090 实测：补齐 Jittor/jittor#18190 的兼容面后，torchao、transformers 与 peft 的导入都能完成；66 个官方示例仍需要在设备上按各自的训练脚本逐个执行（多数需要数据集与基座模型），当前仅完成上游 smoke 套件（21 passed/1 skipped，见单测行）。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 官方脚本使用 --lorafa、两层 tiny Llama 和五条合成样本。固定框架在 Trainer 初始化时缺少 torch.npu.manual_seed_all。候选 4130227f8e1394db9156e6a108f94cea48c9e043 在单张 Ascend 910B3 上完成两次优化更新、适配器保存和检查点写入，并重读检查点校验了两组按名称保存的优化器状态。插桩确认了四次 2×2 伪逆均通过主机 NumPy 回调计算。相同模型、数据和依赖版本的原生 torch_npu 对照也完成两次更新和适配器保存。在本地脚本副本中启用 Trainer 断点续训后，两个运行时均在恢复后的首次更新因命名优化器状态位于 CPU、梯度位于 NPU 而退出。候选 dcd52b631bf3f352c9f5df5ccff027b8d3def662 使用 Ascend 设备端 SVD 计算伪逆。禁用 NumPy 的 SVD 和伪逆入口后，同一脚本完成两次更新，保存了适配器和优化器检查点。 |

<a id="mica-finetuning"></a>

## MICA 微调

上游示例: [`examples/mica_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/mica_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | RTX 4090 实测：补齐 Jittor/jittor#18190 的兼容面后，torchao、transformers 与 peft 的导入都能完成；66 个官方示例仍需要在设备上按各自的训练脚本逐个执行（多数需要数据集与基座模型），当前仅完成上游 smoke 套件（21 passed/1 skipped，见单测行）。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 本地候选 3aab00449f221dfe5924fa739a11e98fab68c23d 在单张 Ascend 910B3 上使用 TRL 1.2.0、两层 tiny Llama 和四条合成样本，关闭梯度检查点后，原始上游训练脚本完成两次更新并保存适配器。MiCA 的 SVD 初始化使用框架的主机 NumPy 回调。固定版本使用相同训练参数时，Trainer 初始化因缺少 torch.npu.manual_seed_all 退出，退出码为 1。候选版本使用默认配置时在首次前向触发非重入梯度检查点未实现错误。使用候选 d1876c79328d1c4c6f223a2b5632035cc8a7b739 禁用 NumPy SVD 后，原脚本仍在初始化适配器时触发主机 SVD 调用，本地副本将模型加载位置显式设为 npu:0，并关闭梯度检查点。该配置在禁用 NumPy SVD 的情况下完成设备端初始化、两次更新和适配器保存。 |

<a id="miss-finetuning"></a>

## MISS 微调

上游示例: [`examples/miss_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/miss_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | RTX 4090 实测：补齐 Jittor/jittor#18190 的兼容面后，torchao、transformers 与 peft 的导入都能完成；66 个官方示例仍需要在设备上按各自的训练脚本逐个执行（多数需要数据集与基座模型），当前仅完成上游 smoke 套件（21 passed/1 skipped，见单测行）。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 本地候选 3aab00449f221dfe5924fa739a11e98fab68c23d 在单张 Ascend 910B3 上使用 TRL 1.2.0、两层 tiny Llama 和四条合成样本，关闭梯度检查点后，原始上游训练脚本完成两次更新并保存适配器，CPU 回退为零。固定版本使用相同训练参数时，Trainer 初始化因缺少 torch.npu.manual_seed_all 退出，退出码为 1。 |

<a id="multi-adapter-examples"></a>

## 多适配器

上游示例: [`examples/multi_adapter_examples`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/multi_adapter_examples)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | RTX 4090 实测：补齐 Jittor/jittor#18190 的兼容面后，torchao、transformers 与 peft 的导入都能完成；66 个官方示例仍需要在设备上按各自的训练脚本逐个执行（多数需要数据集与基座模型），当前仅完成上游 smoke 套件（21 passed/1 skipped，见单测行）。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | Ascend 910B3 实测：peft 0.21.4.dev0 与官方 smoke 套件（22/22）可运行；66 个官方示例是各自的训练配方，均需特定的基座模型与数据集（如 roberta-large+GLUE、SD checkpoint），多数为 Colab notebook 且包含 pip install / push_to_hub 等联网单元，无法在本机端到端执行。 |

<a id="oft-dreambooth"></a>

## OFT DreamBooth 微调

上游示例: [`examples/oft_dreambooth`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/oft_dreambooth)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | RTX 4090 实测：补齐 Jittor/jittor#18190 的兼容面后，torchao、transformers 与 peft 的导入都能完成；66 个官方示例仍需要在设备上按各自的训练脚本逐个执行（多数需要数据集与基座模型），当前仅完成上游 smoke 套件（21 passed/1 skipped，见单测行）。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | Ascend 910B3 实测：peft 0.21.4.dev0 与官方 smoke 套件（22/22）可运行；66 个官方示例是各自的训练配方，均需特定的基座模型与数据集（如 roberta-large+GLUE、SD checkpoint），多数为 Colab notebook 且包含 pip install / push_to_hub 等联网单元，无法在本机端到端执行。 |

<a id="olora-finetuning"></a>

## OLoRA 微调

上游示例: [`examples/olora_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/olora_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | RTX 4090 实测：补齐 Jittor/jittor#18190 的兼容面后，torchao、transformers 与 peft 的导入都能完成；66 个官方示例仍需要在设备上按各自的训练脚本逐个执行（多数需要数据集与基座模型），当前仅完成上游 smoke 套件（21 passed/1 skipped，见单测行）。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 本地候选 f1b442c10 在单张 Ascend 910B3 上运行官方 OLoRA 脚本。使用两层 tiny Llama 的 q_proj 和四条合成样本，完成 QR 初始化、两次优化更新、评估和适配器保存。禁止后端回退，退出码为 0。该次 QR 初始化使用框架的主机 NumPy 回调。候选 ae41af2d8366510e10cc50f2454bcb2cfc34ae3d 在同一单卡上使用原版脚本的 --device_map npu:0 和 float32，禁用 NumPy QR 与后端回退后完成两次更新、评估和保存。使用相同模型、数据、随机种子和依赖版本的原生 torch_npu 对照也通过。两层 q_proj 保存的适配器 B @ A 权重增量最大绝对差为 1.65e-6，评估损失绝对差为 1.91e-6。固定框架版本运行官方脚本时，在冻结基座参数阶段因参数已成为非叶张量而退出，退出码为 1。 |

<a id="orthogonal-subspace-learning"></a>

## orthogonal subspace learning 示例

上游示例: [`examples/orthogonal_subspace_learning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/orthogonal_subspace_learning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | RTX 4090 实测：补齐 Jittor/jittor#18190 的兼容面后，torchao、transformers 与 peft 的导入都能完成；66 个官方示例仍需要在设备上按各自的训练脚本逐个执行（多数需要数据集与基座模型），当前仅完成上游 smoke 套件（21 passed/1 skipped，见单测行）。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | Ascend 910B3 实测：peft 0.21.4.dev0 与官方 smoke 套件（22/22）可运行；66 个官方示例是各自的训练配方，均需特定的基座模型与数据集（如 roberta-large+GLUE、SD checkpoint），多数为 Colab notebook 且包含 pip install / push_to_hub 等联网单元，无法在本机端到端执行。 |

<a id="paca-finetuning"></a>

## PaCA 微调

上游示例: [`examples/paca_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/paca_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | RTX 4090 实测：补齐 Jittor/jittor#18190 的兼容面后，torchao、transformers 与 peft 的导入都能完成；66 个官方示例仍需要在设备上按各自的训练脚本逐个执行（多数需要数据集与基座模型），当前仅完成上游 smoke 套件（21 passed/1 skipped，见单测行）。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 候选 d241a7b9f 在单张 Ascend 910B3 运行官方 PaCA 脚本。使用两层 tiny Llama 的 q_proj 和四条合成样本，完成一次优化更新及适配器保存，禁止后端回退，退出码为 0。固定集成版本仍待复验。 |

<a id="pissa-finetuning"></a>

## PiSSA 微调

上游示例: [`examples/pissa_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/pissa_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | RTX 4090 实测：补齐 Jittor/jittor#18190 的兼容面后，torchao、transformers 与 peft 的导入都能完成；66 个官方示例仍需要在设备上按各自的训练脚本逐个执行（多数需要数据集与基座模型），当前仅完成上游 smoke 套件（21 passed/1 skipped，见单测行）。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 本地候选 3aab00449f221dfe5924fa739a11e98fab68c23d 在单张 Ascend 910B3 上使用 TRL 1.2.0、两层 tiny Llama 和四条合成样本，关闭梯度检查点后，原始上游训练脚本完成两次更新并保存适配器。早期 PiSSA 初始化使用主机 NumPy SVD。候选 dcd52b631bf3f352c9f5df5ccff027b8d3def662 支持在 Ascend 上构建对角矩阵。本地副本显式将模型加载到 NPU 并关闭梯度检查点，封住 NumPy SVD 后完成设备端初始化、两次更新和适配器保存。固定版本使用相同训练参数时，Trainer 初始化因缺少 torch.npu.manual_seed_all 退出，退出码为 1。 |

<a id="poly"></a>

## Poly 多适配器

上游示例: [`examples/poly`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/poly)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | RTX 4090 实测：补齐 Jittor/jittor#18190 的兼容面后，torchao、transformers 与 peft 的导入都能完成；66 个官方示例仍需要在设备上按各自的训练脚本逐个执行（多数需要数据集与基座模型），当前仅完成上游 smoke 套件（21 passed/1 skipped，见单测行）。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | Ascend 910B3 实测：peft 0.21.4.dev0 与官方 smoke 套件（22/22）可运行；66 个官方示例是各自的训练配方，均需特定的基座模型与数据集（如 roberta-large+GLUE、SD checkpoint），多数为 Colab notebook 且包含 pip install / push_to_hub 等联网单元，无法在本机端到端执行。 |

<a id="psoft-finetuning"></a>

## PSoft 微调

上游示例: [`examples/psoft_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/psoft_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | RTX 4090 实测：补齐 Jittor/jittor#18190 的兼容面后，torchao、transformers 与 peft 的导入都能完成；66 个官方示例仍需要在设备上按各自的训练脚本逐个执行（多数需要数据集与基座模型），当前仅完成上游 smoke 套件（21 passed/1 skipped，见单测行）。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 固定框架版本在 Trainer 初始化时因缺少 torch.npu.manual_seed_all 退出。候选 f22015a061489625fe551161326456745aac3baa 修复了非持久 buffer 视图从 CPU 向 NPU 的迁移。在单张 Ascend 910B3 上使用 TRL 1.2.0、两层 tiny Llama 和四条合成样本，关闭梯度检查点后，官方 PSoft 脚本完成两次更新和适配器保存，CPU 回退为零，退出码为 0。 |

<a id="pvera"></a>

## PVERA 示例

上游示例: [`examples/pvera`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/pvera)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | RTX 4090 实测：补齐 Jittor/jittor#18190 的兼容面后，torchao、transformers 与 peft 的导入都能完成；66 个官方示例仍需要在设备上按各自的训练脚本逐个执行（多数需要数据集与基座模型），当前仅完成上游 smoke 套件（21 passed/1 skipped，见单测行）。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | Ascend 910B3 实测：peft 0.21.4.dev0 与官方 smoke 套件（22/22）可运行；66 个官方示例是各自的训练配方，均需特定的基座模型与数据集（如 roberta-large+GLUE、SD checkpoint），多数为 Colab notebook 且包含 pip install / push_to_hub 等联网单元，无法在本机端到端执行。 |

<a id="qalora-finetuning"></a>

## QALoRA 微调

上游示例: [`examples/qalora_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/qalora_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | RTX 4090 实测：补齐 Jittor/jittor#18190 的兼容面后，torchao、transformers 与 peft 的导入都能完成；66 个官方示例仍需要在设备上按各自的训练脚本逐个执行（多数需要数据集与基座模型），当前仅完成上游 smoke 套件（21 passed/1 skipped，见单测行）。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | Ascend 910B3 实测：peft 0.21.4.dev0 与官方 smoke 套件（22/22）可运行；66 个官方示例是各自的训练配方，均需特定的基座模型与数据集（如 roberta-large+GLUE、SD checkpoint），多数为 Colab notebook 且包含 pip install / push_to_hub 等联网单元，无法在本机端到端执行。 |

<a id="semantic-segmentation"></a>

## 语义分割

上游示例: [`examples/semantic_segmentation`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/semantic_segmentation)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | RTX 4090 实测：补齐 Jittor/jittor#18190 的兼容面后，torchao、transformers 与 peft 的导入都能完成；66 个官方示例仍需要在设备上按各自的训练脚本逐个执行（多数需要数据集与基座模型），当前仅完成上游 smoke 套件（21 passed/1 skipped，见单测行）。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | Ascend 910B3 实测：peft 0.21.4.dev0 与官方 smoke 套件（22/22）可运行；66 个官方示例是各自的训练配方，均需特定的基座模型与数据集（如 roberta-large+GLUE、SD checkpoint），多数为 Colab notebook 且包含 pip install / push_to_hub 等联网单元，无法在本机端到端执行。 |

<a id="shira-finetuning"></a>

## ShiRA 微调

上游示例: [`examples/shira_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/shira_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | RTX 4090 实测：补齐 Jittor/jittor#18190 的兼容面后，torchao、transformers 与 peft 的导入都能完成；66 个官方示例仍需要在设备上按各自的训练脚本逐个执行（多数需要数据集与基座模型），当前仅完成上游 smoke 套件（21 passed/1 skipped，见单测行）。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 固定框架版本在官方脚本设置随机种子时缺少 torch.npu.manual_seed_all。本地候选 3aab00449f221dfe5924fa739a11e98fab68c23d 在单张 Ascend 910B3 上使用两层 tiny Llama 和四条合成样本，完成两次优化更新、评估、适配器保存和重载，默认随机掩码和官方脚本的自定义随机掩码各完成一次运行，CPU 回退均为零。 |

<a id="stable-diffusion"></a>

## Stable Diffusion

上游示例: [`examples/stable_diffusion`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/stable_diffusion)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | RTX 4090 实测：补齐 Jittor/jittor#18190 的兼容面后，torchao、transformers 与 peft 的导入都能完成；66 个官方示例仍需要在设备上按各自的训练脚本逐个执行（多数需要数据集与基座模型），当前仅完成上游 smoke 套件（21 passed/1 skipped，见单测行）。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | Ascend 910B3 实测：peft 0.21.4.dev0 与官方 smoke 套件（22/22）可运行；66 个官方示例是各自的训练配方，均需特定的基座模型与数据集（如 roberta-large+GLUE、SD checkpoint），多数为 Colab notebook 且包含 pip install / push_to_hub 等联网单元，无法在本机端到端执行。 |

<a id="token-classification"></a>

## 词元分类

上游示例: [`examples/token_classification`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/token_classification)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | RTX 4090 实测：补齐 Jittor/jittor#18190 的兼容面后，torchao、transformers 与 peft 的导入都能完成；66 个官方示例仍需要在设备上按各自的训练脚本逐个执行（多数需要数据集与基座模型），当前仅完成上游 smoke 套件（21 passed/1 skipped，见单测行）。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | Ascend 910B3 实测：peft 0.21.4.dev0 与官方 smoke 套件（22/22）可运行；66 个官方示例是各自的训练配方，均需特定的基座模型与数据集（如 roberta-large+GLUE、SD checkpoint），多数为 Colab notebook 且包含 pip install / push_to_hub 等联网单元，无法在本机端到端执行。 |

<a id="unilora-finetuning"></a>

## UniLoRA 微调

上游示例: [`examples/unilora_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/unilora_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | RTX 4090 实测：补齐 Jittor/jittor#18190 的兼容面后，torchao、transformers 与 peft 的导入都能完成；66 个官方示例仍需要在设备上按各自的训练脚本逐个执行（多数需要数据集与基座模型），当前仅完成上游 smoke 套件（21 passed/1 skipped，见单测行）。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 本地候选 3aab00449f221dfe5924fa739a11e98fab68c23d 在单张 Ascend 910B3 上使用 TRL 1.2.0、两层 tiny Llama 和四条合成样本，关闭梯度检查点后，原始上游训练脚本完成两次更新并保存适配器，CPU 回退为零。固定版本使用相同训练参数时，Trainer 初始化因缺少 torch.npu.manual_seed_all 退出，退出码为 1。候选版本使用默认配置时在首次前向触发非重入梯度检查点未实现错误。 |

<a id="waveft-finetuning"></a>

## WaveFT 微调

上游示例: [`examples/waveft_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/waveft_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | RTX 4090 实测：补齐 Jittor/jittor#18190 的兼容面后，torchao、transformers 与 peft 的导入都能完成；66 个官方示例仍需要在设备上按各自的训练脚本逐个执行（多数需要数据集与基座模型），当前仅完成上游 smoke 套件（21 passed/1 skipped，见单测行）。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 本地候选 ec3a986547e03c6508aba7b05da9ba6a8b93fa3c 在单张 Ascend 910B3 上运行官方 WaveFT 脚本。使用两层 tiny Llama 的 q_proj 和四条合成样本，完成两次优化更新、评估和适配器保存。逆小波重建使用 Ascend 设备端转置卷积。禁止后端回退，退出码为 0。集成固定版本仍待复验。 |

<a id="xlora"></a>

## X-LoRA

上游示例: [`examples/xlora`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/xlora)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | RTX 4090 实测：补齐 Jittor/jittor#18190 的兼容面后，torchao、transformers 与 peft 的导入都能完成；66 个官方示例仍需要在设备上按各自的训练脚本逐个执行（多数需要数据集与基座模型），当前仅完成上游 smoke 套件（21 passed/1 skipped，见单测行）。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | Ascend 910B3 实测：peft 0.21.4.dev0 与官方 smoke 套件（22/22）可运行；66 个官方示例是各自的训练配方，均需特定的基座模型与数据集（如 roberta-large+GLUE、SD checkpoint），多数为 Colab notebook 且包含 pip install / push_to_hub 等联网单元，无法在本机端到端执行。 |
