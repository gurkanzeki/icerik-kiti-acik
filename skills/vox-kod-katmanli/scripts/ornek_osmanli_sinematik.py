"""İki Geminin Arasında — Osmanlı'nın 1. Dünya Savaşı'na girişi. Meta klipleri + kod katmanı."""
import sys, os
SK = "/root/.claude/skills/synced/ed8d416e-90f8-4b23-9a19-4d8abad1a229_6d78ee5b-5ebb-4683-92a1-40e7f0d1e4e3/vox-kod-katmanli/scripts"
sys.path.insert(0, SK)
from vox_engine import load_narration, narration_block, INK, BLOOD, ease_out_cubic, prog
from kolaj import *

A = SK.replace("/scripts", "/assets")
NAR = load_narration("anlatim.json")
RED = (150, 22, 26); CREAM = (250, 240, 220); PAPER = (236, 226, 200)
def MASKOT(poz, h): return prop(f"{A}/maskot/{poz}.webp", h)
def T_(text, size=44, red=False, seed=None):
    return tag(text, size, CREAM if red else INK, RED if red else PAPER, seed=seed)
PLAY = "/usr/share/fonts/truetype/extra/PlayfairDisplay-Black.ttf"
OSW = "/usr/share/fonts/truetype/extra/Oswald-SemiBold.ttf"
def big(text, size=96, red=True, seed=7):
    return tag(text, size, CREAM if red else INK, RED if red else PAPER, tape=False, seed=seed, font=PLAY)
def O_(text, size=34, red=False, seed=None):
    return tag(text, size, CREAM if red else INK, RED if red else PAPER, seed=seed, font=OSW)
def count(fr, lt, t0, dur, a, b, fmt, x, y, size=96, rot=-3, out=None, red=True):
    if lt < t0: return
    v = a + (b - a) * ease_out_cubic(prog(lt, t0, dur))
    anim(fr, big(fmt(v), size, red), x, y, lt, t0, "pop", rot, 0.35, out=out)
def quote(text, size=30, seed=41): return tag(text, size, INK, font=ELITE, seed=seed)
def src(fr, lt, t0, txt):
    anim(fr, tag("Kaynak: " + txt, 15, INK, font=ELITE, tape=False), 360, 1205, lt, t0, "fade", 0, 0.5, drift=0)

def d0(fr, lt, T):   # 29 Ekim'i herkes bilir. Bir devletin doğduğu gün.
    anim(fr, big("29 EKİM", 110, True, 11), 360, 210, lt, T(0), "drop", -3)
    anim(fr, O_("BİR DEVLETİN DOĞDUĞU GÜN", 36), 380, 340, lt, T(6), "pop", 2)
def d1(fr, lt, T):   # karanlık ikizi... Dokuz yıl önce aynı gün başka bir devlet ölmeye başladı
    anim(fr, T_("KARANLIK İKİZİ", 54, True), 360, 200, lt, T(5), "drop", -2)
    count(fr, lt, T(8), 0.8, 1923, 1914, lambda v: str(round(v)), 360, 330, 90, rot=3, red=False)
def d2(fr, lt, T):   # 29 Ekim 1914. Karadeniz. ... Rus limanlarını topa tutuyor
    anim(fr, big("29 EKİM 1914", 72, True, 13), 360, 190, lt, T(0), "drop", -3)
    anim(fr, T_("KARADENİZ BASKINI", 40), 400, 300, lt, T(3), "pop", 2)
    anim(fr, T_("HEDEF: RUS LİMANLARI", 32, True), 380, 380, lt, T(9), "pop", -2)
def d3(fr, lt, T):   # Yavuz ve Midilli... fes takan denizciler Türk değil abi
    anim(fr, T_("YAVUZ", 52), 230, 190, lt, T(2), "drop", -4)
    anim(fr, T_("MİDİLLİ", 52), 500, 270, lt, T(4), "drop", 3)
    anim(fr, quote("eski adları: Goeben · Breslau", 24), 380, 360, lt, T(5), "pop", 1)
def d4(fr, lt, T):   # Alman. Bu noktaya nasıl geldik? Biraz geri saralım. 1913. Balkan savaşları
    anim(fr, tag("ALMAN", 130, CREAM, RED, tape=False, seed=21), 360, 230, lt, T(0), "drop", -5, out=T(1))
    anim(fr, MASKOT("saskin", 360), 580, 950, lt, T(0), "rise", 4, out=T(5))
    anim(fr, T_("GERİ SARALIM", 52), 360, 200, lt, T(5), "drop", -2, out=T(8))
    anim(fr, big("1913", 110, False, 13), 360, 210, lt, T(8), "drop", -3)
    anim(fr, T_("BALKAN SAVAŞLARI", 40, True), 400, 330, lt, T(9), "pop", 3)
def d5(fr, lt, T):   # Rumeli'yi kaybetmiş. Ordu yorgun, hazine boş, gurur yaralı.
    anim(fr, T_("RUMELİ KAYBEDİLDİ", 48, True), 360, 190, lt, T(1), "drop", -2)
    anim(fr, O_("ORDU YORGUN", 34), 220, 300, lt, T(5), "pop", -4)
    anim(fr, O_("HAZİNE BOŞ", 34), 500, 350, lt, T(7), "pop", 3)
    anim(fr, T_("GURUR YARALI", 34, True), 300, 410, lt, T(9), "pop", -2)
