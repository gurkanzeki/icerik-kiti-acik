---
name: mixskill
description: Yumurta kafalı karakterler + Vox tarzı kodla çizilmiş katman (karaoke altyazı, infografik etiketler, rozetler, damgalar, haritalar) ile ekstra renkli, sürekli hareketli, seslendirmeli 9:16 açıklama/tarih Shorts'u üretir. Kullanıcı "/mixskill", "mix skill", "Egghead History videosu", "yumurta kafalı video", "yumurta skili" dediğinde ya da bir tarih/bilgi konusunu bu tarzda istediğinde kullan.
---

# /mixskill — Yumurta Kafalı × Vox Kod Katmanı

Kullanıcı bu hattı ilk Kleopatra Short'unda gördü ve bayıldı (8 Aralık 2026). Övdüğü şeyler: **renkler, canlılık,
çizimler, yazılar, sürekli hareket ve akıcılık**. Bunları korumak bu skill'in tek amacı. Her şey kodla (pycairo) çizilir;
AI video üretimi, Blender ya da kurgu programı gerekmez.

## Ne üretir
- 1080x1920, 30 fps, 2–3 dk (kullanıcı tercihi: metin 2 dk üstü, 3 dk altı) bitmiş MP4.
- Yumurta kafalı karakterler (`engine.egg`): şapka/kostüm `hat=` ile: `cleo` (siyah kâkül + altın taç + kobra),
  `nemes` (firavun), `baby`, `laurel` (Sezar), `octa`, `helmet` (Romalı asker/komutan), `crown`, `hood` (danışman).
  İfadeler `expr=`: smile, grin, happy, smug, shock, angry, sad, worried. Ek: `lashes`, `sweat`, `crack` (yumurta
  çatlar), `xeyes`, `tint`, `look`, `alpha`, `rot`. Yeni dönem/konu için `egg()` içine yeni `hat` dalı ekle.
- Vox katmanı: `label` (hap etiket), `stamp` (eğik damga), `badge` (yıldız rozet: tarih/sayı), `bubble`
  (konuşma balonu), `arrow` (animasyonlu ok/rota), `map_land` (stilize harita), sayaç (`n = int(hedef*eo(lin(...)))`),
  zaman çizelgesi, `confetti`, `sparkle`, `heart`, `waves`, `pyramid`, `palm`, `moon`, gemi/kayık/taht/halı örnekleri.
- Arka planlar: `grad_bg` + dönen `rays` + süzülen `dots`/`stars` → ekran hiçbir an durağan kalmaz.
- Sahne girişinde çapraz renkli silme geçişi, her öğede `pop()` (easeOutBack) girişi.
- Karaoke altyazı (`core.captions`): 3 kelimelik parçalar, aktif kelime pembe hap içinde sarı ve büyüyerek.
- Üstte kanal etiketi (yumurta ikonu + kanal adı), altta altın ilerleme çubuğu.
- Sentez ses tasarımı (`sfx.py`): her sahne başında whoosh, her pop'a pop sesi, olaylara özel crack/thud/sting/
  tada/chime/boing/cricket/rumble/splash/roll/drum + konuya uygun müzik yatağı (varsayılan: Phrygian dominant,
  Mısır/Orta Doğu tınısı; ölçek/bpm konuya göre değiştir). Karanlık bölümlerde müzik `quiet_sections` ile kısılır.

## Akış (sırayla)
1. **Konu ve dil.** Konuyu kullanıcı verir. Kanal dilini sor ya da hafızadan al (Egghead History = İngilizce, global).
2. **Araştır** (WebSearch, 1–3 arama): tarihler, rakamlar, efsane mi gerçek mi. Tartışmalı noktayı metinde
   "sources argue / historians aren't sure" diye dürüstçe söyle.
3. **Metin yaz**: 330–400 kelime (≈2:20–2:45). Kalıp: şaşırtıcı karşılaştırma kancası → "Hey eggheads" →
   kronolojik hikâye (her paragraf bir sahne grubu) → "real twist" → izleyiciye ikili soru + "crack your answer in
   the comments". Kısa cümle, esprili, yumurta kelime oyunları (crack, shell, egghead).
4. **Seslendirme (ElevenLabs)**: `creative_list_voices search="Zeki"` → kullanıcının klonu **"Zeki " (cloned)**.
   `creative_generate_speech` model `eleven_v4`, metnin başına `[playful, curious storyteller]`, dramatik kısma
   `[serious]`, düşünceli kısma `[thoughtful]`. İki take gelir; bitince `creative_get_generations` ile
   `preview_url`'den curl ile indir, süresi 3 dk altında olanı seç (ilki varsayılan).
5. **Kelime zamanları**: `python transcribe.py ses.mp3 words.json en "Ozel, Isimler"` → yanlış duyulan özel
   isimleri ve rakamları words.json'da elle düzelt (ör. "Caesareum"→"Caesarion", "3 ,000"→"3,000").
6. **İmza sticker'ları** (kullanıcının kalıcı tercihi: giriş ve çıkışta kendi karikatürü, temaya uygun kolajla):
   Drive › Claude › "Karikatur (imza stickerlari)" (klasör id `1iAtYdj_ajdRihzyRpes-leKEnQ47dsTp`).
   `mcp__Google_Drive__download_file_content` ile indir; sonuç dosyası `/tmp/claude-tool-results/...png` yoluna
   düşer, oradan proje klasörüne kopyala. Girişte `yana-isaret`, çıkışta `isaret-sana` iyi çalıştı. Diğerleri:
   begendim, dikkat, guc, havali, kahve, kendinden-emin, kollar-bagli-ceket, laptop, mikrofon, saskin, sessiz.
   Çerçeve: `cartouche_host` (Mısır: kanatlı güneş + piramitler) ya da `host_frame(..., deco=...)` ile konuya özel.
