"""Attach a LoRA adapter to a pinned transformers checkpoint.

Set MODEL_DIR to a local checkpoint directory; nothing is downloaded.
"""
import os
from peft import LoraConfig, get_peft_model
from transformers import AutoModelForCausalLM

model = AutoModelForCausalLM.from_pretrained(os.environ["MODEL_DIR"])
model = get_peft_model(model, LoraConfig(r=8, target_modules=["q_proj", "v_proj"]))
model.print_trainable_parameters()
