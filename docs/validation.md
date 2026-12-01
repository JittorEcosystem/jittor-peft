# 验证记录

[中文](validation.md) · [English](validation.en.md)

章节顺序与支持表一致。每节列出设备状态、验证范围、运行证据和阻塞原因。

[功能与芯片支持](support.md) · [验收与复现方法](testing.md)

<a id="unit-tests"></a>

## 上游单测

已记录 host：14 项通过、0 项跳过（`python tools/run_host_tests.py`）。仅 pin、任务/范围模型、上游快照与打包契约，不是设备验收。

| 设备 | 结果 |
| --- | --- |
| CPU | 通过 |
| NVIDIA / CUDA | 通过 |
| AMD / ROCm | 未验证 |
| Ascend | 未验证 |

**官方套件 / CPU**

- `smoke`：采集 22、通过 22、失败 0、跳过 0；硬件 NVIDIA GeForce RTX 4090 (probe)；commit `c77c81b9bfd0`
  已显式运行平台 skip：locale-encoding regression only manifests on Windows（官方断言原样执行）

**官方套件 / NVIDIA / CUDA**

- `smoke`：采集 22、通过 22、失败 0、跳过 0；硬件 NVIDIA GeForce RTX 4090 (probe)；commit `c77c81b9bfd0`
  已显式运行平台 skip：locale-encoding regression only manifests on Windows（官方断言原样执行）

<a id="adamss-finetuning"></a>

## AdaMSS 微调

