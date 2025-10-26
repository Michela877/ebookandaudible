import asyncio
import edge_tts

async def main():
    # Usa voce italiana naturale
    voice = "it-IT-MarcelloMultilingualNeural"  # puoi vedere altre voci con edge-tts --list-voices
    with open("trascrizione_tradotta.txt", "r", encoding="utf-8") as f:
        text = f.read()
    
    # Pulisci testo come fai già
    import re
    clean_text = re.sub(r'[^a-zA-Z0-9àèéìòù\s\.,;:!?\'"()\[\]-]', '', text)
    clean_text = clean_text.replace('.', '. ...')
    clean_text = clean_text.replace(';', '; ...')
    clean_text = clean_text.replace(':', ': ...')

    # Salva audio in file mp3
    tts = edge_tts.Communicate(clean_text, voice)
    await tts.save("output.mp3")

# Esegui
asyncio.run(main())
