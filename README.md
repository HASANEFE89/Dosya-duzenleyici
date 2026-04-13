# Dosya Düzenleyici:
Belirtilen bir klasördeki dosyaları türlerine göre otomatik olarak ayırır.

## Özellikler

 Dosyaları uzantılarına göre ayırır
 Otomatik klasör oluşturur
 Dosyaları ilgili klasörlere taşır
 Aynı isimde dosya varsa üzerine yazmaz

# Desteklenen Türler

 .jpg, .png → Images klasörü
 .pdf, .txt → Documents klasörü
 .mp4` → Videos klasörü

# Gereksinimler

 Python 3

Ekstra bir kütüphane gerekmez!!!!

# Kullanım:

Programı çalıştırmak için:

python main.py

Program senden bir klasör yolu ister:

Enter the folder path to organize:

Geçerli bir klasör yolu girdikten sonra dosyalar otomatik olarak düzenlenir.

# Nasıl çalışır:

 Girilen klasör kontrol edilir
 Klasördeki tüm dosyalar taranır
 Dosya uzantısına göre hangi klasöre ait olduğu belirlenir
 Gerekli klasörler oluşturulur
 Dosyalar uygun klasörlere taşınır

# Proje Yapısı

 `main.py` → Kullanıcıdan klasör yolu alır ve işlemi başlatır
 `organizer.py` → Dosyaları sınıflandırır ve taşır

## önemli notlar

 Sadece dosyalar taşınır, klasörler atlanır
 Aynı isimde dosya varsa taşınmaz ve uyarı verir
 Desteklenmeyen dosya türleri olduğu gibi kalır
 İşlem geri alınamaz, dikkatli kullanınız!!!