def d6(fr, lt, T):   # Halk tek bir umuda tutunuyor. İngiltere'de iki dev zırhlı.
    anim(fr, T_("TEK UMUT", 60), 360, 200, lt, T(1), "drop", -3)
    anim(fr, T_("İNGİLTERE'DE 2 DEV ZIRHLI", 34, True), 380, 310, lt, T(5), "pop", 2)
def d7(fr, lt, T):   # Sultan Osman ve Reşadiye. Paraları ödenmiş. Mahalle mahalle bağış.
    anim(fr, T_("SULTAN OSMAN", 46), 240, 190, lt, T(0), "drop", -4)
    anim(fr, T_("REŞADİYE", 46), 500, 265, lt, T(3), "drop", 3)
    anim(fr, T_("HALKIN BAĞIŞLARIYLA", 36, True), 370, 360, lt, T(8), "pop", -2)
def d8(fr, lt, T):   # 2 Ağustos 1914. İngiltere el koyuyor. Churchill'in emriyle.
    anim(fr, big("2 AĞUSTOS 1914", 66, True, 13), 360, 190, lt, T(0), "drop", -3)
    anim(fr, tag("EL KONULDU", 70, CREAM, RED, tape=False, seed=23), 370, 310, lt, T(6), "drop", 4)
    anim(fr, quote("Winston Churchill · Bahriye Bakanı", 22), 380, 400, lt, T(8), "pop", 1)
def d9(fr, lt, T):   # Aynı gün gizli antlaşma... Hükümetin çoğunun haberi yok.
    anim(fr, T_("AYNI GÜN", 50), 360, 180, lt, T(0), "drop", -2)
    anim(fr, T_("GİZLİ İTTİFAK: OSMANLI + ALMANYA", 30, True), 380, 280, lt, T(3), "pop", 2)
    anim(fr, O_("KABİNENİN ÇOĞU BİLMİYOR", 32), 360, 370, lt, T(11), "pop", -2)
    src(fr, lt, T(3), "Osmanlı–Alman İttifak Antlaşması, 2 Ağustos 1914")
def d10(fr, lt, T):  # Bir hafta sonra iki Alman gemisi... Çanakkale'den giriyor
    anim(fr, T_("10 AĞUSTOS 1914", 46), 360, 190, lt, T(0), "drop", -2)
    anim(fr, T_("ÇANAKKALE BOĞAZI", 40, True), 400, 290, lt, T(10), "pop", 3)
def d11(fr, lt, T):  # Gemileri size sattık. Bayrak değişiyor... mürettebat aynı kalıyor
    anim(fr, quote("“Gemileri size sattık.”", 34), 360, 190, lt, T(0), "pop", -1)
    anim(fr, T_("BAYRAK DEĞİŞTİ", 44), 250, 290, lt, T(6), "drop", -3)
    anim(fr, tag("MÜRETTEBAT AYNI", 52, CREAM, RED, tape=False, seed=25), 400, 380, lt, T(10), "drop", 3)
def d12(fr, lt, T):  # Ve 29 Ekim sabahı o gemiler Karadeniz'e açılıyor.
    anim(fr, big("29 EKİM SABAHI", 66, True, 13), 360, 210, lt, T(1), "drop", -3)
def d13(fr, lt, T):  # Kabinenin çoğu ... top atıldıktan sonra öğreniyor.
    anim(fr, T_("TOP ATILDIKTAN SONRA ÖĞRENDİLER", 30), 360, 200, lt, T(4), "drop", -2)
def d14(fr, lt, T):  # Dört bakan istifa ediyor. Ama geri dönüş yok. Sonrası...yaraları
    count(fr, lt, T(0), 0.6, 0, 4, lambda v: f"{round(v)} BAKAN İSTİFA", 360, 200, 56, rot=-3)
    anim(fr, T_("GERİ DÖNÜŞ YOK", 46, True), 380, 310, lt, T(4), "drop", 3)
    src(fr, lt, T(0), "Cavid Bey, Oskan Efendi, Süleyman el-Bustani, Çürüksulu Mahmud Paşa")
def d15(fr, lt, T):  # Sarıkamış'ta karda donan on binler. Çanakkale, Filistin, Irak.
    anim(fr, T_("SARIKAMIŞ", 48, True), 210, 180, lt, T(0), "drop", -4)
    anim(fr, T_("ÇANAKKALE", 40), 500, 230, lt, T(5), "drop", 3)
    anim(fr, T_("FİLİSTİN", 40), 230, 300, lt, T(6), "drop", -2)
    anim(fr, T_("IRAK", 40), 500, 350, lt, T(7), "drop", 4)
def d16(fr, lt, T):  # Dört yıl dört bir cephe. Ama bak... sadece Almanlar istemedi.
    anim(fr, T_("4 YIL · 4 BİR CEPHE", 46), 360, 190, lt, T(0), "drop", -2, out=T(5))
    anim(fr, T_("AMA BAK...", 64), 360, 200, lt, T(5), "pop", 0, out=T(10))
    anim(fr, T_("SADECE ALMANLAR İSTEMEDİ", 34, True), 360, 210, lt, T(10), "drop", -2)
def d17(fr, lt, T):  # İstanbul'da Enver Paşa ve bir avuç adam... tek bir zarla
    anim(fr, T_("ENVER PAŞA", 56, True), 360, 190, lt, T(1), "drop", -3)
    anim(fr, O_("+ BİR AVUÇ ADAM", 38), 400, 290, lt, T(4), "pop", 2)
    anim(fr, T_("TEK ZAR", 50), 360, 380, lt, T(10), "drop", -3)
