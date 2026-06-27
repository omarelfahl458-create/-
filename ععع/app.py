from templates import build_contract
from contract_generator import generate_pdf
import os

os.makedirs("output", exist_ok=True)

print("🧾 Smart Contract Generator")

client = input("اسم العميل: ")
provider = input("اسم مقدم الخدمة: ")
service = input("وصف الخدمة: ")
price = input("المبلغ: ")
duration = input("مدة التنفيذ (أيام): ")

# 🔥 توليد النص
contract_text = build_contract(client, provider, service, price, duration)

# 📄 اسم الملف
file_name = f"output/contract_{client}.pdf"

# 🧾 توليد PDF
generate_pdf(contract_text, file_name)

print("\n✅ تم إنشاء العقد بنجاح!")
print("📁 الملف موجود في:", file_name)