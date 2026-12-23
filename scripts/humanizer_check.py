#!/usr/bin/env python3
"""humanizer-iktisat denetleyicisi.

Yalnızca standart kütüphane kullanır. Puan vermez; bağlamda okunacak adayları listeler.

Kullanım:
    python humanizer_check.py revize.txt [--original orijinal.txt] [--lang tr|en|auto]
                              [--keep "ARDL,TCMB,EVDS"]
"""
import argparse
import re
import statistics
import sys
from collections import Counter, defaultdict

TR_UPPER = "A-ZÇĞİÖŞÜ"

ABBREV = [
    "vd.", "vb.", "örn.", "bkz.", "s.", "ss.", "Şek.", "Tab.", "No.", "yy.", "Dr.", "Prof.",
    "Doç.", "et al.", "e.g.", "i.e.", "Fig.", "Eq.", "vs.", "cf.", "pp.", "p.", "Vol.", "Jr.",
]

TR_CANDIDATES = [
    "önem arz", "kritik bir rol", "kritik rol", "hayati öneme", "kilit bir", "kilit rol",
    "ışık tut", "derinlemesine", "çok boyutlu", "kapsamlı bir şekilde", "bütüncül",
    "dinamik yapı", "karmaşık yapı", "rol oynamak", "rol oynadığ", "rol oynamakta",
    "ön plana çık", "göze çarp", "dikkat çek", "altını çiz", "zemin hazırla", "yol haritası",
    "paradigma", "sinerji", "benzersiz", "eşsiz", "dönüştürücü", "son derece",
    "giderek artan", "politika yapıcılara", "literatüre önemli katkı", "boşluğu doldur",
    "söylenebilir", "ifade edilebilir", "değerlendirilmektedir", "öngörülebilir",
    "sadece", "aynı zamanda", "başka bir deyişle", "diğer bir ifadeyle",
    "bu bağlamda", "bu çerçevede", "bu doğrultuda", "söz konusu", "nitekim",
    "genel olarak değerlendirildiğinde", "tüm bu hususlar",
]
EN_CANDIDATES = [
    "delve", "intricate", "interplay", "landscape", "tapestry", "realm", "pivotal", "crucial",
    "paramount", "underscore", "showcase", "foster", "navigate", "multifaceted", "nuanced",
    "holistic", "comprehensive", "meticulous", "commendable", "seamless", "unprecedented",
    "shed light", "sheds light", "pave the way", "testament to", "groundbreaking", "novel",
    "fills a critical gap", "valuable insights", "serves as", "stands as", "not only",
    "in order to", "due to the fact", "it is worth noting", "additionally", "moreover",
    "furthermore", "notably", "highlighting", "underscoring", "reflecting the",
]
TR_CAUSAL = ["neden olmakta", "neden olduğ", "yol açmakta", "yol açtığ", "etkilemekte",
             "etkilediğ", "belirlemekte", "sebep olmakta", "tetiklemekte"]
EN_CAUSAL = ["causes", "caused", "leads to", "led to", "drives", "driven by", "results in",
             "the impact of", "the effect of", "effect on"]
TR_SUMMARY_OPENERS = ["sonuç olarak", "özetle", "genel olarak", "kısacası", "tüm bu"]
EN_SUMMARY_OPENERS = ["overall", "in summary", "in conclusion", "taken together", "in sum"]
STOP = set("ve ile bir bu da de için olarak olan gibi daha en çok ise the of and to in a is "
           "that for on as with by are be was were this an at from or".split())


def tr_lower(s):
    return s.replace("I", "ı").replace("İ", "i").lower()


def detect_lang(text):
    t = tr_lower(text)
    tr_hits = len(re.findall(r"[çğıöşü]", t))
    return "tr" if tr_hits > len(t) * 0.005 else "en"


def split_paragraphs(text):
    paras = [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip()]
    return paras


def split_sentences(par):
    protected = par
    for i, ab in enumerate(ABBREV):
        protected = re.sub(r"(?<![\wçğıöşüÇĞİÖŞÜ])" + re.escape(ab),
                           lambda m, i=i: m.group().replace(".", f"\u0000{i}\u0000"),
                           protected, flags=re.I)
    protected = re.sub(r"(\d)\.(\d)", "\\1\u0001\\2", protected)
    parts = re.split(rf"(?<=[.!?])\s+(?=[\"'(\[“‘]?[{TR_UPPER}0-9])", protected)
    out = []
    for p in parts:
        p = re.sub(r"\u0000\d+\u0000", ".", p).replace("\u0001", ".")
        if p.strip():
            out.append(p.strip())
    return out