def d18(fr, lt, T):  # Zar atıldı. 30 Ekim 1918.
    anim(fr, tag("ZAR ATILDI", 90, CREAM, RED, tape=False, seed=27), 360, 230, lt, T(0), "drop", -4, out=T(2))
    anim(fr, big("30 EKİM 1918", 72, False, 13), 360, 220, lt, T(2), "drop", 3)
def d19(fr, lt, T):  # Mondros. Neredeyse aynı gün dört yıl sonra... teslim oluyor.
    anim(fr, T_("MONDROS MÜTAREKESİ", 46, True), 360, 190, lt, T(0), "drop", -2)
    anim(fr, T_("29 EKİM 1914 → 30 EKİM 1918", 30), 380, 290, lt, T(1), "pop", 2)
    anim(fr, quote("HMS Agamemnon güvertesinde", 24), 360, 370, lt, T(10), "pop", -1)
def d20(fr, lt, T):  # Velhasıl 29 Ekim 1914'te batmaya başlayan gemi
    anim(fr, big("29 EKİM 1914", 70, False, 13), 360, 210, lt, T(1), "drop", -3)
def d21(fr, lt, T):  # 29 Ekim 1923'te yeni bir devlete bıraktı. Arada milyonlarca insan.
    anim(fr, big("29 EKİM 1923", 76, True, 29), 360, 200, lt, T(0), "drop", 3)
    anim(fr, O_("ARADA MİLYONLARCA İNSAN", 36), 370, 320, lt, T(8), "pop", -2)
def d22(fr, lt, T):  # Bir ülkenin kaderi iki geminin arasına sıkışır. Biri el konulan, biri hediye edilen.
    anim(fr, T_("EL KONULAN", 44, True), 230, 190, lt, T(8), "drop", -4)
    anim(fr, T_("HEDİYE EDİLEN", 44), 490, 270, lt, T(11), "drop", 3)
def d23(fr, lt, T):  # Sence o gün başka bir yol var mıydı? ... Tek kelimeyle yaz.
    anim(fr, T_("BAŞKA YOL VAR MIYDI?", 48, True), 360, 190, lt, T(0), "drop", -2)
    anim(fr, O_("EVET / HAYIR · YORUMA YAZ", 34), 380, 300, lt, T(8), "pop", 2)
    anim(fr, MASKOT("dusunme", 400), 170, 950, lt, T(0), "slide_l", -3)

D = [d0, d1, d2, d3, d4, d5, d6, d7, d8, d9, d10, d11, d12, d13, d14, d15, d16, d17, d18, d19, d20, d21, d22, d23]

# ================================================================ 3D KÂĞIT İNSAN / OBJE KATMANI (Meta yeşil perde)
def yuru(fr, im, lt, t0, x0, x1, y, hiz=130, out=None, seed=0):
    if lt < t0: return
    d = 1 if x1 >= x0 else -1
    x = x0 + d * min(abs(x1 - x0), hiz * (lt - t0))
    anim(fr, im, x, y, lt, t0, "fade", 0, 0.4, out=out, drift=0.3, seed=seed)
def batan(fr, im, lt, t0, x, y, out=None):
    if lt < t0: return
    q = max(0.0, lt - t0 - 1.2)                              # 1.2 sn yüzer, sonra yan yatıp batar
    anim(fr, im, x + q * 18, y + q * q * 38, lt, t0, "slide_l", q * 6, 0.7, out=out, drift=0.4, seed=3)
P3 = {k: prop(f"propv/{k}", h, walk=k in ("asker", "gocmen")) for k, h in
      dict(asker=420, gocmen=380, denizci=440, pasa=470, kalabalik=300, gemi=560).items()}
O3 = {k: prop(f"props/{k}.png", h) for k, h in dict(fes=270, zar=260, telgraf=290, madalya=330).items()}
def x3(fr, lt, T): anim(fr, P3["denizci"], 600, 800, lt, T(6), "rise", 2)                        # fes takan denizci
def x5(fr, lt, T):
    yuru(fr, P3["gocmen"], lt, T(1), -140, 860, 800, 150, seed=1)                                    # Rumeli'den göç
    yuru(fr, P3["asker"], lt, T(5), -160, 300, 850, 170, seed=2)                                     # yorgun ordu
def x6(fr, lt, T): anim(fr, P3["kalabalik"], 190, 880, lt, T(0), "rise", -2)                     # halk umut
def x11(fr, lt, T): anim(fr, O3["fes"], 160, 850, lt, T(8), "fall", -8)                           # fesler takılıyor
def x13(fr, lt, T): anim(fr, O3["telgraf"], 300, 880, lt, T(3), "drop", -12)                      # top atıldı haberi
def x14(fr, lt, T): anim(fr, P3["pasa"], 570, 790, lt, T(0), "slide_r", 0)                        # istifa eden bakan
def x16(fr, lt, T): anim(fr, O3["madalya"], 540, 800, lt, T(0), "flip", 6)              # kırık madalya
def x18(fr, lt, T): anim(fr, O3["zar"], 360, 780, lt, T(0), "fall", 14)                           # ZAR ATILDI
def x20(fr, lt, T): batan(fr, P3["gemi"], lt, T(0), 330, 700)                                     # batmaya başlayan gemi
def x21(fr, lt, T): yuru(fr, P3["gocmen"], lt, T(8), -140, 500, 830, 140, seed=4)                 # milyonlarca insan

