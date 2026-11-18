# Quickstart

1. Install Jittor `2.0.2` (`0a23c2410cf3571e15200466b4caf4019f90d8cf`) and enable `jittor.compat` (`JITTOR_TORCH_SHIM=1`);
2. Install upstream `peft` at `https://github.com/huggingface/peft` @ `c77c81b9bfd0947e855a81303129a7202842877a`;
3. Keep using the official API; start from the minimal examples under `examples/`;
4. Run the [upstream tests](upstream-guide.en.md) once and record the environment,
   device count and result on the [validation page](validation.en.md).

Why this repository exists: LoRA and QLoRA gate every fine-tune: adapter injection into nn.Linear, state-dict round trips and the transformers integration.

This checkout has not been validated on a device; commands follow the upstream
documentation.
