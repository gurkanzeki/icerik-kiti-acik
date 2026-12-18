"""Yirmi Yıllık Ateşkes — İkinci Dünya Savaşı'nı tetikleyenler. Stil B + C (tam ekran kolaj + kâğıt sahne)."""
import sys, os
SK = "/root/.claude/skills/synced/ed8d416e-90f8-4b23-9a19-4d8abad1a229_6d78ee5b-5ebb-4683-92a1-40e7f0d1e4e3/vox-kod-katmanli/scripts"
sys.path.insert(0, SK)
from vox_engine import load_narration, narration_block, INK, BLOOD, ease_out_cubic, prog
import vox_engine as V
from kolaj import *
from sahne import Sahne, CanliKlip

NAR = load_narration("anlatim.json")
RED = (150, 22, 26); CREAM = (250, 240, 220); PAPER = (236, 226, 200)
def PR(n, h, **kw): return prop(f"props/{n}.png", h, **kw)
ASSET = "/root/.claude/skills/synced/ed8d416e-90f8-4b23-9a19-4d8abad1a229_6d78ee5b-5ebb-4683-92a1-40e7f0d1e4e3/vox-kod-katmanli/assets"
def MASKOT(poz, h): return prop(f"{ASSET}/maskot/{poz}.webp", h)

def T_(text, size=44, red=False, font=ANTON, seed=None):
    return tag(text, size, CREAM if red else INK, RED if red else PAPER, font=font, seed=seed)
def big(text, size=96, red=True, seed=7):
    return tag(text, size, CREAM if red else INK, RED if red else PAPER, tape=False, seed=seed)
def count(fr, lt, t0, dur, a, b, fmt, x, y, size=96, rot=-3, out=None, red=True):
    if lt < t0: return
    v = a + (b - a) * ease_out_cubic(prog(lt, t0, dur))
    anim(fr, big(fmt(v), size, red), x, y, lt, t0, "pop", rot, 0.35, out=out)
def src(fr, lt, t0, txt):
    anim(fr, tag("Kaynak: " + txt, 15, INK, font=ELITE, tape=False), 360, 1205, lt, t0, "fade", 0, 0.5, drift=0)
def nokta(n): return f"{round(n):,}".replace(",", ".")

# ---------------------------------------------------------------- bloklar (T(i) = i. kelimenin zamanı)
def d0(fr, lt, T):     # Bir savaşın faturası 2010'da kapandı.
    anim(fr, PR("zarf", 260), 520, 980, lt, T(2), "fall", 8)
    count(fr, lt, T(3), 0.8, 1919, 2010, lambda v: str(round(v)), 360, 230, 120, rot=-4)
    anim(fr, T_("KAPANDI", 50, True), 470, 350, lt, T(4), "drop", 4)

def d1(fr, lt, T):     # Hangi savaş... Birinci Dünya Savaşı... ikinci savaş... faturanın içinden doğdu
    anim(fr, T_("1914–1918", 54), 200, 190, lt, T(4), "drop", -4)
    anim(fr, T_("1939–1945", 54, True), 520, 290, lt, T(15), "drop", 3)
    anim(fr, T_("FATURADAN DOĞDU", 38), 360, 400, lt, T(20), "pop", -2)

def d2(fr, lt, T):     # 28 Haziran 1919. Versay Sarayı. Aynalı salon. Almanlar masaya çağrılmadı abi.
    anim(fr, big("28 HAZİRAN 1919", 64, False, 11), 360, 180, lt, T(0), "drop", -3)
    anim(fr, T_("VERSAY · AYNALI SALON", 36), 400, 290, lt, T(3), "pop", 2, out=T(6))
    anim(fr, T_("MASADA YOKLAR", 46, True), 380, 300, lt, T(8), "drop", 3)

