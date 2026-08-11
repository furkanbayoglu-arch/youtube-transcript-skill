#!/usr/bin/env python3
"""
YouTube video transkriptlerini çekip Markdown dosyasına kaydeder.

Kurulum (bir kere):
    pip install youtube-transcript-api requests

Kullanım:
    python yt_transkript.py <video_url_veya_id> [<url2> <url3> ...]

Örnek:
    python yt_transkript.py https://www.youtube.com/watch?v=dQw4w9WgXcQ

Not: Bu scripti KENDİ bilgisayarınızda çalıştırın. Ev/ofis internetinizin
IP'si "residential" olduğu için YouTube genelde engellemez. Bulut
sunucularda (AWS vb.) çalıştırırsanız YouTube IP'yi engelleyebilir.
"""

import re
import sys
from pathlib import Path

import requests
from youtube_transcript_api import YouTubeTranscriptApi
from youtube_transcript_api._errors import (
    NoTranscriptFound,
    TranscriptsDisabled,
    VideoUnavailable,
)

# Tercih edilen altyazı dilleri (sırayla denenir)
DILLER = ["tr", "en"]
CIKTI_KLASORU = Path("transkriptler")


def video_id_bul(url_veya_id: str) -> str:
    """URL'den 11 karakterlik video ID'sini çıkarır."""
    desenler = [
        r"(?:v=|/videos/|embed/|youtu\.be/|/shorts/|/live/)([A-Za-z0-9_-]{11})",
        r"^([A-Za-z0-9_-]{11})$",
    ]
    for desen in desenler:
        m = re.search(desen, url_veya_id)
        if m:
            return m.group(1)
    raise ValueError(f"Video ID bulunamadı: {url_veya_id}")


def baslik_al(video_id: str) -> str:
    """oEmbed ile video başlığını alır (API anahtarı gerekmez)."""
    try:
        r = requests.get(
            "https://www.youtube.com/oembed",
            params={"url": f"https://www.youtube.com/watch?v={video_id}", "format": "json"},
            timeout=10,
        )
        if r.ok:
            return r.json().get("title", video_id)
    except requests.RequestException:
        pass
    return video_id


def guvenli_dosya_adi(metin: str) -> str:
    metin = re.sub(r'[\\/*?:"<>|]', "", metin).strip()
    return metin[:80] or "video"


def transkript_cek(video_id: str) -> tuple[str, str]:
    """Transkripti çeker; (dil, metin) döner."""
    api = YouTubeTranscriptApi()
    liste = api.list(video_id)

    # Önce tercih edilen diller, sonra ne bulursa
    try:
        t = liste.find_transcript(DILLER)
    except NoTranscriptFound:
        t = next(iter(liste))  # mevcut ilk transkript

    parcalar = t.fetch()
    metin = "\n".join(p.text.strip() for p in parcalar if p.text.strip())
    return t.language_code, metin


def isle(url: str) -> None:
    video_id = video_id_bul(url)
    baslik = baslik_al(video_id)
    print(f"⏳ {baslik} ({video_id})")

    try:
        dil, metin = transkript_cek(video_id)
    except TranscriptsDisabled:
        print("   ✗ Bu videoda altyazı kapalı.")
        return
    except VideoUnavailable:
        print("   ✗ Video erişilemez durumda.")
        return
    except Exception as e:
        print(f"   ✗ Hata: {e}")
        if "block" in str(e).lower() or "ip" in str(e).lower():
            print("   → YouTube bu IP'yi engelliyor olabilir. Scripti kendi"
                  " bilgisayarınızda/ev internetinde çalıştırmayı deneyin.")
        return

    CIKTI_KLASORU.mkdir(exist_ok=True)
    dosya = CIKTI_KLASORU / f"{guvenli_dosya_adi(baslik)}.md"
    dosya.write_text(
        f"# {baslik}\n\n"
        f"- Video: https://www.youtube.com/watch?v={video_id}\n"
        f"- Dil: {dil}\n\n---\n\n{metin}\n",
        encoding="utf-8",
    )
    print(f"   ✓ Kaydedildi: {dosya}")


def main() -> None:
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    for url in sys.argv[1:]:
        isle(url)


if __name__ == "__main__":
    main()
