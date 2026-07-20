# download_model.py
from transformers import AutoModelForCausalLM, AutoTokenizer

# مدل فارسی (بهتر از TinyLlama برای فارسی)
model_name = "VikhyatK/farsigram-1.5b"  # یا "HooshvareLab/farsbert"

print("در حال دانلود مدل فارسی...")
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForCausalLM.from_pretrained(model_name)
print("دانلود کامل شد!")