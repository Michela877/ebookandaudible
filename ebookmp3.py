import asyncio
import edge_tts
import re
import time
import sys
from datetime import datetime

async def main():
    start_time = time.time()
    start_datetime = datetime.now()
    
    print("=" * 50)
    print(f"🚀 INIZIO GENERAZIONE AUDIO")
    print(f"📅 {start_datetime.strftime('%H:%M:%S')}")
    print("=" * 50)
    
    voice = "it-IT-GiuseppeMultilingualNeural"
    
    print("📖 Lettura file...")
    with open("trascrizione_tradotta.txt", "r", encoding="utf-8") as f:
        text = f.read()
    
    print("🧹 Pulizia testo...")
    clean_text = re.sub(r'[^a-zA-Z0-9àèéìòù\s\.,;:!?\'"()\[\]-]', '', text)
    clean_text = clean_text.replace('.', '. ...')
    clean_text = clean_text.replace(';', '; ...')
    clean_text = clean_text.replace(':', ': ...')
    
    word_count = len(clean_text.split())
    char_count = len(clean_text)
    
    print(f"📝 {word_count:,} parole | {char_count:,} caratteri")
    print(f"⏱️ Stimato: ~{char_count/500:.1f}s (~{(char_count/500)/60:.1f}m)")
    print("-" * 50)
    print("🎤 Generazione... (premi Ctrl+C per interrompere)")
    print("-" * 50)
    
    # Spinner animato
    spinner = ['⠋', '⠙', '⠹', '⠸', '⠼', '⠴', '⠦', '⠧', '⠇', '⠏']
    spinner_idx = 0
    last_update = time.time()
    
    # Funzione per mostrare il tempo che passa
    async def show_progress():
        nonlocal spinner_idx
        while True:
            elapsed = time.time() - start_time
            # Mostra tempo trascorso
            sys.stdout.write(f'\r⏱️ Tempo trascorso: {elapsed:.0f}s ({elapsed/60:.1f}m) {spinner[spinner_idx]}')
            sys.stdout.flush()
            spinner_idx = (spinner_idx + 1) % len(spinner)
            await asyncio.sleep(0.1)
    
    # Avvia il progresso in background
    progress_task = asyncio.create_task(show_progress())
    
    try:
        # Genera audio
        tts = edge_tts.Communicate(clean_text, voice)
        await tts.save("output.mp3")
        
        # Ferma lo spinner
        progress_task.cancel()
        
        # Fine
        total_time = time.time() - start_time
        print("\n" + "=" * 50)
        print("✅ AUDIO COMPLETATO!")
        print(f"⏱️ Tempo: {total_time:.2f}s ({total_time/60:.2f}m)")
        print(f"📊 {char_count/total_time:.1f} caratteri/s")
        print(f"📁 output.mp3")
        print("=" * 50)
        
    except KeyboardInterrupt:
        progress_task.cancel()
        print("\n\n⚠️ Interrotto dall'utente")
    except Exception as e:
        progress_task.cancel()
        print(f"\n❌ Errore: {e}")

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n\n⚠️ Interrotto")
