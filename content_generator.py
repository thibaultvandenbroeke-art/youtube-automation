import asyncio
import edge_tts
import os

class AudioGenerator:
    def __init__(self):
        # List of good male/female English voices
        self.voices = [
            "en-US-GuyNeural",
            "en-US-JennyNeural",
            "en-GB-RyanNeural",
            "en-GB-SoniaNeural"
        ]

    async def generate_audio(self, text, filename, voice=None):
        if not voice:
            voice = self.voices[0]
            
        communicate = edge_tts.Communicate(text, voice)
        filepath = os.path.join("assets", filename)
        await communicate.save(filepath)
        return filepath

if __name__ == "__main__":
    ag = AudioGenerator()
    asyncio.run(ag.generate_audio("Hello, this is a test for the YouTube automation agent.", "test_audio.mp3"))
