import asyncio
import os
import sys
from dotenv import load_dotenv

from content_generator import ContentGenerator
from video_downloader import VideoDownloader
from audio_generator import AudioGenerator
from video_assembler import VideoAssembler

async def main():
    print("🚀 Starting YouTube Shorts Automation Agent...")
    load_dotenv()
    
    # Create necessary directories
    os.makedirs("assets", exist_ok=True)
    os.makedirs("output", exist_ok=True)
    
    if not os.getenv("PEXELS_API_KEY"):
        print("❌ Error: PEXELS_API_KEY not found in .env file.")
        print("Please get a free API key from https://www.pexels.com/api/ and add it to your .env file.")
        return

    # 1. Generate Content
    print("📝 Generating interesting fact...")
    gen = ContentGenerator()
    fact = gen.get_fact()
    print(f"Fact: {fact}")

    # 2. Get Video
    print("🎬 Searching for background video...")
    downloader = VideoDownloader()
    # Simple keyword extraction (just use 'nature' or 'space' as a fallback if nothing specific)
    # For now, we use general high-quality keywords for the niche
    keywords = ["nature", "universe", "abstract", "technology", "ocean"]
    query = keywords[hash(fact) % len(keywords)]
    
    video_url = downloader.fetch_video(query)
    if not video_url:
        print("❌ Could not find a suitable video on Pexels.")
        return
    
    video_path = downloader.download_video(video_url, "temp_bg.mp4")
    if not video_path:
        print("❌ Download failed.")
        return

    # 3. Generate Audio
    print("🎙️ Generating voice-over...")
    audio_gen = AudioGenerator()
    audio_path = await audio_gen.generate_audio(fact, "temp_voice.mp3")

    # 4. Assemble Video
    print("🎞️ Assembling final video (this might take a minute)...")
    assembler = VideoAssembler()
    output_filename = f"short_{int(asyncio.get_event_loop().time())}.mp4"
    final_path = assembler.create_video(video_path, audio_path, fact, output_filename)

    print(f"✅ Success! Your video is ready at: {final_path}")
    
    # Clean up temp files
    # os.remove(video_path)
    # os.remove(audio_path)

if __name__ == "__main__":
    asyncio.run(main())
