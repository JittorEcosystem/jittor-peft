# 验证记录

[中文](validation.md) · [English](validation.en.md)

章节顺序与支持表一致。每节列出设备状态、验证范围、运行证据和阻塞原因。

[功能与芯片支持](support.md) · [验收与复现方法](testing.md)

<a id="unit-tests"></a>

## 上游单测

已记录 host：14 项通过、0 项跳过（`python tools/run_host_tests.py`）。仅 pin、任务/范围模型、上游快照与打包契约，不是设备验收。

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

<a id="alora-finetuning"></a>

## ALoRA 微调

上游示例: [`examples/alora_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/alora_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | 单张 RTX 4090 上完成上游 ALoRA 两步训练并保存适配器。使用 tiny-random-LlamaForCausalLM 与 24 条本地训练样本。同一适配器在上游 model_inference 中完成 CUDA 生成。模型、输入 token、生成 token 均在 CUDA，两个阶段后端回退均为 0。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 官方 aLoRA 脚本在固定框架版本上因 Trainer 缺少 torch.npu.manual_seed_all 退出。候选 b3eb2b387c31ae591d7846750be8107ce3f06919 修复了 Ascend 行掩码赋值。使用 tiny Llama 和四条合成训练样本时，官方 FP16 配置的梯度范数为 NaN，保存并重载适配器后，默认生成在 160 秒时限内未结束。将本地脚本改为 FP32、取消预热并限制为生成 3 个 token 后，完成一次优化更新、适配器保存和重载以及生成，CPU 回退为零，退出码为 0。配齐相同 Transformers、Accelerate 和 Datasets 版本的原生 torch_npu 对照生成了相同的三 token 文本，两侧梯度范数不同。原生 FP16 对照在首次优化更新因 Adam.step 不接受 grad_scaler 参数退出。 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:alora-finetuning:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="beft-finetuning"></a>

## BeFT 微调

上游示例: [`examples/beft_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/beft_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | 锁定版本 Jittor 在单张 RTX 4090 上运行原版 BEFT 脚本，使用 mT0-small 和 Financial PhraseBank all-agree，完成一轮 500 条训练样本（63 批）和全部 159 条验证样本（20 批）。验证损失 0.76252，24 个可训练张量均为有限值，JT_NO_FUSE=1，后端回退 0 次。作业 195716。 [验证记录](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7045986920) |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 固定框架离线运行原始 BEFT 脚本时，首个数据集加载调用因缺少本地 Financial PhraseBank 缓存而退出。候选 4952e8ee2e43d18ebe8201e2322e5fe754622baf 用本地脚本副本、随机初始化的 tiny MT5 和 15 条合成语句，在单张 Ascend 910B3 上完成两次更新和一次评估。相同权重、分割和训练配置的原生 torch_npu 对照也通过。两侧均确认参数位于 NPU。候选与原生训练损失分别为 23.8275 和 23.8453，评估损失分别为 25.7028 和 25.6819。随后使用原示例的 mt0-small（8116a34237e19160ec003147e758f065876d95f0）和 Financial PhraseBank 5768 配置（c9e6cd6b3a367dd6a5b9043745ecc2c8b292571b）。两项文件经 SHA-256 校验。脚本副本使用本地资产并固定数据划分种子，在同一候选上完成 500 条训练样本的 63 次更新和 159 条验证样本的评估，训练和评估损失为 2.2429 和 0.7806。原生 torch_npu 使用同一数据划分完成全部批次，损失为 2.3068 和 0.7989。两次运行保留脚本的默认训练批次随机顺序。另一次关闭批次洗牌的对拍中，候选与原生训练损失分别为 2.3173 和 2.3276，评估损失分别为 0.8310 和 0.8381。固定框架跳过加载前的随机初始化后，首个训练批次因 ACL 缺少 unary/conj 变体触发回退错误。 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:beft-finetuning:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="causal-language-modeling"></a>

## 因果语言建模

上游示例: [`examples/causal_language_modeling`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/causal_language_modeling)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | 固定 Jittor 在 RTX 4090 上运行 BLOOMZ-560m 和 RAFT Twitter Complaints 的三个官方 notebook。Prefix、Prompt 和 LayerNorm Tuning 各完成 50 轮及 350 个训练批次，按原 notebook 在训练集上执行验证，并各完成 adapter 本地保存、重载和生成。训练进程使用原始 Parquet 的本地缓存，保存的 adapter 均为有限值，CUDA 回退 0 次。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 在固定 Jittor 的 Ascend 910B3 环境运行官方 peft_lora_clm_accelerate_ds_zero3_offload.py，缺少 torch.npu.manual_seed_all 并触发 AttributeError，退出码为 1。 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:causal-language-modeling:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="cpt-finetuning"></a>

## CPT 微调

上游示例: [`examples/cpt_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/cpt_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | 单张 RTX 4090 上执行原始 CPT notebook 的 11 个代码单元。使用 BLOOM-1b7 和 SST-2 完成原配方的五轮共 500 步训练，并在 notebook 的 quick_review 配置下评估前 100 条验证样本，得到 88.0% 准确率。后端回退 0 次。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 在固定 Jittor 的 Ascend 910B3 环境离线复验 cpt_train_and_inference.ipynb 中的资产加载，bigscience/bloom-1b7 的分词器未命中本地缓存。 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:cpt-finetuning:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="deft-finetuning"></a>

## DEFT 微调

上游示例: [`examples/deft_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/deft_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | 官方 DEFT 脚本以 tiny Llama 和 56 条训练、8 条测试的合成输入在 RTX 4090 上完成一轮、4 次迭代，优化器更新 4 次。保存的 adapter 权重均为有限值，loss 10.3965，后端回退 0 次。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 本地候选 39c0109549ae437356ba073c5b1a008674506bf3 在 1 张 Ascend 910B3 上运行官方 DEFT 脚本。使用两层 tiny Llama 的 q_proj、4 条合成训练记录和 2 条验证记录，完成一轮训练和一次优化更新，保存适配器与随机状态检查点。禁止后端回退，退出码为 0。集成固定版本的验收仍待完成。 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:deft-finetuning:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="dora-finetuning"></a>

## DoRA 微调

上游示例: [`examples/dora_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/dora_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | 官方非量化 DoRA 脚本在 RTX 4090 上用 tiny Llama 和 56 条合成训练样本完成一轮，启用 DoRA 和 FP16。4 个训练步中，梯度缩放器因首步溢出跳过一次更新，随后完成 3 次有限优化器更新。6 个 adapter 张量均为有限值，两个零初始化的 B 权重已更新，CUDA 回退 0 次。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 候选 d241a7b9f 在单张 Ascend 910B3 运行官方 DoRA 脚本。使用两层 tiny Llama 的 q_proj 和四条合成样本，完成一次优化更新及适配器保存，禁止后端回退，退出码为 0。固定集成版本仍待复验。 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:dora-finetuning:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="ephemeral-gpu-offloading"></a>

## Ephemeral GPU offloading 示例

上游示例: [`examples/ephemeral_gpu_offloading`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/ephemeral_gpu_offloading)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | 在单张 RTX 4090 上，锁定框架 f0e862552 使用官方 Hermes-2-Pro-Mistral-7B 和 DoRA 权重完成原版 load_with_dora.py --ephemeral_gpu_offload。Jittor 和原生对照各执行 224 次 CUDA 范数计算，加载后参数回到 CPU，672 个 adapter 张量逐值一致，Jittor 后端回退 0 次。锁定版 PEFT 加载耗时 10,812 秒，早先的一小时作业在 CPU 初始化阶段超时。作业 197163、197044。 [验证记录](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7063564845) |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 在固定 Jittor 的 Ascend 910B3 环境中，离线运行官方 load_with_dora.py 时，加载 NousResearch/Hermes-2-Pro-Mistral-7B 的模型文件因本地缓存缺失而退出，退出码为 1。 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:ephemeral-gpu-offloading:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="evaluation"></a>

## 评估

上游示例: [`examples/evaluation`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/evaluation)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | 锁定 Jittor 在一张 RTX 4090 上完成本地 BERT 评估流程。显式指定 bert-base-cased 的 [CLS] 前缀（ID 101）并用同一 IMDb 数据集的规范离线标识 stanfordnlp/imdb。HellaSwag 在训练前和本地 adapter 重载后各评 10,042 条，IMDb 使用全部 25,000 条训练和 25,000 条验证，五轮 3,910 次更新。IMDb 验证准确率 92.456%（原生 Torch 92.532%），重载后 HellaSwag 原始准确率 24.9950%、长度归一准确率 24.7660%。50 个 adapter 张量均有限，CUDA 回退 0 次。原版隐式 EOS 前缀在原生 Torch 和两版 Jittor 均因 tokenizer 缺少 EOS 而失败。作业 196447、196448。 [完整配对验证](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7056396368) [隐式前缀复现](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7055134197) |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 在固定 Jittor 的 Ascend 910B3 环境离线复验 lora-lm-eval.ipynb 中的资产加载，bert-base-cased 的模型配置未命中本地缓存。 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:evaluation:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="feature-extraction"></a>

## 特征提取

上游示例: [`examples/feature_extraction`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/feature_extraction)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | 固定 Jittor 在 RTX 4090 以 tiny BERT 和缓存的 Amazon ESCI 数据运行官方语义检索脚本的默认全参数分支。完成两步和验证，ROC AUC 0.5580。权重为有限值，85 个张量与初始值不同，后端回退 0 次。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 在固定 Jittor 的 Ascend 910B3 环境离线运行官方 peft_lora_embedding_semantic_search.py，加载 intfloat/e5-large-v2 时因本地缓存缺少模型配置或 tokenizer 文件而退出，退出码为 1。 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:feature-extraction:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="glora-finetuning"></a>

## GLoRA 微调

上游示例: [`examples/glora_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/glora_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | 官方 GLoRA 脚本以 tiny Llama 和 56 条训练、8 条测试的合成输入在 RTX 4090 上完成一轮、52 次迭代，优化器更新 52 次。保存的 adapter 权重均为有限值，loss 10.4070，后端回退 0 次。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 在 Ascend 910B3 上，用两层 tiny Llama 的 q_proj 和四条本地合成记录运行官方脚本。加入设置种子的接口后，训练和评估完成，Trainer 写检查点时缺少 torch.npu.random.get_rng_state。将候选提交 9bbffeff19a6fa8bb2c345f4d07c123bfafd3325 的 NPU 随机状态接口应用到固定运行时后，以零回退完成两步训练、评估、保存检查点及重载适配器，退出码为 0。 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:glora-finetuning:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="gralora-finetuning"></a>

## GraLoRA 微调

上游示例: [`examples/gralora_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/gralora_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | 官方 GraLoRA 脚本以 tiny Llama 和 56 条训练、8 条测试的合成输入在 RTX 4090 上完成一轮、四步。保存的 adapter 权重均为有限值，初始为零的参数发生更新，loss 10.3964，后端回退 0 次。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 本地候选 112755ab1a41ab5153521ba081bf25e3b8610560 的注意力和矩阵乘修复 在 1 张 Ascend 910B3 上运行官方 GraLoRA 脚本。使用两层 tiny Llama 的 q_proj、4 条合成训练记录和 2 条验证记录，完成一轮训练和一次优化更新，保存适配器与随机状态检查点。禁止后端回退，退出码为 0。集成固定版本的验收仍待完成。 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:gralora-finetuning:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="hira-finetuning"></a>

## HiRA 微调

上游示例: [`examples/hira_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/hira_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | 官方 HiRA 脚本以 tiny Llama 和 56 条训练、8 条测试的合成输入在 RTX 4090 上完成一轮、52 次迭代，优化器更新 52 次。保存的 adapter 权重均为有限值，loss 10.4070，后端回退 0 次。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 官方 HiRA 脚本在固定框架版本上完成模型加载和数据分词，随后 Transformers Trainer 初始化因缺少 torch.npu.manual_seed_all 停止，退出码为 1。候选 3aab00449f221dfe5924fa739a11e98fab68c23d 在单张 Ascend 910B3 上用两层 tiny Llama 的 q_proj 和四条合成样本完成两次优化更新、评估、适配器保存和重载，CPU 回退为零，退出码为 0。 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:hira-finetuning:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="kasa-finetuning"></a>

## KaSA 微调

上游示例: [`examples/kasa_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/kasa_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | 单张 RTX 4090，使用 tiny-random-LlamaForCausalLM 与 IMDB 训练集前 1%，执行 KaSA 上游脚本 2 步并保存 adapter。训练 loss 10.3671，后端回退 0 次。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 本地候选 3aab00449f221dfe5924fa739a11e98fab68c23d 在单张 Ascend 910B3 上使用 TRL 1.2.0、两层 tiny Llama 和四条合成样本，关闭梯度检查点后，原始上游训练脚本完成两次更新并保存适配器，CPU 回退为零。固定版本使用相同训练参数时，Trainer 初始化因缺少 torch.npu.manual_seed_all 退出，退出码为 1。候选版本使用默认配置时在首次前向触发非重入梯度检查点未实现错误。 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:kasa-finetuning:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="lily-finetuning"></a>

## Lily 微调

上游示例: [`examples/lily_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/lily_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | 官方 Lily 脚本以 tiny Llama 和 56 条训练、8 条测试的合成输入在 RTX 4090 上完成一轮、4 次迭代，优化器更新 3 次。保存的 adapter 权重均为有限值，loss 10.3964，后端回退 0 次。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 本地候选 112755ab1a41ab5153521ba081bf25e3b8610560 在 1 张 Ascend 910B3 上运行官方 Lily 脚本。使用两层 tiny Llama 的 q_proj、4 条合成训练记录和 2 条验证记录，完成一轮训练和一次优化更新，保存适配器与随机状态检查点。禁止后端回退，退出码为 0。集成固定版本的验收仍待完成。 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:lily-finetuning:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="mica-finetuning"></a>

## MICA 微调

上游示例: [`examples/mica_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/mica_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | 单张 RTX 4090，使用 tiny-random-LlamaForCausalLM 与 IMDB 训练集前 1%，执行 MICA 上游脚本 2 步并保存 adapter。训练 loss 10.3525，后端回退 0 次。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 本地候选 3aab00449f221dfe5924fa739a11e98fab68c23d 在单张 Ascend 910B3 上使用 TRL 1.2.0、两层 tiny Llama 和四条合成样本，关闭梯度检查点后，原始上游训练脚本完成两次更新并保存适配器。MiCA 的 SVD 初始化使用框架的主机 NumPy 回调。固定版本使用相同训练参数时，Trainer 初始化因缺少 torch.npu.manual_seed_all 退出，退出码为 1。候选版本使用默认配置时在首次前向触发非重入梯度检查点未实现错误。使用候选 d1876c79328d1c4c6f223a2b5632035cc8a7b739 禁用 NumPy SVD 后，原脚本仍在初始化适配器时触发主机 SVD 调用，本地副本将模型加载位置显式设为 npu:0，并关闭梯度检查点。该配置在禁用 NumPy SVD 的情况下完成设备端初始化、两次更新和适配器保存。 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:mica-finetuning:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="miss-finetuning"></a>

## MISS 微调

上游示例: [`examples/miss_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/miss_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | 锁定 Jittor 在单张 RTX 4090 上执行原版 MiSS 脚本。Qwen2.5-0.5B 在默认 IMDb train[:1%] 的 250 条样本上训练一轮，序列长度 128，完成 63 次更新和 31,265 个 token。保存 168 个有限、非零的适配器张量，训练损失 3.27265，后端回退 0 次。作业 195786。 [验证记录](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7046966379) |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 本地候选 3aab00449f221dfe5924fa739a11e98fab68c23d 在单张 Ascend 910B3 上使用 TRL 1.2.0、两层 tiny Llama 和四条合成样本，关闭梯度检查点后，原始上游训练脚本完成两次更新并保存适配器，CPU 回退为零。固定版本使用相同训练参数时，Trainer 初始化因缺少 torch.npu.manual_seed_all 退出，退出码为 1。 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:miss-finetuning:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="multilayer-perceptron"></a>

## 多层感知机

上游示例: [`examples/multilayer_perceptron`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/multilayer_perceptron)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | 锁定 Jittor 在 RTX 4090 上完成原版 MLP 的本地训练、LoRA 导出与重载。使用原版 2,000 隐藏宽度和 800/200 数据划分，原模型与 LoRA 各训练 30 轮、390 次更新。4 个冻结参数不变，6 个 adapter 张量更新且有限。将同一基座和 adapter 交给原生 Torch 重载，1,000 条输入的 2,000 个输出逐元素一致，Jittor CUDA 回退 0 次。Hub 发布及删除仍待验。作业 196425、196446。 [配对验证](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7055104813) |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 通过 | 使用官方 notebook 的自带合成数据和 MLP，在单张 Ascend 910B3 分别完成基线和 LoRA 的一轮训练与评估。把 Hub 单元替换为本地适配器保存和重载，确认两次预测在 Ascend 上一致，CPU 回退为零。 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:multilayer-perceptron:cuda`（`python tools/run_upstream_tests.py` 生成）。

运行记录见 [support/results.json](../support/results.json) 中的 `example:multilayer-perceptron:ascend`（`python tools/run_upstream_tests.py` 生成）。

<a id="olora-finetuning"></a>

## OLoRA 微调

上游示例: [`examples/olora_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/olora_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | 精确锁定版通过原脚本的 device_map=cuda:0 与 data_path 选项，在一张 RTX 4090 上完成原版 OPT-350M 和全部 Alpaca-cleaned 数据的 FP16 本地训练与保存。51,744 条训练和 16 条评估，批量 16，序列长度上限 256，1 轮 3,234 次更新。388 个 QR 初始化后的冻结参数逐个不变，96 个 adapter 张量均有更新且有限，CUDA 回退 0 次。原版自动设备选择会留在 CPU；实测选项指向同一份完整官方 JSON。作业 196688。 [完整实测](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7057660131) 同一锁定版训练的 adapter 在锁定 Jittor 和原生 Torch 上重载，16 条留出指令全部选择相同的下一 token。804,352 个 logits 最大绝对差 0.03437614，CUDA 回退 0 次。作业 196768、196769。 [同权重重载复验](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7057796402) |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 本地候选 f1b442c10 在单张 Ascend 910B3 上运行官方 OLoRA 脚本。使用两层 tiny Llama 的 q_proj 和四条合成样本，完成 QR 初始化、两次优化更新、评估和适配器保存。禁止后端回退，退出码为 0。该次 QR 初始化使用框架的主机 NumPy 回调。候选 ae41af2d8366510e10cc50f2454bcb2cfc34ae3d 在同一单卡上使用原版脚本的 --device_map npu:0 和 float32，禁用 NumPy QR 与后端回退后完成两次更新、评估和保存。使用相同模型、数据、随机种子和依赖版本的原生 torch_npu 对照也通过。两层 q_proj 保存的适配器 B @ A 权重增量最大绝对差为 1.65e-6，评估损失绝对差为 1.91e-6。固定框架版本运行官方脚本时，在冻结基座参数阶段因参数已成为非叶张量而退出，退出码为 1。 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:olora-finetuning:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="peanut-finetuning"></a>

## PEANUT 微调

上游示例: [`examples/peanut_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/peanut_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | 官方 Peanut 脚本以 tiny Llama 和 56 条训练、8 条测试的合成输入在 RTX 4090 上完成一轮、4 次迭代，优化器更新 3 次。保存的 adapter 权重均为有限值，loss 10.3964，后端回退 0 次。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 本地候选 112755ab1a41ab5153521ba081bf25e3b8610560 的注意力和矩阵乘修复 在 1 张 Ascend 910B3 上运行官方 PEANuT 脚本。使用两层 tiny Llama 的 q_proj、4 条合成训练记录和 2 条验证记录，完成一轮训练和一次优化更新，保存适配器与随机状态检查点。禁止后端回退，退出码为 0。集成固定版本的验收仍待完成。 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:peanut-finetuning:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="pissa-finetuning"></a>

## PiSSA 微调

上游示例: [`examples/pissa_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/pissa_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | 锁定 Jittor 在单张 RTX 4090 上执行原版 PiSSA 脚本，使用默认 PiSSA 初始化和 Qwen2.5-0.5B。默认 IMDb train[:1%] 的 250 条样本完成一轮，序列长度 128，63 次更新和 31,265 个 token。保存 336 个有限、非零的适配器张量，训练损失 3.30957，后端回退 0 次。作业 195809。 [验证记录](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7047071209) |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 本地候选 3aab00449f221dfe5924fa739a11e98fab68c23d 在单张 Ascend 910B3 上使用 TRL 1.2.0、两层 tiny Llama 和四条合成样本，关闭梯度检查点后，原始上游训练脚本完成两次更新并保存适配器。早期 PiSSA 初始化使用主机 NumPy SVD。候选 dcd52b631bf3f352c9f5df5ccff027b8d3def662 支持在 Ascend 上构建对角矩阵。本地副本显式将模型加载到 NPU 并关闭梯度检查点，封住 NumPy SVD 后完成设备端初始化、两次更新和适配器保存。固定版本使用相同训练参数时，Trainer 初始化因缺少 torch.npu.manual_seed_all 退出，退出码为 1。 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:pissa-finetuning:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="randlora-finetuning"></a>

## RandLoRA 微调

上游示例: [`examples/randlora_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/randlora_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | 官方 RandLoRA 脚本以 tiny Llama 和 56 条训练、8 条测试的合成输入在 RTX 4090 上完成一轮、四步。保存的 adapter 权重均为有限值，初始为零的参数发生更新，loss 10.3965，后端回退 0 次。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 使用本地候选 112755ab1a41ab5153521ba081bf25e3b8610560 在 1 张 Ascend 910B3 上运行官方 RandLoRA 示例。两层 tiny Llama 针对 q_proj，使用 4 条本地合成训练记录，完成一轮训练并保存适配器。禁止后端回退，退出码为 0。集成固定版本的验收仍待完成。 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:randlora-finetuning:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="road-finetuning"></a>

## RoAd 微调

上游示例: [`examples/road_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/road_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | 固定 Jittor 版本和 RTX 4090 上，原 RoAD 脚本使用逐字节核验的 OPT-125M safetensors 转换及 56 条训练、8 条测试的合成输入，完成一轮、4 次迭代和 3 次优化器更新。adapter 和优化器状态为有限值，loss 5.7132，回退 0 次。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 使用本地候选 112755ab1a41ab5153521ba081bf25e3b8610560 在 1 张 Ascend 910B3 上运行官方 RoAd 示例。两层 tiny Llama 针对 up_proj，使用 4 条本地合成训练记录，完成一轮训练并保存适配器。禁止后端回退，退出码为 0。集成固定版本的验收仍待完成。 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:road-finetuning:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="sequence-classification"></a>

## 序列分类

上游示例: [`examples/sequence_classification`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/sequence_classification)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | 固定 Jittor 在 RTX 4090 运行原 Accelerate P-Tuning 分类脚本，使用 tiny BERT 和完整 GLUE MRPC，完成一轮、459 个训练批次和 51 个验证批次。F1 0.8122，准确率 0.6838。保存的 prompt adapter 和分类头为有限值，后端回退 0 次。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 在固定 Jittor 的 Ascend 910B3 环境离线复验 Prompt_Tuning.ipynb 中的资产加载，roberta-large 的分词器未命中本地缓存。 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:sequence-classification:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="sft"></a>

## SFT

上游示例: [`examples/sft`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/sft)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | 固定版本 Jittor 在 RTX 4090 上运行原 PEFT/TRL SFT 脚本。使用 tiny-random-GPT2、LoRA c_attn 和完整 9,846 条 Guanaco 训练集，完成一轮、9,846 次优化器更新及 1,243,461 个训练 token。Loss 为 6.8121，adapter 与 Adam 动量张量均为有限值，后端回退 0 次。Slurm 194682。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 在固定 Jittor 的 Ascend 910B3 环境运行官方 train.py --help，缺少 trl 并触发 ModuleNotFoundError，退出码为 1。 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:sft:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="shadow-finetuning"></a>

## Shadow 微调

上游示例: [`examples/shadow_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/shadow_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | 固定 Jittor 在 RTX 4090 以 tiny GPT-2 运行原 Shadow 脚本，完成两步、保存并本地重载 adapter、运行 shadow-only 生成并导出独立模型。两份权重全部为有限值，后端回退 0 次。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 通过 | Ascend 910B3 上用合成 tiny GPT-2 和示例内置文本完成两步训练、适配器重载、生成和独立 shadow 模型保存。启用零回退策略，关闭自动图回放，退出码为 0。启用自动图回放的对照在写出产物后于 aclmdlRIDestroy 触发 SIGSEGV。 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:shadow-finetuning:cuda`（`python tools/run_upstream_tests.py` 生成）。

运行记录见 [support/results.json](../support/results.json) 中的 `example:shadow-finetuning:ascend`（`python tools/run_upstream_tests.py` 生成）。

<a id="token-classification"></a>

## 词元分类

上游示例: [`examples/token_classification`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/token_classification)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | 固定 Jittor 版本在 RTX 4090 上运行官方 BERT LoRA NER notebook，使用完整 CoNLL-2003 数据，完成 5 轮、2195 步，验证 F1 0.9143。adapter 权重均为有限值，已本地重载并在 CUDA 上得到实体识别结果。跳过 Hub 登录和上传，后端回退 0 次。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 在固定 Jittor 的 Ascend 910B3 环境离线复验 peft_lora_ner.ipynb 中的资产加载，conll2003 的数据集未命中本地缓存。 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:token-classification:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="unilora-finetuning"></a>

## UniLoRA 微调

上游示例: [`examples/unilora_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/unilora_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | 单张 RTX 4090，使用 tiny-random-LlamaForCausalLM 与 IMDB 训练集前 1%，执行 UniLoRA 上游脚本 2 步并保存 adapter。训练 loss 10.3525，后端回退 0 次。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 本地候选 3aab00449f221dfe5924fa739a11e98fab68c23d 在单张 Ascend 910B3 上使用 TRL 1.2.0、两层 tiny Llama 和四条合成样本，关闭梯度检查点后，原始上游训练脚本完成两次更新并保存适配器，CPU 回退为零。固定版本使用相同训练参数时，Trainer 初始化因缺少 torch.npu.manual_seed_all 退出，退出码为 1。候选版本使用默认配置时在首次前向触发非重入梯度检查点未实现错误。 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:unilora-finetuning:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="waveft-finetuning"></a>

## WaveFT 微调

上游示例: [`examples/waveft_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/waveft_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 通过 | 锁定 Jittor 在单张 RTX 4090 上执行原版 WaveFT，使用 OPT-125M 和完整 Alpaca-cleaned 数据。默认逆小波变换在 FP32 下运行，覆盖 51,744 条训练样本和 16 条验证样本，完成 3,234 次更新与七次评估。保存 24 个有限适配器张量，训练损失 1.534，后端回退 0 次。作业 195875。 [验证记录](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7048733984) |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 本地候选 ec3a986547e03c6508aba7b05da9ba6a8b93fa3c 在单张 Ascend 910B3 上运行官方 WaveFT 脚本。使用两层 tiny Llama 的 q_proj 和四条合成样本，完成两次优化更新、评估和适配器保存。逆小波重建使用 Ascend 设备端转置卷积。禁止后端回退，退出码为 0。集成固定版本仍待复验。 |

运行记录见 [support/results.json](../support/results.json) 中的 `example:waveft-finetuning:cuda`（`python tools/run_upstream_tests.py` 生成）。

<a id="kappatune"></a>

## KappaTune 示例

上游示例: [`examples/KappaTune`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/KappaTune)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | 原版脚本要求完整 Mixtral-8x7B-Instruct、bitsandbytes NF4 和 BF16 计算。公开配置返回成功并确认有八个专家。已检查缓存缺少完整权重，CUDA 量化加载和训练待验证。 [前置检查记录](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7084882601) |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 在固定 Jittor 的 Ascend 910B3 环境离线运行官方 experiments_kappatune_peft.py，加载 Mixtral-8x7B-Instruct-v0.1 时因本地缓存缺少模型配置或 tokenizer 文件而退出，退出码为 1。 |

<a id="adamss-finetuning"></a>

## AdaMSS 微调

上游示例: [`examples/adamss_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/adamss_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | 在 AdaMSS 文档列出的依赖环境中，Jittor 组合候选使用原版 GLUE 脚本在 RTX 4090 上完成完整 MRPC 两轮训练、918 次更新和 408 条验证样本。Jittor 与原生 PyTorch 的准确率均为 68.38%，F1 均为 0.8122。两边均有 472 个 adapter 参数在 ASA 的第 460 步停止更新、8 个继续至第 918 步。508 个保存张量和 24 个冻结基底通过检查，Jittor 后端回退为 0。作业 195530、195411。 [验证记录](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7043591720) |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 在固定 Jittor 的 Ascend 910B3 环境中，离线运行官方 test_adamss_quick.py 时，加载 uoft-cs/cifar10 的数据集因本地缓存缺失而退出，退出码为 1。 |

<a id="arrow-multitask"></a>

## Arrow 多任务

上游示例: [`examples/arrow_multitask`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/arrow_multitask)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | 精确锁定版在 bitsandbytes 注册处缺少 torch.library.define。兼容扩展候选在 RTX 4090 完成原版三个路线。ARC-Challenge 全部 299 条候选准确率 44.1472%、原生 43.8127%，297 条预测相同。Arrow BoolQ 在相同批量 4 下覆盖全部 3,270 条，候选准确率 79.6636%、原生 80.4281%，3,193 条预测一致。GKS HellaSwag 在相同批量 8 下覆盖全部 10,042 条，候选 73.8797%、原生 73.8000%，9,935 条预测一致。保留 NF4 和原版权重，Arrow 和 GKS 分别使用十个任务 adapter 及十个任务加三个通用 adapter，Jittor CUDA 回退 0 次。作业 196549、196565、196602。 [完整对拍](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7056645304) |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 在固定 Jittor 的 Ascend 910B3 环境离线运行官方 arrow_phi3_mini.py，加载 microsoft/Phi-3-mini-4k-instruct 时因本地缓存缺少模型配置或 tokenizer 文件而退出，退出码为 1。 |

<a id="astra-finetuning"></a>

## ASTRA 微调

上游示例: [`examples/astra_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/astra_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | 原生 Qwen2.5-0.5B 完成 256 条 WikiText-2 校准数据的预处理，再在 1,024 条官方 MetaMathQA 数据上完成 256 次更新，336 个 adapter 张量有限。锁定版的原始 device_map="auto" 把全部 494,032,768 个参数留在 CPU。最小复现表明自动映射选中了 GPU 0，锁定版和集成版均未执行 Tensor.to(device=0) 的迁移。关键字修复候选以原版 auto 加载把全部参数放到 CUDA，完成 256 条校准数据，导出的 336 个 adapter 和 290 个残差张量均有限，CUDA 回退 0 次。 [完整预处理](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7052921264)锁定版使用原生初始化产物的微调已完成 1,024 条训练记录和 256 次更新，全部 336 个 adapter 张量更新且有限。Jittor 与原生损失分别为 0.2298 和 0.2299，Jittor 回退 0 次。 [完整微调](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7053196416) [设备定位](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7052698654) [微调复验](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7052567870) 在原始锁上仅显式指定 CUDA 后，也完成相同 256 条校准数据，导出 336 个有限 adapter 张量和 291 个有限残差条目，回退 0 次。多出的 lm_head.weight 与输入嵌入权重逐元素相同。作业 196190。 [锁定版显式 CUDA](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7053591247) 两边使用同一份 Jittor CUDA 预处理产物，在 1,024 条 MetaMathQA 记录上各完成 256 次更新。336 个 adapter 张量全部更新且有限。微调损失原生 0.2299、Jittor 0.2298，Jittor 回退 0 次。作业 196216、196217。 [从 Jittor 初始化产物的配对微调](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7054488278) 两边还使用同一份 Jittor 微调 adapter 和残差模型在 CUDA 重载，单个固定提示的 16 个贪心生成 token 完全一致，Jittor 回退 0 次。作业 196372、196373。 [同权重重载对拍](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7054760983) Jittor 主线 adf3cd45 在 RTX 4090 通过原版 Astra 的 device_map="auto" 将 494,032,768 个基座参数全部放到 CUDA。两侧从相同的 Astra 初始化权重出发，逐值核对两批输入、标签和掩码后各执行两次更新。两次 loss 均在容差内。全量 logits 的最大绝对差分别为 0.15625 和 0.50390625。每步 8,798,208 个 adapter 梯度元素中分别有 500,541 和 549,066 个超差，更新后的参数分别有 99,153 和 108,333 个元素超差。冻结权重保持逐值一致，两侧均保存了 adapter，Jittor CUDA 回退 0 次。作业 199680。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 在单张 Ascend 910B3 上，固定框架使用 tiny Llama 和四条合成校准样本运行官方预处理脚本，保存了残差模型和初始适配器。脚本默认自动放置模型。固定框架运行训练脚本时，即使 num_proc=1，分词子进程也会退出。用本地副本串行分词后，固定框架在 Trainer 初始化时缺少 torch.npu.manual_seed_all。候选 4952e8ee2e43d18ebe8201e2322e5fe754622baf 使用显式 NPU 放置完成预处理，插桩确认 14 次 eigh 的输入位于 NPU，分解全部通过主机 NumPy 回调。随后使用串行分词副本完成两次更新和适配器保存。原生 torch_npu 完成同样的流程，两侧训练损失均为 10.76。合并初始适配器与残差权重后，14 个矩阵与原生对照的最大绝对差为 1.53e-5。 |

<a id="bdlora-finetuning"></a>

## bdlora 微调

上游示例: [`examples/bdlora_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/bdlora_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | 原版 BD-LoRA notebook 使用 meta-llama/Llama-3.2-1B（4e20de36），默认 nblocks=2、rank 96、IMDb train[:1%] 和 10 次更新。官方模型需人工审批访问，现有公开快照缺少权重，匿名请求原版配置返回 403。原版训练和面向两个分片的推理均待设备验证。 [官方模型](https://huggingface.co/meta-llama/Llama-3.2-1B) |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 在固定 Jittor 的 Ascend 910B3 环境离线复验 bdlora_peft_demo.ipynb 中的资产加载，meta-llama/Llama-3.2-1B 的模型配置未命中本地缓存。 |

<a id="boft-controlnet"></a>

## BOFT ControlNet 示例

上游示例: [`examples/boft_controlnet`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/boft_controlnet)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | 隔离原生环境中原版 BOFT ControlNet 训练命令通过 --help。官方 Control-CelebA-HQ 固定版本 a89037e45136 的两个 Parquet 分片通过哈希校验，原版数据管线在 CPU 完成 4 条训练和 2 条测试样本的预处理，均生成 512×512 图像、条件图张量和 77 个 token。使用校验过的 SD2.1 镜像 tokenizer。[数据和环境验证记录](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7086642886) 使用 SD2.1 镜像 bb2154823665 的完整权重，原生 PyTorch 与 Jittor 10ba0dd8 加既有 BOFT 索引和放置补丁在 RTX 4090 完成两步 512×512 FP32 训练，并保存 192 个 UNet 和 16 个 ControlNet 张量。两步的文本条件和 loss 均在容差内。UNet 输出两步均超差，反向分别有 92 和 173 个梯度超差，更新参数各有 95 个超差，CUDA 回退为 0。作业 199395。 [两步 CUDA 对拍](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7087454176) 用归档的首步操作数和 192 个初始 adapter 张量复放 UNet 前向，原生侧精确复现归档输出，Jittor 复现前向最大绝对差 1.21e-4。卷积探针实测 FP32 FMA，CUDA 回退为 0。conv_in 逐元素一致，首个超差的采样边界为 down_blocks.0，最大差 4.89e-5。作业 199411。 [逐块定位](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7087739561) 首个下采样块的 43 点追踪发现，首次采样超差在 time_proj（320 个元素中 1 个，最大差 5.83e-5）。time_embedding、输入卷积、已采样的残差输出和第一组注意力均在容差内。第二组自注意力 Q、K、V 投影分别有 13、28、2 个元素超差，下采样后块输出有 10 个元素超差，最大差 5.03e-5，CUDA 回退为 0。作业 199420。 [块内定位](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7088041379) RTX 4090 上将 Jittor 的 time_proj 替换为原生 CUDA 的同一段输出，43 个位置采用相同顺序采样。对齐后 time_proj 逐值相同，第二组自注意力 Q、K、V 的超差数从 13、28、2 变为 10、21、1，下采样块输出从 10 个变为 9 个，最大差从 5.03e-5 降到 4.82e-5。两侧的可选 FBD 扩展加载失败后均运行单因子 CUDA 路径，Jittor 后端回退为 0。作业 199444。 RTX 4090 上的下一组对照固定时间投影，核对 192 个初始张量及三组投影的基础权重。第二组自注意力使用各自激活时，Q、K、V 的超差数为 8、19、1。两侧读取同一份原生激活后，BOFT 投影和基础线性层的输出均逐值一致，每个输出包含 1,310,720 个元素。应用扩展加载缓存后，Jittor 只尝试编译 FBD 一次，后端回退为 0。作业 199483。 在框架候选 10ba0dd82 加 BOFT 索引和设备放置补丁后，固定首处空间块的真实输入与权重，在 RTX 4090 上复验原生 PyTorch 和 Jittor 的 FP32 前向。卷积加零引导信号的结果逐元素一致。两边使用相同输入时，GroupNorm 在 1,310,720 个元素中的最大绝对差为 7.15e-7，全部在容差内，CUDA 回退 0 次。作业 199518。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 在固定 Jittor 的 Ascend 910B3 环境中，运行官方 train_controlnet.py 时，导入 huggingface_hub.HfFolder 失败，退出码为 1。 |

<a id="boft-dreambooth"></a>

## BOFT DreamBooth 微调

上游示例: [`examples/boft_dreambooth`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/boft_dreambooth)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | 使用文档依赖 Transformers 4.54.0、Diffusers 0.34.0 和 Accelerate 1.9.0 时，锁定框架在加载 BOFT DreamBooth 原版入口依赖时因 CompileConfig 导入失败。追踪定位到 Transformers cache_utils 在 torch.fx._pytree 注册 DynamicCache 时缺少该模块。仅回移框架 #18069 中的已有实现后，同一依赖的导入及确定性的 CUDA Conv2d 探针都通过，RTX 4090 上回退 0 次。整例使用文档允许的 SD1.5 和 6 张官方背包图，原生 TensorBoard 尝试生成了 200 张先验图后在跟踪器初始化失败。作业 197665、197667、197677。 [导入根因与复跑记录](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7076945997) 512×512 SD1.5 UNet 的三步对照使用相同的去噪输入、目标和初始参数。原生 RTX 4090 完成三步并记录全部 288 个训练张量的梯度与更新。FX pytree 候选逐值核对了 288 个初始张量，在首步 BOFT dropout 的整数索引写入遇到 CUDA 维度错误，回退 0 次。作业 198698。 [三步对拍复现](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7077696827) 索引赋值和 block_diag 设备放置修复的组合候选在 RTX 4090 上使用相同去噪输入和 288 个逐值一致的初始参数，跑完 SD1.5 UNet 的三步训练，后端回退 0 次。VAE 和文本编码张量来自原生对照。rtol=1e-3、atol=1e-5 时，损失和全部梯度在容差内，梯度最大差 6.52e-6。前向输出和参数更新仍超差，最大绝对差分别为 1.374e-3 和 5.91e-5。作业 198790。 [三步组合对照](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7078290911) 两侧显式关闭卷积和矩阵乘法的 TF32 后，同一组合候选在 RTX 4090 通过 512×512 的三步 UNet 数值对拍。实际 cuDNN 调用为 CUDNN_FMA_MATH，回退 0 次。前向、损失、梯度和参数更新的最大绝对差分别为 7.69e-6、2.98e-8、6.65e-8 和 3.73e-6，全部张量在 rtol=1e-3、atol=1e-5 内。作业 198820。 [精度对齐后的三步对拍](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7078639733) |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 在固定 Jittor 的 Ascend 910B3 环境中，运行官方 train_dreambooth.py 时，导入 huggingface_hub.Repository 失败，退出码为 1。 |

<a id="cartridge-self-study"></a>

## Cartridge 自学习

上游示例: [`examples/cartridge_self_study`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/cartridge_self_study)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | 使用公开 Cartridge 论文与脚本默认 Qwen2.5-0.5B-Instruct。原生 Torch 在 RTX 4090 以默认 Transformers 后端生成 256 条数据，并对同一 JSONL 执行全部 1,000 次蒸馏更新，保存的 cartridge 张量发生更新且有限。精确锁定 Jittor 使用 device_map=auto 加载模型后，硬件审计确认参数未全部位于 CUDA。含 Tensor.to 整数设备修复的候选生成全部 256 条，并重载同一原生训练 adapter，对官方示例问题生成相同的 100 个贪心 token，CUDA 回退 0 次。候选消费与原生相同的 256 条 JSONL，完成全部 1,000 次蒸馏更新，100 个观测 loss 有限，保存的 256×6,144 cartridge 张量更新且有限，CUDA 回退 0 次。同一 Jittor 训练权重在 Jittor 与原生重载，100 次贪心 token 完全一致。候选自生成 256 条接入原版训练，完成全部 1,000 次更新，经两边 CUDA 重载生成相同 100 个贪心 token，首 token logits 最大绝对差 0.02734375。单一 Tensor.to 整数设备修复回移至锁定版也完成 256 条生成，并用与原生同一 JSONL 完成全部 1,000 次更新，Jittor 回退 0 次。作业 196572–196576、196600、196601。 [原生对照与锁定复现](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7056633188) 候选生成和重载作业 196573、196622、196623。 [生成与同权重重载](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7056785798) 作业 196576、196668–196670。 [蒸馏与重载](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7057088404)  作业 196600、196601、196670、196714、196715。 [完整链路](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7057388915) |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 在固定 Jittor 的 Ascend 910B3 环境中，运行官方 arxiv_synthesize.py 时，默认输入 data/cartridges.tex 缺失，触发 FileNotFoundError，退出码为 1。 |

<a id="conditional-generation"></a>

## 条件生成

上游示例: [`examples/conditional_generation`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/conditional_generation)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | 原版 AdaLoRA 序列到序列脚本使用官方 BART-base 和 Twitter Financial News Sentiment。原生 PyTorch 在单张 RTX 4090 完成 8 个 epoch、8,592 次更新与 955 条验证样本，保存并重载 288 个 adapter 张量进行生成。Datasets 3.6.0 的单进程预处理让锁定 Jittor f0e862552 进入训练，随后在动态 rank 分配的 kthvalue 调用内因 cub_argsort 输入设备混用停止。该结果覆盖本目录的 AdaLoRA 脚本。作业 195962、195965、195972、195973。 [验证记录](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7050462939) 集成候选加 CUDA 排序和布尔列表索引后完成 8 轮、8,592 次更新、955 条验证记录，并保存 288 个有限张量，CUDA 回退 0 次。用同一产物在 CUDA 重载后，Jittor 与原生生成的 token 完全一致。原版最后一段 CPU 生成在零秩矩阵乘法的 reshape 处报错。 [CUDA 重载](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7053241880)作业 196100、196234。 [保存和重载记录](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7053147140) 零宽矩阵乘法修复候选用同一个 checkpoint 完成原版最后的 CPU 生成路径。Jittor 与原生均验证 288 个有限张量、两个零秩层，生成 token 完全一致，Jittor 回退 0 次。作业 196240、196267。 [CPU 对拍](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7053559519) |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 在固定 Jittor 的 Ascend 910B3 环境离线运行官方 peft_adalora_seq2seq.py，因本地数据集缓存缺少 zeroshot/twitter-financial-news-sentiment 而在加载数据时退出，退出码为 1。 |

<a id="corda-finetuning"></a>

## CorDA 微调

上游示例: [`examples/corda_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/corda_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | 原版 CorDA 使用 Qwen2.5-0.5B 和默认的 256 条 WikiText-2 校准样本。锁定 Jittor 和集成提交 10ba0dd82 在 RTX 4090 上均因 CUDA 后端缺少确定性算法策略而停止。原生 PyTorch 完成分解和残差模型重载，336 个适配器张量和 290 个残差张量均为有限值。重载模型与原模型的末 token Top-1 在 256 条样本中一致 254 条。作业 195951、195952、195956、195957。 [验证记录](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7049418060) |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 候选 03d8be31feb723e5f5c6e159767e02acc1d5d2c1 补齐 torch.dist 后，在单张 Ascend 910B3 上使用 tiny Llama 和四条合成校准样本完成官方 CorDA 预处理，保存残差模型和初始适配器。使用相同模型、合成校准输入和依赖版本的原生 torch_npu 对照也完成了预处理和保存。原始训练脚本使用 Datasets 5.2.0 时，即使 num_proc=1，分词子进程仍发生段错误。本地副本省略 Dataset.map 的 num_proc 参数后，以四条合成指令完成两次更新并保存适配器。原生 torch_npu 使用同一串行配置也完成两次更新和保存，两侧日志报告的训练损失均为 10.76。预处理和串行训练均退出码为 0。该次协方差矩阵求逆和 SVD 使用主机 NumPy。候选 ae41af2d8366510e10cc50f2454bcb2cfc34ae3d 的原版预处理脚本使用 device_map=auto 时，实测求逆和 SVD 的输入均在 CPU。本地副本显式将模型加载到 NPU 后，禁用 NumPy SVD 仍可完成预处理和保存。14 次协方差矩阵求逆仍调用 NumPy。后续在候选 4952e8ee2e43d18ebe8201e2322e5fe754622baf 上，实验入口用设备端 SVD 重构这些加阻尼的协方差逆矩阵，封住 NumPy 的 inv、pinv 和 SVD 后完成了 14 次求逆和保存。14 层的残差权重与初始适配器合并后，与原生 torch_npu 预处理结果的最大绝对差为 5.73e-5。使用该产物和串行分词的脚本副本完成两次更新并保存适配器，日志训练损失为 10.76。固定版本也完成了四条校准样本的前向，随后在协方差逆检查中触发 AttributeError，缺少 torch.dist。 |

<a id="deft-dreambooth"></a>

## DEFT DreamBooth 微调

上游示例: [`examples/deft_dreambooth`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/deft_dreambooth)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | 原版 DeFT DreamBooth 使用完整 SD1.5 与上游 backpack 图片，在 RTX 4090 以 512×512 FP32、rank 8、alpha 16 和 QR 分解对拍两步。两侧实际准备 CUDA 输入，再对齐准备后的操作数和目标。Jittor 10ba0dd8 使用同步执行和 TensorBoardX。前向、loss、128 个梯度和更新全部符合容差，128 个已保存 adapter 张量也符合容差，686 个冻结张量未变，CUDA 回退为 0。唯一新增的私有模块来自 Torchvision ROIAlign 的导入。作业 199317。 [两步对拍记录](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7085409663) 使用 SD2.1 Base 镜像 4e63672c0310 的完整权重，同一上游脚本同时训练 UNet 与 text encoder adapter 两步，秩 8、alpha 16、QR 分解。Jittor 10ba0dd8 与原生 PyTorch 的十项前向、loss、梯度及参数更新对拍均符合容差，保存的 128 个 UNet 与 92 个 text encoder adapter 张量也符合容差，1,058 个冻结张量未变。原版 notebook 代码在两个新进程逐项重载各自保存的 adapter，以相同初始 latent 执行 50 步设置下的 51 次 PNDM 更新，生成 512×512 RGB 图像。两侧图像 PSNR 为 72.72 dB。训练和推理的 Jittor CUDA 回退为 0。作业 199360。 [SD2.1 训练和推理对拍](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7086400324) |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 在固定 Jittor 的 Ascend 910B3 环境中，离线运行官方 train_dreambooth.py 时，加载 stabilityai/stable-diffusion-2-1-base 的模型文件因本地缓存缺失而退出，退出码为 1。 |

<a id="delora-finetuning"></a>

## DeLoRA 微调

上游示例: [`examples/delora_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/delora_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | 在固定 Jittor 版本和 RTX 4090 上，原 DeLoRA 脚本使用 tiny Llama 和本地样本完成一轮、四步，写出 TensorBoard 文件和 adapter。后端回退 0 次。保存的 8 个 adapter 张量中 6 个含 NaN，训练结果待验证。 在 `0ab80932e` 加 L2 零范数梯度修复后，同样的训练完成，8 个 adapter 张量均为有限值，delora_B 发生更新，后端回退 0 次。 集成 Jittor 10ba0dd82 与原生对照在 RTX 4090 以 Qwen2.5-0.5B、官方 Guanaco、512 序列长度、秩 32 和关闭模块 dropout 的配置完成三步对拍。每步 144 个梯度和更新张量均有限，Jittor 回退 0 次。对拍器同步回放有效 token 数后，首步损失差由 1.091 降为 0.001450。48 个初始权重范数的最大差为 0.03125，三步 bfloat16 logits 和梯度仍超差。作业 198849。 [匹配 token 归一化的三步记录](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7078823253) 三步逐层追踪确认 291 个冻结权重与前 7 个节点的输出逐值一致，首个观测差异在首层注意力输出投影。使用首步真实 Q/K/V 的 RTX 4090 对照将差异定位到 BF16 注意力计算，前向最大差 9.77e-4，653 个值超差。显式重复 K/V 得到同样的前向差异。FP32 对照的输出和三个输入梯度均在探针容差内，回退 0 次。作业 198879、198902。 [逐层跟踪和注意力复现](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7079141318) 双方显式选用 MATH 注意力时，框架候选在 FP32 合并共享 K/V 头的梯度后再转回 BF16。真实激活对拍的 K/V 梯度超差元素从 921、3178 降至 0，前向和 Q 梯度也在容差内。同卡完整模型使用相同批次、损失 token 数和初始 adapter 状态各跑三步，Jittor 回退 0 次。首步损失在容差内，但 logits、梯度和更新仍超差，后两步损失也超差。作业 198928、198934。 [三步对拍](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7079527862) [框架修复](https://github.com/Jittor/jittor/pull/18261) |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 本地候选 39c0109549ae437356ba073c5b1a008674506bf3 在 1 张 Ascend 910B3 上运行官方 DeLoRA 脚本。使用两层 tiny Llama 的 q_proj、4 条合成训练记录和 2 条验证记录，完成一轮训练和一次优化更新，保存适配器与随机状态检查点。禁止后端回退，退出码为 0。集成固定版本的验收仍待完成。 |

<a id="dna-language-models"></a>

## DNA 语言模型

上游示例: [`examples/dna_language_models`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/dna_language_models)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | RTX 4090 实测：补齐 Jittor/jittor#18190 的兼容面后，torchao、transformers 与 peft 的导入都能完成；66 个官方示例仍需要在设备上按各自的训练脚本逐个执行（多数需要数据集与基座模型），当前仅完成上游 smoke 套件（21 passed/1 skipped，见单测行）。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 在固定 Jittor 的 Ascend 910B3 环境中，按 dna_lm.ipynb 的模型和修订做离线配置检查，gagneurlab/SpeciesLM 的 downstream_species_lm 修订未命中本地缓存。该次检查止于模型配置。 |

<a id="eva-finetuning"></a>

## EVA 微调

上游示例: [`examples/eva_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/eva_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | 原版单进程与多加速器入口分别需要 Llama-3.1-8B 和 Llama-2-7b-hf。两套模型的匿名配置请求均返回访问限制的 HTTP 403，已检查的缓存也缺少权重。取得原版权重后需分别验证两个入口。 [前置检查记录](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7084882601) |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 在固定 Jittor 的 Ascend 910B3 环境中，离线运行官方 eva_finetuning.py 时，加载 meta-llama/Llama-3.1-8B 的模型文件因本地缓存缺失而退出，退出码为 1。 |

<a id="fp4-finetuning"></a>

## fp4 微调

上游示例: [`examples/fp4_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/fp4_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | 原生 PyTorch 和 Jittor 候选在 RTX 4090 上使用官方 OPT-350M、2,508 条 English Quotes 和原版 NF4 双重量化配方，均完成 20 次更新与 50 token 生成。两边各有 146 个 CUDA NF4 层，20 次损失和梯度范数均有限，240 个保存的 adapter 张量全部有限。独立训练后生成的 token 序列有差异。Jittor 回退 0 次。候选包含整数设备关键字、算子注册和子模块替换修复，并使用进程内版本比较与 XPU 标记诊断。锁定版缺少 torch.library.define。作业 196280、196309。 [配对验证](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7054362218) 框架接口版在同一配方上完整复验，双方均完成 20 次更新，388 个冻结参数不变，240 个 adapter 张量更新且有限。相同 Jittor adapter 的 NF4 CUDA 重载生成同样的 50 个贪心 token，首步 logits 最大绝对差 0.015625，CUDA 回退 0 次。作业 196366、196367、196444、196445。 [冻结参数复验](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7054977422) [同权重重载](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7055104796) |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 在固定 Jittor 的 Ascend 910B3 环境离线运行官方 finetune_fp4_opt_bnb_peft.py，加载 facebook/opt-350m 时因本地缓存缺少模型配置或 tokenizer 文件而退出，退出码为 1。 |

<a id="frod-finetuning"></a>

## FROD 微调

上游示例: [`examples/frod_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/frod_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | 锁定框架在 RTX 4090 执行原 FRoD SST-2 脚本，因稀疏 COO 缺少 coalesce 停止。作业 194680。应用 Jittor #18217 和 #18220 的候选框架完成全部 67,349 个训练样本、16,838 个优化步和 872 个验证样本，后端回退 0 次。作业 194760。 原版 FRoD 图像分类脚本使用官方 CLIP 和完整 Stanford Cars，在原生 RTX 4090 完成 384 次更新，训练集 8,144 张，四次评估均覆盖 8,041 张。最终准确率 38.60%，全部 144 个稀疏和对角因子张量改变，164 个保存张量均有限。锁定 Jittor 在 CLIP 权重元数据扫描时拒绝 torch.load(map_location='meta')，尚未进入 GPU 训练。作业 197150、197176。 [图像分类及加载证据](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7061294309) meta 加载、布尔索引和稀疏 COO 的组合候选完成原版 FRoD 图像流程。保留 CLIP、8,144 张训练图、每轮 8,041 张评估图和 384 次更新。Jittor 与原生独立训练后的末轮准确率分别为 44.57% 和 38.60%。全部 144 个 FRoD 因子更新，164 个保存张量均有限，CUDA 回退 0 次。作业 197214。 [完整图像对照](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7062275268) |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 在固定 Jittor 的 Ascend 910B3 环境离线运行官方 frod_text_classification.py，因本地数据集缓存缺少 nyu-mll/glue 而在加载数据时退出，退出码为 1。 |

<a id="hra-dreambooth"></a>

## HRA DreamBooth 微调

上游示例: [`examples/hra_dreambooth`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/hra_dreambooth)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | 原版 HRA 训练脚本的有界验证使用上游背包图、SD1.5、128×128、秩 8 和两步训练。原生 Torch 在 RTX 4090 的 FP32 验证保存 128 个有限张量，FP16 在梯度反缩放时停止。锁定版在装有可选 TorchAO 时因安全序列化注册失败，配方依赖环境在 Transformers 4.55.0 的 CompileConfig 导入处停止。集成 10ba0dd82 在首步的 CUDA VAE 编码触发执行器张量存活检查，禁用融合仍复现。仅加载真实 VAE 权重并输入相同图像字节时，原生返回有限的 1×4×16×16 latent，Jittor 复现同一检查，后端回退 0 次。SD2.1 完整配方另计。作业 197432、197437、197444、197449、197492、197517。 [验证记录](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7063949041) 冻结 VAE 加 no_grad 可执行 CUDA 编码，现有三角求解核通过秩 8 的 HRA 前向及梯度对拍。组合候选进入 UNet 后在首个更新前触发同一执行器断言。独立 Transformer 块以固定同源输入完成前向与反向，输出和梯度最大绝对差分别为 1.19e-6 和 6.05e-9。使用官方 UNet 权重的原版首个下采样块复现该断言，原生对照得到 16 个有限且非零的 adapter 梯度。作业 197527、197616、197617、197637、197652。 [框架复现](https://github.com/Jittor/jittor/issues/18257#issuecomment-7065844344) 冻结 VAE guard、秩 8 CUDA 三角求解绑定以及禁用两类自动提交阈值的组合候选在 RTX 4090 完成 SD1.5、上游单张背包图和 128×128 的两步配方，保存 128 个有限 adapter 张量，回退 0 次。独立下采样块仅关闭异步执行并保留 128/64 阈值时也完成 CUDA 前向和反向，相对原生的输出和梯度最大绝对差为 0.002147 和 3.30e-5。作业 197661、197670。 [调度复验](https://github.com/Jittor/jittor/issues/18257#issuecomment-7076861485) 保留冻结 VAE 与 CUDA 求解候选，调度上仅关闭异步执行并保留 128/64 阈值时，同一两步配方也在 RTX 4090 完成，128 个保存张量均有限、形状与原生对照一致，回退 0 次。作业 198617。 [整例同步调度对照](https://github.com/Jittor/jittor/issues/18257#issuecomment-7077099152) SD2.1 权重固定到 bb2154823665，核对全部 13 个文件。RTX 4090 上两侧使用同一张类别先验图、512×512、秩 8 和两次 FP32 更新。Jittor 10ba0dd82 的诊断运行对冻结 VAE 使用 no_grad、临时绑定 CUDA 三角求解，仅关闭异步执行并保留 128/64 阈值。1,274 个冻结张量保持不变，CUDA 回退 0 次。两步 loss 均在容差内，梯度超差分别为 25/160 和 131/160，更新后参数超差分别为 151/160 和 160/160，最终 adapter 最大绝对差为 0.01873（rtol=1e-3，atol=1e-5）。 两侧各重载本侧的 160 个 adapter 张量并从相同初始 latent 完成 50 次去噪，生成 768×768 RGB 图像。Jittor 推理回退为 0，图像最大像素差为 225，逐步 latent 最大绝对差为 2.4835。 图像 PSNR 为 27.69 dB。 作业 199422。 在 RTX 4090 上复用 199422 的 160 个初始张量和两步原生梯度，单独重放 FP32 AdamW。Jittor 10ba0dd82 和原生的梯度范数逐值一致，两次更新后的参数都在容差内，最大绝对差 5.96e-8，CUDA 回退 0 次。作业 199435。 RTX 4090 上分别固定初始权重与首步原生更新后的权重，复算两步 UNet 前向。同一独立运行条件下，Jittor 和原生的输出分别有 38、20 个元素超差，每步共有 32,768 个元素。恢复首步原生权重后，相对原训练的第二步输出，最大差从 1.45e-2 降至 1.81e-4。14 点采样中 time_proj 在容差内，最早超差出现在 down_blocks.0。带钩子的 Jittor 输出与无钩子输出存在差异，因此该层位置适用于采样运行。CUDA 回退为 0。作业 199480。 在 Jittor 主线 adf3cd45e 上应用 `torch.linalg.solve_triangular` 候选补丁后，对 HRA 秩 8 三角矩阵的 FP32 前向和两个输入梯度进行了隔离对拍。相对原生 PyTorch 的最大绝对差为 CPU 2.38e-7、RTX 4090 1.19e-7，CUDA 回退 0 次。作业 199535。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 在固定 Jittor 的 Ascend 910B3 环境中，运行官方 train_dreambooth.py 时，导入 huggingface_hub.Repository 失败，退出码为 1。 |

<a id="image-classification"></a>

## 图像分类

上游示例: [`examples/image_classification`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/image_classification)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | 两份图像分类 notebook 的原生 RTX 4090 对照均已完成本地训练和重载。Beans 用同一 PoolFormer 权重和原有训练单元，在补齐 hf-hub: 模型名前缀后完成 10 轮、330 次更新及 133 张验证图，重载准确率为 129/133，logits 逐值一致。锁定 Jittor 缺 torch.fx.Tracer，集成 10ba0dd82 的分类头副本未随模型移到 CUDA。Food101 根据固定 Transformers 的 ViT 参数路径使用 query/value，在原定 128 批大小下完成 5 轮、45 次更新及 500 张验证图，重载后 FP16 和 FP32 均正确分类 479 张。Hub 操作未纳入本地复验。 [Beans 记录](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7052217270) [Food101 记录](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7052426227) 加入命名 Sequential 子模块修复后，集成版与锁定版加 FX 和 GroupNorm 移植的候选均完成 Beans 的 10 轮和 330 次更新，验证准确率为 129/133，各自在重载后逐值复现全部 logits，CUDA 回退 0 次。Food101 在集成版的 128、32 和 8 的设备批大小下触发 CUDA 显存不足， 在批大小 8、梯度累积 64 的完整复跑中，每个 microbatch 后显式同步，Jittor 与原生均完成 45 次更新和 500 张验证图。重载后分别正确分类 477 和 480 张，各自重载前后的 logits 一致，Jittor 回退 0 次。作业 196201、196208。 [Food101 配对结果](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7052994363) [Beans 候选](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7052722311) [框架修复](https://github.com/Jittor/jittor/pull/18239) |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 在固定 Jittor 的 Ascend 910B3 环境离线复验 image_classification_peft_lora.ipynb 中的资产加载，food101 的数据集未命中本地缓存。 |

<a id="int8-training"></a>

## int8 训练

上游示例: [`examples/int8_training`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/int8_training)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | 原生 Torch 与 Jittor 兼容候选在 RTX 4090 上使用相同输入与 bitsandbytes 0.50.2，逐元素对拍了实际 CUDA INT8 逐行量化数据、缩放值和反量化结果。回退 0 次。作业 196303、196347。候选已将这条探针的版本元组比较和 XPU 标记接入框架，复验无需进程内补丁。完整训练笔记本仍待验收。 [内核对拍](https://github.com/Jittor/jittor/pull/18242#issuecomment-7054400100) 原生 FLAN-T5-large INT8 笔记本在 RTX 4090 上使用 8,588 条训练和 955 条验证数据完成 1,074 次更新，384 个冻结 INT8 基座权重哈希保持不变，全部 288 个 adapter 张量更新且有限。完成新 adapter 的生成和原公开 adapter 的重载生成。使用本地导出替代远端发布单元。Jittor 已加载同一模型的 384 个 CUDA INT8 权重并运行前向，首次反向传播时激活检查点重算丢失冻结 Int8Params 的 CB 属性。独立 CUDA 小用例复现同类缺陷。 [重算复现](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7054690520)作业 196352、196353。 [原生完整本地流程](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7054592173) 含检查点修复 #18245 的候选完成同一 FLAN-T5-large INT8 整例，1,074 次更新、955 条验证，384 个冻结 INT8 权重不变，全部 288 个导出的 adapter 张量有限且更新。新训练和原公开 adapter 的生成 token 与原生分别一致；同一 Jittor 导出 adapter 在两边的 INT8 CUDA 重载生成也完全一致，回退 0 次。作业 196431、196530、196531。 [完整 Jittor 对照](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7055892403) 原版 OPT-6.7B 8-bit notebook 的原生 RTX 4090 对照使用全 2,508 条 English Quotes，FP16、批量 4 × 累积 4，完成 200 次更新且 AMP 跳步为 0。192 个 CUDA INT8 张量保持冻结，128 个 adapter 张量全部更新且有限，本地重载后按原提示词生成 30 个 token。Jittor 同配方完成 7 次更新后在重计算反向传播申请 256 MiB 时显存不足，CUDA 回退 0 次。作业 196835、196846、196908。 [实际 OPT 路径](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7058493859) 微批同步后，批量 4 × 累积 4 仍在第 7 步后显存不足。保持有效批量 16，微批量 2 和 1 分别走到第 25 和 26 个训练步后显存不足。微批量 1 的失败点是反向重算中对 4096 × 16384 INT8 权重执行 FP32 去量化的 256 MiB 分配，CUDA 回退为零。作业 196908、196932、196966。 [显存边界与原生对照](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7059340674) 两条完整批量 4 候选均执行 7 次更新，框架临时内存优化仍遇到 54 MiB FP32 激活分配失败，分块去量化遇到 8 MiB FP16 矩阵乘法输出分配失败。作业 197077、197035。保持完整数据、有效批量 16 和 200 步目标的物理微批量 1 分块候选为作业 197151。 [完整复验状态](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7060940294) 包含注意力分块 #18256 和 bitsandbytes 兼容修复的组合候选使用官方模型和全部 2,508 条记录，以物理微批量 1、梯度累积 16 在 RTX 4090 完成 200 次优化器更新。同配置原生对照同样处理 3,196 个微批，两侧 AMP 跳步均为 0。各自重载后生成的 30 个 token 完全相同。Jittor 和原生的末次损失分别为 1.8513 和 1.8108，CUDA 峰值分别为 17.51 和 13.50 GiB，Jittor 回退 0 次。作业 197327、197421。 [同配置完整对拍](https://github.com/Jittor/jittor/pull/18256#issuecomment-7063772205) |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 在固定 Jittor 的 Ascend 910B3 环境离线复验 Finetune_flan_t5_large_bnb_peft.ipynb 中的资产加载，google/flan-t5-large 的模型配置未命中本地缓存。 |

<a id="loftq-finetuning"></a>

## LoftQ 微调

上游示例: [`examples/loftq_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/loftq_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | 锁定框架 f0e862552 与集成框架 10ba0dd82 均在 bitsandbytes 0.50.2 注册时缺少 torch.library.define。补齐接口的 Jittor 候选与原生 PyTorch 在同型号 RTX 4090 上运行原版 quantize_save_load.py，使用完整 BERT base uncased 权重、4 位 NF4、秩 16 和 1 次迭代。两侧各有 37 个矩阵在 CUDA 执行 NF4 与 SVD，76 个保存的适配器张量均有限。24,679 个采样位置上的反量化权重完全一致，低秩修正最大绝对差为 2.92e-6，Jittor 回退 0 次。Llama/GSM8K 训练属于独立验收范围。作业 197390、197391、197392、197398。 [验证记录](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7063020841) |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 在固定 Jittor 的 Ascend 910B3 环境离线运行官方 quantize_save_load.py，加载 TinyLlama-1.1B-Chat-v1.0 时因本地缓存缺少模型配置或 tokenizer 文件而退出，退出码为 1。 |

<a id="lora-dreambooth"></a>

## LoRA DreamBooth 微调

上游示例: [`examples/lora_dreambooth`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/lora_dreambooth)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | 在 Jittor 0ab80932e 加候选修复的 RTX 4090 环境中，原 LoRA DreamBooth 脚本使用完整 SD1.5 权重与 PEFT HRA 示例随附的单张 512×512 背包 PNG，完成两步 FP16 训练。128 个 adapter 张量均为有限值，64 个 LoRA B 张量非零。调用上游 notebook 的单 adapter 加载函数并启用安全检查器，完成 50 步去噪，生成 512×512 RGB PNG。两次运行的后端回退均为 0。固定框架版本和多 adapter 笔记本流程仍待验证。Slurm 194640、194645。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 在固定 Jittor 的 Ascend 910B3 环境中，离线运行官方 train_dreambooth.py 时，加载 stabilityai/stable-diffusion-2-1 的模型文件因本地缓存缺失而退出，退出码为 1。 |

<a id="lora-finetuning-transformer-engine"></a>

## LoRA finetuning transformer engine 示例

上游示例: [`examples/lora_finetuning_transformer_engine`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/lora_finetuning_transformer_engine)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | RTX 4090 实测：补齐 Jittor/jittor#18190 的兼容面后，torchao、transformers 与 peft 的导入都能完成；66 个官方示例仍需要在设备上按各自的训练脚本逐个执行（多数需要数据集与基座模型），当前仅完成上游 smoke 套件（21 passed/1 skipped，见单测行）。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 在固定 Jittor 的 Ascend 910B3 环境运行官方 lora_finetuning_te.py，默认 nvidia/esm2_t6_8M_UR50D 在加载前要求 --trust_remote_code。默认配置触发 ValueError，退出码为 1。 |

<a id="lora-ga-finetuning"></a>

## LoRA GA 微调

上游示例: [`examples/lora_ga_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/lora_ga_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | 锁定 Jittor f0e86255 在 RTX 4090 上运行原版 GPT-2 / WikiText-2 脚本时，Conv1D 缺少 register_full_backward_hook（作业 195741）。框架 PR #18233 的候选版在序列长度 512 下完成梯度估计、三轮训练、验证和保存，批大小 16 和 8 分别完成 6,885 和 13,770 次更新。两组最终适配器均含 24 个有限张量，且与各自最佳检查点一致，后端回退 0 次。作业 195737、195746。 [验证记录](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7047925773) |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 使用本地 tiny GPT-2 和合成文本运行固定上游的 LoRA-GA 脚本。固定框架版本与候选 3aab00449f221dfe5924fa739a11e98fab68c23d 均完成模型加载和数据分词，随后在梯度估计阶段因 Conv1D 缺少 register_full_backward_hook 停止，退出码均为 1。 |

<a id="lorafa-finetune"></a>

## LoRA-FA 微调

上游示例: [`examples/lorafa_finetune`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/lorafa_finetune)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | 原版 LoRA-FA 在 RTX 4090 用官方 OPT-125M 和完整 MetaMathQA-40K 训练。Jittor 命名优化器状态候选 4dde6c4e5 与原生 PyTorch 均完成 3 轮、6,750 次更新，36 个 A 张量保持冻结，36 个 B 张量更新并保存，训练损失分别为 2.685 和 2.683。Jittor 回退 0 次。锁定框架 f0e862552 在首次优化器更新时抛出命名 state 的 KeyError。独立的断点复验需要 PEFT 恢复后把动量迁移到参数所在设备。作业 195963、195964、195988。 [完整训练](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7051787168) [断点复验](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7051352279) 集成版加 #18236 后，用原版 OPT-125M BF16 和 MetaMathQA-40K、关闭 dropout，在 RTX 4090 上两侧各跑三步。232 个冻结张量逐值不变，每步均生成 36 组命名状态。B 参数更新在容差内，logits、梯度和动量有超差。单独复放同一真实 q_proj 的三步归档梯度时，B 更新和两组动量均在容差内，动量最大差 5.82e-11。CUDA 回退 0 次。作业 199174、199205。 [三步对拍与优化器复放](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7082738669) 首步追踪确认带 padding 的 BF16 词嵌入被升成 FP32，首层 LayerNorm 最大差 8.90e-3。padding dtype 修复候选在归档真实 OPT 输入上保留 BF16，相同位置的最大差降为 2.38e-7。共享 Q/K/V 和掩码的 MATH 注意力复放在容差内。两侧用 MATH 在真实数据上复跑三步，全部损失和 B 更新在容差内，232 个冻结张量未变，logits、梯度和动量仍有超差，CUDA 回退 0 次。作业 199227、199244、199250。 [首步追踪](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7083159692) [修复与三步复验](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7083578850) Embedding dtype 修复已提交评审。 [Jittor #18263](https://github.com/Jittor/jittor/pull/18263) |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 官方脚本使用 --lorafa、两层 tiny Llama 和五条合成样本。固定框架在 Trainer 初始化时缺少 torch.npu.manual_seed_all。候选 4130227f8e1394db9156e6a108f94cea48c9e043 在单张 Ascend 910B3 上完成两次优化更新、适配器保存和检查点写入，并重读检查点校验了两组按名称保存的优化器状态。插桩确认了四次 2×2 伪逆均通过主机 NumPy 回调计算。相同模型、数据和依赖版本的原生 torch_npu 对照也完成两次更新和适配器保存。在本地脚本副本中启用 Trainer 断点续训后，两个运行时均在恢复后的首次更新因命名优化器状态位于 CPU、梯度位于 NPU 而退出。候选 dcd52b631bf3f352c9f5df5ccff027b8d3def662 使用 Ascend 设备端 SVD 计算伪逆。禁用 NumPy 的 SVD 和伪逆入口后，同一脚本完成两次更新，保存了适配器和优化器检查点。 |

<a id="monteclora-finetuning"></a>

## MonteCLoRA 微调

上游示例: [`examples/monteclora_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/monteclora_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | 锁定框架在 RTX 4090 上执行原版 MRPC 训练时遇到标量 lgamma 缺陷，作业 194674。加入标量 Gamma、CUDA Gamma 采样、Wishart 及补充采样的设备继承修复后，Jittor 候选 59c31065c 加标量 Gamma 修复使用完整 MRPC 跑完一轮 917 次更新并保存 adapter。在相同的 408 条验证样本上，Jittor 的准确率为 82.11%、F1 为 0.8708，原生 Torch 的准确率为 81.13%、F1 为 0.8684。两侧均保存 148 个有限 adapter 张量，Jittor 后端回退 0 次。作业 195336、195317。 [验证记录](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7041074366) |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 在固定 Jittor 的 Ascend 910B3 环境中，官方 sequence_classification_finetune_monteclora.py 两次运行均在 100 秒内未进入训练，退出码为 124。单独离线检查也无法从本地缓存加载默认 roberta-base 分词器。 |

<a id="multi-adapter-examples"></a>

## 多适配器

上游示例: [`examples/multi_adapter_examples`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/multi_adapter_examples)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | 原版 TinyLlama 1.1B TIES 配方使用官方基座权重和 norobots、adcopy、SQL 适配器。Transformers 5.5.3 的原始 tokenizer 调用在两边均因 adapter 仓库缺少模型 config.json 停止。使用 Transformers 4.56.2 与 bitsandbytes 0.50.2 后，两边在 RTX 4090 上完成原版 4-bit 合并与全部三条生成。314 个导出张量有限，最大绝对差 7.45e-9，三个首步最高概率 token 全部一致。采样续写长度有差异。加入 Jittor #18244 的框架候选完整复验通过，直接使用框架版本比较和 XPU 标记 API。314 个 adapter 张量保存文件与早期候选的 SHA-256 相同，三个首步 logits 数组逐元素一致，回退 0 次。作业 196356。 [框架候选复验](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7054712052)FP16 对照也完成。作业 196276、196277、196278、196296。 [4-bit 对拍](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7054193210) [FP16 对照](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7053803395) |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 在固定 Jittor 的 Ascend 910B3 环境离线复验 Lora_Merging.ipynb 中的资产加载，smangrul/tinyllama_lora_norobots 的adapter_config.json未命中本地缓存。 |

<a id="oft-dreambooth"></a>

## OFT DreamBooth 微调

上游示例: [`examples/oft_dreambooth`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/oft_dreambooth)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | 原版 OFT DreamBooth 用完整 SD1.5 和上游 backpack 图片，在 RTX 4090 以 512×512 FP32、OFT 块大小 32 对拍两步。原生和 Jittor 10ba0dd8 均实际准备 CUDA 输入，再对齐准备后的输入与目标；Jittor 使用同步执行与 TensorBoardX。前向、loss、64 个梯度和参数更新均符合容差，保存的 64 个张量也符合容差，686 个冻结张量未变，CUDA 回退为 0。严格命名空间审计发现新增私有 torch._dynamo.utils，现有模块无替换。作业 199316。 [两步数值与运行时记录](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7085119769) 独立导入跟踪将这条新增模块定位到 Torchvision ROIAlign。 [导入定位](https://github.com/JittorEcosystem/jittor-torchvision/pull/26#issuecomment-7085374921) 使用 SD2.1 Base 镜像 4e63672c0310 的完整权重，同一上游脚本同时训练 UNet 与 text encoder adapter 两步。Jittor 10ba0dd8 与原生 PyTorch 的十项前向、loss、梯度及参数更新对拍均符合容差，保存的 64 个 UNet 与 46 个 text encoder adapter 张量也符合容差，1,058 个冻结张量未变。原版 notebook 代码在两个新进程逐项重载各自保存的 adapter，以相同初始 latent 执行 50 步设置下的 51 次 PNDM 更新，生成 512×512 RGB 图像。两侧图像 PSNR 为 61.88 dB。训练和推理的 Jittor CUDA 回退为 0。作业 199330。 [SD2.1 训练和推理对拍](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7085947833) |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 在固定 Jittor 的 Ascend 910B3 环境中，离线运行官方 train_dreambooth.py 时，加载 stabilityai/stable-diffusion-2-1 的模型文件因本地缓存缺失而退出，退出码为 1。 |

<a id="orthogonal-subspace-learning"></a>

## orthogonal subspace learning 示例

上游示例: [`examples/orthogonal_subspace_learning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/orthogonal_subspace_learning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | 默认 Llama-3.1-8B-Instruct 权重需要授权。原版脚本通过公开 Qwen2.5-0.5B-Instruct 和三套已校验数据在原生 RTX 4090 上跑完 ScienceQA、NumGLUE、FOMC 两轮，分别更新 64、64、22 次，写出 504 个有限张量。锁定框架 f0e862552 使用同一脚本和数据，在第一次训练前未将全部参数放到 CUDA。作业 196982、196985。候选保留 device_map=auto 后，已验证全部参数在 CUDA，首个 ScienceQA 前向在 OSF 适配器拼接时申请 24 MiB 失败，CUDA 回退 0 次。作业 197008。候选以微批量 1 × 累积 32 保持有效批量 32，完整执行三项任务、两轮训练及全部六次评估。完成 64、64、22 次更新，末轮准确率 65.0%、14.5%、28.77%，504 个 adapter 张量均有限，CUDA 回退 0 次。作业 197039。 [完整候选验证](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7060083719) [显存实测](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7059607115) [原生对照](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7059340674) [锁定版设备失败](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7059420758) 候选复跑 150 次更新，并在同一 Slurm 作业用独立原生 Torch 重载相同 checkpoint。RTX 4090 上全部 504 个 GPU adapter 张量逐值一致，三项准确率均同为 64.0%、15.5%、28.77%。ScienceQA 损失分别为 6.6879 和 5.9461，NumGLUE 为 9.1922 和 8.5723，仍需进一步定位。Jittor CUDA 回退 0 次，作业 197097。 [同权重重载及差异](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7060417562) 原版末轮三项评估的 69 批输入指纹一致。用各自前向 logits 独立重算，批次损失与框架报告值的最大误差低于 0.00158。两侧前向 logits 已产生差异。作业 197131。 [逐批追踪](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7060940294) 五批原版输入的基座参数、缓冲区和嵌入完全一致，差异首先出现在 BF16 首层注意力投影。FP32 eager 的逐 token 损失最大差为 3.01e-5。关闭融合未改变 BF16 结果。原生 Torch 禁用 BF16 低精度归约后，一批 ScienceQA 的三项投影与 Jittor 逐值一致。 [精度追踪](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7061358119)  三方复验使用同一检查点和全部 69 批指纹匹配的输入。Jittor 自身重载后，ScienceQA 损失从 6.6907 变为 5.8970，原生 Torch 重载为 5.9282。两种重载的三个汇总损失最大差为 0.0312。Jittor 保存前后 290 个基座参数和 504 个初始分解张量的哈希一致，两次均无 CUDA 回退。作业 197097 的对照由作业 197274 进一步定位。 [三方重载证据](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7061839790) 完整验证确认 Jittor 训练后模型仍带 Accelerate 的 BF16 autocast 包装，两种独立重载均处于关闭状态。临时移除包装后，同一原模型与独立 Jittor 重载的三个汇总损失最大差为 0.0044，全部 69 批输入指纹一致。290 个基座参数、504 个初始分解张量和 504 个训练张量的哈希在 Jittor 保存前后均一致。两种独立重载的最大汇总损失差为 0.0635。作业 197294。 [精度对齐及重载](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7062122570) |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 在固定 Jittor 的 Ascend 910B3 环境离线运行官方 osf_continual_learning.py，加载 meta-llama/Llama-3.1-8B-Instruct 时因本地缓存缺少模型配置或 tokenizer 文件而退出，退出码为 1。 |

<a id="paca-finetuning"></a>

## PaCA 微调

上游示例: [`examples/paca_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/paca_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | 固定 Jittor 和 RTX 4090 上，Transformers 4.56.2 拒绝原脚本的 warmup_steps=0.1，较新 Transformers 在导入时需要 torch.library.triton_op。下游候选将 10% 预热写为 warmup_ratio 并检查实际存在的 hook 表后，tiny Llama 和本地样本完成 2 次优化器更新，两个增量张量非零，保存的 4 个张量均为有限值，回退 0 次。 用相同候选和锁定 Jittor、完整 Qwen2.5-0.5B 与官方 Guanaco，在 RTX 4090 上以 BF16 各跑三步。两侧对齐 168 个 adapter 张量、选列和初始 290 个冻结权重。原生冻结权重未变，Jittor 至少八个改变。单层复现中，锁定版经 Parameter.data 写回后仍有 14,336 个被选列元素改变，集成提交 10ba0dd8 逐值恢复。集成版单独复现 mm(out_dtype) 缺失，BF16 回退的 10,863 个超差值在先转 FP32 后降到 0。CUDA 回退 0 次。作业 198992、199005、199007、199018、199028。 [三步对拍及最小复现](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7080246303) 集成版加 CUDA mm(out_dtype) 候选后用同配置复跑三步，双方 290 个冻结权重保持逐值一致。后两步损失在容差内，三步 logits 和梯度仍超差，第二和第三步的非零学习率更新也超差。CUDA 回退 0 次。作业 199036。 [集成候选复测](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7080544389) |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 候选 d241a7b9f 在单张 Ascend 910B3 运行官方 PaCA 脚本。使用两层 tiny Llama 的 q_proj 和四条合成样本，完成一次优化更新及适配器保存，禁止后端回退，退出码为 0。固定集成版本仍待复验。 |

<a id="poly"></a>

## Poly 多适配器

上游示例: [`examples/poly`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/poly)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | 原版笔记本选择 SuperGLUE 的 test split。已验证四个任务的 12 份官方 Parquet，公开测试标签全部为 -1；原版索引把它们变成每任务一个固定答案，原版 400 条评估的真实标签数为 0。四个 validation split 各有足够的真实标注，仍使用原版 flan-t5-xl、4,000 条训练和 400 条评估、8 轮，使用验证划分启动原生对照，作业 196664。 [数据验证](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7057075944)  原版 FP32 与 BF16 的配对原生 RTX 4090 试跑均完成 4,000/400 数据准备，分别在第一个训练批次触发 CUDA OOM。保持模型、样本、序列长度、批量和轮数，BF16 激活重计算已安排。作业 196664、196695、196713。 激活重计算在首批反向传播丢失路由 task_ids。原生 BF16 以 2 × 4 梯度累积维持有效批量 8，已进入完整训练。Jittor 的同配方准备全 4,000/400 数据后，在首轮 CUDA logits 和 RelaxedBernoulli 的 CPU 均匀噪声混用处失败。RTX 4090 独立复现同时覆盖 RelaxedOneHotCategorical，Torch 侧已定位默认设备作用域覆盖 logits。作业 196713、196760、196834、196898、196916。 [采样复现与实测](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7058493859) 原生 RTX 4090 对照按相同有效批量 8，完成全部八轮、4,000 次更新和每轮 400 条带标签评估。末轮准确率 80.0%，432 个 adapter 张量有限，本地重载后可生成。应用 RelaxedBernoulli 设备修复后，Jittor 完成全部 4,000 次更新及八轮评估，末轮准确率 80.0%。432 个 adapter 张量均有限，本地重载后生成的 token 与原生 Torch 一致，序列为 [0, 71, 1]。CUDA 回退 0 次。 [完整 Jittor 验证](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7060940294)作业 196760、196924。 [原生全程及候选](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7059340674) [框架修复](https://github.com/Jittor/jittor/pull/18252) |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 在固定 Jittor 的 Ascend 910B3 环境离线复验 peft_poly_seq2seq_with_generate.ipynb 中的资产加载，google/flan-t5-xl 的分词器未命中本地缓存。 |

<a id="psoft-finetuning"></a>

## PSoft 微调

上游示例: [`examples/psoft_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/psoft_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | 锁定 Jittor f0e86255 在将 PSoft 适配器迁移至基础层的 CUDA 设备时，Module.to 因 CPU/CUDA 混合 setitem 报错（作业 195813）。集成提交 10ba0dd82 和原生 PyTorch 均用 Qwen2.5-0.5B 完成原版默认 IMDb train[:1%] 的 250 条样本、63 次更新与 31,265 个 token。集成版保存 144 个有限张量，后端回退 0 次。作业 195815、195812。 [验证记录](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7047311628) 仅回移 24464d88d 的 buffer view 重绑定后，完整局部锁定候选在 RTX 4090 完成同一配方的 63 次更新，144 个保存张量有限，CUDA 回退 0 次。将该 Jittor adapter 在原生和补丁版重载，8 条真实 IMDb 验证文本的贪心下一 token 全部一致，1,215,488 个 logits 最大绝对差 0.00322342。作业 196577、196594、196596。 [训练及重载](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7056532782) |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 固定框架版本在 Trainer 初始化时因缺少 torch.npu.manual_seed_all 退出。候选 f22015a061489625fe551161326456745aac3baa 修复了非持久 buffer 视图从 CPU 向 NPU 的迁移。在单张 Ascend 910B3 上使用 TRL 1.2.0、两层 tiny Llama 和四条合成样本，关闭梯度检查点后，官方 PSoft 脚本完成两次更新和适配器保存，CPU 回退为零，退出码为 0。 |

<a id="pvera"></a>

## PVERA 示例

上游示例: [`examples/pvera`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/pvera)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | 锁定 Jittor f0e86255 在导入原版 PVeRA 时缺少 torch.nn.LazyLinear。基于 10ba0dd82 的 LazyLinear 和 Tensor.mode 组合候选版在 RTX 4090 上使用 DINOv2-base 完成 Beans 的 1,034 张训练图、33 批训练、权重保存和重载，并生成 16 次预测的置信区间。两侧独立运行选中同一类别，区间数值见对照记录。候选版后端回退 0 次。作业 195882、195924、195881。 [验证记录](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7048930496) |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 在固定 Jittor 的 Ascend 910B3 环境运行官方 confidence_interval_generation.py，缺少 torch.nn.LazyLinear 并触发 ImportError，退出码为 1。 |

<a id="qalora-finetuning"></a>

## QALoRA 微调

上游示例: [`examples/qalora_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/qalora_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | 原版 TheBloke Llama-2-7B-GPTQ 的公开配置已取回，确认是 4-bit GPTQ、组大小 128。已检查缓存没有权重，隔离原生环境也缺少 GPTQModel、AutoGPTQ 和 Optimum。真实 CUDA GPTQ 加载和训练待验证。 [前置检查记录](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7084882601) |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 在固定 Jittor 的 Ascend 910B3 环境中，离线运行官方 qalora_gptq_finetuning.py 时，加载 TheBloke/Llama-2-7b-GPTQ 的模型文件因本地缓存缺失而退出，退出码为 1。 |

<a id="semantic-segmentation"></a>

## 语义分割

上游示例: [`examples/semantic_segmentation`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/semantic_segmentation)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | 原版 SegFormer 的 q_proj/v_proj 与实际 query/value 层名不同。用实际 8 个 query 和 8 个 value 层，保留 MIT ADE20K 原档案前 150 张图和 135/15 划分。原生 Torch、锁定框架补丁版（张量工厂梯度、nearest-exact 和抗锯齿）及集成抗锯齿候选各完成 50 轮、1,700 次 CUDA 更新，189 个冻结参数不变，64 个 adapter 张量更新且有限，同一运行时本地重载 logits 完全一致。三边原版 NumPy 指标的 mIoU 分别为 0.00022316、0.00027417、0.00012271。两版 Jittor 将 NumPy 指标显式放在 CPU；精确锁定版未经修复仍无法通过。集成候选导出的同一个 adapter 在两个 RTX 4090 运行时重载，273,280 个像素中 272,316 个分类相同，logits 最大绝对差 0.218732，Jittor CUDA 回退 0 次。作业 196474、196567、196568、196578、196579。 [完整训练和重载](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7056436010) 加入输入设备修复后，使用同一已训练候选 adapter 重载全部 15 张验证图。常驻 CUDA 下直接调用原版 NumPy 指标未增加 CUDA 显存，303 项输出与显式 CPU 参考一致，回退 0 次。作业 196603。 [原版指标复验](https://github.com/Jittor/jittor/pull/18247#issuecomment-7056661629) |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 在固定 Jittor 的 Ascend 910B3 环境离线复验 semantic_segmentation_peft_lora.ipynb 中的资产加载，scene_parse_150 的数据集未命中本地缓存。 |

<a id="shira-finetuning"></a>

## ShiRA 微调

上游示例: [`examples/shira_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/shira_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | 锁定 Jittor f0e86255 在 RTX 4090 上执行原版 ShiRA 时，首次前向缺少 Linear 的 _forward_hooks 表。框架 PR #18224 候选版和原生 PyTorch 均使用 OPT-125M，在完整 Alpaca-cleaned 的 51,744 条训练样本和 16 条验证样本上完成 3,234 次更新、评估、保存及适配器重载。每侧保存 48 个有限张量，候选版后端回退 0 次。作业 195873、195894、195872。 [验证记录](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7048607011) |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 固定框架版本在官方脚本设置随机种子时缺少 torch.npu.manual_seed_all。本地候选 3aab00449f221dfe5924fa739a11e98fab68c23d 在单张 Ascend 910B3 上使用两层 tiny Llama 和四条合成样本，完成两次优化更新、评估、适配器保存和重载，默认随机掩码和官方脚本的自定义随机掩码各完成一次运行，CPU 回退均为零。 |

<a id="stable-diffusion"></a>

## Stable Diffusion

上游示例: [`examples/stable_diffusion`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/stable_diffusion)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | 原版 Stable Diffusion LoHa 脚本用完整 SD1.5、六张上游背包图和 512 分辨率。原生在 RTX 4090 上完成默认 TensorBoard 配置的三步，Jittor 10ba0dd8 在 SummaryWriter 处停止。切换到离线 WandB 后，Jittor 在真实 VAE 编码时触发存储检查。给冻结 VAE 加 no-grad 并切换为同步调度后，两侧在同一批归档操作数上完成三步 FP32 训练。前向、损失、梯度和更新均在容差内，686 个冻结张量逐值不变，CUDA 回退 0 次。作业 199261、199269、199274。 [三步对拍与阻塞记录](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7084203647) 同样控制下的 LoKr 三步前向、损失、梯度和更新均在容差内，两侧保存的 834 个有限 adapter 张量键名与形状一致。额外安装 TensorBoardX 2.6.4 后，LoHa 原版 TensorBoard 入口完成一步，实际写出 loss 和学习率事件。两项 Jittor 复测 CUDA 回退均为 0。作业 199302、199306。 [LoKr 与 TensorBoard 复测](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7084654032) |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 在固定 Jittor 的 Ascend 910B3 环境中，运行官方 inc_flux_lora_hpu.py 时，导入 neural_compressor 失败，退出码为 1。 |

<a id="supertuning-finetuning"></a>

## SuperTuning 微调

上游示例: [`examples/supertuning_finetuning`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/supertuning_finetuning)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | 锁定框架与集成提交 10ba0dd8 上，原 SuperTuning 在首次训练前向访问 Linear 的 hook 表时停止。加入框架 hook 表修复后，RTX 4090 上的未修改上游脚本在同一 tiny Llama 和本地样本上完成一轮及 4 次更新，4 个 adapter 张量和 6 个优化器张量均为有限值，后端回退 0 次。作业 195075 和 195090。 合并模块钩子与版本化权重候选 71c31c46 后，作业 195143 通过 51 项回归，并复现四次更新及逐字节一致的 adapter。 |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 本地候选 53e6172fe9b9b3db2583fcefd499caea3610920f 发布模块钩子表后，官方 Super-Tuning 脚本在 1 张 Ascend 910B3 上使用两层 tiny Llama、q_proj 和 4 条合成训练记录完成一轮训练，保存了适配器与随机状态检查点。禁止后端回退，退出码为 0。集成固定版本的验收仍待完成。 |

<a id="xlora"></a>

## X-LoRA

上游示例: [`examples/xlora`](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/xlora)

| 设备 | 结果 | 验证范围与限制 |
| --- | --- | --- |
| CPU | 未验证 | 全部配置未验证 |
| NVIDIA / CUDA | 阻塞 | 原版示例的唯一运行时依赖是 Mistral.rs。固定提交中的基座模型、X-LoRA 模型和排序文件仍为占位值。隔离的原生环境运行原版入口时因缺少 mistralrs 在第 1 行退出。配置完整的 Mistral.rs 推理待验证。 [前置检查记录](https://github.com/JittorEcosystem/jittor-peft/pull/26#issuecomment-7084882601) |
| AMD / ROCm | 不适用 | ROCm 不在本仓范围内 |
| Ascend | 阻塞 | 在固定 Jittor 的 Ascend 910B3 环境运行官方 xlora_inference_mistralrs.py，缺少 mistralrs 并触发 ModuleNotFoundError，退出码为 1。 |