def d3(fr, lt, T):     # Sadece imzaya çağrıldı... Savaşın bütün suçu sizin... yüzde 13'ü
    anim(fr, T_("SADECE İMZA", 50), 230, 190, lt, T(1), "drop", -4, out=T(7))
    anim(fr, PR("antlasma", 300), 200, 960, lt, T(3), "slide_l", -6)
    anim(fr, T_("MADDE 231", 58, True), 360, 200, lt, T(7), "drop", -3)
    anim(fr, T_("SAVAŞ SUÇLUSU: ALMANYA", 34), 380, 305, lt, T(9), "pop", 2)
    anim(fr, PR("harita", 260), 540, 930, lt, T(11), "flip", 5)
    count(fr, lt, T(13), 0.8, 0, 13, lambda v: f"%{round(v)}", 560, 760, 96, rot=6)
    src(fr, lt, T(7), "Versay Antlaşması, 1919")

def d4(fr, lt, T):     # Sömürgelerin hepsi... 100 bin... 132 milyar altın mark... ad taktı
    anim(fr, T_("SÖMÜRGELER: HEPSİ", 42), 360, 180, lt, T(0), "drop", -3, out=T(3))
    count(fr, lt, T(4), 0.9, 0, 100000, lambda v: nokta(v) + " ASKER", 360, 200, 70, rot=-3, out=T(10))
    anim(fr, T_("ORDU SINIRI", 40, True), 420, 300, lt, T(5), "pop", 4, out=T(10))
    anim(fr, PR("altin", 300), 560, 960, lt, T(10), "fall", 4)
    count(fr, lt, T(11), 1.1, 0, 132, lambda v: f"{round(v)} MİLYAR", 330, 200, 84, rot=-4)
    anim(fr, T_("ALTIN MARK", 48, True), 450, 310, lt, T(13), "drop", 3)
    src(fr, lt, T(11), "Londra Ödeme Planı, 1921")

def d5(fr, lt, T):     # Dikte. ... Halının altına süpürülenlerdi. Birincisi, Almanya yenildiğine inanmadı.
    anim(fr, tag("DİKTE", 150, CREAM, RED, tape=False, seed=21), 360, 230, lt, T(0), "drop", -6, out=T(7))
    anim(fr, T_("HALININ ALTINDAKİLER", 44), 360, 190, lt, T(7), "drop", -2)
    anim(fr, PR("firca", 330), 590, 900, lt, T(8), "slide_r", -12)
    anim(fr, big("1", 110, True, 31), 140, 320, lt, T(10), "pop", -6)
    anim(fr, T_("YENİLMEDİK!", 50, True), 400, 320, lt, T(12), "drop", 3)

def d6(fr, lt, T):     # Ateşkes günü ... Ebert, "Hiçbir düşman sizi yenmedi" dedi.
    anim(fr, T_("11 KASIM 1918", 50), 230, 180, lt, T(0), "drop", -3)
    anim(fr, T_("ALMAN TOPRAĞINDA DÜŞMAN: 0", 34, True), 380, 285, lt, T(4), "pop", 2, out=T(13))
    anim(fr, T_("FRIEDRICH EBERT", 40, True), 360, 285, lt, T(13), "drop", -2)
    anim(fr, tag("“Hiçbir düşman sizi yenmedi.”", 30, INK, font=ELITE, seed=41), 380, 375, lt, T(14), "pop", 1)
    src(fr, lt, T(13), "Ebert, Berlin, 10 Aralık 1918")

def d7(fr, lt, T):     # Yenilmediysen neden kaybettin? ... Sırtımızdan bıçaklandık ... 20 yıl ... İkincisi, para.
    anim(fr, T_("NEDEN KAYBETTİK?", 50), 360, 190, lt, T(0), "drop", -3, out=T(5))
    anim(fr, MASKOT("buyutec", 360), 160, 940, lt, T(0), "slide_l", 3, out=T(5))
    anim(fr, PR("hancer", 300), 560, 920, lt, T(5), "fall", -35)
    anim(fr, T_("SIRTTAN BIÇAKLANMA", 46, True), 360, 200, lt, T(5), "drop", -2)
    anim(fr, T_("EFSANESİ", 40), 470, 300, lt, T(7), "pop", 3, out=T(15))
    anim(fr, big("2", 110, True, 31), 140, 320, lt, T(15), "pop", -6)
    anim(fr, T_("PARA", 60), 330, 320, lt, T(16), "drop", 3)

