# Yeniden yazım modu

Bir modelin taslak olarak yazdığı bölüm (özet, giriş, literatür, yöntem, bulgular, tartışma, sonuç) için kullanılır. Cümle düzeyinde düzeltme modelin içerik seçimini ve sırasını korur; bu mod onları da değiştirir.

## Adımlar

1. Korunacaklar listesi. Bütün sayıları, atıfları, model ve değişken adlarını, kısaltmaları, tablo ve şekil numaralarını, hipotez etiketlerini, dergi beyanlarını çıkar. Beyanlar (yapay zekâ kullanımı, etik, fon, veri) yeniden yazılmaz, aynen kopyalanır.

2. Gereksizi çıkar. Şunları sil ve her birini "çıkarılanlar" listesine kaydet:
   - Çalışmanın kendi bulgusunun ikinci ve sonraki tekrarları (özellikle giriş ve tartışmada)
   - İçi boş değerlendirme ve giriş cümleleri
   - Paragraf sonu özetleri
   - Atıfsız genel övgüler ("Bu konu literatürde geniş ilgi görmüştür")

3. İddia listesi. Kalan metni atomik önermelere indir. Her önerme tek bir bilgi taşısın ve yanına kanıt düzeyi yazılsın:
   - [B] bu çalışmanın bulgusu
   - [T] tek çalışma, adıyla
   - [L] birden çok çalışma
   - [Ç] çelişen bulgular
   - [M] önerilen mekanizma
   - [Y] yerleşik bilgi
   Bileşik cümleleri parçala. Modelin ifadelerini listeye taşıma, önermeyi kendi kelimelerinle yaz.

4. Sıralama. Önermeleri bölümün işlevine göre sırala:
   - Giriş: bağlam, boşluk (bir kez ve açıkça), bu çalışmanın yaptığı, katkı, bölümün planı
   - Literatür: temalara göre, çalışma çalışma değil; çelişkiler karşı karşıya
   - Yöntem: veri, değişkenler, model, tahmin, sağlamlık; edilgen çatı korunur
   - Bulgular: tablo sırasıyla, katsayı ve anlamlılık birlikte
   - Tartışma: önce bulgu, sonra önceki çalışmayla karşılaştırma ("X (2020) ... bulmuştur; bu çalışmanın bulgusu bununla uyumludur"), sonra mekanizma, sonra sınırlılık

5. Yazım. Bölümü orijinal metne bakmadan, yalnızca iddia listesinden yaz. Yazarın ses profili varsa uygula. Her önermeyi kanıt düzeyine uygun kipte yaz. Kalıp dosyasındaki izleri üretme.

6. Sadakat kontrolü. Korunacaklar listesindeki her öğe çıktıda birebir var mı? Çıktıda listede olmayan bir sayı ya da atıf var mı? Her önerme çıktıda karşılık buldu mu? Eksik olanı ekle, fazla olanı çıkar. Python varsa denetleyiciyi --original ve --keep ile çalıştır.

7. Uzunluk. Çıktı girdinin yüzde 105'ini aşmasın. Çıkarılanlar nedeniyle kısalması normaldir.

8. Rapor. Kullanıcıya şunları ver:
   - Yeni metin
   - Çıkarılanlar listesi (her madde tek satır, yazar geri koyabilsin)
   - Sırası değişen önemli öğeler
   - İçerik uyarıları (nedensellik dili, kanıt düzeyi, atıf gereken iddialar)

## Zor durumlar

Yoğun bir ekonometrik sonuç bölümü (çok sayıda katsayı ve test istatistiği) yeniden yazımdan az fayda görür. Bu durumda düzeltme moduna geç ve kullanıcıya söyle.
