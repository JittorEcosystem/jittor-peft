# 安装与使用

1. 按 Jittor 的方式安装 `2.0.2`（`0a23c2410cf3571e15200466b4caf4019f90d8cf`）并启用 `jittor.compat`（`JITTOR_TORCH_SHIM=1`）；
2. 安装上游 `peft` 到这个提交：`https://github.com/huggingface/peft` @ `c77c81b9bfd0947e855a81303129a7202842877a`；
3. 用官方 API 原样使用，先跑 `examples/` 里的最小示例；
4. 跑一次[上游测试](upstream-guide.md)并把环境、卡数与结果补到[验证记录](validation.md)。

原因：LoRA/QLoRA 是所有微调的门槛：适配器注入 `nn.Linear`、state dict 往返、与 transformers 的集成。

本 checkout 尚未做过设备验证，命令以上游文档为准。
