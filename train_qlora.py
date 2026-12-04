"""QLoRA fine-tune of Qwen3-4B-Instruct-2507 on the Lumen Home support dataset."""
import json, torch
from datasets import Dataset
from peft import LoraConfig
from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig
from trl import SFTConfig, SFTTrainer

BASE = "Qwen/Qwen3-4B-Instruct-2507"
tok = AutoTokenizer.from_pretrained(BASE)

rows = []
for line in open("train.jsonl", encoding="utf-8"):
    m = json.loads(line)["messages"]
    # prompt/completion format: loss is computed on the assistant answer only
    rows.append({"prompt": m[:2], "completion": m[2:]})
ds = Dataset.from_list(rows)

bnb = BitsAndBytesConfig(load_in_4bit=True, bnb_4bit_quant_type="nf4",
                         bnb_4bit_compute_dtype=torch.bfloat16, bnb_4bit_use_double_quant=True)
model = AutoModelForCausalLM.from_pretrained(BASE, quantization_config=bnb,
                                             torch_dtype=torch.bfloat16, device_map={"": 0})

lora = LoraConfig(r=16, lora_alpha=32, lora_dropout=0.05, task_type="CAUSAL_LM",
                  target_modules=["q_proj","k_proj","v_proj","o_proj","gate_proj","up_proj","down_proj"])

cfg = SFTConfig(output_dir="out", num_train_epochs=3, per_device_train_batch_size=4,
                gradient_accumulation_steps=4, learning_rate=2e-4, lr_scheduler_type="cosine",
                warmup_steps=3, logging_steps=5, save_strategy="no", bf16=True,
                gradient_checkpointing=True, max_length=512, report_to="none", seed=42)

trainer = SFTTrainer(model=model, args=cfg, train_dataset=ds, processing_class=tok, peft_config=lora)
trainer.train()
trainer.model.save_pretrained("lumen-support-lora")
tok.save_pretrained("lumen-support-lora")
print("Saved adapter to lumen-support-lora/")
