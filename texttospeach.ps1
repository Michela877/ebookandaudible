Add-Type -AssemblyName System.Speech
$synthesizer = New-Object -TypeName System.Speech.Synthesis.SpeechSynthesizer

# Imposta la velocità di lettura (più lenta)
$synthesizer.Rate = -1  # da -10 (molto lento) a +10 (molto veloce)

# Leggi il file e conserva la punteggiatura utile
$text = Get-Content "trascrizione_tradotta.txt" -Raw

# Rimuove solo simboli strani
$cleanText = ($text -replace '[^a-zA-Z0-9àèéìòù\s\.,;:!?''"()\[\]-]', '')

# Aggiungi pause naturali
$cleanText = $cleanText -replace '\.', '. ...'
$cleanText = $cleanText -replace ';', '; ...'
$cleanText = $cleanText -replace ':', ': ...'

# Leggi riga per riga per dare tempo di respirare
$cleanText -split "`n" | ForEach-Object {
    $line = $_.Trim()
    if ($line -ne "") {
        $synthesizer.Speak($line)
        Start-Sleep -Milliseconds 300  # piccola pausa extra tra righe
    }
}