7. **Proje dosyası**: `scripts/ornek_cleopatra.py`'yi kopyala → `SCENES = [(bas, son, fonksiyon), ...]`.
   Sahne sınırlarını words.json'daki cümle başlangıçlarına koy; her öğenin `pop(t, kelime_zamani)` değeri o kelimenin
   başlangıcı olsun → görsel, sese kelime kelime oturur. Bir sahne ≈ 5–10 sn; 15–20 sahne. Son sahne: çıkış
   (sticker + SUBSCRIBE + iki küçük karakter, ≈3 sn, ses bittikten sonra).
8. **Kontrol**: `python crashtest.py proje` (pop 0 → cairo matris hatası yakalar), sonra
   `python still.py proje kontrol.png t1,t2,...` ile en kalabalık anları 4'lü paftada GÖR. Bak: yazı-altyazı
   çakışması (altyazı y≈1640, sahne yazılarını 1450'nin üstünde tut), kadraj dışına taşan karakter, üst üste
   binen etiketler, boş kalan alt yarı (öğeleri aşağı kaydır). Düzelt, tekrar bak.
9. **Render**: 2 süreçte paralel: `python render.py proje 0 2 4 ...` ve `python render.py proje 1 3 5 ...`
   (arka planda; ≈145 sn video ≈ 5–6 dk). Sonra concat (`-c copy`).
10. **Ses**: `sfx.build_bed(total, events, scene_starts, quiet_sections, outro_start)` → bed.wav. Mix:
    `[voice]loudnorm=I=-15:TP=-1.5,apad[v];[bed]volume=0.55[b];[v][b]amix=normalize=0,alimiter` → yatak ≈ -27 LUFS,
    toplam ≈ -16 LUFS. Video `-c:v copy`.
11. **Kapak**: `ornek_kapak.py` kalıbı: büyük başlık + kısa merak cümlesi + ana karakter + küçük sticker çerçevesi;
    **bütün yazılar 1080x1920'nin ortasındaki kare alanda (y≈420–1500)**, kare/4:5 kırpılınca kesilmesin.
12. **Teslim** (kullanıcının kalıcı tercihleri, unutma): video (orijinal crf 18), kapak, **ayrı dosyada yalnız
    okunacak seslendirme metni**, paket (başlık, açıklama + kaynaklar, en popüler 5 hashtag). Hepsi SendUserFile.
    Drive › Claude (`1vvZEprOfDxdrZCQtcEBZbIv73j-tJKAk`) altında proje klasörü aç, `create_file` +
    `base64Content: sha256:<hash>:<mutlak yol>` + `disableConversionToGoogleType: true`. Drive bağlayıcısı ~10 MB
    üstünü yüklemez → MP4'ü kullanıcının elle atması gerektiğini söyle.
13. Cevabın sonunda "Günün kelimesi" ver (kullanıcı kelime haznesini geliştirmek istiyor).

## Renk paleti (canlılık burada)
Arka plan geçişleri sahneden sahneye değişir, iki sahne aynı renkte olmaz: mor-gece (#120B3D→#5B2A86),
turuncu-sarı (#FF8A3D→#FFD93D), turkuaz-mor (#11998E→#7B2FF7), pembe-mor (#FF6CAB→#7366FF), mavi-deniz
(#1FA2D6→#0B5FA5), kızıl-öfke (#8E0E00→#1F1C18), gün batımı (#3A1C71→#FF7E5F). Vurgu: sarı #FFD93D, pembe #FF4D7D,
yeşil #3DDC97, mavi #4DA8FF, mor #B07CFF, turuncu #FF8A3D, altın #F2C14E. Kontur her zaman koyu mürdüm INK.
Hüzünlü an (ölüm vb.) bilinçli olarak koyu ve sade: yıldızlar + mum ışığı, sonra yeniden renge dön.

## Hareket kuralları (akıcılık burada)
- Her karede en az üç şey hareket etsin: dönen ışınlar, süzülen noktalar, karakterlerin `bob` salınımı, göz kırpma.
- Hiçbir öğe aniden belirmesin: `pop()`; çıkışta `sc=pop(...)*(1-lin(t, a, b))`.
- Kamera yerine öğe hareketi: `eo/eio` ile kayan karakterler, `wob` ile sallanan damgalar, sayaçlar, çizilen oklar.
- Vurgulu olayda ekran efekti: kırmızı flaş (bıçaklanma), konfeti (sürpriz), sarsıntı (`rot=wob(t,9,0.06)`).

## Dosyalar
- `scripts/engine.py` — çizim ilkel öğeleri, `egg()` karakteri, props, metin/etiket/damga/rozet/balon, easing.
- `scripts/core.py` — PNG yükleme, sticker çerçeveleri, karaoke altyazı, kanal etiketi, `make_frame()` (sahne + silme geçişi).
- `scripts/sfx.py` — sentez SFX kütüphanesi ve `build_bed()` (müzik + efekt yatağı).
- `scripts/transcribe.py`, `render.py`, `still.py`, `crashtest.py` — hat araçları.
- `scripts/ornek_cleopatra.py` — 19 sahnelik tam örnek proje (en iyi referans: sahne kalıpları buradan kopyalanır).
- `scripts/ornek_kapak.py` — kapak örneği.
- `references/ornek_metin_cleopatra.txt` — beğenilen metnin tonu.

## Bağımlılıklar
`pip install pycairo faster-whisper --break-system-packages`; ffmpeg; fontlar: "Archivo Black" (başlık),
"Poppins" bold (küçük yazı), Yunanca vb. için "DejaVu Sans".
