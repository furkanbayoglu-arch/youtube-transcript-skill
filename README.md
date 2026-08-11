# YouTube Transcript Extractor

YouTube videolarından **Türkçe** altyazı çekip Markdown dosyasına kaydeden Python script'i.

## Özellikler

✅ Türkçe altyazı öncelikli (İngilizce fallback)  
✅ URL veya Video ID kabul eder  
✅ oEmbed ile video başlığını çeker (API key gereksiz)  
✅ youtube-transcript-api ile transkript çeker  
✅ Markdown formatında kaydeder (`transkriptler/` klasörü)  
✅ Hata yönetimi (kapalı altyazılar, erişilemez videolar)  

## Kurulum

```bash
pip install -r requirements.txt
```

## Kullanım

```bash
python yt_transkript.py <video_url_veya_id> [<url2> <url3> ...]
```

### Örnekler

```bash
# URL ile
python yt_transkript.py https://www.youtube.com/watch?v=dQw4w9WgXcQ

# Video ID ile
python yt_transkript.py dQw4w9WgXcQ

# Birden fazla video
python yt_transkript.py url1 url2 url3
```

## Çıktı

Transkriptler `transkriptler/` klasörüne kaydedilir:

```
transkriptler/
├── Video Başlığı 1.md
├── Video Başlığı 2.md
└── ...
```

Dosya formatı:
```markdown
# Video Başlığı

- Video: https://www.youtube.com/watch?v=VIDEO_ID
- Dil: tr / en

---

[Transkript metni...]
```

## ⚠️ IP Engelleme Riski

YouTube bulut sunuculardan (AWS, VPS, vb.) gelen istekleri engelleyebilir.

**Çözüm:** Scripti kendi bilgisayarınızda (ev/ofis interneti) çalıştırın.

## Lisans

MIT

## Yazar

Created by Furkan Bayoğlu  
YouTube Transcript Extractor for Turkish Content
