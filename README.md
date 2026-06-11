# Tweet Bot - Otomatik Twitter Sistemi

Günde 8 tweet otomatik atar. Claude API ile tweet üretir, IFTTT ile Twitter'a gönderir.

## Kurulum

### 1. tweet_bot.py dosyasını düzenle
Dosyanın üstündeki şu iki satırı kendi key'lerinle değiştir:
```
IFTTT_KEY = "IFTTT_KEY_BURAYA"
ANTHROPIC_API_KEY = "ANTHROPIC_API_KEY_BURAYA"
```

### 2. GitHub'a yükle
- `tweet_bot.py` → repo ana klasörüne
- `.github/workflows/tweet_bot.yml` → olduğu gibi yükle (klasör yapısını koru)

### 3. GitHub Actions'ı aktifleştir
Repo → Actions → Enable

## Tweet Saatleri (Türkiye)
| Saat  | Konu                  |
|-------|-----------------------|
| 07:30 | Motivasyon            |
| 09:00 | Teknoloji haberi      |
| 11:30 | AI ipucu / Hack       |
| 13:00 | İlginç bilgi          |
| 15:30 | Tartışmalı görüş      |
| 17:30 | Thread / Derin içerik |
| 20:00 | Soru / Etkileşim      |
| 22:00 | Özlü söz              |

## Maliyet
- GitHub Actions: Ücretsiz
- IFTTT: Ücretsiz
- Anthropic API: ~$0.25/ay