def words(s):
    return re.findall(r"[\wçğıöşüÇĞİÖŞÜ'’%.,-]+", s)


def word_count(s):
    return len([w for w in words(s) if re.search(r"\w", w)])


NUM_RE = re.compile(r"(?<![\w])[-−]?%?\d+(?:[.,]\d+)*%?(?:\s?[-–]\s?\d+(?:[.,]\d+)*)?")
CIT_RE = re.compile(
    r"\((?:[^()]*?\b\d{4}[a-z]?\b[^()]*?)\)"          # (Yazar, 2020) (Author et al., 2019; X, 2020)
    r"|[A-ZÇĞİÖŞÜ][\wçğıöşü'’-]+(?: (?:vd\.|et al\.|ve [A-ZÇĞİÖŞÜ][\wçğıöşü-]+|and [A-Z][\w-]+))?\s?\(\d{4}[a-z]?\)"
    r"|\[\d+(?:[,–-]\s?\d+)*\]"
)


def norm_num(n):
    return n.replace("−", "-").replace(" ", "").replace("–", "-")


def numbers(text):
    return Counter(norm_num(m.group()) for m in NUM_RE.finditer(text))


def cit_key(c):
    c = tr_lower(c)
    c = c.replace("et al.", "vd").replace("vd.", "vd").replace(" and ", " ve ").replace("&", "ve")
    return " ".join(re.findall(r"[\wçğıöşü]+", c))


def citations(text):
    found = []
    for m in CIT_RE.finditer(text):
        c = m.group()
        if c.startswith("(") and not re.search(r"[A-Za-zÇĞİÖŞÜçğıöşü]", c):
            continue  # (2006-2023) gibi yalnızca sayı içeren parantezler
        parts = c.strip("()").split(";") if c.startswith("(") else [c]
        for x in parts:
            k = cit_key(x)
            if k:
                found.append(k)
    return Counter(found)


def ngrams(tokens, n):
    return [" ".join(tokens[i:i + n]) for i in range(len(tokens) - n + 1)]