def d8(fr, lt, T):     # 1923'te Fransa ... Ruhr'u işgal etti. Mark çöktü. Kasım ayında 1 dolar 4 trilyon 200 milyar marktı.
    anim(fr, T_("1923 · RUHR İŞGALİ", 44), 360, 180, lt, T(0), "drop", -2, out=T(10))
    anim(fr, T_("MARK ÇÖKTÜ", 48, True), 400, 290, lt, T(8), "drop", 3, out=T(10))
    anim(fr, T_("KASIM 1923 · 1 $ =", 40), 360, 180, lt, T(10), "drop", -2)
    count(fr, lt, T(14), 1.6, 1, 4.2e12, lambda v: nokta(v), 360, 300, 62, rot=-2)
    anim(fr, T_("MARK", 44, True), 560, 400, lt, T(18), "pop", 6)
    src(fr, lt, T(14), "Alman Merkez Bankası, Kasım 1923")

def d9(fr, lt, T):     # Yanlış duymadın. ... banknotla yaktı ... bir somun ekmeğe ... Sonra 1929.
    anim(fr, T_("YANLIŞ DUYMADIN", 48), 360, 190, lt, T(0), "drop", -3, out=T(8))
    anim(fr, MASKOT("saskin", 380), 590, 930, lt, T(0), "rise", 4, out=T(6))
    anim(fr, PR("banknot", 300), 300, 880, lt, T(6), "fall", -8, out=T(16))
    anim(fr, T_("BİR ÖMÜR", 50, True), 250, 200, lt, T(8), "drop", -4, out=T(16))
    anim(fr, PR("ekmek", 170), 560, 1010, lt, T(12), "fall", 0, out=T(16))
    anim(fr, T_("= BİR SOMUN EKMEK", 40), 430, 300, lt, T(12), "pop", 3, out=T(16))
    anim(fr, big("1929", 120, False, 13), 360, 230, lt, T(17), "drop", -3)

def d10(fr, lt, T):    # Buhran. 6 milyon işsiz. 1928'de %2,6 ... 4 yıl sonra %37
    anim(fr, T_("BÜYÜK BUHRAN", 54, True), 360, 180, lt, T(0), "drop", -2)
    count(fr, lt, T(1), 1.0, 0, 6, lambda v: f"{round(v)} MİLYON İŞSİZ", 360, 290, 56, rot=2, out=T(4))
    bars(fr, lt, T(4), T(13))
    src(fr, lt, T(4), "Reichstag seçimleri 1928 / Temmuz 1932")

def bars(fr, lt, t1, t2):
    if lt < t1: return
    base, x1, x2, s = 570, 230, 490, 6.0
    for x, v, t0, lab, col in ((x1, 2.6, t1, "1928", INK), (x2, 37.3, t2, "1932", BLOOD)):
        if lt < t0: continue
        u = ease_out_cubic(prog(lt, t0, 0.9)); h = max(4, v * s * u)
        V.bar(fr, x - 60, x + 60, base, h, col)
        anim(fr, big(f"%{v * u:.1f}".replace(".", ","), 50, col == BLOOD, 17), x, base - h - 45, lt, t0, "pop", 0, 0.3, drift=0)
        anim(fr, T_(lab, 34), x, base + 45, lt, t0, "pop", 0, drift=0)

def d11(fr, lt, T):    # O partinin adını biliyorsun. Üçüncüsü ... Avrupa gördü ve sustu. 1936'da ... Ren'e girdi.
    anim(fr, T_("NSDAP", 70, True), 360, 200, lt, T(1), "flip", -3, out=T(4))
    anim(fr, big("3", 110, True, 31), 140, 200, lt, T(4), "pop", -6)
    anim(fr, T_("AVRUPA SUSTU", 52), 400, 200, lt, T(8), "drop", 3, out=T(12))
    anim(fr, T_("MART 1936 · REN", 48), 360, 200, lt, T(12), "drop", -2)
    anim(fr, T_("ASKERSİZ BÖLGE", 38, True), 420, 300, lt, T(15), "pop", 3)

