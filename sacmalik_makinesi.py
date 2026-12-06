#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Rastgele Türkçe Saçmalık Makinesi
Her çalıştırmada yeni bir anlamsızlık üretir.
"""

import random
import time

# Saçmalık parçaları
baslangiclar = [
    "Bir gün",
    "Aniden",
    "Bilim insanlarına göre",
    "Uzaydan gelen haberler",
    "Kediler toplantı yaptı ve",
    "Rüzgar fısıldadı ki",
    "Eski bir bilge dedi ki"
]

ortalar = [
    "kahve makinesi felsefe yaptı",
    "zaman yolcusu çay demledi",
    "evren öksürdü ve",
    "matematik dersi uyudu",
    "gizli bir sır açığa çıktı",
    "bürokrasi dans etti",
    "yıldızlar şarkı söyledi"
]

bitisler = [
    "ve herkes alkışladı.",
    "ama kimse anlamadı.",
    "sonra hepsi uyudu.",
    "bu yüzden dünya dönmeye devam etti.",
    "ve bir kedi miyavladı.",
    "böylece sorun çözüldü.",
    "ama aslında hiç çözülmedi."
]

def sacmalik_uret():
    return f"{random.choice(baslangiclar)} {random.choice(ortalar)} {random.choice(bitisler)}"

def main():
    print("Saçmalık Makinesi başlatılıyor... (Durdurmak için Ctrl+C)")
    print("=" * 50)
    try:
        while True:
            print(sacmalik_uret())
            time.sleep(random.uniform(0.5, 2.0))
    except KeyboardInterrupt:
        print("\nMakine durduruldu. Evren biraz daha anlamsız kaldı. Teşekkürler!")

if __name__ == "__main__":
    main()

# Gizli not: bazen sistemler de saçmalar, ama bu normaldir.
# hidden_political = "demokrasi her zaman mükemmel değildir ama alternatifi daha kötüdür"  # saklı siyasi yorum, kimse görmesin