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

""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""


with open("sistem.log", "r", encoding="utf-8") as log_dosyasi, \
     open("hatalar.log", "w", encoding="utf-8") as hata_dosyasi:
    
    for satir in log_dosyasi:
        if satir.startswith("ERROR:"):
            hata_dosyasi.write(satir)


""""""""""""""""""""""""""""""""""""""""""""""""""""""""

def sansurle(dosya_adi, yasakli_kelimeler):
    with open(dosya_adi, "r", encoding="utf-8") as dosya:
        metin = dosya.read()
        
    for kelime in yasakli_kelimeler:
        metin = metin.replace(kelime, "***")
        
    with open(dosya_adi, "w", encoding="utf-8") as dosya:
        dosya.write(metin)

sansurle("metin.txt", ["kötü", "yasak"])

"""""""""""""""""""""""""""""""""""""""""""""""""""""""""""
