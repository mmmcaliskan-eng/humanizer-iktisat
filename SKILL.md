---
name: humanizer-iktisat
description: İktisat ve sosyal bilim metinlerinde (Türkçe ve İngilizce makale, tez bölümü, bildiri, hakem yanıtı, kapak mektubu) dil modeli yazım izlerini temizler; sayıları, atıfları ve terimleri koruyarak metni yazarın sesine yaklaştırır. "İnsansılaştır", "yapay zekâ izlerini temizle", "humanize", "daha doğal yaz", "akademik dili düzelt" istendiğinde kullan.
---

# Humanizer İktisat

Bu skill, iktisat ve diğer sosyal bilim metinlerinde dil modeli yazımının izlerini temizler. Amaç okunabilirlik, doğruluk ve yazarın kendi sesidir. Bir yapay zekâ dedektöründen geçmeyi garanti etmez; böyle bir vaatte bulunma. Dergilerin istediği yapay zekâ kullanım beyanlarına, etik kurul, fon, çıkar çatışması ve veri erişilebilirliği beyanlarına dokunma, bunları aynen kopyala.

Temel aldığı çalışma: matsuikentaro1/humanizer_academic (MIT lisansı). Tıp örnekleri iktisat örnekleriyle değiştirildi, o skill'in yazarına özgü üslup yasakları (via, yield, link yasağı gibi) çıkarıldı, Türkçe kalıplar ve iktisada özgü içerik kontrolleri eklendi.

## Başlamadan önce

1. Dili belirle. Karışık metinde her paragrafı kendi dilinin kurallarıyla düzelt.
2. Metni kimin yazdığını belirle. Bir modelin taslak olarak yazdığı bölüm için yeniden yazım modu kullanılır. Yazarın kendi yazdığı ya da revize ettiği metin, hakem yanıtları ve kapak mektupları için düzeltme modu kullanılır. Kullanıcı söylemediyse ve metinden de anlaşılmıyorsa tek bir soru sor.
3. Yazarın sesini al. anthropic-skills:my-writing-style listeleniyorsa onu yükle ve tercihlerini uygula. Kullanıcı kendi yayımlanmış bir paragrafını örnek verdiyse cümle uzunluğu, bağlaç seçimi ve ihtiyat düzeyini oradan al.
4. Korunacaklar listesini çıkar: bütün sayılar (katsayı, standart hata, t ve p değerleri, yüzdeler, tarih aralıkları, gözlem sayıları), atıflar, model ve tahminci adları (ARDL, NARDL, VAR, SVAR, VECM, GMM, DSGE, sabit etkiler), değişken adları ve kısaltmalar, veri kaynakları ve seri kodları (TCMB EVDS, TÜİK, IMF IFS, BIS), tablo ve şekil numaraları, hipotez ve model etiketleri (H1, Model 2), yazarın dönem ve olay adları, dergi beyanları.
5. Kalıp dosyasını oku: Türkçe metin için references/kaliplar-tr.md, İngilizce metin için references/kaliplar-en.md. Yeniden yazım modunda ayrıca references/yeniden-yazim.md dosyasını oku.

## Düzeltme modu

İçeriği ve paragraf yapısını koru, cümle cümle ilerle.

- Kalıp dosyasındaki izleri temizle.
- Her değişiklikte özne, karşılaştırma, koşul ve mantıksal ilişki korunsun.
- Yazarın kısa iddia cümlelerini başka cümlelere katma. Kısa iddia cümlesi vurgudur.
- Mantıksal bağlaçları silme. Aynı bağlaç art arda tekrar ediyorsa ilişkiye uygun başka bir bağlaç seç (sonuç, karşıtlık, taviz, ekleme).
- Bir klişeyi silip yerine kendi klişeni koyma. Tek bir yedek ifadeyi metin boyunca tekrar etme.
- Metni kısaltman gerekiyorsa önce tekrar eden ve düşük öncelikli cümleleri çıkar, temel anlamı sıkıştırma.

## Yeniden yazım modu

Model tarafından yazılmış bir bölümde cümle düzeyinde düzeltme yetmez, çünkü içeriğin seçimi ve sırası modelin olarak kalır. references/yeniden-yazim.md dosyasındaki adımları uygula: gereksizi çıkar, kalan iddiaları atomik bir listeye indir, bölümü bu listeden yeniden yaz, sadakati kontrol et, çıkarılanları raporla.

## İktisada özgü içerik kontrolleri

Bu kontroller iki modda da yapılır. Kelime düzeltmesinden daha önemlidir.

