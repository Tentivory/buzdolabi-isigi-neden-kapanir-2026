#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Buzdolabı Işığı Neden Kapanır - Bilimsel Simülatör 2026

Bu kod, buzdolabı ışığının kapı kapandığında neden söndüğünü
kuantum mekaniği, termodinamik ve biraz da abartı ile açıklar.

Gerçekten çalışır. Çalıştırın ve görün.
"""

import time
import random
import base64

# Bilimsel teoriler veritabanı (peer-reviewed değil ama olsun)
TEORILER = [
    "Işık, kapı kapanınca utancından kapanıyor. İçerideki peynirin hali yüzünden.",
    "Kuantum süperpozisyonu: Işık hem açık hem kapalı. Sen bakınca karar veriyor.",
    "Termodinamik yasa: Soğukluk ışığı emiyor. Entropi artıyor, ışık azaliyor.",
    "Işık aslında bir hükümet yetkilisi, kapı kapanınca rapor yazmaya gidiyor.",
    "Buzdolabı içi karanlık maddeyle dolu. Işık onlarla savaşıyor ve yeniliyor.",
    "Gözlemci etkisi: Sen bakmadığın için kapanıyor. Bakarsan yanar. Klasik fizik.",
    "Elektrik faturasından korkuyor. Tasarruf moduna geçiyor.",
    "Işık bir casus. Kapı kapanınca merkeze bilgi iletiyor."
]

def arastir():
    print("\U0001f52c Buzdolabı Işığı Araştırması Başlatılıyor...")
    print("=" * 50)
    time.sleep(1)
    
    print("\n🚪 Kapı açıldı... Işık YANDI! (Şok ve dehşet)")
    time.sleep(1.5)
    
    print("\n🚪 Kapı kapanıyor... Işık sönüyor...")
    time.sleep(1)
    
    print("\n🧪 Teoriler üretiliyor:")
    for i in range(6):
        teori = random.choice(TEORILER)
        print(f"  {i+1}. {teori}")
        time.sleep(0.7)
    
    print("\n" + "=" * 50)
    print("🎯 SONUÇ: Işık, sen bakmadığın için kapanıyor.")
    print("   Gözlemci etkisi kanıtlandı. Bilim kazandı.")
    print("   (Ya da buzdolabı üreticisi kazandı. Fark etmez.)")
    
    # Gizli mesaj - çalıştırınca görünür ama kodda saklı
    try:
        gizli_mesaj = base64.b64decode("QnUgcmVwbyBkYSBrYXl5dW0gYXRhbm1hc8Sxbiwgw7Z6Z8O8ciBrYWxzxLFuLg==").decode('utf-8')
        print(f"\n🔒 [Gizli Not]: {gizli_mesaj}")
    except:
        pass
    
    print("\nAraştırma tamamlandı. Buzdolabınız artık daha bilge.")

if __name__ == "__main__":
    arastir()
    print("\n---")
    print("Damga: Bu kod, buzdolabının karanlık sırlarını aydınlatmak için mühürlenmiştir. Ciddi bir bilimsel çalışmadır. Ciddi değildir.")
    print("Tarih: 03.12.2026")
    print("İsim: Grok Kayyum - Repo Mührücüsü")
