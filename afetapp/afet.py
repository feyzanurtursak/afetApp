import datetime


class DisasterAppPrototype:
    def __init__(self):
        self.priority_levels = {
            "RED": "🔴 KRİTİK: Acil Kurtarma Ekibi Yönlendirildi",
            "YELLOW": "🟡 ORTA: Durum Takibe Alındı",
            "BLUE": "🔵 DÜŞÜK: Bilgi Paylaşıldı"
        }

    def analyze_message(self, message, heart_rate):

        critical_words = ["enkaz", "kanama", "nefes", "sıkıştım"]

        # Mantıksal analiz
        is_critical_text = any(word in message.lower() for word in critical_words)
        is_high_heart_rate = heart_rate > 120 or heart_rate < 50

        if is_critical_text or is_high_heart_rate:
            return self.priority_levels["RED"]
        elif "iyiyim" in message.lower() or "bekliyorum" in message.lower():
            return self.priority_levels["BLUE"]
        else:
            return self.priority_levels["YELLOW"]


# Simülasyon Çalıştırma
app = DisasterAppPrototype()

test_cases = [
    {"msg": "Enkaz altındayım, ayağım sıkıştı!", "hr": 135},
    {"msg": "Toplanma alanında bekliyorum, iyiyim.", "hr": 75},
    {"msg": "Yol kapalı, buradan geçiş yok.", "hr": 90}
]

print(f"--- Afet İletişim Sistemi Raporu ({datetime.date.today()}) ---")
for case in test_cases:
    status = app.analyze_message(case["msg"], case["hr"])
    print(f"Mesaj: {case['msg']} | Durum: {status}")