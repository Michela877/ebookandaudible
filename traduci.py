from deep_translator import GoogleTranslator

# -----------------------------
# Funzioni di utilità
# -----------------------------

def clean_text(text):
    """
    Rimuove caratteri speciali indesiderati, tranne: .,;:
    """
    import re
    return re.sub(r"[^a-zA-Z0-9\s.,;:]", "", text)

def split_into_char_blocks(text, block_size=3000):
    """
    Divide il testo in blocchi di block_size caratteri.
    """
    blocks = []
    for i in range(0, len(text), block_size):
        blocks.append(text[i:i+block_size])
    return blocks

def translate_block(block):
    """
    Traduce un singolo blocco di testo dall'inglese all'italiano.
    """
    if not block.strip():
        return block
    translated = GoogleTranslator(source='en', target='it').translate(block)
    return translated if translated else block

# -----------------------------
# Funzione principale
# -----------------------------

def translate_file_in_char_blocks(input_file, output_file, block_size=3000):
    # Lettura file robusta
    try:
        with open(input_file, "r", encoding="utf-8") as f:
            text = f.read()
        print("✅ File letto con codifica UTF-8")
    except UnicodeDecodeError:
        with open(input_file, "r", encoding="utf-16", errors="ignore") as f:
            text = f.read()
        print("⚠️ File letto con codifica UTF-16 (ignore errors)")

    # Pulizia testo
    text = clean_text(text)
    print("✅ Testo ripulito dai caratteri speciali")

    # Creazione blocchi
    blocks = split_into_char_blocks(text, block_size=block_size)
    print(f"🔹 Numero di blocchi creati: {len(blocks)}")

    # Traduzione blocco per blocco
    translated_blocks = []
    for i, block in enumerate(blocks, start=1):
        print(f"🔹 Traduzione blocco {i}/{len(blocks)}...")
        translated_blocks.append(translate_block(block))

    # Unisci blocchi tradotti
    full_translated_text = "\n\n".join(translated_blocks)
    with open(output_file, "w", encoding="utf-8") as f:
        f.write(full_translated_text)

    print(f"\n✅ Traduzione completa salvata in '{output_file}'.")

# -----------------------------
# Esecuzione script
# -----------------------------

if __name__ == "__main__":
    input_file = r"trascrizione.txt"
    output_file = r"trascrizione_tradotta.txt"
    translate_file_in_char_blocks(input_file, output_file, block_size=3000)