def d12(fr, lt, T):    # Hitler "Hayatımın en gergin 48 saatiydi" ... Kıpırdamadı.
    count(fr, lt, T(5), 0.8, 0, 48, lambda v: f"{round(v)} SAAT", 360, 200, 100, rot=-3)
    anim(fr, tag("“Hayatımın en gergin 48 saati.”", 28, INK, font=ELITE, seed=43), 380, 320, lt, T(2), "pop", 1, out=T(8))
    anim(fr, T_("FRANSA: ?", 52), 380, 320, lt, T(8), "drop", 2, out=T(12))
    anim(fr, T_("KIPIRDAMADI", 58, True), 380, 320, lt, T(12), "drop", -3)
    src(fr, lt, T(2), "Paul Schmidt (Hitler'in tercümanı), anılar")

def d13(fr, lt, T):    # 1938'de Münih. Chamberlain ... "Zamanımız için barış." Ama bak, bütün suçu ...
    anim(fr, T_("EYLÜL 1938 · MÜNİH", 46), 360, 180, lt, T(0), "drop", -2, out=T(10))
    anim(fr, PR("semsiye", 270), 590, 960, lt, T(2), "fall", 10, out=T(10))
    anim(fr, tag("“Zamanımız için barış.”", 34, INK, font=ELITE, seed=47), 380, 290, lt, T(7), "pop", -1, out=T(10))
    anim(fr, T_("AMA BAK...", 64), 360, 190, lt, T(10), "pop", 0, out=T(16))
    anim(fr, T_("TEK SUÇLU ≠ BİR KÂĞIT", 44, True), 360, 200, lt, T(16), "drop", -2)

def d14(fr, lt, T):    # Versay barutu doldurdu. Kibriti çakan ... milyonlar ... Foch
    anim(fr, T_("VERSAY = BARUT", 54), 360, 180, lt, T(0), "drop", -2, out=T(13))
    anim(fr, T_("KİBRİT = BİR ADAM", 44, True), 400, 280, lt, T(3), "drop", 3, out=T(13))
    anim(fr, T_("+ ALKIŞLAYAN MİLYONLAR", 36), 380, 370, lt, T(9), "pop", -2, out=T(13))
    anim(fr, T_("MAREŞAL FERDINAND FOCH", 40, True), 360, 200, lt, T(14), "drop", -2)
    anim(fr, tag("Fransız başkomutan, 1918", 22, INK, font=ELITE, seed=49), 400, 290, lt, T(15), "pop", 1)

def d15(fr, lt, T):    # Bu barış değil. 20 yıllık bir ateşkes. 1 Eylül 1939. 20 yıl, 2 ay sonra.
    anim(fr, tag("“Bu barış değil.", 38, INK, font=ELITE, seed=51), 360, 170, lt, T(0), "pop", -2)
    anim(fr, tag("Yirmi yıllık bir ateşkes.”", 38, INK, font=ELITE, seed=52), 380, 240, lt, T(3), "pop", 1)
    anim(fr, big("1 EYLÜL 1939", 78, True, 53), 360, 360, lt, T(7), "drop", -3)
    count(fr, lt, T(10), 0.8, 0, 20, lambda v: f"{round(v)} YIL 2 AY", 400, 470, 54, rot=3, red=False)
    src(fr, lt, T(0), "Foch'a atfedilir (P. Reynaud, anılar)")

def d16(fr, lt, T):    # Mesele savaş değil. Çözülmeyen kriz bitmez. Sadece taksitlendirilir. Sence...
    anim(fr, T_("ÇÖZÜLMEYEN KRİZ BİTMEZ", 44), 360, 180, lt, T(3), "drop", -2, out=T(8))
    anim(fr, tag("TAKSİTLENDİRİLİR", 64, CREAM, RED, tape=False, seed=61), 360, 290, lt, T(7), "drop", 3, out=T(8))
    anim(fr, T_("SENCE HANGİSİ?", 54, True), 360, 190, lt, T(8), "drop", -2)
    anim(fr, T_("TEK KELİMEYLE YORUMA YAZ", 36), 380, 295, lt, T(16), "pop", 2)
    anim(fr, MASKOT("dusunme", 420), 170, 930, lt, T(8), "slide_l", -3)
    anim(fr, PR("zarf", 220), 560, 1000, lt, T(13), "fall", -8)

