import pyttsx3
import re

engine = pyttsx3.init()

# Imposta la velocità di lettura più lenta
engine.setProperty('rate', 150)

# Imposta voce maschile o preferita
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)  # cambia indice per provare altre voci

# Leggi file
with open("trascrizione_tradotta.txt", "r", encoding="utf-8") as f:
    text = f.read()

# Pulisci testo
clean_text = re.sub(r'[^a-zA-Z0-9àèéìòù\s\.,;:!?\'"()\[\]-]', '', text)

# Inserisci pause più naturali: aggiungi '...' dopo punti, e pausa extra dopo paragrafi
clean_text = clean_text.replace('.', '. ...')
clean_text = clean_text.replace(';', '; ...')
clean_text = clean_text.replace(':', ': ...')

# Leggi riga per riga per dare tempo di respirare
for sentence in clean_text.split('\n'):
    if sentence.strip():
        engine.say(sentence)
        engine.runAndWait()
