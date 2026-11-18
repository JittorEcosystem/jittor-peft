"""本仓最小接入示例：在 Jittor 模块上注入 PEFT LoRA 适配器。

任务与验收范围见 support/tasks.json；本文件只是接入冒烟，未在设备上验证。
"""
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