D = [d0, d1, d2, d3, d4, d5, d6, d7, d8, d9, d10, d11, d12, d13, d14, d15, d16]
PUNCH = {0: [3], 1: [20], 2: [8], 3: [10], 4: [11], 5: [0], 6: [17], 7: [6], 8: [15], 9: [13], 10: [13],
         11: [11], 12: [12], 13: [9], 14: [4], 15: [9], 16: [7]}
CLIP = {i: f"clips/c{i + 1}.mp4" for i in range(17)}
for i in (9, 14):                                   # Higgsfield hareketli klipleri (varsa)
    if os.path.exists(f"clips/ai{i + 1}.mp4"): CLIP[i] = f"clips/ai{i + 1}.mp4"
blocks = [narration_block(NAR, i, CLIP[i], D[i], punches=PUNCH.get(i, []), sfx=[]) for i in range(17)]

# ---------------------------------------------------------------- kâğıt sahne + sanal kamera
def sahne_salon():         # blok 3: diplomatlar masaya yürür, odak öndeki figüre kayar
    b = blocks[2]; S = Sahne(b.dur)
    S.ekle("bg", CanliKlip(), z=2.3, olcek=1.4)
    S.ekle("d1", PR("diplomat", 300, walk=True), z=1.0, yol=[(0.6, -560, 330), (4.6, -150, 330)], yuru=True)
    S.ekle("d2", PR("diplomat", 250, walk=True), z=1.25, yol=[(1.4, 620, 290), (5.4, 210, 290)], yuru=True)
    S.kamera([(0.0, dict(x=0, y=0, zoom=1.0, focus=2.3, dof=0.6)), (2.5, dict(x=-10, y=10, zoom=1.05, focus=2.0, dof=0.6)), (b.dur, dict(x=-30, y=40, zoom=1.15, focus=1.3, dof=0.6, rot=-0.6))])
    S.toz(45); return S

def sahne_brandenburg():   # blok 7: askerler kapıdan yürüyerek döner
    b = blocks[6]; S = Sahne(b.dur)
    S.ekle("bg", CanliKlip(), z=2.3, olcek=1.4)
    S.ekle("a1", PR("asker", 320, walk=True), z=0.95, yol=[(2.5, -600, 360), (b.dur, 120, 360)], yuru=True)
    S.ekle("a2", PR("asker", 260, walk=True), z=1.2, yol=[(3.2, -620, 320), (b.dur, -60, 320)], yuru=True)
    S.kamera([(0.0, dict(x=40, y=0, zoom=1.0, focus=2.3)), (b.dur, dict(x=-40, y=30, zoom=1.12, focus=1.4, dof=0.6, rot=0.5))])
    S.toz(40); return S

def sahne_issiz():         # blok 11: kuyruk büyür; kamera gerilimle yaklaşır
    b = blocks[10]; S = Sahne(b.dur)
    S.ekle("bg", CanliKlip(), z=2.3, olcek=1.4)
    for k, (x, z, g) in enumerate([(-260, 1.0, 1.0), (-80, 1.1, 1.6), (120, 1.2, 2.2), (300, 1.3, 2.8)]):
        S.ekle(f"i{k}", PR("issiz", 250), z=z, x=x, y=390, giris=g, flip_giris=True)
    S.kamera([(0.0, dict(x=0, y=0, zoom=1.0, focus=1.6, dof=0.6)), (b.dur, dict(x=10, y=60, zoom=1.2, focus=1.4, dof=0.6, rot=-0.8))])
    S.titreme = 1.6; S.toz(35); return S

def sahne_ren():           # blok 12: askerler köprüden geçer; vertigo
    b = blocks[11]; S = Sahne(b.dur)
    S.ekle("bg", CanliKlip(), z=2.2, olcek=1.4)
    t0 = NAR["blocks"][11]["words"][12][1]
    S.ekle("a1", PR("asker", 280, walk=True), z=0.95, yol=[(t0, -600, 380), (b.dur, 260, 380)], yuru=True)
    S.ekle("a2", PR("asker", 240, walk=True), z=1.15, yol=[(t0 + 0.5, -620, 340), (b.dur, 60, 340)], yuru=True)
    S.kamera([(0.0, dict(x=0, y=0, zoom=1.0, focus=2.2)), (t0, dict(x=0, y=0, zoom=1.06, focus=2.2)),
              (b.dur, dict(x=40, y=40, zoom=1.25, focus=1.4, dof=0.6, rot=1.0))])
    S.toz(40); return S

