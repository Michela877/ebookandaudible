encodings = ["utf-8", "utf-16", "latin1"]

for enc in encodings:
    try:
        with open("trascrizione.txt", "r", encoding=enc) as f:
            raw = f.read()
        print(f"✅ File letto con codifica: {enc}")
        break
    except UnicodeDecodeError:
        continue
else:
    print("❌ Nessuna codifica ha funzionato.")
    exit()

# Ora puoi continuare con la pulizia del testo
import re
texts = re.findall(r"'text':\s*'([^']+)'", raw)
cleaned_text = " ".join(texts)

with open("trascrizione.txt", "w", encoding="utf-8") as f:
    f.write(cleaned_text)

print("✅ File ripulito e sovrascritto.")