O3.update({k: prop(f"props/{k}.png", h) for k, h in dict(istifa_mektubu=190, piyon=130, kabalak=140).items()})
P3["marti"] = prop("propv/marti", 120); P3["marti2"] = prop("propv/marti", 80)
def x14(fr, lt, T):                      # dört istifa mektubu sayaçla birlikte masaya düşer
    for i in range(4): anim(fr, O3["istifa_mektubu"], 150 + i * 28, 900 - i * 22, lt, T(0) + 0.3 * i, "drop", -10 + i * 6, seed=i)
def x15(fr, lt, T): anim(fr, O3["kabalak"], 560, 560, lt, T(3), "fall", 18)          # karda kalan kabalak
def x17(fr, lt, T):                      # "bir avuç adam": haritaya dizilen piyonlar
    for i, (x, y) in enumerate([(430, 930), (520, 960), (610, 925)]): anim(fr, O3["piyon"], x, y, lt, T(4) + 0.18 * i, "drop", 0, seed=i)
def xfinal(t0, fr, lt, T):              # finalde süzülen martılar (üç bloğa yayılan tek uçuş)
    yuru(fr, P3["marti"], lt + t0, 0.0, -120, 900, 400, 55, seed=7)
    yuru(fr, P3["marti2"], lt + t0, 1.5, -100, 900, 470, 45, seed=8)
O3.update({k: prop(f"props/{k}.png", h) for k, h in dict(bozuk_paralar=170, muhur_damga=200, madalya_k=320).items()})
O3["madalya"] = O3["madalya_k"]          # kâğıt dokulu yeni madalya
def x7(fr, lt, T): anim(fr, O3["bozuk_paralar"], 150, 1010, lt, T(4), "drop", -6, out=T(9))      # "Paraları ... ödenmiş"
def x8(fr, lt, T): anim(fr, O3["muhur_damga"], 560, 300, lt, T(6) - 0.75, "fall", 0, out=T(6) + 0.45, outdur=0.25)   # EL KONULDU mührü iner
X3 = {5: x5, 7: x7, 8: x8, 14: x14, 15: x15, 16: x16, 17: x17, 21: x21}   # yeni Meta klipleri bu nesneleri zaten içeriyor; tekrar etmesin
def _birles(f, g):
    def h(fr, lt, T): g(fr, lt, T); f(fr, lt, T)          # obje önce (arkada), yazılar üstte
    return h
for _i, _g in X3.items(): D[_i] = _birles(D[_i], _g)
_bd = [b["dur"] for b in NAR["blocks"]]
for _i, _off in ((21, 0.0), (22, _bd[21]), (23, _bd[21] + _bd[22])):
    D[_i] = _birles(D[_i], (lambda o: lambda fr, lt, T: xfinal(o, fr, lt, T))(_off))

# ---- ÇOK KATMAN: Meta kâğıt insanları (ön plan büyük = yakın, arka plan küçük = uzak)
_PV = dict(gocmen_adam_araba=("gocmen_adam_araba", 300), gocmen_adam_araba2=("gocmen_adam_araba", 360), tersane_iscisi=("tersane_iscisi", 560),
           pasa_k=("pasa_k", 620), alman_diplomat=("alman_diplomat", 620), alman_subay_arkadan=("alman_subay", 600),
           alman_denizci_k=("alman_denizci_k", 600), bakan_giden_arkadan=("bakan_giden", 470), osmanli_asker_k=("osmanli_asker_k", 380),
           osmanli_delege=("osmanli_delege", 600), ingiliz_amiral=("ingiliz_amiral", 600))
for _k, (_d, _h) in _PV.items(): P3[_k] = prop("propv/" + _d, _h, walk=_k.startswith(("gocmen", "osmanli_asker")))
def y5(fr, lt, T): yuru(fr, P3["gocmen_adam_araba"], lt, T(2), -160, 640, 780, 120, seed=5)                     # arkada (uzak) el arabalı göçmen
def y6(fr, lt, T): anim(fr, P3["tersane_iscisi"], 600, 1010, lt, T(5), "slide_r", 0)                         # "İngiltere'de yapılan": tersane işçisi
def y9(fr, lt, T):
    anim(fr, P3["pasa_k"], 120, 1030, lt, T(7), "slide_l", 0)                                                     # "Osmanlı"
    anim(fr, P3["alman_diplomat"], 610, 1030, lt, T(9), "slide_r", 0)                                             # "Almanya"
def y10(fr, lt, T): anim(fr, P3["alman_subay_arkadan"], 140, 1050, lt, T(6), "rise", 0)                        # filoyu izleyen Alman subay
def y11(fr, lt, T): anim(fr, P3["alman_denizci_k"], 590, 1040, lt, T(8), "rise", 0)                           # "fesler takılıyor"
def y13(fr, lt, T): anim(fr, P3["pasa_k"], 130, 1040, lt, T(0) + 0.2, "slide_l", 0)                          # haberi okuyan bakan
def y14(fr, lt, T):                                                                                                # sırtını dönüp giden bakanlar
    anim(fr, P3["bakan_giden_arkadan"], 250, 1010, lt, T(1), "fade", 0, 0.5, out=T(7), outdur=0.8, seed=1)
    anim(fr, P3["bakan_giden_arkadan"], 480, 1000, lt, T(2), "fade", 0, 0.5, out=T(7) + 0.3, outdur=0.8, seed=2)
def y15(fr, lt, T): yuru(fr, P3["osmanli_asker_k"], lt, T(5), -150, 900, 1010, 170, seed=6)                    # cepheye yürüyen asker
def y19(fr, lt, T):
    anim(fr, P3["ingiliz_amiral"], 610, 1040, lt, T(0) + 0.3, "slide_r", 0)                                      # dimdik İngiliz subay
    anim(fr, P3["osmanli_delege"], 120, 1040, lt, T(7), "slide_l", 0)                                             # "Bir imparatorluk": başı eğik delege
