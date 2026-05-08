import asyncio
from src.content_generator import ContentGenerator
from src.audio_generator import AudioGenerator

async def test_modules():
    print("Testing ContentGenerator...")
    gen = ContentGenerator()
    fact = gen.get_fact()
    print(f"Fact: {fact}")
    assert len(fact) > 0

    print("Testing AudioGenerator...")
    audio_gen = AudioGenerator()
    path = await audio_gen.generate_audio("Test fact for testing.", "test_precommit.mp3")
    print(f"Audio path: {path}")
    import os
    assert os.path.exists(path)
    os.remove(path)
    print("Pre-commit tests passed!")

if __name__ == "__main__":
    asyncio.run(test_modules())
