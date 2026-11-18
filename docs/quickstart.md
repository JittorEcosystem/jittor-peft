# 安装与使用

1. 按 Jittor 的方式安装 `2.0.2`（`0a23c2410cf3571e15200466b4caf4019f90d8cf`）并启用 `jittor.compat`（`JITTOR_TORCH_SHIM=1`）；
2. 在 `https://github.com/huggingface/peft` 按固定提交 `c77c81b9bfd0947e855a81303129a7202842877a` 取上游 checkout；
3. 先用 `python examples/minimal.py` 确认接入；再在上游 checkout 内按示例自身文档
   运行官方示例（任务与入口见[功能与芯片支持](support.md)）；
4. 跑一次[上游测试](upstream-guide.md)并把环境、卡数与结果补到[验证记录](validation.md)。

原因：LoRA/QLoRA 是所有微调的门槛：适配器注入 `nn.Linear`、state dict 往返、与 transformers 的集成。

本 checkout 尚未做过设备验证，命令以上游文档为准。
