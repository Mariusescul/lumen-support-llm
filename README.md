# Lumen Home support assistant: QLoRA fine-tune of Qwen3-4B

Portfolio project: fine-tune `Qwen/Qwen3-4B-Instruct-2507` with QLoRA into a customer-support assistant for a **fictional** lighting shop, then evaluate it against the base model on held-out questions.

Weights and model card: Hugging Face `Mariusescul/lumen-support-qwen3-4b-qlora`.

## Pipeline
1. `kb.md` – the fictional shop policies (single source of truth)
2. `build_dataset.py` – builds `train.jsonl` (288 chat examples) and `test.jsonl` (30 held-out questions with required keywords)
3. `train_qlora.py` – QLoRA training (TRL SFTTrainer, loss on assistant tokens only)
4. `eval.py` – base vs. fine-tuned answers, keyword check, writes `results.md` / `results.json`

Run (1x 24 GB GPU): `pip install -U transformers trl peft accelerate bitsandbytes datasets`, then `USE_HUB_KERNELS=0 python train_qlora.py` and `USE_HUB_KERNELS=0 python eval.py`. (`USE_HUB_KERNELS=0` avoids a Hugging Face rate-limit error seen with transformers 5.x on shared IPs.)

## Results (30 held-out questions)
Keyword check: base 13/30, fine-tuned 30/30. After reading all answers myself: base about 8/30, fine-tuned 29/30; one fine-tuned answer invents "15,000 hours (E14)" for bulb life. See `results.md`.

## Honest limitations
- All data is synthetic and template-generated from `kb.md`. The test questions rephrase topics seen in training, so this measures fact retention, not generalisation.
- For a real shop with changing policies, RAG (retrieval over current documents) is usually the better choice; a real project would combine it with fine-tuning for tone and format.
- English only; 288 examples; crude keyword metric.

Training ran for about 2 minutes on a rented RTX 3090 (about $0.34 for the whole session). License: code MIT, base model Apache-2.0.
