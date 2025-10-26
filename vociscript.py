import asyncio
import edge_tts

async def list_voices():
    voices = await edge_tts.VoicesManager.create()
    for voice in voices.voices:
        if "it-IT" in voice["ShortName"]:
            print(voice["ShortName"], "-", voice["Gender"], "-", voice["Locale"])

asyncio.run(list_voices())