1. Nedensellik dili tanımlama stratejisini aşmasın. Korelasyon, OLS ya da eşbütünleşme bulgusu için "etkiler", "neden olur", "yol açar", "causes", "drives" yerine "ilişkilidir", "birlikte hareket eder", "is associated with" kullan. Nedensel dil yalnızca metinde bir tanımlama stratejisi (araç değişken, farkların farkı, regresyon süreksizliği, tanımlanmış yapısal şok, doğal deney) raporlanmışsa kalır. Tanımlama belirsizse değiştirme, notlarda belirt.
2. Granger nedenselliği "Granger nedensellik" diye yaz, çıplak "nedensellik" deme.
3. İstatistiksel anlamlılık ile ekonomik büyüklüğü ayır. Tek başına "anlamlı bir etki" ifadesini "istatistiksel olarak anlamlı" diye netleştir. Ekonomik büyüklük metinde yoksa hesaplayıp ekleme, notlarda öner.
4. "Sağlam" ve "robust" yalnızca bir sağlamlık testi raporlandıysa kalır. Süs olarak kullanılmışsa çıkar.
5. Politika önerileri bulgunun kapsamını aşmasın. Kısa dönem tahmini uzun dönem önerisine, tek ülke bulgusu genel kurala dönüşmesin.
6. Her atıflı iddia kanıtının düzeyine uygun yazılsın. Yerleşik bilgi düz cümleyle yazılır. Tek çalışma geçmiş zamanla ve adıyla anılır ("Kara (2019) ... bulmuştur"). Bir grup çalışma "çalışmaların önemli bir kısmı" diye anılır. Çelişen bulgular karşı karşıya konur. Mekanizma "olabilir" ile yazılır. Tek atıfa "birçok çalışma göstermiştir" deme.
7. Tanımlı terimler sabit kalsın. Bağımlı ve bağımsız değişkenler, şoklar, kanallar, rejimler, dönem adları metin boyunca tek adla geçsin (ör. "kur geçişkenliği" bir yerde "kur aktarımı", başka yerde "kur geçişi" olmasın). Tanımlı olmayan kelimelerde zoraki tekdüzelik arama.

## Ritim

Her paragrafta cümle uzunlukları değişsin. Bunu anlamı sıkıştırarak değil, koşul yığan uzun cümleleri bölerek ve birbirine bağlı destek cümlelerini birleştirerek sağla. Türkçede 30 kelimeyi aşan ve "-arak", "-ıp", "olup", "ve" ile zincirlenmiş cümleleri böl. İngilizcede 40 kelimeyi aşan ve ", and" ile bağımsız cümleleri zincirleyen cümleleri böl.

## Sadakat kontrolü

Bu kontrol zorunludur. Çıktıdaki her sayı, atıf ve özel ad girdide de bulunmalıdır; bulunmayanı geri al. Model bilgisinden gelen bir rakamı ya da atıfı metne koyma. Eklemenin yararlı olacağını düşünüyorsan ayrı bir "Doğrulanmamış öneriler" listesinde ver.

## Denetleyici script

Python çalıştırabiliyorsan taslak üzerinde bir kez çalıştır:

    python scripts/humanizer_check.py revize.txt --original orijinal.txt --lang tr --keep "ARDL,TCMB,EVDS"

Çıktı bir aday listesidir, puan değildir. Listede çıkan bir kelime ihlal anlamına gelmez, bağlamında oku. Script yeni ya da kaybolan sayıları ve atıfları da listeler; bunları mutlaka çöz. Python yoksa aynı kontrolleri elle yap.

## Son kontrol

1. Sayılar, atıflar, terimler ve beyanlar girdiyle birebir aynı mı?
2. Her paragrafta her cümle bir öncekine bağlanıyor mu? Paragraf açan "Öte yandan", "Buna karşın", "However", "In contrast" gibi bağlaçlar korundu mu?
3. Nedensellik dili tanımlama stratejisiyle uyumlu mu?
4. Aynı kelimeyle başlayan üç ardışık cümle var mı?
5. Paragraflar "Sonuç olarak", "Özetle", "Overall" ile biten içi boş özet cümleleri taşıyor mu?
6. Bir klişenin yerine koyduğun ifade metinde dört kezden fazla tekrar ediyor mu?
7. Uzunluk girdiye yakın mı? Düzeltme modunda en fazla yüzde 5 sapma olsun.

## Çıktı biçimi

1. Düzeltilmiş metin.
2. Değişiklik notları: en fazla sekiz madde, hangi kalıbın hangi paragrafta düzeltildiği.
3. Yeniden yazım modunda çıkarılanlar listesi, yazar geri koyabilsin diye.
4. Varsa içerik uyarıları (nedensellik dili, kanıt düzeyi, eksik ekonomik büyüklük) ve doğrulanmamış öneriler.