def sahne_final():         # son blok: kâğıt yığını büyür, kamera geri çekilir
    b = blocks[16]; S = Sahne(b.dur)
    S.ekle("bg", CanliKlip(), z=2.3, olcek=1.4)
    S.kamera([(0.0, dict(x=0, y=40, zoom=1.22, focus=2.3)), (b.dur, dict(x=0, y=0, zoom=1.0, focus=2.3, rot=-0.5))])
    S.titreme = 0.6; S.toz(70); return S

SAHNELER = {6: sahne_brandenburg(), 10: sahne_issiz(), 11: sahne_ren()}
for bi, S in SAHNELER.items(): blocks[bi].sahne = S

SPEC = dict(
    blocks=blocks, narration=NAR["audio"],
    pages=[(0, "gorsel/p1919.png", "Versay Gazetesi", "PARİS · 28 HAZİRAN 1919"),
           (8, "gorsel/p1923.png", "Berlin Gazetesi", "BERLİN · KASIM 1923"),
           (10, "gorsel/p1933.png", "Berlin Gazetesi", "BERLİN · 1932"),
           (15, "gorsel/p1939.png", "Avrupa Gazetesi", "1 EYLÜL 1939")],
    hook=("YİRMİ YILLIK", "ATEŞKES"),
    intro=dict(page="gorsel/p1919.png", title="Versay Gazetesi", sub="PARİS · 28 HAZİRAN 1919",
               cx=380, cy=630, w=430, h=764, rot=-3, zoom_at=1.9, zoom_dur=1.1,
               kosu=dict(prop="propv/ben", h=500, t0=0.15, t1=1.95, x0=-200, x1=930, y=1000, yazi="gurkanzekipost")),
    fullscreen=True, cut_sfx=f"file:{SFX_LIB['tear_long']}@0.55", cut_sfx_lead=0.02, punch_sfx=f"file:{SFX_LIB['stamp']}@0.6",
    music="muzik/ana.mp3", music_gain=0.30, duck_to=0.26, ambient_gain=0.10,
)
ST = [0.0]
for b in blocks: ST.append(ST[-1] + b.dur)
A = ASSET + "/ambiyans/"
SPEC["ambiyans"] = [(ST[2], ST[5], A + "toplanti_salonu.mp3", 0.35), (ST[6], ST[8], A + "ruzgar_kurak.mp3", 0.3),
                    (ST[8], ST[9], A + "buro_daktilo.mp3", 0.25), (ST[10], ST[12], A + "istasyon_yagmur.mp3", 0.3),
                    (ST[12], ST[13], A + "oda_saat.mp3", 0.4), (ST[15], ST[16], A + "kusatma_kis.mp3", 0.35),
                    (ST[16], ST[17], A + "oda_saat.mp3", 0.3)]
auto_sfx(SPEC)
for bi, S in SAHNELER.items():
    SPEC["blocks"][bi].sfx += [(("t", t0), k) for t0, k in S.sesler(SFX_LIB)]
B0 = SPEC["blocks"][0].sfx
B0 += [(("t", 1.6), f"file:{SFX_LIB['riser']}@0.4"), (("t", 1.85), f"file:{SFX_LIB['whoosh']}@0.6"),
       (("t", 0.15), f"file:{SFX_LIB['walk']}@0.55#1.8"), (("t", 0.2), f"file:{SFX_LIB['swish']}@0.4")]
SPEC["blocks"][8].sfx.append((14, f"file:{SFX_LIB['cash']}@0.45"))
SPEC["blocks"][12].sfx.append((5, f"file:{SFX_LIB['clock']}@0.5#3"))
SPEC["blocks"][15].sfx.append((7, f"file:{SFX_LIB['uzak_patlama']}@0.55"))
SPEC["blocks"][15].sfx.append((10, f"file:{SFX_LIB['page_riffle']}@0.5"))
if __name__ == "__main__":
    run(SPEC, sys.argv)
