import anthropic
import requests
from datetime import datetime

IFTTT_KEY = "cWvLnV5odT1Qoat-WWVMTH"
IFTTT_EVENT = "post_tweet"
ANTHROPIC_API_KEY = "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"


SLOTS = [
    {"time": "07:30", "label": "Sabah",        "topic": "Motivasyon / Günlük hedef"},
    {"time": "09:00", "label": "Sabah 2",       "topic": "Teknoloji haberi"},
    {"time": "11:30", "label": "Öğle öncesi",   "topic": "AI ipucu / Hack"},
    {"time": "13:00", "label": "Öğle",          "topic": "İlginç bilgi / Fakt"},
    {"time": "15:30", "label": "İkindi",        "topic": "Tartışmalı görüş"},
    {"time": "17:30", "label": "Akşam üstü",    "topic": "Thread / Derin içerik"},
    {"time": "20:00", "label": "Akşam",         "topic": "Soru / Etkileşim"},
    {"time": "22:00", "label": "Gece",          "topic": "Özlü söz / Düşünce"},
]

def get_current_slot():
    now = datetime.utcnow()
    hour = (now.hour + 3) % 24
    minute = now.minute
    for slot in SLOTS:
        sh, sm = map(int, slot["time"].split(":"))
        if hour == sh and sm <= minute < sm + 10:
            return slot
    return None

def generate_tweet(slot):
    client = anthropic.Anthropic(api_key=ANTHROPIC_API_KEY)
    msg = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=300,
        messages=[{"role": "user", "content": f"""Sen viral Türkçe Twitter içeriği üreten bir uzmansın.

Saat: {slot['time']} ({slot['label']})
Konu/Ton: {slot['topic']}

Bu saate ve konuya uygun, maksimum etkileşim alacak bir tweet yaz.
- Maksimum 260 karakter
- Türkçe
- 2-3 hashtag kullan
- Saate uygun ton kullan

SADECE tweet metnini yaz, başka hiçbir şey yazma."""}]
    )
    return msg.content[0].text.strip()

def send_to_ifttt(tweet, slot):
    url = f"https://maker.ifttt.com/trigger/{IFTTT_EVENT}/with/key/{IFTTT_KEY}"
    r = requests.post(url, json={"value1": tweet, "value2": slot["time"], "value3": slot["topic"]})
    return r.status_code == 200

def main():
    slot = get_current_slot()
    if not slot:
        print("Bu saat için aktif slot yok.")
        return
    print(f"Slot: {slot['time']} - {slot['topic']}")
    tweet = generate_tweet(slot)
    print(f"Tweet: {tweet}")
    ok = send_to_ifttt(tweet, slot)
    print("Gönderildi!" if ok else "Gönderilemedi.")

if __name__ == "__main__":
    main()