def y21(fr, lt, T): yuru(fr, P3["gocmen_adam_araba2"], lt, T(8) + 0.9, -160, 420, 860, 120, seed=9)              # "milyonlarca insan"
for _i, _g in {5: y5, 6: y6, 9: y9, 10: y10, 11: y11, 13: y13, 14: y14, 15: y15, 19: y19, 21: y21}.items(): D[_i] = _birles(D[_i], _g)

# ---- HARİTA (blok 12): "Ve 29 Ekim sabahı o gemiler Karadeniz'e açılıyor" — İstanbul'dan Karadeniz'e kırmızı rota
from PIL import ImageDraw as _ID
ROTA = [(324, 418), (345, 372), (420, 334), (510, 304), (590, 292)]          # tasarım koord. (720x1280)
O3["zirhli_k"] = prop("props/zirhli_k.png", 68); O3["altin_bilezik_k"] = prop("props/altin_bilezik_k.png", 180)
def _rota_noktasi(u):
    L = [math.dist(a, b) for a, b in zip(ROTA, ROTA[1:])]; d = u * sum(L)
    for (a, b), l in zip(zip(ROTA, ROTA[1:]), L):
        if d <= l: q = d / l; return (a[0] + (b[0] - a[0]) * q, a[1] + (b[1] - a[1]) * q)
        d -= l
    return ROTA[-1]
def y12(fr, lt, T):
    t0, t1 = T(4), T(7) + 0.5
    import kolaj as _KL
    if lt < t0 or _KL.AUDIT is not None: return
    import math
    u = min(1.0, (lt - t0) / (t1 - t0)); K = fr.size[0] / 720; dr = _ID.Draw(fr)
    n = 60; pts = [_rota_noktasi(u * i / n) for i in range(n + 1)]
    for i in range(0, n, 2): dr.line([(pts[i][0] * K, pts[i][1] * K), (pts[i + 1][0] * K, pts[i + 1][1] * K)], fill=(178, 24, 28, 255), width=int(10 * K))
    x, y = pts[-1]
    if u >= 1.0:                                                          # hedef: atımlı kırmızı halka
        r = (14 + 6 * math.sin(lt * 8)) * K; dr.ellipse([x * K - r, y * K - r, x * K + r, y * K + r], outline=(178, 24, 28, 255), width=int(5 * K))
    anim(fr, O3["zirhli_k"], x, y - 26, lt, t0, "fade", 0, 0.3, drift=0)
def y7b(fr, lt, T): anim(fr, O3["altin_bilezik_k"], 190, 980, lt, T(10), "drop", 12, seed=4)     # "bağış toplanmış": altın bilezik
for _i, _g in {12: y12, 7: y7b}.items(): D[_i] = _birles(D[_i], _g)

# ---- son tur: şenlik konfetisi + bayrak süsü (açılış), karda asker (Sarıkamış), kâğıt duman (dört cephe)
P3["konfeti"] = prop("propv/konfeti", 1000); P3["duman"] = prop("propv/duman", 720); P3["asker_karda_k"] = prop("propv/asker_karda_k", 560)
O3["bayrak_susu"] = prop("props/bayrak_susu.png", 120)
def z0(fr, lt, T):
    anim(fr, O3["bayrak_susu"], 360, 92, lt, T(6), "slide_t", 0, drift=0.6)
    anim(fr, P3["konfeti"], 360, 640, lt, T(6), "fade", 0, 0.3, drift=0)
def z15(fr, lt, T): anim(fr, P3["asker_karda_k"], 130, 1040, lt, T(0) + 0.15, "slide_l", 0, out=T(5), outdur=0.5)
def z16(fr, lt, T): anim(fr, P3["duman"], 600, 980, lt, T(0), "fade", 0, 0.6, drift=0.5)
for _i, _g in {0: z0, 15: z15, 16: z16}.items(): D[_i] = _birles(D[_i], _g)
PUNCH = {0: [0], 2: [2], 4: [0], 8: [6], 11: [10], 14: [2], 18: [1], 19: [0], 21: [2], 22: [7]}
blocks = [narration_block(NAR, i, f"clips/c{i + 1}.mp4", D[i], punches=PUNCH.get(i, []), sfx=[]) for i in range(24)]

