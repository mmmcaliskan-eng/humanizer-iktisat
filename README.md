# humanizer-iktisat

İktisat ve sosyal bilim metinlerinde dil modeli yazım izlerini temizleyen bir **agent skill**. Türkçe ve İngilizce çalışır; sayıları, atıfları ve tanımlı terimleri korur.

*An agent skill that removes LLM writing patterns from economics and social science texts in Turkish and English, while keeping numbers, citations and defined terms intact.*

## Ne yapar

- **Düzeltme modu**: yazarın kendi metni, hakem yanıtları ve kapak mektupları için cümle cümle düzeltme.
- **Yeniden yazım modu**: model taslağını önce iddia listesine indirir, sonra o listeden yeniden yazar ve çıkarılanları raporlar.
- **İktisada özgü kontroller**: nedensel dil tanımlama stratejisini aşıyor mu, Granger nedenselliği doğru adlandırılmış mı, istatistiksel anlamlılık ile ekonomik büyüklük ayrılmış mı, "robust" gerçekten bir teste mi dayanıyor.
- **Denetleyici betik**: revizyonda beliren ya da kaybolan sayı ve atıfları, tekdüze cümle ritmini ve aday klişeleri listeler. Puan vermez.

Bir yapay zekâ dedektöründen geçmeyi vaat etmez ve dergilerin istediği yapay zekâ kullanım beyanlarına dokunmaz. Amaç okunabilir ve doğru metindir.

## Kurulum

Grok Build:

```bash
git clone https://github.com/mmmcaliskan-eng/humanizer-iktisat ~/.grok/skills/humanizer-iktisat
```

Claude Code:

```bash
git clone https://github.com/mmmcaliskan-eng/humanizer-iktisat ~/.claude/skills/humanizer-iktisat
```

Sonra metni verip "bunu insansılaştır" ya da "akademik dili düzelt" deyin.

## Betiği tek başına kullanma

Yalnızca Python standart kütüphanesi gerekir.

```bash
python scripts/humanizer_check.py revize.txt --original orijinal.txt --lang tr --keep "ARDL,TCMB"
```

## Dosyalar

| Dosya | İçerik |
|---|---|
| `SKILL.md` | Ana talimatlar |
| `references/kaliplar-tr.md` | Türkçe akademik metinde 17 kalıp, örnekleriyle |
| `references/kaliplar-en.md` | İngilizce kalıplar ve iktisatta korunacak terimler |
| `references/yeniden-yazim.md` | Yeniden yazım adımları |
| `scripts/humanizer_check.py` | Denetleyici |

## Kaynak ve lisans

[matsuikentaro1/humanizer_academic](https://github.com/matsuikentaro1/humanizer_academic) çalışmasından uyarlanmıştır; o da [blader/humanizer](https://github.com/blader/humanizer) üzerine kuruludur. Tıp örnekleri iktisat örnekleriyle değiştirildi, Türkçe kalıplar, iktisada özgü kontroller ve denetleyici betik eklendi. Lisans: MIT.
