# Feature and hardware support

[中文](support.md) · [English](support.en.md)

Unit tests first, then the common core tasks. A state is the declared support boundary; it becomes verified only after a real run bound to the current pin.

| Task | CPU | NVIDIA / CUDA | AMD / ROCm | Ascend |
| --- | --- | --- | --- | --- |
| [Unit tests](testing.md) | Verified | Unverified | Unverified | Unverified |
| [Causal-LM LoRA fine-tuning](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/causal_language_modeling) | Unverified | Unverified | Not applicable | Unverified |
| [Sequence-classification fine-tuning](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/sequence_classification) | Unverified | Unverified | Not applicable | Unverified |
| [Image-classification fine-tuning](https://github.com/huggingface/peft/tree/c77c81b9bfd0947e855a81303129a7202842877a/examples/image_classification) | Unverified | Unverified | Not applicable | Unverified |