ST = [0.0]
for b in blocks: ST.append(ST[-1] + b.dur)
M, AM = A + "/muzik/", A + "/ambiyans/"
SPEC = dict(
    blocks=blocks, narration=NAR["audio"],
    pages=[(0, "sayfa.png", "Tanin Gazetesi", "İSTANBUL · EKİM 1914")],
    hook=("İKİ GEMİNİN", "ARASINDA"),
    intro=dict(page="sayfa.png", title="Tanin Gazetesi", sub="İSTANBUL · EKİM 1914",
               cx=380, cy=630, w=430, h=764, rot=-3, zoom_at=1.9, zoom_dur=1.1,
               kosu=dict(prop="../versay/propv/ben", h=500, t0=0.15, t1=1.95, x0=-200, x1=930, y=1000, yazi="gurkanzekipost")),
    fullscreen=True, cut_sfx=f"file:{SFX_LIB['tear_long']}@0.5", cut_sfx_lead=0.02, punch_sfx=f"file:{SFX_LIB['stamp']}@0.6",
    muzik_kesit=[(0, M + "merak.mp3", 0.30), (ST[2], M + "gerilim.mp3", 0.30), (ST[4], M + "tarih.mp3", 0.28),
                 (ST[8], M + "gerilim.mp3", 0.30), (ST[15], M + "agit.mp3", 0.30), (ST[17], M + "gerilim.mp3", 0.30),
                 (ST[19], M + "huzun.mp3", 0.30), (ST[21], M + "umut.mp3", 0.30)],
    ambiyans=[(ST[2], ST[4], AM + "liman.mp3", 0.25), (ST[9], ST[10], AM + "oda_saat.mp3", 0.3),
              (ST[13], ST[15], AM + "toplanti_salonu.mp3", 0.3), (ST[15], ST[16], AM + "kusatma_kis.mp3", 0.35),
              (ST[17], ST[19], AM + "oda_saat.mp3", 0.35), (ST[19], ST[21], AM + "liman.mp3", 0.25)],
    music_gain=0.30, duck_to=0.26, ambient_gain=0.12,
)
auto_sfx(SPEC)
B0 = SPEC["blocks"][0].sfx
B0 += [(("t", 1.6), f"file:{SFX_LIB['riser']}@0.4"), (("t", 1.85), f"file:{SFX_LIB['whoosh']}@0.6"),
       (("t", 0.15), f"file:{SFX_LIB['walk']}@0.55#1.8"), (("t", 0.2), f"file:{SFX_LIB['swish']}@0.4")]
SPEC["blocks"][2].sfx.append((2, f"file:{SFX_LIB['uzak_patlama']}@0.6"))
SPEC["blocks"][12].sfx.append((6, f"file:{SFX_LIB['uzak_patlama']}@0.5"))
SPEC["blocks"][17].sfx.append((12, f"file:{SFX_LIB['knock']}@0.6"))
SPEC["blocks"][18].sfx.append((0, f"file:{SFX_LIB['impact']}@0.6"))

# ================================================================ SİNEMATİK KATMAN
import kolaj as KL, math, numpy as np
from PIL import Image, ImageEnhance
from sinema import gecis_sayfa, gecis_iris, renk_tonu
# blok -> geçiş türü (varsayılan: yırtılıp düşen kâğıt)
GECIS = {2: "v_yirtil", 4: "flas", 6: "v_sayfa", 8: "flas", 9: "v_murekkep", 10: "v_serit", 11: "v_burus", 12: "flas",
         13: "v_sayfa", 15: "flas", 17: "v_murekkep", 18: "flas", 19: "v_yan", 21: "isik"}
# Meta kâğıt geçiş videoları (yeşil perde kesilmiş, gecis/<ad>/NNNN.png, 30 fps)
_REVEAL = {"yirtil", "yan", "sayfa", "burus"}; _COVER = {"murekkep", "serit"}
_GN = {k: len(os.listdir(f"gecis/{k}")) for k in _REVEAL | _COVER}
def _gf(n, k, a=1.0):
    k = max(0, min(_GN[n] - 1, k)); im = Image.open(f"gecis/{n}/{k + 1:04d}.png").convert("RGBA")
    if a < 0.999: im.putalpha(im.getchannel("A").point(lambda v: int(v * a)))
    return im
def _meta_gecis(fr, st, bi, t, lt):
    kn = GECIS.get(bi, ""); nx = GECIS.get(bi + 1, "") if bi + 1 < len(st) else ""
    if kn.startswith("v_"):
        n = kn[2:]; k = int(lt * 30)
        if n in _REVEAL and k < _GN[n]: fr.alpha_composite(_gf(n, k))
        elif n == "serit" and k < _GN[n]: fr.alpha_composite(_gf(n, _GN[n] - 1 - k))
        elif n == "murekkep" and lt < 0.45: fr.alpha_composite(Image.new("RGBA", fr.size, (6, 4, 3, int(255 * (1 - lt / 0.45)))))
    if nx.startswith("v_"):
        n = nx[2:]; tl = st[bi + 1] - t
        if n in _REVEAL and tl < 0.2: fr.alpha_composite(_gf(n, 0, 1 - tl / 0.2))
        if n in _COVER:
            dc = _GN[n] / 30
            if tl < dc: fr.alpha_composite(_gf(n, int((dc - tl) * 30)))
            if n == "murekkep" and tl < 0.25: fr.alpha_composite(Image.new("RGBA", fr.size, (6, 4, 3, int(255 * (1 - tl / 0.25)))))
    return fr
# parçacık katmanları: blok -> (ad, opaklık, başlangıç kelimesi, bitiş kelimesi|None)
PARCA = {4: ("p_kul", 0.75, 5, None), 5: ("p_kul", 0.75, 0, None), 9: ("p_toz", 0.45, 0, None), 14: ("p_yagmur", 0.8, 0, 8),
         15: ("p_kar", 0.9, 0, 5), 18: ("p_kul", 0.85, 1, None)}
def _parca(fr, bi, lt, T):
    p = PARCA.get(bi)
    if not p: return
    n, a, w0, w1 = p; t0 = T(w0) if w0 else 0.0
    if lt < t0 or (w1 is not None and lt > T(w1) + 0.6): return
    fade = min(1.0, (lt - t0) / 0.4) * (1.0 if w1 is None else max(0.0, min(1.0, (T(w1) + 0.6 - lt) / 0.6)))
    im = Image.open(f"gecis/{n}/{int((lt - t0) * 15) % 120 + 1:04d}.png").convert("RGBA").resize(fr.size, Image.BILINEAR)
    im.putalpha(im.getchannel("A").point(lambda v: int(v * a * fade))); fr.alpha_composite(im)