上游示例: [`examples/adamss_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/adamss_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | 在 RTX 4090 上使用 Jittor 85f71db14 运行原版 glue_adamss_asa_example.py（roberta-base 与 GLUE MRPC，启用 ASA 子空间自适应），完成 2 轮完整训练（230 步）与 408 条验证，零后端回退。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 未验证 | 全部配置未验证 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:adamss-finetuning:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="alora-finetuning"></a>

## ALoRA 微调

上游示例: [`examples/alora_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/alora_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | 在 RTX 4090 上使用 Jittor 85f71db14 运行原版 alora_finetuning.py（tiny-random-LlamaForCausalLM 与本地 Alpaca 样本），完成训练、保存与推理生成，零后端回退。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 未验证 | 全部配置未验证 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:alora-finetuning:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="astra-finetuning"></a>

## ASTRA 微调

上游示例: [`examples/astra_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/astra_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | 在 RTX 4090 上使用 Jittor 85f71db14 完整运行原版 Astra preprocess.py（Qwen/Qwen2.5-0.5B + WikiText-2 校准）与 astra_finetuning.py（2 步微调），零后端回退。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 未验证 | 全部配置未验证 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:astra-finetuning:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="beft-finetuning"></a>

## BeFT 微调

上游示例: [`examples/beft_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/beft_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | 在 RTX 4090 上使用 Jittor 85f71db14 运行原版 beft_finetuning.py（bigscience/mt0-small 与 Financial PhraseBank），完成训练与验证，零后端回退。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 未验证 | 全部配置未验证 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:beft-finetuning:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="boft-controlnet"></a>

## BOFT ControlNet 示例

上游示例: [`examples/boft_controlnet`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/boft_controlnet)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | 在 RTX 4090 上使用 Jittor bdc5c9647 与 Diffusers 0.34.0 运行原版 boft_controlnet/train_controlnet.py（SD1.5、本地条件图像集、128x128、BOFT block_size 16、单因子模式、--seed 42、离线屏蔽 wandb 登录、2 步 FP32 训练并完成 LightControlNetPipeline 4 图×50 步验证生成），零后端回退。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 未验证 | 全部配置未验证 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:boft-controlnet:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="boft-dreambooth"></a>

## BOFT DreamBooth 微调

上游示例: [`examples/boft_dreambooth`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/boft_dreambooth)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | 在 RTX 4090 上使用 Jittor 85f71db14 与 Diffusers 0.34.0 运行原版 boft_dreambooth/train_dreambooth.py（SD1.5、128x128、BOFT block_size 8、单因子模式、gradient_checkpointing、离线屏蔽 wandb 登录、2 步 FP32 训练），零后端回退。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 未验证 | 全部配置未验证 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:boft-dreambooth:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="cartridge-self-study"></a>

## Cartridge 自学习

上游示例: [`examples/cartridge_self_study`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/cartridge_self_study)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | 在 RTX 4090 上使用 Jittor 85f71db14 完整运行原版 Cartridge synthesize.py 与 train_distill.py（Qwen/Qwen2.5-0.5B，4 条合成样本、2 步蒸馏），零后端回退。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 未验证 | 全部配置未验证 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:cartridge-self-study:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="causal-language-modeling"></a>

## 因果语言建模

上游示例: [`examples/causal_language_modeling`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/causal_language_modeling)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | 在 RTX 4090 上使用 Jittor 85f71db14 运行原版 peft_prompt_tuning_clm.ipynb（bigscience/bloomz-560m 与本地缓存 ought/raft twitter_complaints Parquet，主进程映射数据集，完整 50 轮 Prompt Tuning、评估、本地保存重载与生成），零后端回退。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 未验证 | 全部配置未验证 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:causal-language-modeling:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="conditional-generation"></a>

## 条件生成

上游示例: [`examples/conditional_generation`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/conditional_generation)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | 在 RTX 4090 上使用 Jittor 85f71db14 运行原版 conditional_generation/peft_adalora_seq2seq.py（facebook/bart-base 与 Twitter Financial News Sentiment），完整完成 8 轮 AdaLoRA 动态 rank 分配（kthvalue）、评估、保存重载与生成，零后端回退。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 未验证 | 全部配置未验证 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:conditional-generation:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="corda-finetuning"></a>

## CorDA 微调

上游示例: [`examples/corda_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/corda_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | 在 RTX 4090 上使用 Jittor bdc5c9647 完整运行原版 corda_finetuning 两阶段流程：preprocess.py（Qwen/Qwen2.5-0.5B、wikitext2 8 样本校准、r=8、启用 torch.use_deterministic_algorithms(True)）及 corda_finetuning.py（yahma/alpaca-cleaned、2 步 CorDA 微调并保存适配器），零后端回退。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 未验证 | 全部配置未验证 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:corda-finetuning:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="cpt-finetuning"></a>

## CPT 微调

上游示例: [`examples/cpt_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/cpt_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | 在 RTX 4090 上使用 Jittor 85f71db14 运行原版 cpt_train_and_inference.ipynb（bigscience/bloom-1b7 与 GLUE SST-2，5 轮 500 步 CPT 微调与 100 条验证评估），零后端回退。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 未验证 | 全部配置未验证 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:cpt-finetuning:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="deft-dreambooth"></a>

## DEFT DreamBooth 微调

上游示例: [`examples/deft_dreambooth`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/deft_dreambooth)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | 在 RTX 4090 上使用 Jittor 85f71db14 与 Diffusers 0.34.0 运行原版 deft_dreambooth/train_dreambooth.py（SD1.5、128x128、DeFT rank 8、2 步 FP32 训练），零后端回退。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 未验证 | 全部配置未验证 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:deft-dreambooth:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="deft-finetuning"></a>

## DEFT 微调

上游示例: [`examples/deft_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/deft_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | 在 RTX 4090 上使用 Jittor 85f71db14 运行原版 deft_finetuning.py（tiny-random-LlamaForCausalLM 与本地 Alpaca 样本），零后端回退。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 未验证 | 全部配置未验证 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:deft-finetuning:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="delora-finetuning"></a>

## DeLoRA 微调

上游示例: [`examples/delora_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/delora_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | 在 RTX 4090 上使用 Jittor 85f71db14 与 tensorboardX 运行原版 delora_finetuning.py（tiny-random-LlamaForCausalLM 与本地 Alpaca 样本），完成训练与适配器保存，零后端回退。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 未验证 | 全部配置未验证 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:delora-finetuning:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="dora-finetuning"></a>

## DoRA 微调

上游示例: [`examples/dora_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/dora_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | 在 RTX 4090 上使用 Jittor 85f71db14 运行原版 dora_finetuning.py（tiny-random-LlamaForCausalLM 与本地 Alpaca 样本，启用 DoRA），零后端回退。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 未验证 | 全部配置未验证 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:dora-finetuning:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="ephemeral-gpu-offloading"></a>

## Ephemeral GPU offloading 示例

上游示例: [`examples/ephemeral_gpu_offloading`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/ephemeral_gpu_offloading)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | 在 RTX 4090 上使用 Jittor 85f71db14 运行原版 load_with_dora.py --ephemeral_gpu_offload（tiny-random-LlamaForCausalLM 与真实 DoRA 权重），零后端回退。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 未验证 | 全部配置未验证 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:ephemeral-gpu-offloading:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="evaluation"></a>

## 评估

上游示例: [`examples/evaluation`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/evaluation)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | 在 RTX 4090 上使用 Jittor bdc5c9647 完整运行原版 lora-lm-eval.ipynb（bert-base-cased、stanfordnlp/imdb 全 5 轮 3,910 步 LoRA 微调，以及微调前后在 HellaSwag 全量 10,042 条样本上的 lm-eval 评测，指定 [CLS] 前缀 token），零后端回退。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 未验证 | 全部配置未验证 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:evaluation:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="feature-extraction"></a>

## 特征提取

上游示例: [`examples/feature_extraction`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/feature_extraction)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | 在 RTX 4090 上使用 Jittor 85f71db14 运行原版 peft_lora_embedding_semantic_search.py（tiny-random-bert 与 smangrul/amazon_esci --sanity_test，2 步训练与评估），零后端回退。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 未验证 | 全部配置未验证 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:feature-extraction:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="fp4-finetuning"></a>

## fp4 微调

上游示例: [`examples/fp4_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/fp4_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | 在 RTX 4090 上使用 Jittor 85f71db14 与 bitsandbytes 0.50.2 运行原版 finetune_fp4_opt_bnb_peft.py（facebook/opt-350m、4-bit NF4 双量化、Abirate/english_quotes 20 步训练与推理生成），零后端回退。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 未验证 | 全部配置未验证 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:fp4-finetuning:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="frod-finetuning"></a>

## FROD 微调

上游示例: [`examples/frod_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/frod_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | 在 RTX 4090 上使用 Jittor 85f71db14 运行原版 frod_text_classification.py（roberta-base 与 GLUE SST-2，4 步更新），稀疏 COO coalesce 与 FRoD 微调零后端回退通过。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 未验证 | 全部配置未验证 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:frod-finetuning:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="glora-finetuning"></a>

## GLoRA 微调

上游示例: [`examples/glora_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/glora_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | 在 RTX 4090 上使用 Jittor 85f71db14 运行原版 glora_finetuning.py（tiny-random-LlamaForCausalLM 与本地 Alpaca 样本），零后端回退。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 未验证 | 全部配置未验证 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:glora-finetuning:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="gralora-finetuning"></a>

## GraLoRA 微调

上游示例: [`examples/gralora_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/gralora_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | 在 RTX 4090 上使用 Jittor 85f71db14 运行原版 gralora_finetuning.py（tiny-random-LlamaForCausalLM 与本地 Alpaca 样本），零后端回退。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 未验证 | 全部配置未验证 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:gralora-finetuning:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="hira-finetuning"></a>

## HiRA 微调

上游示例: [`examples/hira_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/hira_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | 在 RTX 4090 上使用 Jittor 85f71db14 运行原版 hira_finetuning.py（tiny-random-LlamaForCausalLM 与本地 Alpaca 样本），零后端回退。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 未验证 | 全部配置未验证 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:hira-finetuning:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="hra-dreambooth"></a>

## HRA DreamBooth 微调

上游示例: [`examples/hra_dreambooth`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/hra_dreambooth)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | 在 RTX 4090 上使用 Jittor bdc5c9647 与 Diffusers 0.34.0 运行原版 hra_dreambooth/train_dreambooth.py（SD1.5、128x128、HRA rank 8、--report_to none、2 步 FP32 训练），零后端回退。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 未验证 | 全部配置未验证 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:hra-dreambooth:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="image-classification"></a>

## 图像分类

上游示例: [`examples/image_classification`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/image_classification)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | 在 RTX 4090 上使用 Jittor 85f71db14 与 timm 1.0.31 运行原版 image_classification_timm_peft_lora.ipynb（timm/poolformer_m36.sail_in1k 与官方 Beans 数据集，使用 hf-hub: 前缀适配 timm 1.0 解析并跳过离线 Hub 上传与拉取单元格，完整 10 轮 LoRA 微调与验证），零后端回退。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 未验证 | 全部配置未验证 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:image-classification:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="kasa-finetuning"></a>

## KaSA 微调

上游示例: [`examples/kasa_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/kasa_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | 在 RTX 4090 上使用 Jittor 85f71db14 运行原版 kasa_finetuning.py（tiny-random-LlamaForCausalLM 与 stanfordnlp/imdb 切片，默认开启 gradient_checkpointing，2 步更新），零后端回退。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 未验证 | 全部配置未验证 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:kasa-finetuning:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="lily-finetuning"></a>

## Lily 微调

上游示例: [`examples/lily_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/lily_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | 在 RTX 4090 上使用 Jittor 85f71db14 运行原版 lily_finetuning.py（tiny-random-LlamaForCausalLM 与本地 Alpaca 样本），零后端回退。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 未验证 | 全部配置未验证 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:lily-finetuning:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="loftq-finetuning"></a>

## LoftQ 微调

上游示例: [`examples/loftq_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/loftq_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | 在 RTX 4090 上使用 Jittor 85f71db14 与 bitsandbytes 0.50.2 运行原版 quantize_save_load.py（google-bert/bert-base-uncased、4-bit NF4、rank 16、1 次迭代），完成 LoftQ 量化保存与重载，零后端回退。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 未验证 | 全部配置未验证 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:loftq-finetuning:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="lora-dreambooth"></a>

## LoRA DreamBooth 微调

上游示例: [`examples/lora_dreambooth`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/lora_dreambooth)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | 在 RTX 4090 上使用 Jittor 85f71db14 与 Diffusers 0.34.0 运行原版 lora_dreambooth/train_dreambooth.py（SD1.5、128x128、默认 RandomCrop、LoRA rank 4、2 步 FP32 训练），零后端回退。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 未验证 | 全部配置未验证 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:lora-dreambooth:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="lora-ga-finetuning"></a>

## LoRA GA 微调

上游示例: [`examples/lora_ga_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/lora_ga_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | 在 RTX 4090 上使用 Jittor 85f71db14 运行原版 lora_ga_finetuning.py（gpt2 与 Salesforce/wikitext），完成梯度估计初始化与完整训练，零后端回退。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 未验证 | 全部配置未验证 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:lora-ga-finetuning:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="lorafa-finetune"></a>

## LoRA-FA 微调

上游示例: [`examples/lorafa_finetune`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/lorafa_finetune)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | 在 RTX 4090 上使用 Jittor 85f71db14 运行原版 lorafa_finetuning.py（facebook/opt-125m 与本地数学样本），完成 LoRA-FA 冻结 A 更新 B 训练与保存，零后端回退。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 未验证 | 全部配置未验证 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:lorafa-finetune:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="mica-finetuning"></a>

## MICA 微调

上游示例: [`examples/mica_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/mica_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | 在 RTX 4090 上使用 Jittor 85f71db14 运行原版 mica_finetuning.py（tiny-random-LlamaForCausalLM 与 stanfordnlp/imdb 切片，2 步更新），零后端回退。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 未验证 | 全部配置未验证 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:mica-finetuning:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="miss-finetuning"></a>

## MISS 微调

上游示例: [`examples/miss_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/miss_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | 在 RTX 4090 上使用 Jittor 85f71db14 运行原版 miss_finetuning.py（Qwen/Qwen2.5-0.5B 与 stanfordnlp/imdb 切片，默认开启 gradient_checkpointing，2 步更新），零后端回退。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 未验证 | 全部配置未验证 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:miss-finetuning:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="monteclora-finetuning"></a>

## MonteCLoRA 微调

上游示例: [`examples/monteclora_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/monteclora_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | 在 RTX 4090 上使用 Jittor 85f71db14 运行原版 sequence_classification_finetune_monteclora.py（roberta-base 与 GLUE MRPC），完成 MonteCLoRA CUDA Gamma/Wishart 采样与 1 轮训练验证，零后端回退。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 未验证 | 全部配置未验证 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:monteclora-finetuning:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="multilayer-perceptron"></a>

## 多层感知机

上游示例: [`examples/multilayer_perceptron`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/multilayer_perceptron)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | 在 RTX 4090 上使用 Jittor 85f71db14 运行原版 multilayer_perceptron_lora.ipynb（跳过离线 Hub 上传与拉取单元格），完整执行基线与 LoRA 训练及推理校验，零后端回退。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 未验证 | 全部配置未验证 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:multilayer-perceptron:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="oft-dreambooth"></a>

## OFT DreamBooth 微调

上游示例: [`examples/oft_dreambooth`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/oft_dreambooth)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | 在 RTX 4090 上使用 Jittor 85f71db14 与 Diffusers 0.34.0 运行原版 oft_dreambooth/train_dreambooth.py（SD1.5、128x128、OFT block_size 32、2 步 FP32 训练），零后端回退。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 未验证 | 全部配置未验证 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:oft-dreambooth:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="olora-finetuning"></a>

## OLoRA 微调

上游示例: [`examples/olora_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/olora_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | 在 RTX 4090 上使用 Jittor 85f71db14 运行原版 olora_finetuning.py（facebook/opt-350m 与本地 Alpaca 样本），完成 OLoRA 正交初始化、训练与保存，零后端回退。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 未验证 | 全部配置未验证 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:olora-finetuning:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="paca-finetuning"></a>

## PaCA 微调

上游示例: [`examples/paca_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/paca_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | 在 RTX 4090 上使用 Jittor 85f71db14 运行原版 paca_finetuning.py（tiny-random-LlamaForCausalLM 与本地 Alpaca 样本，2 步更新），零后端回退。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 未验证 | 全部配置未验证 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:paca-finetuning:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="peanut-finetuning"></a>

## PEANUT 微调

上游示例: [`examples/peanut_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/peanut_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | 在 RTX 4090 上使用 Jittor 85f71db14 运行原版 peanut_finetuning.py（tiny-random-LlamaForCausalLM 与本地 Alpaca 样本），零后端回退。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 未验证 | 全部配置未验证 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:peanut-finetuning:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="pissa-finetuning"></a>

## PiSSA 微调

上游示例: [`examples/pissa_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/pissa_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | 在 RTX 4090 上使用 Jittor 85f71db14 运行原版 pissa_finetuning.py（Qwen/Qwen2.5-0.5B 与 stanfordnlp/imdb 切片，2 步更新），零后端回退。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 未验证 | 全部配置未验证 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:pissa-finetuning:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="psoft-finetuning"></a>

## PSoft 微调

上游示例: [`examples/psoft_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/psoft_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | 在 RTX 4090 上使用 Jittor 85f71db14 与 trl 0.29.1 运行原版 psoft_finetuning.py（tiny-random-LlamaForCausalLM 与 stanfordnlp/imdb 切片，2 步更新），零后端回退。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 未验证 | 全部配置未验证 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:psoft-finetuning:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="pvera"></a>

## PVERA 示例

上游示例: [`examples/pvera`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/pvera)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | 在 RTX 4090 上使用 Jittor 85f71db14 运行原版 confidence_interval_generation.py（facebook/dinov2-base 与官方 Beans 数据集），LazyLinear、Tensor.mode 与 PVeRA 置信区间推理全流程通过且零后端回退。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 未验证 | 全部配置未验证 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:pvera:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="randlora-finetuning"></a>

## RandLoRA 微调

上游示例: [`examples/randlora_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/randlora_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | 在 RTX 4090 上使用 Jittor 85f71db14 运行原版 randlora_finetuning.py（tiny-random-LlamaForCausalLM 与本地 Alpaca 样本），零后端回退。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 未验证 | 全部配置未验证 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:randlora-finetuning:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="road-finetuning"></a>

## RoAd 微调

上游示例: [`examples/road_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/road_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | 在 RTX 4090 上使用 Jittor 85f71db14 运行原版 road_finetuning.py（facebook/opt-125m 与本地 Alpaca 样本），零后端回退。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 未验证 | 全部配置未验证 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:road-finetuning:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="sequence-classification"></a>

## 序列分类

上游示例: [`examples/sequence_classification`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/sequence_classification)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | 在 RTX 4090 上使用 Jittor 85f71db14 运行原版 peft_no_lora_accelerate.py（tiny-random-bert 与 GLUE MRPC，1 轮 P-Tuning 训练与评估），零后端回退。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 未验证 | 全部配置未验证 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:sequence-classification:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="sft"></a>

## SFT

上游示例: [`examples/sft`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/sft)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | 在 RTX 4090 上使用 Jittor 85f71db14 运行原版 examples/sft/train.py（tiny-random-gpt2 与 openassistant-guanaco，2 步 LoRA SFT），零后端回退。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 未验证 | 全部配置未验证 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:sft:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="shadow-finetuning"></a>

## Shadow 微调

上游示例: [`examples/shadow_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/shadow_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | 在 RTX 4090 上使用 Jittor 85f71db14 运行原版 shadow_finetuning.py（tiny-random-gpt2，2 步训练、重载生成与独立模型保存），零后端回退。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 未验证 | 全部配置未验证 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:shadow-finetuning:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="shira-finetuning"></a>

## ShiRA 微调

上游示例: [`examples/shira_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/shira_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | 在 RTX 4090 上使用 Jittor 85f71db14 运行原版 shira_finetuning.py（facebook/opt-125m 与本地 Alpaca 样本），完成训练、评估、保存与适配器重载，零后端回退。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 未验证 | 全部配置未验证 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:shira-finetuning:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="stable-diffusion"></a>

## Stable Diffusion

上游示例: [`examples/stable_diffusion`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/stable_diffusion)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | 在 RTX 4090 上使用 Jittor 85f71db14、Diffusers 0.34.0 与 tensorboardX 运行原版 stable_diffusion/train_dreambooth.py loha（SD1.5、128x128、2 步 FP32 训练并写出 TensorBoard 事件），零后端回退。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 未验证 | 全部配置未验证 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:stable-diffusion:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="supertuning-finetuning"></a>

## SuperTuning 微调

上游示例: [`examples/supertuning_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/supertuning_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | 在 RTX 4090 上使用 Jittor 85f71db14 运行原版 supertuning_finetuning.py（tiny-random-LlamaForCausalLM 与本地 Alpaca 样本），完成单轮训练与适配器保存，零后端回退。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 未验证 | 全部配置未验证 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:supertuning-finetuning:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="token-classification"></a>

## 词元分类

上游示例: [`examples/token_classification`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/token_classification)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | 在 RTX 4090 上使用 Jittor 85f71db14 运行原版 peft_lora_ner.ipynb（bert-base-cased 与完整 CoNLL-2003 数据集，5 轮 2195 步 LoRA NER 微调、seqeval 评估、本地保存重载与实体识别推理，跳过离线 Hub 登录与上传），零后端回退。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 未验证 | 全部配置未验证 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:token-classification:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="unilora-finetuning"></a>

## UniLoRA 微调

上游示例: [`examples/unilora_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/unilora_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | 在 RTX 4090 上使用 Jittor 85f71db14 运行原版 unilora_finetuning.py（tiny-random-LlamaForCausalLM 与 stanfordnlp/imdb 切片，默认开启 gradient_checkpointing，2 步更新），零后端回退。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 未验证 | 全部配置未验证 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:unilora-finetuning:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="waveft-finetuning"></a>

## WaveFT 微调

上游示例: [`examples/waveft_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/waveft_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | 在 RTX 4090 上使用 Jittor 85f71db14 运行原版 waveft_finetuning.py（facebook/opt-125m 与本地 Alpaca 样本），零后端回退。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 未验证 | 全部配置未验证 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:waveft-finetuning:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="kappatune"></a>

## KappaTune 示例

上游示例: [`examples/KappaTune`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/KappaTune)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | 原版脚本要求完整 Mixtral-8x7B-Instruct 权重（离线缓存未包含完整分片），保持阻塞。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 未验证 | 全部配置未验证 |

<a id="arrow-multitask"></a>

## Arrow 多任务

上游示例: [`examples/arrow_multitask`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/arrow_multitask)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | 原版脚本依赖 microsoft/Phi-3-mini-4k-instruct 及 13 个远端任务/通用 Hub 适配器，离线缓存未齐备，保持阻塞。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 未验证 | 全部配置未验证 |

<a id="bdlora-finetuning"></a>

## bdlora 微调

上游示例: [`examples/bdlora_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/bdlora_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | 原版 notebook 依赖受限访问模型 meta-llama/Llama-3.2-1B（未在离线缓存中提供），保持阻塞。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 未验证 | 全部配置未验证 |

<a id="dna-language-models"></a>

## DNA 语言模型

上游示例: [`examples/dna_language_models`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/dna_language_models)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | 原版 notebook 依赖 gagneurlab/SpeciesLM 与 InstaDeepAI/nucleotide_transformer_downstream_tasks（未在离线缓存中提供），保持阻塞。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 未验证 | 全部配置未验证 |

<a id="eva-finetuning"></a>

## EVA 微调

上游示例: [`examples/eva_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/eva_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | 原版脚本依赖受限访问模型 meta-llama/Llama-3.1-8B（未在离线缓存中提供），保持阻塞。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 未验证 | 全部配置未验证 |

<a id="int8-training"></a>

## int8 训练

上游示例: [`examples/int8_training`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/int8_training)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | 原版 notebook 固定使用 facebook/opt-6.7b 与 8-bit 量化（本地离线缓存未含该 6.7B 权重），保持阻塞。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 未验证 | 全部配置未验证 |

<a id="lora-finetuning-transformer-engine"></a>

## LoRA finetuning transformer engine 示例

上游示例: [`examples/lora_finetuning_transformer_engine`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/lora_finetuning_transformer_engine)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | 上游示例依赖 NVIDIA TransformerEngine 原生扩展（transformer_engine），当前通用 Jittor CUDA 环境不含该专有扩展，保持阻塞。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 未验证 | 全部配置未验证 |

<a id="multi-adapter-examples"></a>

## 多适配器

上游示例: [`examples/multi_adapter_examples`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/multi_adapter_examples)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | 原版示例依赖远端 Hub 适配器 smangrul/tinyllama_lora_*（未在离线缓存中提供），保持阻塞。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 未验证 | 全部配置未验证 |

<a id="orthogonal-subspace-learning"></a>

## orthogonal subspace learning 示例

上游示例: [`examples/orthogonal_subspace_learning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/orthogonal_subspace_learning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | 原版脚本依赖 metaeval/num-glue 数据集（远端镜像返回 404 且离线缓存缺失），保持阻塞。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 未验证 | 全部配置未验证 |

<a id="poly"></a>

## Poly 多适配器

上游示例: [`examples/poly`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/poly)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | 原版脚本固定使用 google/flan-t5-xl 并在 SuperGLUE 测试集标签为 -1 的路径上需要上游外部资产，离线环境保持阻塞。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 未验证 | 全部配置未验证 |

<a id="qalora-finetuning"></a>

## QALoRA 微调

上游示例: [`examples/qalora_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/qalora_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | 上游示例依赖 AutoGPTQ / GPTQModel 原生 PyTorch CUDA 量化扩展，不适用于纯 Jittor 后端，保持阻塞。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 未验证 | 全部配置未验证 |

<a id="semantic-segmentation"></a>

## 语义分割

上游示例: [`examples/semantic_segmentation`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/semantic_segmentation)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | 上游 notebook 将 SegFormer 的 LoRA target_modules 写为 ["q_proj", "v_proj"]（实际层名为 query/value），不修改上游文件时无法匹配适配器层，保持阻塞。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 未验证 | 全部配置未验证 |

<a id="xlora"></a>

## X-LoRA

上游示例: [`examples/xlora`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/xlora)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | 上游示例使用基于 Rust 的 mistralrs 推理运行时而非 Python PEFT 训练入口，保持阻塞。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 未验证 | 全部配置未验证 |
