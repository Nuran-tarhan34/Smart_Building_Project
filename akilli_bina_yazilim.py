def akilli_bina_hesapla():
    print("\nAKILLI BINA ENERJI YONETIM SISTEMI")
    print("Tek Ofis Odasi - Bolu")
    print("-" * 40)

    # SABITLER
    ISITMA_TAM_GUC = 2.0
    ISITMA_ECO_GUC = 1.2
    AYDINLATMA_GUC = 0.3
    GUNLUK_CALISMA_SAATI = 9
    GUNLUK_TOPLAM_SAAT = 24
    ELEKTRIK_BIRIM_FIYAT = 2.43

    # KULLANICI GIRDISI
    saat = int(input("Saat (0-23): "))
    oda_dolu = input("Oda dolu mu? (E/H): ").upper()
    dis_sicaklik = float(input("Dis ortam sicakligi (°C): "))
    gun_sayisi = int(input("Bulundugunuz ayin gun sayisi (28-31): "))

    # ISITMA
    if oda_dolu == "E" and 9 <= saat <= 18:
        if dis_sicaklik < 15:
            isitma_gucu = ISITMA_TAM_GUC
            isitma_durumu = "ON"
        else:
            isitma_gucu = ISITMA_ECO_GUC
            isitma_durumu = "ECO"
    else:
        isitma_gucu = ISITMA_ECO_GUC
        isitma_durumu = "ECO"

    # AYDINLATMA
    if oda_dolu == "E" and 9 <= saat <= 18:
        aydinlatma_gucu = AYDINLATMA_GUC
        aydinlatma_durumu = "ON"
    else:
        aydinlatma_gucu = 0
        aydinlatma_durumu = "OFF"

    toplam_guc = isitma_gucu + aydinlatma_gucu
    toplam_guc_akilli_degildir = ISITMA_TAM_GUC + AYDINLATMA_GUC

    gunluk_akilli = toplam_guc * GUNLUK_CALISMA_SAATI
    gunluk_akilli_degildir = toplam_guc_akilli_degildir * GUNLUK_TOPLAM_SAAT

    aylik_akilli = gunluk_akilli * gun_sayisi
    aylik_akilli_degildir = gunluk_akilli_degildir * gun_sayisi

    aylik_maliyet_akilli = aylik_akilli * ELEKTRIK_BIRIM_FIYAT
    aylik_maliyet_akilli_degildir = aylik_akilli_degildir * ELEKTRIK_BIRIM_FIYAT

    sonuc = f"""
--- SISTEM DURUMU ---
Isitma           : {isitma_durumu}
Aydinlatma       : {aydinlatma_durumu}

--- AYLIK SONUCLAR ---
Akilli enerji    : {aylik_akilli:.2f} kWh
Akilli degil     : {aylik_akilli_degildir:.2f} kWh
Enerji tasarruf  : {aylik_akilli_degildir - aylik_akilli:.2f} kWh

Akilli maliyet   : {aylik_maliyet_akilli:.2f} TL
Akilli degil     : {aylik_maliyet_akilli_degildir:.2f} TL
TL tasarruf      : {aylik_maliyet_akilli_degildir - aylik_maliyet_akilli:.2f} TL
"""
    print(sonuc)
    return sonuc


# ================= MENÜ =================
while True:
    print("\n===== MENU =====")
    print("1 - Akilli bina hesapla")
    print("2 - Sonucu dosyaya kaydet")
    print("3 - Cikis")

    secim = input("Seciminiz (1/2/3): ")

    if secim == "1":
        son_cikti = akilli_bina_hesapla()
    elif secim == "2":
        try:
            with open("akilli_bina_sonuc.txt", "w", encoding="utf-8") as f:
                f.write(son_cikti)
            print("Sonuc dosyaya kaydedildi: akilli_bina_sonuc.txt")
        except:
            print("Once hesaplama yapmalisiniz!")
    elif secim == "3":
        print("Programdan cikiliyor...")
        break
    else:
        print("Hatali secim!")