# blok -> renk derecesi (duygu)
GRADE = {2: dict(doygunluk=1.1, sicaklik=0.6), 3: dict(doygunluk=1.05, sicaklik=0.4),
         4: dict(doygunluk=0.55, parlaklik=0.95), 5: dict(doygunluk=0.6, parlaklik=0.93),
         9: dict(doygunluk=0.8, parlaklik=0.9, sicaklik=-0.4), 12: dict(doygunluk=1.15, sicaklik=0.7),
         13: dict(doygunluk=0.7, parlaklik=0.9), 14: dict(doygunluk=0.7, parlaklik=0.9),
         15: dict(doygunluk=0.75, sicaklik=-0.6), 16: dict(doygunluk=0.8),
         17: dict(doygunluk=0.75, parlaklik=0.88, sicaklik=0.3), 18: dict(doygunluk=0.7, parlaklik=0.85, sicaklik=0.5),
         19: dict(doygunluk=0.85, sicaklik=0.5), 20: dict(doygunluk=0.6, parlaklik=0.9),
         21: dict(doygunluk=1.1, parlaklik=1.05, sicaklik=0.5), 22: dict(doygunluk=1.1, sicaklik=0.4), 23: dict(sicaklik=0.3)}
# (blok, kelime) -> patlama ışığı (top ateşi, darbe anları)
FLAS = [(2, 11), (2, 12), (3, 2), (12, 6), (15, 0), (15, 5), (18, 1), (8, 6)]
DUR = {}
_orig_finish = KL._finish
def _cine_finish(spec, fr, b, T, t, lt, total):
    bi = spec["blocks"].index(b)
    g = GRADE.get(bi)
    if g: fr = renk_tonu(fr, g)
    for (fb, wi) in FLAS:                       # turuncu namlu ışığı + beyaz parlama
        if fb != bi: continue
        t0 = T(wi); dt = lt - t0
        if 0 <= dt < 0.5:
            k = math.exp(-dt / 0.09)
            ov = Image.new("RGBA", fr.size, (255, 170, 80, int(170 * k))); fr.alpha_composite(ov)
            if dt < 0.06: fr.alpha_composite(Image.new("RGBA", fr.size, (255, 250, 235, int(200 * (1 - dt / 0.06)))))
    if bi == 18 and lt < 2.0:                    # "Zar atıldı": nabız gibi kararan kenarlar
        k = 0.5 * (1 + math.sin(lt * 9)) * (1 - lt / 2.0)
        a = np.zeros((fr.size[1], fr.size[0]), np.float32)
        yy, xx = np.ogrid[:fr.size[1], :fr.size[0]]
        r = np.hypot((xx - fr.size[0] / 2) / fr.size[0], (yy - fr.size[1] / 2) / fr.size[1])
        a = np.clip((r - 0.25) * 2.2, 0, 1) * 200 * k
        m = Image.fromarray(a.astype(np.uint8)); dark = Image.new("RGBA", fr.size, (20, 0, 0, 255)); dark.putalpha(m); fr.alpha_composite(dark)
    _parca(fr, bi, lt, T)
    return _orig_finish(spec, fr, b, T, t, lt, total)
KL._finish = _cine_finish

