# Gebruik een Python base image
FROM python:3.11-slim

# Installeer systeem afhankelijkheden: FFmpeg en ImageMagick
RUN apt-get update && apt-get install -y \
    ffmpeg \
    imagemagick \
    fonts-dejavu-core \
    && rm -rf /var/lib/apt/lists/*

# Configureer ImageMagick policy om tekstbewerking toe te staan (nodig voor MoviePy)
RUN sed -i 's/domain="path" rights="none" pattern="@\*"/domain="path" rights="read|write" pattern="@\*"/g' /etc/ImageMagick-6/policy.xml

# Zet de werkmap
WORKDIR /app

# Kopieer requirements en installeer python pakketten
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Kopieer de rest van de code
COPY . .

# Maak mappen aan voor assets en output
RUN mkdir -p assets output

# Start de app (Railway stelt de PORT automatisch in)
CMD ["python", "app.py"]
