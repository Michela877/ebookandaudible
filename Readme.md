python3 -m venv .venv
.venv\Scripts\Activate.ps1
.\.venv\Scripts\python.exe codifica.py
con questo comando si prende il testo dal video di youtube
python -m youtube_transcript_api _PStZNlJptQ > trascrizione.txt
python -m youtube_transcript_api feN4w3iZHus --languages es > trascrizione.txt
python -m youtube_transcript_api feN4w3iZHus --languages es en> trascrizione.txt
python .\codifica.py
con questo codifichi il txt soltanto in testo 

con questo lo traduci 
python .\traduci.py
usare ebookmp3.py per audio con linguaggio naturale
powershell -ExecutionPolicy Bypass -Command ".\texttospeach.ps1"


python .\texttospeach.py

pip install --upgrade youtube-transcript-api
pip install googletrans==4.0.0-rc1
pip install deep-translator

python -m pip install pyttsx3
pip install edge-tts
