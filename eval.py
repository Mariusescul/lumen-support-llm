"""Compare base model vs fine-tuned adapter on held-out questions (keyword check)."""
import json, torch
from peft import PeftModel
from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig

BASE = "Qwen/Qwen3-4B-Instruct-2507"
tok = AutoTokenizer.from_pretrained(BASE)
bnb = BitsAndBytesConfig(load_in_4bit=True, bnb_4bit_quant_type="nf4",
                         bnb_4bit_compute_dtype=torch.bfloat16, bnb_4bit_use_double_quant=True)
base = AutoModelForCausalLM.from_pretrained(BASE, quantization_config=bnb,
                                            torch_dtype=torch.bfloat16, device_map={"": 0})
model = PeftModel.from_pretrained(base, "lumen-support-lora")
model.eval()
tests = [json.loads(l) for l in open("test.jsonl", encoding="utf-8")]

def ask(system, q):
    msgs = [{"role": "system", "content": system}, {"role": "user", "content": q}]
    ids = tok.apply_chat_template(msgs, add_generation_prompt=True, return_tensors="pt",
                                  return_dict=True).to(model.device)
    with torch.no_grad():
        out = model.generate(**ids, max_new_tokens=160, do_sample=False)
    return tok.decode(out[0][ids["input_ids"].shape[1]:], skip_special_tokens=True).strip()

def passed(ans, kws):
    a = ans.lower()
    return all(any(k.lower() in a for k in group) for group in kws)

res = []
for t in tests:
    with model.disable_adapter():
        b = ask(t["system"], t["question"])
    f = ask(t["system"], t["question"])
    res.append({"question": t["question"], "base": b, "base_ok": passed(b, t["keywords"]),
                "tuned": f, "tuned_ok": passed(f, t["keywords"])})
    print(res[-1]["question"], "| base:", res[-1]["base_ok"], "| tuned:", res[-1]["tuned_ok"])

n = len(res)
bs, ts = sum(r["base_ok"] for r in res), sum(r["tuned_ok"] for r in res)
json.dump(res, open("results.json", "w"), indent=2, ensure_ascii=False)
with open("results.md", "w", encoding="utf-8") as f:
    f.write(f"# Results (keyword check, {n} held-out questions)\n\nBase: {bs}/{n}  |  Fine-tuned: {ts}/{n}\n\n")
    for r in res:
        f.write(f"**Q:** {r['question']}\n\n- Base ({'pass' if r['base_ok'] else 'fail'}): {r['base']}\n- Tuned ({'pass' if r['tuned_ok'] else 'fail'}): {r['tuned']}\n\n")
print(f"\nBASE {bs}/{n}  TUNED {ts}/{n}")
