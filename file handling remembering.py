not_metni = input("Günlüğe eklenecek notu yazın: ")

with open("gunluk.txt", "a", encoding="utf-8") as dosya:
    dosya.write(not_metni + "\n")

print("Not kaydedildi.")

""""""""""""""""""""""""""""""""
satir_sayisi = 0
kelime_sayisi = 0

with open("ornek.txt", "r", encoding="utf-8") as dosya:
    for satir in dosya:
        satir_sayisi += 1
        kelime_sayisi += len(satir.split())

print(f"Toplam Satır: {satir_sayisi}")
print(f"Toplam Kelime: {kelime_sayisi}")

""""""""""""""""""""""""""""""""
with open("giris.txt", "r", encoding="utf-8") as kaynak:
    icerik = kaynak.read()

with open("cikis.txt", "w", encoding="utf-8") as hedef:
    hedef.write(icerik.upper())

""""""""""""""""""""""""""""""""""""

with open("notlar.txt", "r", encoding="utf-8") as kaynak, \
     open("gecenler.txt", "w", encoding="utf-8") as hedef:
    
    for satir in kaynak:
        temiz_satir = satir.strip()
        if not temiz_satir:
            continue
            
        isim, vize, final = temiz_satir.split(",")
        ortalama = (float(vize) * 0.4) + (float(final) * 0.6)
        
        if ortalama > 50:
            hedef.write(f"{isim} - Ortalama: {ortalama:.2f}\n")
