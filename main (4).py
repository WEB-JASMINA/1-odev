# -*- coding: utf-8 -*-
"""
Ödev 1 — Metin Temizleme & N-Gram Analizi
Dil işleme dersi
İsim: Jasmina
"""

# Gerekli kütüphaneleri import ediyoruz
import re  # Düzenli ifadeler (regular expressions) için
from collections import Counter  # Frekans sayımı için

def temizle_ve_ayir(metin):
    """
    Metni temizler ve kelimelere ayırır.
    - Küçük harfe çevirir
    - Noktalama işaretlerini kaldırır
    - Sayıları kaldırır
    - Fazla boşlukları temizler
    - Kelimelere ayırır
    """
    # Küçük harfe çevirme (büyük/küçük harf farkını ortadan kaldırmak için)
    metin = metin.lower()
    
    # Noktalama işaretlerini ve sayıları kaldırma
    metin = re.sub(r'[^\w\s]', '', metin)  # Noktalama: kelime karakterleri ve boşluk dışındaki her şeyi kaldır
    metin = re.sub(r'\d+', '', metin)       # Sayılar: bir veya daha fazla rakamı kaldır
    
    # Fazla boşlukları temizleme (birden fazla boşluğu tek boşluğa indirgeyip baştaki/sondaki boşlukları kaldır)
    metin = re.sub(r'\s+', ' ', metin).strip()
    
    # Kelimelere ayırma (boşluklardan bölerek liste oluştur)
    kelimeler = metin.split()
    
    return kelimeler  # Temizlenmiş kelime listesini döndür

def ngram_olustur(kelimeler, n):
    """
    Verilen kelime listesinden n-gram'lar oluşturur.
    """
    ngramlar = []  # n-gram'ları saklamak için boş liste
    # Sliding window ile n-gram'ları oluştur
    for i in range(len(kelimeler) - n + 1):
        ngram = ' '.join(kelimeler[i:i + n])  # n kelimeyi birleştirerek n-gram oluştur
        ngramlar.append(ngram)  # Listeye ekle
    return ngramlar  # n-gram listesini döndür

def analiz_yap(metin):
    """
    Metin üzerinde temizleme ve n-gram analizi yapar.
    """
    # Orijinal metni göster
    print("ORİJİNAL METİN:")
    print(f"\"{metin}\"")
    print("\n" + "="*50 + "\n")  # Ayırıcı çizgi
    
    # Metni temizleme ve kelimelere ayırma
    kelimeler = temizle_ve_ayir(metin)
    
    # Temizlenmiş kelimeleri göster
    print("TEMİZLENMİŞ KELİMELER:")
    print(kelimeler)
    print(f"\nToplam kelime sayısı: {len(kelimeler)}")  # Kelime sayısını yazdır
    print("\n" + "="*50 + "\n")  # Ayırıcı çizgi
    
    # Farklı n değerleri için n-gram analizi (unigram, bigram, trigram)
    for n in [1, 2, 3]:
        ngramlar = ngram_olustur(kelimeler, n)  # n-gram'ları oluştur
        frekanslar = Counter(ngramlar)  # Frekansları hesapla
        
        # Analiz sonuçlarını göster
        print(f"{n}-GRAM (N={n}) ANALİZİ:")
        print(f"Oluşturulan {n}-gram sayısı: {len(ngramlar)}")
        
        # En sık kullanılan 5 n-gram'ı göster
        print(f"En sık kullanılan 5 {n}-gram:")
        for gram, sayi in frekanslar.most_common(5):  # En çok geçen 5 taneyi al
            print(f"  '{gram}': {sayi} kez")  # n-gram ve frekansını yazdır
        
        print("-" * 30)  # Alt çizgi

# Örnek metin - dil işleme dersiyle ilgili
ornek_metin = """
Dil işlemeciliği dersindeyiz, derste oturuyoruz ve dinliyoruz. 
Her şeyi anladığımız gibi otutuyoruz. Türkçe metinler üzerinde 
çalışıyoruz ve n-gram analizi yapıyoruz. Dil modelleri 
doğal dil işlemenin temelini oluşturur. Kelime frekansları 
ve dil kalıpları metin analizinde önemlidir.
"""

# Analizi çalıştır (ana fonksiyonu çağır)
analiz_yap(ornek_metin)

# Ek test için kısa bir metin daha
print("\n" + "="*50)  # Ayırıcı
print("EK TEST - KISA METİN")
print("="*50)

# İkinci test metni
kisa_metin = "Dil işleme dersinde n-gram analizi yapıyoruz. Türkçe metinlerle çalışmak güzel!"
analiz_yap(kisa_metin)  # İkinci analizi çalıştır