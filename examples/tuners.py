"""Inject a LoRA adapter into a Jittor module through the official PEFT API."""
import jittor as jt
from jittor import nn
from peft import LoraConfig, get_peft_model


class Toy(nn.Module):
    def __init__(self):
        super().__init__()
        self.proj = nn.Linear(8, 8)

    def execute(self, x):
        return self.proj(x)


model = get_peft_model(Toy(), LoraConfig(r=4, target_modules=["proj"]))
print(tuple(model(jt.randn((2, 8))).shape))
