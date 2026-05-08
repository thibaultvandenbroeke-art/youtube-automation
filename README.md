# 🚀 YouTube Automation AI Agent (Shorts)

Deze AI agent genereert automatisch korte, "viral-worthy" video's (YouTube Shorts, TikTok, Instagram Reels) over interessante feitjes. Alles is gebouwd met gratis tools en bibliotheken.

## 📋 Benodigdheden

1. **Python 3.10+**
2. **Pexels API Key**: Ga naar [Pexels API](https://www.pexels.com/api/) en maak een gratis account aan om je API key te krijgen. Dit is nodig om de achtergrondvideo's te downloaden.
3. **ImageMagick**: Dit is nodig voor MoviePy om tekst op video's te plaatsen.
   - **Windows**: Download de installer van de [ImageMagick website](https://imagemagick.org/script/download.php#windows). Vink "Install legacy utilities (e.g. convert)" aan tijdens installatie.
   - **macOS**: `brew install imagemagick`
   - **Linux**: `sudo apt install imagemagick`

## ⚙️ Installatie

1. Clone deze repository of download de bestanden.
2. Installeer de benodigde Python bibliotheken:
   ```bash
   pip install "moviepy>=2.0.0" edge-tts requests python-dotenv
   ```
3. Maak een bestand aan genaamd `.env` in de hoofdmap en voeg je Pexels API key toe:
   ```env
   PEXELS_API_KEY=jouw_api_key_hier
   ```

## 🚀 Hoe te gebruiken

Run het hoofdscript om een nieuwe video te genereren:

```bash
python3 src/main.py
```

Het script zal:
1. Een interessant feitje ophalen (via API of interne database).
2. Een passende verticale achtergrondvideo zoeken op Pexels.
3. Een AI voice-over genereren (Engels).
4. Alles samenvoegen met ondertiteling.
5. De uiteindelijke video opslaan in de map `output/`.

## 📁 Projectstructuur

- `src/`: De broncode van de AI agent.
  - `main.py`: Het startpunt van de applicatie.
  - `content_generator.py`: Verantwoordelijk voor het bedenken van de tekst.
  - `video_downloader.py`: Haalt beelden op van Pexels.
  - `audio_generator.py`: Maakt de voice-over.
  - `video_assembler.py`: Voegt alles samen tot één video.
- `assets/`: Tijdelijke opslag voor downloads.
- `output/`: Hier vind je jouw voltooide video's.

## 🛠️ Aanpassingen

- **Niche veranderen**: Pas de keywords in `src/main.py` aan of verander de facts in `src/content_generator.py`.
- **Stem aanpassen**: Verander de stem in `src/audio_generator.py`. Bekijk de [edge-tts documentatie](https://github.com/rany2/edge-tts) voor alle beschikbare stemmen.
- **Lettertype**: Je kunt het lettertype en de styling aanpassen in `src/video_assembler.py`.

## ⚠️ Belangrijk
Het genereren van de video kan even duren afhankelijk van je internetverbinding en de snelheid van je computer. Zorg dat je voldoende schijfruimte hebt voor de tijdelijke bestanden in de `assets/` map.
