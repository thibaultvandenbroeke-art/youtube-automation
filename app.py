import asyncio
import os
import time
from flask import Flask, request, send_file, jsonify
from dotenv import load_dotenv

# Import our existing modules
from src.content_generator import ContentGenerator
from src.video_downloader import VideoDownloader
from src.audio_generator import AudioGenerator
from src.video_assembler import VideoAssembler

load_dotenv()

app = Flask(__name__)

# Create directories
os.makedirs("assets", exist_ok=True)
os.makedirs("output", exist_ok=True)

@app.route('/health', methods=['GET'])
def health():
    return jsonify({"status": "ok", "message": "YouTube Automation Service is running"})

@app.route('/generate', methods=['POST', 'GET'])
def generate_video():
    # Run the async generation in a separate thread or just run it synchronously for simplicity in this context
    # Flask is sync, so we use a helper to run our async audio gen
    
    try:
        print("🚀 Starting Video Generation...")
        
        # 1. Content
        gen = ContentGenerator()
        fact = gen.get_fact()
        print(f"Fact: {fact}")

        # 2. Video
        downloader = VideoDownloader()
        keywords = ["universe", "nature", "science", "technology", "abstract"]
        query = keywords[int(time.time()) % len(keywords)]
        video_url = downloader.fetch_video(query)
        
        if not video_url:
            return jsonify({"error": "Could not find video on Pexels"}), 500
        
        video_path = downloader.download_video(video_url, f"bg_{int(time.time())}.mp4")

        # 3. Audio (Run async in sync)
        audio_gen = AudioGenerator()
        audio_filename = f"voice_{int(time.time())}.mp3"
        audio_path = asyncio.run(audio_gen.generate_audio(fact, audio_filename))

        # 4. Assemble
        assembler = VideoAssembler()
        output_filename = f"final_video_{int(time.time())}.mp4"
        final_path = assembler.create_video(video_path, audio_path, fact, output_filename)

        print(f"✅ Video created: {final_path}")
        
        # Return the video file
        return send_file(final_path, as_attachment=True)

    except Exception as e:
        print(f"❌ Error: {str(e)}")
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    # Railway uses PORT env var
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)