_orig_compose = KL.compose
_state = dict(bi=-1, last=None, prev=None)
def _cine_compose(spec, t, clip_now, clip_prev_last):
    st, total = KL.block_starts(spec)
    bi = max(i for i, s in enumerate(st) if s <= t); lt = t - st[bi]
    kind = GECIS.get(bi)
    fr = _orig_compose(spec, t, clip_now, None if kind else clip_prev_last)
    if bi != _state["bi"]:
        _state["prev"] = _state["last"]; _state["bi"] = bi
    prev = _state["prev"]
    fr = _meta_gecis(fr, st, bi, t, lt)
    if kind and not kind.startswith("v_") and prev is not None:
        D = {"flas": 0.45, "sayfa": 0.8, "iris": 0.75, "karart": 0.9, "isik": 1.1}[kind]
        if lt < D:
            p = lt / D
            if kind == "sayfa": fr = gecis_sayfa(prev, fr, p)
            elif kind == "iris": fr = gecis_iris(prev, fr, p, tohum=bi)
            elif kind == "flas":                 # beyaz patlama + hızlı zoom-in (whip)
                z = 1 + 0.25 * (1 - p) ** 2
                w, h = fr.size; cw, ch = int(w / z), int(h / z)
                fr = fr.crop(((w - cw) // 2, (h - ch) // 2, (w + cw) // 2, (h + ch) // 2)).resize((w, h), Image.BICUBIC)
                fr.alpha_composite(Image.new("RGBA", (w, h), (255, 248, 230, int(255 * max(0, 1 - p * 1.6)))))
            elif kind == "karart":               # karanlığa batıp yeniden doğma
                o = prev if p < 0.5 else fr
                o = o.copy(); o.alpha_composite(Image.new("RGBA", o.size, (8, 4, 2, int(255 * (1 - abs(p - 0.5) * 2)))))
                fr = o
            elif kind == "isik":                 # altın ışık sızıntısı (light leak) ile çapraz geçiş
                a = Image.blend(prev.convert("RGB"), fr.convert("RGB"), p).convert("RGBA")
                w, h = a.size; leak = Image.new("RGBA", (w, h), (255, 200, 120, 0))
                g = np.clip(1 - np.abs(np.linspace(-1, 1, w) - (p * 2.4 - 1.2)) * 1.6, 0, 1)
                al = (np.tile(g, (h, 1)) * 210 * math.sin(math.pi * p)).astype(np.uint8)
                leak.putalpha(Image.fromarray(al)); a.alpha_composite(leak); fr = a
    _state["last"] = fr
    return fr
KL.compose = _cine_compose

# ---- ses: aksiyon katmanı, gerilim, patlamalar
SFXD = os.path.abspath("sfx") + "/"
def S_(bi, ref, name, g): SPEC["blocks"][bi].sfx.append((ref, f"file:{SFXD}{name}@{g}"))
S_(1, ("t", 2.0), "drone9.wav", 0.5)                    # karanlık ikiz: alçak drone
S_(2, ("t", 0.0), "savas_build_9.wav", 0.75)           # Karadeniz baskını: yükselen davullar
S_(2, 11, "boom.wav", 0.8)
S_(3, 2, "davul_tek.wav", 0.6)
S_(4, 0, "boom.wav", 0.7)                               # "ALMAN."
S_(8, 6, "boom.wav", 0.6)                               # el koyuyor
S_(9, ("t", 0.0), "kalp.wav", 0.55)                     # gizli antlaşma: kalp atışı
S_(10, ("t", 0.0), "savas_build_6.wav", 0.5)
S_(11, ("t", 0.0), "drone9.wav", 0.4)
S_(12, ("t", 0.0), "savas_build_6.wav", 0.8)            # 29 Ekim sabahı
S_(12, 6, "boom.wav", 0.9)
S_(14, ("t", 0.0), "drone9.wav", 0.45)
S_(15, ("t", 0.0), "savas_build_14.wav", 0.85)          # dört cephe: büyük yükseliş (15-16)
S_(15, 0, "boom.wav", 0.7); S_(15, 5, "boom.wav", 0.6)
S_(17, ("t", 0.0), "kalp.wav", 0.6)                     # Enver: kalp atışı hızlanır
S_(17, ("t", 0.5), "drone9.wav", 0.5)
S_(18, 1, "boom.wav", 1.0)                              # ZAR ATILDI
S_(19, ("t", 0.0), "drone14.wav", 0.4)
SPEC["blocks"][17].sfx.append((("t", SPEC["blocks"][17].dur - 1.4), f"file:{SFX_LIB['riser']}@0.6"))
for bi, kind in GECIS.items():
    snd = {"flas": "whoosh", "sayfa": "page_turn", "iris": "swish", "karart": "whoosh", "isik": "riser", "v_yirtil": "tear_long",
           "v_yan": "whoosh", "v_sayfa": "page_turn", "v_burus": "crumple", "v_murekkep": "swish", "v_serit": "slide"}[kind]
    if kind[2:] in _COVER:                      # örtme geçişi: ses önceki bloğun sonunda
        pb = SPEC["blocks"][bi - 1]; pb.sfx.append((("t", max(0.0, pb.dur - _GN[kind[2:]] / 30)), f"file:{SFX_LIB[snd]}@0.55"))
    else: SPEC["blocks"][bi].sfx.append((("t", 0.0), f"file:{SFX_LIB[snd]}@0.55"))
SPEC["blocks"][19].sfx.append((("t", 0.0), f"file:{SFX_LIB['uzak_patlama']}@0.35"))   # yanma geçişi
# müzik: dramatik bölümlerde yükselen kazanç
SPEC["muzik_kesit"] = [(0, M + "merak.mp3", 0.30), (ST[1], M + "gerilim.mp3", 0.30), (ST[2], M + "gerilim.mp3", 0.42),
                       (ST[4], M + "tarih.mp3", 0.28), (ST[8], M + "gerilim.mp3", 0.36), (ST[12], M + "gerilim.mp3", 0.45),
                       (ST[13], M + "agit.mp3", 0.30), (ST[15], M + "gerilim.mp3", 0.48), (ST[17], M + "agit.mp3", 0.34),
                       (ST[19], M + "huzun.mp3", 0.34), (ST[21], M + "umut.mp3", 0.38)]
SPEC["duck_to"] = 0.30

# ---- ElevenLabs sahne efektleri
S_(2, 10, "el_top.mp3", 0.75)          # top salvosu
S_(12, 5, "el_top.mp3", 0.7)
S_(7, 8, "el_bagis.mp3", 0.6)          # bağış kutusu
S_(10, 0, "el_duduk.mp3", 0.5)         # gemi düdüğü: Çanakkale'ye giriş
S_(19, 0, "el_duduk.mp3", 0.4)         # Mondros
S_(15, 0, "el_tipi.mp3", 0.65)         # Sarıkamış tipisi
S_(17, 10, "el_zar.mp3", 0.8)          # "tek bir zarla" zar yuvarlanır
import glob as _g
_EL = sorted(_g.glob("muzik/el_skor*.mp3"))
if _EL:                                 # ElevenLabs film müziği varsa tek parça skor kullan
    SPEC.pop("muzik_kesit", None); SPEC["music"] = _EL[-1]; SPEC["music_gain"] = 0.42; SPEC["duck_to"] = 0.34
    for b in SPEC["blocks"]:            # sentez davulları skorla çakışmasın: kıs
        b.sfx = [(r, k.replace("savas_build_14.wav@0.85", "savas_build_14.wav@0.35").replace("savas_build_9.wav@0.75", "savas_build_9.wav@0.3").replace("savas_build_6.wav@0.8", "savas_build_6.wav@0.35").replace("savas_build_6.wav@0.5", "savas_build_6.wav@0.25")) if isinstance(k, str) else (r, k) for r, k in b.sfx]

if __name__ == "__main__":
    run(SPEC, sys.argv)