def section(title):
    print("\n== " + title + " ==")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("revised")
    ap.add_argument("--original")
    ap.add_argument("--lang", default="auto", choices=["auto", "tr", "en"])
    ap.add_argument("--keep", default="", help="virgülle ayrılmış, birebir korunacak terimler")
    a = ap.parse_args()

    rev = open(a.revised, encoding="utf-8").read()
    orig = open(a.original, encoding="utf-8").read() if a.original else None
    lang = detect_lang(rev) if a.lang == "auto" else a.lang
    long_lim = 30 if lang == "tr" else 40
    print(f"Dil: {lang}  |  Uzun cümle eşiği: {long_lim} kelime")

    paras = split_paragraphs(rev)
    low = tr_lower if lang == "tr" else str.lower

    # 1. Ritim
    section("Cümle uzunlukları ve ritim")
    for i, p in enumerate(paras, 1):
        sents = split_sentences(p)
        lens = [word_count(s) for s in sents]
        flags = []
        if len(lens) >= 4:
            m = statistics.mean(lens)
            cv = statistics.pstdev(lens) / m if m else 0
            if cv < 0.2:
                flags.append(f"tekdüze ritim (değişkenlik {cv:.2f})")
        longs = [j + 1 for j, l in enumerate(lens) if l > long_lim]
        if longs:
            flags.append("uzun cümle: " + ", ".join(map(str, longs)))
        print(f"P{i}: {lens}" + ("  <- " + "; ".join(flags) if flags else ""))

    # 2. Biçim
    section("Biçim")
    em = rev.count("—")
    dash_spaced = len(re.findall(r"\s–\s", rev))
    curly = sum(rev.count(c) for c in "“”‘’")
    print(f"Uzun tire (—): {em}   Aralıklı kısa tire ( – ): {dash_spaced}   Kıvrık tırnak: {curly}")

    # 3. Cümle başları
    section("Cümle başları")
    issues = 0
    for i, p in enumerate(paras, 1):
        sents = split_sentences(p)
        firsts = [low(s.split()[0].strip(",;:")) if s.split() else "" for s in sents]
        for j in range(len(firsts) - 2):
            if firsts[j] and firsts[j] == firsts[j + 1] == firsts[j + 2]:
                print(f"P{i}: üç ardışık cümle '{firsts[j]}' ile başlıyor (cümle {j + 1}-{j + 3})")
                issues += 1
        if sents:
            last = low(sents[-1])
            openers = TR_SUMMARY_OPENERS if lang == "tr" else EN_SUMMARY_OPENERS
            if any(last.startswith(o) for o in openers) and len(paras) > 1:
                print(f"P{i}: paragraf özet cümlesiyle bitiyor: '{sents[-1][:60]}...'")
                issues += 1
    if not issues:
        print("Aday yok.")

    # 4. Türkçe -mektedir yoğunluğu
    if lang == "tr":
        section("-mekte/-makta yoğunluğu")
        hit = 0
        for i, p in enumerate(paras, 1):
            for j, s in enumerate(split_sentences(p), 1):
                c = len(re.findall(r"m[ae]kt[ae]", tr_lower(s)))
                if c >= 3:
                    print(f"P{i} cümle {j}: {c} kez")
                    hit += 1
        if not hit:
            print("Aday yok.")

    # 5. Aday kelimeler
    section("Aday ifadeler (bağlamda oku, ihlal değildir)")
    cand = TR_CANDIDATES if lang == "tr" else EN_CANDIDATES
    lt = low(rev)
    found = [(c, lt.count(c)) for c in cand if c in lt]
    print(", ".join(f"{c} ({n})" for c, n in sorted(found, key=lambda x: -x[1])) or "Aday yok.")

    # 6. Nedensellik dili
    section("Nedensellik dili (tanımlama stratejisiyle karşılaştır)")
    causal = TR_CAUSAL if lang == "tr" else EN_CAUSAL
    hits = []
    for i, p in enumerate(paras, 1):
        for j, s in enumerate(split_sentences(p), 1):
            ls = low(s)
            for c in causal:
                if c in ls:
                    hits.append(f"P{i} cümle {j}: '{c}'")
    if "granger" not in lt and ("nedensellik" in lt or "causality" in lt):
        hits.append("'nedensellik/causality' geçiyor; Granger nedenselliği mi, kastedilen netleştir")
    print("\n".join(hits) or "Aday yok.")

    # 7. Tekrarlanan ifadeler
    section("Tekrarlanan 3-4 kelimelik ifadeler (≥4 kez, ≥2 paragraf)")
    where = defaultdict(set)
    cnt = Counter()
    for i, p in enumerate(paras):
        toks = [low(w.strip(".,;:()")) for w in p.split()]
        toks = [t for t in toks if t and not re.fullmatch(r"[\d.,%-]+", t)]
        for n in (3, 4):
            for g in ngrams(toks, n):
                gw = g.split()
                if all(w in STOP for w in gw) or gw[0] in STOP or gw[-1] in STOP:
                    continue
                cnt[g] += 1
                where[g].add(i)
    rep = [(g, c) for g, c in cnt.items() if c >= 4 and len(where[g]) >= 2]
    print(", ".join(f"'{g}' ({c})" for g, c in sorted(rep, key=lambda x: -x[1])[:15]) or "Aday yok.")

    # 8. Sadakat
    if orig is not None:
        section("Sadakat: sayılar")
        no, nr = numbers(orig), numbers(rev)
        new = [n for n in nr if n not in no]
        lost = [n for n in no if n not in nr]
        print("Revizyonda yeni: " + (", ".join(new) or "yok"))
        print("Orijinalden kaybolan: " + (", ".join(lost) or "yok"))

        section("Sadakat: atıflar")
        co, cr = citations(orig), citations(rev)
        print("Revizyonda yeni: " + ("; ".join(c for c in cr if c not in co) or "yok"))
        print("Orijinalden kaybolan: " + ("; ".join(c for c in co if c not in cr) or "yok"))

        section("Uzunluk ve ortak ifade")
        wo, wr = word_count(orig), word_count(rev)
        print(f"Kelime: orijinal {wo}, revizyon {wr} (%{100 * wr / max(wo, 1):.0f})")
        to = [low(w) for w in words(orig)]
        tr_ = [low(w) for w in words(rev)]
        g5o = set(ngrams(to, 5))
        g5r = ngrams(tr_, 5)
        share = sum(1 for g in g5r if g in g5o) / max(len(g5r), 1)
        print(f"Revizyondaki 5'li kelime dizilerinin orijinalde de geçen payı: %{100 * share:.0f}"
              " (yeniden yazım modunda düşük olması beklenir)")

    if a.keep:
        section("Korunacak terimler")
        for term in [t.strip() for t in a.keep.split(",") if t.strip()]:
            r = rev.count(term)
            o = orig.count(term) if orig is not None else None
            mark = "" if (o is None or r >= min(o, 1)) else "  <- KAYIP"
            print(f"{term}: revizyon {r}" + (f", orijinal {o}" if o is not None else "") + mark)


if __name__ == "__main__":
    sys.exit(main())
