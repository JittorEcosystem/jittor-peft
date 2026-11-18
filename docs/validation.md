# 验证记录

[中文](validation.md) · [English](validation.en.md)

与支持表由同一份范围和证据生成，每项任务有固定章节。

[支持范围](support.md) · [测试说明](testing.md)

<a id="unit-tests"></a>

## 单测

已记录 host：7 项通过、0 项跳过（`python tools/run_host_tests.py`）。仅 pin、任务/范围模型、上游示例清单与打包契约，不是设备验收。

| 设备 | 结果 |
| --- | --- |
| CPU | 已验证 |
| NVIDIA / CUDA | 未验证 |
| AMD / ROCm | 未验证 |
| Ascend | 未验证 |

<a id="causal-language-modeling"></a>

## 因果语言模型 LoRA 微调

上游示例: [`examples/causal_language_modeling`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/causal_language_modeling)

入口: `peft_lora_clm_accelerate_ds_zero3_offload.py`

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 未验证 | 全部配置未验证 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 未验证 | 全部配置未验证 |

<a id="sequence-classification"></a>

## 序列分类微调

上游示例: [`examples/sequence_classification`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/sequence_classification)

入口: `LoRA.ipynb`

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 未验证 | 全部配置未验证 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 未验证 | 全部配置未验证 |

<a id="image-classification"></a>

## 图像分类微调

上游示例: [`examples/image_classification`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/image_classification)

入口: `image_classification_peft_lora.ipynb`

| 设备 | 结果 | 未覆盖范围 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 未验证 | 全部配置未验证 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 未验证 | 全部配置未验证 |
