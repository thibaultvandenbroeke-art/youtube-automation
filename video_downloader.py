from moviepy import VideoFileClip, AudioFileClip, TextClip, CompositeVideoClip
import os

class VideoAssembler:
    def __init__(self):
        self.width = 1080
        self.height = 1920
        # Create output directory if it doesn't exist
        os.makedirs("output", exist_ok=True)

    def create_video(self, video_path, audio_path, text, output_filename):
        # Load clips
        video = VideoFileClip(video_path)
        audio = AudioFileClip(audio_path)
        
        # Trim video to match audio duration or loop it
        if video.duration < audio.duration:
            # Simple speed adjust if close, or just use the video as is if it's long enough
            video = video.with_duration(audio.duration)
        else:
            video = video.with_duration(audio.duration)
            
        video = video.with_audio(audio)
        
        # Resize video to 1080x1920 (crop/fill)
        video = self._resize_and_crop(video, self.width, self.height)

        # Create Text Overlays
        words = text.split()
        clips = [video]
        
        # We divide the text into chunks of 3-5 words
        chunk_size = 4
        chunks = [" ".join(words[i:i + chunk_size]) for i in range(0, len(words), chunk_size)]
        
        chunk_duration = audio.duration / len(chunks)
        
        for i, chunk in enumerate(chunks):
            start_time = i * chunk_duration
            # Create text clip without hardcoded font path (will use default or ImageMagick's choice)
            try:
                txt_clip = TextClip(
                    text=chunk.upper(),
                    font_size=70,
                    color='white',
                    stroke_color='black',
                    stroke_width=2,
                    method='caption',
                    size=(self.width - 200, None)
                )
            except Exception as e:
                print(f"Error creating TextClip (is ImageMagick installed?): {e}")
                # Fallback to no text if it fails
                continue
            
            txt_clip = txt_clip.with_start(start_time).with_duration(chunk_duration).with_position('center')
            clips.append(txt_clip)

        final_video = CompositeVideoClip(clips)
        
        output_path = os.path.join("output", output_filename)
        final_video.write_videofile(output_path, fps=24, codec="libx264", audio_codec="aac")
        
        return output_path

    def _resize_and_crop(self, clip, target_w, target_h):
        # Simple resize keeping aspect ratio and then cropping
        w, h = clip.size
        target_ratio = target_w / target_h
        current_ratio = w / h
        
        if current_ratio > target_ratio:
            # Too wide
            new_h = target_h
            new_w = int(target_h * current_ratio)
            clip = clip.resized(height=new_h)
            # Crop width
            margin = (clip.w - target_w) // 2
            clip = clip.cropped(x1=margin, y1=0, x2=margin + target_w, y2=target_h)
        else:
            # Too tall
            new_w = target_w
            new_h = int(target_w / current_ratio)
            clip = clip.resized(width=new_w)
            # Crop height
            margin = (clip.h - target_h) // 2
            clip = clip.cropped(x1=0, y1=margin, x2=target_w, y2=margin + target_h)
            
        return clip.resized((target_w, target_h))

if __name__ == "__main__":
    # For testing, you would need a sample mp4 and mp3
    pass
