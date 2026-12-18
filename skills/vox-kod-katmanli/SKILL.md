---
name: "vox-kod-katmanli"
description: "Türkçe seslendirmeli, Vox tarzı eğitici açıklama videosu üretir: Higgsfield ile yazısız kolaj/diorama arka plan klipleri + Claude'un kodla çizdiği, seslendirmeye kelime kelime senkron grafik katmanı (gerçek rakamlar, bar grafikler, Türkçe başlıklar, marker çizgileri, karaoke altyazı) → 1080p bitmiş MP4. Seslendirmeyi KULLANICI KENDİSİ yapar (kayıt dosyası gönderir); \"Vox tarzı video\", \"eğitici açıklama videosu\", \"motion graphics\", \"veri videosu\", \"kolaj belgesel\", \"şunun hakkında video yap\", \"seslendirmemi videoya çevir\", \"vox hattını çalıştır\" isteklerinde kullan. KONUYU KULLANICI VERİR; konu yoksa kendin seçme, sor. Shorts/Reels/TikTok (9:16) varsayılan, YouTube 16:9."
---

# Vox Tarzı + Kod Katmanlı Açıklama Videosu (Türkçe, kullanıcının kendi sesiyle)

## ⭐ Kullanıcının kalıcı tercihleri (2026-11-20)
1. **Varsayılan stil = Stil B + C**: tam ekran AI klip + çok katmanlı eskimiş kâğıt kolaj (bantlı etiketler,
   yırtılma geçişleri, gazete sayfasından çerçeveye zoom'lu açılış) + **3D kâğıt objeler/insanlar olay örgüsüne
   göre hareketli, sanal kamerayla** (paralaks, yavaş zoom, rack focus). Mixed Media kolaj artık yalnız istenirse.
2. **Maskot**: kullanıcının kâğıt figürü (gazete kâğıdı desenli ceket) açılışta "gurkanzekipost" bayrağıyla koşar;
   uygun sahnelerde poz kütüphanesinden (`assets/maskot/`) kullan. Açılış kamerası koşanı takip edip hafif zoom yapar.
3. **Ses efektleri bol**: her harekete `auto_sfx`; ElevenLabs'te sahneye özel efekt üretmekten çekinme.
4. **HER PROJE BİTİMİNDE YAYIN PAKETİ (unutma!)**: videoyla birlikte
   - Kapak görseli: 1080x1920 (Shorts/Reels) + 1280x720 (YouTube) — `scripts/kapak.py`
   - Başlık (3–5 seçenek, ilki önerilen), açıklama (ilk 2 satır kanca + kaynaklar + hashtag), etiketler,
     sabit yorum. Hepsini `videolar/<proje>-paket.md` dosyasına da yaz ve SendUserFile ile gönder.
5. **Masraftan kaçma, en yüksek kalite** (2026-11-21): her sahne gerçek AI animasyonu olsun.
6. **HAREKETLENDİRME ARTIK META'DA** (2026-11-21, kullanıcının kararı): kullanıcının Meta AI hesabında sınırsız
   video üretimi var. Varsayılan akış: görselleri Google'dan üret (gemini-3-pro-image, 4K) → her sahne için
   `sahneNN_ad.jpg` (1440x2580) + İngilizce hareket promptu hazırla → **Meta AI'da image-to-video, 9:16, 10 sn**.
   Claude in Chrome bağlıysa (mcp__claude-in-chrome__*) Meta AI'da üretimi Claude yapar (önce chrome-browser skill'ini
   oku); bağlı değilse kullanıcıya `kalanN/` paketi (görseller + PROMPTLAR.md) gönder, o üretip geri yollar.
   Gelen klipler (720x1280, 10 sn, sesli) → `uydur.py klip.mp4 blok_no clips/cN.mp4`. Meta klipleri çok iyi çıktı
   (Aynalı Salon, Münih, takvim, final). Google Omni/Higgsfield yalnızca yedek (ikisinin de bakiyesi bitebilir).
   Klip kendi kamera hareketini yapıyorsa o bloğa ayrıca `Sahne` kamera zoom'u ekleme (çift zoom olur).
   **CHROME / META AKIŞI:** Görsel ve hareketin ikisi de Meta'da (ya da görsel Gemini'de, hareket Meta'da) üretilebilir.
   Bulut oturumunda Chrome araçları YOK → her sahne için seslendirme cümlesi + GÖRSEL + saniye saniye VİDEO promptu
   içeren tek dosya yaz (örnek: `scripts/google/ornek_CHROME_GOREV.md`, Osmanlı'da `META_TAM_15_SAHNE.md`), kullanıcıya
   gönder. Ayrı **`meta-vox-uretim`** skill'i stil rehberi + kalite kontrolü taşır. Gelen klipleri kontaktla tanı,
   `gelen/sahneNN.mp4` yap, `esle.py` ile bloklara dağıt (bir sahne birden çok bloğa yayılabilir).
   Prompt kuralları: yazı yok, ünlü yüz yok (liderler arkadan/gölgede; Atatürk benzerliği = RED), tek sahne,
   üst üçte bir boş, dönem doğruluğu (bayrak, fes/sarık, gemi tipi).
6b. **KAYNAK YAZILARI GÖRÜNÜR OLSUN** (2026-12-15, tüm Vox stilleri): kaynak satırını ASLA en alta koyma (Shorts/Reels arayüzü altı kapatıyor, görünmüyor). Kaynak, ilgili bilgi söylenirken üstteki güvenli alanda (1080x1920'de merkez y≈255, yaklaşık y 170–340) iğneli sarı not kartı olarak kayarak girer: kalın başlık satırı "KAYNAK: …" (Anton ~48 px) + ayrıntı satırı (Special Elite ~38 px, 810 px'e sığdır), siyah kontur ve gölge; giriş sesi sticky + tape. Sahne başlıklarını bu kartın altına (y ≥ 470) yerleştir. Kaynakları ayrıca açıklamaya da yaz.
7. **TESLİMDE HER ZAMAN HAM (ORİJİNAL) DOSYAYI DA GÖNDER** (2026-11-21): kullanıcı sosyal medyaya orijinal
   boyutta yüklüyor. Render çıktısını (1080x1920, crf 18, sıkıştırılmamış) SendUserFile ile mutlaka gönder;
   sıkıştırılmış önizleme ancak ek olarak gönderilebilir, onun yerine geçmez.
8. **HER BİTİŞTE GOOGLE DRIVE + BİLGİSAYAR** (2026-11-21): Drive'da `Vox Videolar` klasörü
   (id `19fMNppiqUXQaEvl3lKKYV3wPFM543rJe`) altında `<Proje adı> (YYYY-AA-GG)` alt klasörü aç; iki kapak ve yayın
   paketi .md yükle: `mcp__Google_Drive__create_file`, `base64Content` = `sha256:<sha256sum>:<mutlak yol>`
   (dosya referansı; base64 yazma), `disableConversionToGoogleType: true`. **Drive bağlayıcısının yükleme sınırı
   10 MB**: MP4 oradan yüklenmez → videoyu SendUserFile ile gönder, kullanıcıya Drive klasörüne sürüklemesini söyle.
   Bilgisayar: `list_computer_folders` → kullanıcının PC'si `DESKTOP-C43VPD8` (Windows), Desktop listede ama
   "not_available" (Claude masaüstü uygulaması güncellenmeli). Kullanılabilir olursa `request_computer_folder` ile
   bağlan, `Desktop/Vox Videolar/<proje>/` içine kopyala; olmazsa SendUserFile (indirilebilir) yeterli.

## ⭐ ÜRETİM PAKETİ = 3 AYRI SAYFA (2026-11-21, kullanıcının kalıcı talimatı — HER VİDEODA)
Kayıt/senaryo netleşince kullanıcıya Meta için **üç ayrı dosya** gönder; sırası: **1 → 2 → 3**. Her öğenin başında
açıkça **[SABİT · ben oynatırım]** ya da **[HAREKETLİ · Meta'da animate]** yaz. Promptlar İngilizce, Meta'nın anladığı
düz dille; Türkçe yalnızca başlık ve açıklama. Kullanıcı Meta'da objeler için ayrı bir "yetenek" kurdu
(`scripts/google/ornek_META_3D_OBJE_INSAN.md` sayfasından) — o dille uyumlu yaz.
1. **`01_OBJELER.md`**: 3D kâğıt insan ve objeler, **düz saf yeşil (#00FF00) fon**, zemin/gölge yok, tek figür
   ortada, ayaklar dahil, dikey 9:16. Her öğe: dosya adı (`insan_*.png` / `obje_*.png`), tür etiketi, hangi sahnede ve
   hangi cümlede kullanılacağı, ben ne yapacağım (düşer, kayar, yürür, salınır...). Ortak görsel kuyruğu tek kez yaz.
   Hareketsiz objeler SABİT (ben `prop` + `anim` + `Sahne` ile oynatırım); yürüyen/el sallayan insanlar HAREKETLİ.
2. **`02_ZEMINLER.md`**: Sahne arka planları (tam diorama sahneleri, üst üçte bir boş, yazısız, 9:16), `zemin_NN.png`.
   Her sahne için: seslendirme cümlesi, ön planına hangi objelerin konacağı (o yüzden zeminde o objeleri ÇİZDİRME,
   yer bırak), SABİT mi HAREKETLİ mi.
3. **`03_VIDEOLAR.md`**: Hareketlendirilecek her şeyin Meta animate promptu: HAREKETLİ zeminler (saniye saniye,
   tek kamera hareketi) ve HAREKETLİ insan/objeler (kilitli kamera, yeşil fon değişmez, figür yerinde döngü).
   Dosya adı `sahneNN.mp4` / `insan_*.mp4`.
Gelen dosyalar: yeşil olanları `chroma_cut` / `chroma_video` ile kes → `props/`, `propv/`; zemin klipleri `esle.py`;
objeleri `Sahne` (z, paralaks, odak, yol, yürüme) ve `anim` (fall/flip/slide/rise) ile yerleştir, `auto_sfx` ses ekler.

## ⭐ GOOGLE HATTI (2026-11-21) — GÖRSELLER + MÜZİK BURADAN (hareketlendirme META, bkz. madde 6)
Kullanıcının Gemini API anahtarı ortamda kayıtlı (`generativelanguage.googleapis.com`, başlık `x-goog-api-key`,
sahte değer ver, proxy ekler). Faturalandırma AÇIK (Tier 1). Higgsfield/ElevenLabs bakiyesi bitebilir; Google ana hat.
Hazır scriptler: `scripts/google/` (proje klasörüne kopyala, orada çalıştır).
1. **Görsel** (sahne 9:16 4K, sayfa 4K, obje 1:1 2K): `uret.py` + `istemler.json` → `gorsel/*.png`.
   Model `gemini-3-pro-image` (= nano_banana_pro), `generateContent`, `imageConfig: {aspectRatio, imageSize:"4K"}`,
   6 paralel iş + 429'da bekleyip tekrar. Objeler yeşil perdede → `chroma_cut`. Kontakt sayfasına BAK (tarihî hata
   olabilir: Ren sahnesinde Notre-Dame çizdi → "Cologne Cathedral" diye düzeltildi).
2. **Video — SADECE YEDEK, varsayılan hareketlendirme META** — `gemini-omni-1.1-flash` (Veo bu anahtarda YOK, 404; arama yapma). SADECE **Interactions API**:
   `POST /v1beta/interactions` gövde: `{"model":"gemini-omni-1.1-flash","input":[{"type":"image","data":b64,
   "mime_type":"image/jpeg"},{"type":"text","text":prompt}],"response_modalities":["video"],
   "generation_config":{"video_config":{"task":"image_to_video"}}}`. `aspect_ratio`/`duration` parametresi YOK
   (hata verir): görsel 9:16 ise çıktı 720x1280 dikey; süre ~8 sn (prompta "about 10 seconds" yaz).
   Yanıt senkron; video `steps[].content[]` içinde `type=="video"`, base64 `data`. `generateContent` ile çağırma
   ("only supports Interactions API" hatası). Görseli 1440x2580 JPEG'e küçültüp gönder. `omni_hepsi.py` (5 paralel).
3. **Klip uydurma**: `uydur.py klip.mp4 blok_no clips/cN.mp4` → blok süresine setpts ile esnetir (+atempo), 1080x1920.
   Motor kliplerde SES KANALI bekler; sessiz klibe `anullsrc` ekle (yoksa render "c1.mp4 exit 234" ile düşer).
   Yedek: `kenburns.py` (4K görselden titremesiz kamera hareketi).
4. **Müzik**: `lyria-3-pro-preview`, `generateContent`, `responseModalities:["AUDIO"]` → mp3. Duygu akışını ve
   toplam süreyi ("2 minutes 35 seconds") prompta zaman damgalarıyla yaz (`muzik.py`).
5. **Yedek**: kullanıcı isterse `harici_paket.zip` (sahne JPEG 1440x2580 + PROMPTLAR.md) gönder; o harici
   hareketlendirip `sahneNN.mp4` olarak geri yollar → `uydur.py` ile yerine koy.
6. **Ses kontrolü**: ElevenLabs "Zeki" sesi yılı yanlış okuyabilir ("2010" → "1918"). Hazırlıktan sonra rakamlı
   cümleleri whisper ile dinlet; hatalıysa kullanıcıdan o cümleyi iste (yılı yazıyla yazdır), ffmpeg concat ile
   yerine koy, hazırlığı yeniden çalıştır, `duzelt.py` ile özel isimleri düzelt (Versay, Ebert, Ruhr, Ren, Münih).
7. Gemini anahtarı ücretsiz katmandaysa görsel kotası 0 (429 "free_tier... limit 0") → kullanıcıya AI Studio'da
   "Set up billing" adımını anlat; premium abonelik (Google AI Pro/Ultra) API'ye yansımaz.
Örnek tam spec: `scripts/ornek_versay_google.py` (17 blok, 5 sahne, maskot pozları, ambiyans, bar grafik).

## İş bölümü

| Katman | Kim | Ne |
|---|---|---|
| **Ses** | **Kullanıcı** (kendi kaydı) | Senaryoyu okur, dosyayı sohbete ekler. *Yapay zekâ TTS beğenilmedi, varsayılan değil.* |
| Arka plan | **Meta AI** (kullanıcı üretir) · yedek: Google Omni / Higgsfield | Kolaj dokusu, kesik fotoğraflar, kamera hareketi, ortam sesi. **Klipte yazı yok** |
| Grafik | Claude, `scripts/vox_engine.py` | Rakamlar, sayaçlar, barlar, başlık kartları, marker, karaoke altyazı, darbe zoom'u, geçişler |
| Müzik | **ElevenLabs MCP** `eleven_music_v2_5` (zaman çizelgeli film skoru) | Enstrümantal altlık; konuşma gelince otomatik kısılır (ducking) |

Stil rehberleri: `references/vox-prompts.md` (Mixed Media kolaj, varsayılan) ve
`references/diorama-doc.md` (sepya diorama). Diorama dosyasındaki job id'ler
başka bir hesaba ait, kullanıcının hesabında yeniden üret.

## Çalışma modu

- Konu ve (varsa) senaryo kullanıcınındır. Diğer ayrıntıları kullanıcı bana bıraktı. Varsayılanlarla ilerle. Eksik paket, araç
  ya da ağ izni gerekiyorsa **sormadan kur ya da çöz** (kullanıcının açık talimatı).
- İlk ücretli üretimden önce tek bir plan mesajı yaz (blok sayısı, kredi), sonra
  beklemeden devam et.
- Teslim edilen şey her zaman **bitmiş MP4**.

## Akış

### A) Kullanıcının kaydı henüz yoksa: senaryo yaz ve kaydı iste
0. **Konu her zaman kullanıcıdan gelir.** Konu verilmediyse kendin seçme, konuyu
   sor. Kullanıcı kendi senaryosunu getirirse onu kullan; yalnızca rakam ve
   gerçek hatalarını işaretle, üslubuna dokunma.
1. Konuyu araştır. Her rakamı iki kaynakla doğrula, kaynak listesi tut.
2. Senaryoyu yaz. Bloklar şöyle dizilir: soğuk açılış → önem → kanıtlar →
   dönüş → kicker. Cümleler kısa olsun. **Bir cümle yüksek sesle ≤10 saniye**
   sürmeli (Türkçede yaklaşık 15–18 kelime). Tek bir taşıyıcı nesne seç.
3. Kullanıcıya senaryoyu numaralı cümlelerle ver ve kayıt ipuçlarını ekle:
   - Telefon ağza 20–30 cm uzaklıkta olsun. Halı ya da perde olan, yankısız bir
     oda seç.
   - Cümleler arasında **1 saniye nefes** bırak. Uzun duraklamalar otomatik
     kırpılır, merak etme.
   - Yanlış okursan cümleyi baştan tekrar oku. Hatalı kısmı ben kesip
     ayıklarım (whisper transkriptinden tekrarı bulup çıkar).
   - Rakamları senaryodaki gibi oku.
4. Kullanıcı dosyayı ekleyince B'ye geç. Kayıt beklerken klip üretimine
   **başlama**. Klip süreleri kayda göre belirlenir.

### B) Kayıt geldi
1. **Hazırla:**
   `HF_HUB_DISABLE_XET=1 python3 -I scripts/seslendirme_hazirla.py KAYIT`
   - Ses temizlenir: uğultu kesme, FFT gürültü azaltma, de-esser, kompresör,
     -16 LUFS.
   - Whisper kelime zamanlarını çıkarır.
   - Duraklamalar kelime zamanlarına göre kırpılır. Oda gürültüsünde ffmpeg
     `silenceremove` yanılıyor, bu yöntem yanılmaz.
   - Dinamik programlamayla cümle sonlarından ≤10,6 saniyelik bloklara bölünür.
   - Çıktılar: `ses_temiz.wav`, `anlatim.json` ve bir plan tablosu (blok süresi,
     istenecek `clip_dur`).
   - Tekrar okunan cümle varsa transkriptten bulup `anlatim.json`'u düzelt ya da
     kaydı kırpıp yeniden çalıştır.
2. **Stil anahtarı:** `resolve_explainer_preset` ile Mixed Media
   `80e4dd7b-cd65-42d4-b191-b58d62558602`. Ücretsizdir.
3. **Klipler:** `generate_video_batch` ile her blok için bir klip:
   - model `gemini_omni_flash_1_1`, `mode: "reference-to-video"`
   - `duration`: bloğun `clip_dur` değeri (3–10)
   - `resolution: "720p"`, `aspect_ratio: "9:16"`
   - `medias: [{value: <stil media_id>, role: "image_references"}]`
   - Prompt şablonu `references/vox-prompts.md` içinde. SCENE satırına ekle:
     *"Keep the upper third of the frame a calm empty flat ... area (negative space)"*.
   - Aynı batch'e müziği de ekle (`generate_audio_batch`):
     `elevenlabs_music_v2_5`, `duration` = toplam süre (tam sayı, yukarı yuvarla),
     `force_instrumental: true`. Prompt: merak uyandıran pizzicato, marimba,
     ~100 BPM, sonda temiz bir final vuruşu.
4. **İndir:** result_url'leri `curl` ile indir, `ffprobe` ile kontrol et.
   Kontakt sayfasına (`fps=0.5,tile=5x1`) **bak**. Grafik etiketlerini klipte
   gerçekten görünen nesnelere göre seç.
5. **Spec yaz:** `scripts/ornek_kendi_sesin.py` dosyasını kopyala.
   - Bloklar `narration_block(NAR, i, clip, draw, words=..., punches=..., sfx=...)`
     ile kurulur.
   - `T(i)` = bloğun i. kelimesinin başlangıç zamanı. Her grafik olayı söylendiği
     kelimeye bağlanır.
   - Whisper yanlış duyduysa ("elle" → "50") `words=` ile düzelt. Kelime sayısı
     aynı kalmalı.
   - `groups="auto"` altyazıyı otomatik böler: noktalama ve duraklamalarda keser,
     bağlaçları sonraki parçaya taşır.
   - `punches=[i]`: o kelimede zoom ve sarsıntı + thump sesi.
     `sfx=[(i, "pop"|"tick"|"whoosh"|"thump")]`.
6. **Önizleme:** `python3 -I spec.py still 1 12 25` komutuyla birkaç kare üret
   ve bak.
7. **Render:** `python3 -I spec.py render video.mp4`. 30 saniyelik video
   yaklaşık 1 dakikada çıkar. Çıktı 1080x1920, 30 fps, -14 LUFS.
8. **Kontrol:** 6–7 kare çıkar ve bak. Ses seviyesini `ebur128` ile ölç
   (≈ -14 LUFS).
9. **Teslim:** `/home/user/videolar/` altına kopyala, `SendUserFile` ile gönder.
   Mesaja senaryoyu, kaynakları, harcanan krediyi ve YouTube/Shorts paketini
   (başlık, açıklama, etiketler) ekle.

### Yapay zekâ sesiyle (sadece kullanıcı isterse)
`scripts/ornek_kutu.py` örneğine bak: `Block(clip, voice_wav, words, groups, draw,
stamps)`. Ses `seed_audio`, voice **Alistair**
`d9d5c263-f84e-4752-97b5-3750fcc6fd2f`. `speech_rate`'e dokunma: -8 değeri
9 saniyelik cümleyi 15,6 saniyeye çıkardı.

## Stil B: Çok katmanlı eskimiş kâğıt kolaj (`scripts/kolaj.py`) — kullanıcının favorisi
Referans: kâğıt üstüne kâğıt, gravür gazete sayfaları, bantlı etiketler, yırtık kartlar.
- **Taban katman**: tam ekran eskimiş gazete sayfası (`nano_banana_pro` 9:16, "top 20% blank masthead,
  engraved illustration, illegible print"). Gazete adı kodla basılır (UnifrakturMaguntia, yalnız ı/ş yok;
  "Kongo Gazetesi" gibi bu harfleri içermeyen başlık seç). Bölümler arası sayfa **yırtılarak** değişir
  (`spec["pages"]=[(blok_idx, png, başlık, alt satır)]`).
- **Kartlar**: her blok klibi yırtık kenarlı kâğıt kartın içinde oynar (`block.card = dict(kind=slide_l|slide_r|
  slide_b|drop|reveal, cx, cy, w, h, rot, seed)`); önceki kart düşerek çekilir.
- **3D kâğıt objeler/insanlar**: `nano_banana_pro` 1:1, stil anahtarı referanslı, "isolated on flat pure
  chroma-key green (#00FF00), no floor" → `chroma_cut(src, dst, keep_top=…)` ile kes (zemin kalırsa keep_top).
  `prop(png, yükseklik)` + `anim(fr, im, x, y, lt, t0, kind, rot, out=…)`. Görsel başına 2 kredi.
- **Etiketler**: `tag(metin, boyut, renk, kağıt)` = yırtık kâğıt + bant (Anton). Kaynak satırı Special Elite.
- Altyazı: Anton, beyaz + siyah kontur, aktif kelime **LIME**. Gren + vinyet + kâğıt SFX (`cut_sfx="paper"`,
  sfx "paper"/"tape").
- **Tam ekran modu** (`fullscreen=True`, kullanıcının tercihi): klip tam ekran, taban sayfa yok; blok
  geçişinde önceki sahne yırtık kâğıt gibi kopup düşer (`cut_sfx="file:…/tear.mp3@0.55", cut_sfx_lead=0.02`).
- **Açılış zoom'u** (kullanıcı onayladı): ilk blokta gazete sayfası + 9:16 çerçeve görünür, `zoom_at`
  saniyesinde kamera çerçeveye dalar ve tam ekrana dikişsiz geçer:
  `intro=dict(page=png, title=, sub=, cx=380, cy=630, w=430, h=764, rot=-3, zoom_at=1.9, zoom_dur=1.1)`;
  zoom anına `whoosh` SFX ekle.
- **3D objeler `Prop`**: renk sepyaya eşlenir, zemin (temas) gölgesi, sürekli salınım/nefes. Girişler:
  `fall` (yerçekimiyle düşer, ezilir, seker), `flip` (perspektifli Y-dönüşü), `rise`, `slide_*`, `pop`, `drop`.
  **Hareketli obje**: `gemini_omni_flash_1_1` `image-to-video`, start_image = end_image = obje görseli (döngü),
  "locked-off camera, flat green background unchanged", 4 sn = 12 kr → `chroma_video(mp4, klasör)` → `prop(klasör, h)`.
  Not: 1:1 kare görsellerden image-to-video "Something went wrong" ile düştü (2 deneme); 9:16/16:9 görsel kullan.
- **Otomatik ses efektleri**: `auto_sfx(SPEC)` her `anim` girişine kendi efektini koyar (kayma, düşme+tak,
  bant, kart çevirme, sayaç, kalem, fişek şıngırtısı). Kâğıt insanlar için `prop(..., walk=True)`: ekranda
  kaldıkları sürece kâğıt üstünde ayak sesi (`assets/sfx/walk.mp3`, ElevenLabs; kullanıcının isteği).
  SFX dizgesi `"file:yol@kazanç#süre"` (süreye kesip yumuşatır).
  **Sadece sesi değiştirmek için video baştan render edilmez**: `mix_audio(SPEC, wav)` + ffmpeg `-c:v copy` ile mux. Kütüphane `assets/sfx/*.mp3` (Higgsfield
  `mirelo_text_to_audio`, 0,5 kr/adet). `punch_sfx="file:…/stamp.mp3@0.6"`.
- **Vox SFX kütüphanesi** (`assets/sfx/`, 31 ses; ElevenLabs `eleven_text_to_sound_v3` ≈19 kr/adet + Higgsfield):
  kâğıt/kalem: pen_write, marker_circle, marker_line, page_turn, crumple, map_unfold, scissors, sticky, tape,
  tear, slide, drop, flip, walk · mekanik: typewriter, type, stamp, shutter, projector, clock, cash, count,
  clink, knock · motion: swish, pop, whoosh, impact, riser. `SFX_LIB` klasörü otomatik tarar.
  `auto_sfx` eşlemesi: ELITE yazı→typewriter, sayılı pop→count+pop, etiket drop→sticky+tape, obje fall→
  swish+drop+knock, slide→swish+slide, flip→flip+swish, marker→marker_line, afrika/harita→map_unfold,
  rapor/defter→page_turn, fişek→clink, walk=True→ayak sesi. Yeni ihtiyaç olursa ElevenLabs'te üret, buraya ekle.
- Örnek spec: `scripts/ornek_kolaj_emperyalizm.py`. Fontlar `/usr/share/fonts/truetype/extra/` (Google Fonts
  GitHub raw'dan indirildi: Anton, UnifrakturMaguntia, SpecialElite, Oswald, Playfair).

## Kanal maskotu: kullanıcının kendi kâğıt figürü (`assets/maskot/`)
- **Güncel görünüm: gazete kâğıdı desenli biker ceket** (kullanıcının isteği). 10 poz + koşu döngüsü:
  `maskot.json` (pozlar, Higgsfield job id'leri, kullanım yerleri, yeni poz üretme tarifi). Pozlar: kosu_bayrak,
  gosterme, el_sallama, buyutec, dusunme, saskin (kapak!), gazete_okuma, megafon, zafer_bayrak, yuruyus.
  Koşu videosu: `kosu_gazete_yesil.mp4` → `chroma_video(..., "propv/ben", fps=20)`.
- `kosucu()` sapı kodla 150 px uzatır, bayrağı yeni uca bağlar (bayrak başın üstünde kalır). Açılış kamerası
  `intro["cam_zoom"]` (vars. 0.08) + koşanı takip (`cam_takip`) ile yavaş zoom yapar, sonra çerçeveye dalar.
- `ben.png`: kullanıcının kâğıt figürü (koşarken, elinde uzun bayrak sapı; yeşil perdeden kesilmiş).
  `ben_kosu_yesil.mp4`: koşu döngüsü (yeşil perde) → `chroma_video(mp4, "propv/ben", fps=20)`.
  Higgsfield job id'leri: figür `3e3d511f-d0e7-43e9-aca0-aae08605612c` (image_references / start_image olarak kullan).
- Bayrak yazısı **"gurkanzekipost"** (kullanıcının Instagram hesabı) — kodla çizilir (`bayrak()`), AI'ya yazdırma.
- Açılışta kullanım: `intro=dict(..., kosu=dict(prop="propv/ben", h=500, t0=0.15, t1=1.95, x0=-200, x1=930,
  y=1000, yazi="gurkanzekipost"))` + `walk` (1.8 sn) ve `swish` SFX. `kosucu()` başka sahnelerde de kullanılabilir.
- Sadece açılışı değiştirmek için: `spec.py range 3.5667 intro.mp4` → eski videonun 107. karesinden sonrasıyla
  ffmpeg concat → `remix.py` ile ses. Tüm videoyu yeniden render etme.

## Sinema dili (`scripts/sinema.py`) — kullanıcının yönetmen notları (2026-11-20)
Her videoda uygula: hareketli 3D objeler ve maskot birçok sahnede yavaş hareket eder, konuya göre duygu verir.
- **Işık**: `S.isik = Isik(x, y, guc=[(t, 0..1)], titreme=[(t, 0..1)], ortam=0.4)` — masa lambası yanar/söner/titrer,
  her obje lambaya göre gölge düşürür (gölgeler ışıkla oynar), ampul halesi. Oda: `assets/sahne/oda.webp`, lamba: `sahne/lamba.webp`.
- **Duygu kamerası**: `S.kamera(duygu_kamera(tur, t0, t1, hedef=yuz(katman), bas=...) + ...)`; tur: huzun (yüze yavaş
  zoom + sığ odak), merak (yandan kayış + odak), gerilim (vertigo + titreme), sok (ani zoom), umut (geri çekilme), tarih (ağır pan).
  `S.titreme=[(t, şiddet)]`, `S.renk([(t, dict(doygunluk, parlaklik, sicaklik))])` — hüzünde renk solar.
- **Maskot duygu pozları**: dusunme / uzgun / saskin / gosterme / buyutec ... iki katman `cikis`/`giris` ile çapraz geçiş.
  Objeler durağanken bile nefes + salınım (`salinim=`), yürüyenler adım zıplar.
- **Naif geçişler**: `gecis_cek(eski, yeni, p, figur=maskot/cekme.webp)` (figür yeni sayfayı çekip getirir — obje sahneyi
  yönetir), `gecis_sayfa` (3D sayfa çevirme), `gecis_iris` (yırtık daire). SFX: slide + walk + map_unfold.
- **Duyguya göre müzik**: `spec["muzik_kesit"] = [(t, assets/muzik/{merak,huzun,gerilim,umut,tarih}.mp3, kazanç)]`
  (2 sn çapraz geçiş, ducking'li). Ambiyans: `spec["ambiyans"] = [(t0, t1, assets/ambiyans/{oda_saat,yagmur,orman_gece,
  liman,toplanti_salonu,ruzgar_kurak}.mp3, kazanç)]` döngü + yumuşak geçiş. Konuya göre yeni ambiyans/müzik üret, ekle.
- Örnek: `scripts/ornek_sinema_oda.py` (12 sn: lamba açılışı → merak → hüzün+yağmur → figür sayfayı çeker → gerilim).
- Render hızı: ışıklı sahne ~30 sn/sn (numpy ışık haritası). Uzun videoda sadece duygusal anlarda kullan.

## Stil C: Kâğıt sahne + sanal kamera (`scripts/sahne.py`) — kullanıcı "çok kullanacağız" dedi
3D kâğıt objeleri **olay örgüsüne göre** hareket ettir, hareketli kamerayla sanatsal çek. Her konuda tercih et.
- `Sahne(dur)`; `S.ekle(ad, kaynak, z=, x=, y=, olcek=, yol=[(t,x,y[,z[,rot]])], yuru=True, giris=, cikis=, flip_giris=)`.
  z: 1 = odak düzlemi, >1 uzak, <1 yakın. Kaynak: `prop(...)` (hareketli/sabit kâğıt obje) ya da `Duz(png)` (arka plan,
  klip karesi). Yürüyen insanlar adım zıplar + yalpalar.
- `S.kamera([(t, dict(x, y, zoom, rot, focus, dof)), ...])`: dolly/pan/zoom/dönme, paralaks (1/z), **rack focus**
  (focus=z), el kamerası mikro titreme (`S.titreme`). `S.toz(n)` ön plan toz. `S.ciz(t)` -> kare. `S.sesler(SFX_LIB)`
  ayak sesi/swish/pop-up.
- Sahne kalıpları: kalabalık soldan yürüyüp masaya gelir; kamera kayarken önde bulanık sembol obje (taç, para)
  sonunda odağa girer = "asıl mesele bu" vurgusu; dolly zoom (zoom ↑, kamera geri) gerilim anına.
- Arka plan için AI klip karesi (`ffmpeg -ss … -frames:v 1`) ya da düz sahne görseli kullan (uzak plan z≈2.5).
- **Kolaj videosunun bloğuna sahne bağlama**: `blocks[i].sahne = S` → bloğun AI klibi `CanliKlip()` katmanı olarak
  arka plana (z≈2.2–2.4, olcek≈1.4) girer, objeler önünde derinlikli hareket eder; etiketler/altyazı üstte kalır.
  Sahne sesleri: `blocks[i].sfx += [(("t", t0), k) for t0, k in S.sesler(SFX_LIB)]`.
  Örnekte 3 sahne: Berlin (yürüyen diplomatlar + harita), gemiler (kadrajı geçen gemi + arka plana odak), final
  (diplomatlar silinir, boş koltuklar düşer).
- Örnek: `scripts/ornek_sahne_kamera.py` (7 sn Berlin sahnesi, ~25 sn/sn render).


- 1080x1920 çıktı. Tasarım koordinatları 720x1280, `P()` ile ölçeklenir.
- Kliplerde `tpad` ile son kare dondurma ve ≤%6 yavaşlatma var, böylece blok
  süresi ve klip süresi uyuşmazlığı sorun olmaz.
- Kanca kartı (ilk kare = kapak), seri etiketi, ilerleme çubuğu, kapanış CTA'sı,
  kesmelerde kâğıt geçişi.
- Karaoke altyazı: aktif kelime sarı yanar.
- Numpy mikser: seslendirme + ducking'li müzik + ortam sesi (0.16) + sentez
  SFX. Ardından ffmpeg `loudnorm` ile -14 LUFS.
- Türkçe büyük harf için `tr_upper()` kullan. Python'un `upper()` fonksiyonu
  "i"yi "İ" değil "I" yapar.

## Fiyatlar (2026-11 doğrulandı)
- Video `gemini_omni_flash_1_1` 720p: **3 kredi/saniye** (10 sn = 30 kr). Blok
  sayısı maliyeti etkilemez, toplam süre etkiler.
- Müzik `elevenlabs_music_v2_5`: 30 saniye ≈ 4,4 kredi.
- TTS `seed_audio`: cümle başına ≈ 0,6 kredi.
- 1 dakikalık video ≈ 180 + 9 ≈ **190 kredi**.

## Ortam ön koşulları
1. Ağ izin listesinde şu adresler olmalı: `d8j0ntlcm91z4.cloudfront.net`,
   `d1xarpci4ikg0w.cloudfront.net`, `cdn.higgsfield.ai`. Default ortama
   eklendi. 403 alırsan `update_environment` ile ekle.
2. `pip install faster-whisper`. Model indirirken `HF_HUB_DISABLE_XET=1` kullan.
   PyAV uyumsuz olduğu için ses ffmpeg ile çözülüyor, scriptler bunu zaten yapıyor.
3. ffmpeg, PIL, numpy ve Inter fontları hazır geliyor.
4. ElevenLabs doğrudan REST anahtarı geçersiz (401) ama **ElevenLabs MCP bağlı** (2026-11-20). Ses efekti:
   `creative_generate_in_flow(node_type="sfx", model_id="eleven_text_to_sound_v3", prompt=…,
   generations_count=1)` → `creative_get_flow_run_status` ile bekle. Efekt başına ≈64 ElevenLabs kredisi;
   kullanıcı "premium, kredimiz çok" dedi: **sahneye özel efektleri çekinmeden üret** (gemi düdüğü, zincir,
   kalabalık, daktilo…), iyi olanları `assets/sfx`'e ekle. Kredi biterse kullanıcıya söyle. Yedek: Higgsfield
   `mirelo_text_to_audio` (0,5 kr).

## Öğrenilen dersler (her videodan sonra ekle)
- **2026-11-21 "İki Geminin Arasında" (Osmanlı 1914, 133 sn, 24 blok, 15 Meta sahnesi) — SİNEMATİK SÜRÜM:**
  - Kullanıcı istedi: sinematik geçişler, savaşta yükselen aksiyon müziği, dramatik yerlerde müzik artışı,
    sanatsal geçiş, font ve görsel/sesli efekt. Hepsi `scripts/ornek_osmanli_sinematik.py` içinde (kolaj.compose ve
    kolaj._finish sarmalanıyor, motor değişmiyor). VARSAYILAN YAP:
    `GECIS={blok:"flas"|"sayfa"|"iris"|"karart"|"isik"}` (savaş=flas+whip zoom, zamanda geri=sayfa, gizem=iris,
    karanlık karar=karart, umut/final=isik ışık sızıntısı); `GRADE={blok:dict(doygunluk,parlaklik,sicaklik)}`
    (kayıp=soluk, savaş=sıcak, kar=soğuk, umut=altın); `FLAS=[(blok,kelime)]` namlu ışığı; kritik cümlede kızıl
    nabız vinyeti. Fontlar: büyük tarihler **Playfair Display Black**, açıklama etiketleri **Oswald SemiBold**
    (variable fontlardan `fontTools.varLib.instancer` ile statik üret), vurgu Anton.
  - **Müzik = ElevenLabs film skoru (en iyisi):** `creative_generate_in_flow(node_type="music",
    model_id="eleven_music_v2_5", generations_count=1)`; prompta TOPLAM süre + sahne zaman çizelgesi
    ("0:11-0:24 war erupts: taiko, brass…", "1:42 massive impact") yaz. 2:14 skor ≈1.040 ElevenLabs kredisi;
    çıktı "Instrumental: False" yazsa da vokalsiz geldi — whisper ile kontrol et. `muzik/el_skor.mp3` olarak koy,
    spec onu `SPEC["music"]` yapar (muzik_kesit kapanır). Sahne SFX'i `eleven_text_to_sound_v3` ≈19 kredi/adet
    (top salvosu, gemi düdüğü, tipi, zar, bağış). Krediler yoksa `efekt_sentez.py` (numpy davul build, boom,
    kalp, drone) + `assets/muzik` kesitleri yedek.
  - Sadece ses değişince `remix.py` (mix_audio) + `ffmpeg -c:v copy` ile mux; video yeniden render edilmez.
  - Meta tekrar üretimlerinde bazı sahneler kötüleşebilir (sarık/fötr/ahşap gemi): her sahne için eski ve yeni
    klibi kontaktla karşılaştır, metne uyanı seç. `esle.py`: bir klibi birden çok bloğa böler (ofsetli).
  - Meta görselinde yanlış bayrak (Mondros'ta Türk bayrağı) ve sarıklı devlet adamları çıktı → kalite-kontrol.
- **2026-11-21 "Yirmi Yıllık Ateşkes" (Versay→1939, 151 sn):** Google Omni klibi kamerayı boş kâğıda kaydırabiliyor
  (2. sahne son 3 sn) → kontakt sayfasına bak, boş kısmı kırp (`ffmpeg -t`) ve `uydur.py` ile esnet; düzeltmeyi
  `spec.py range <blok_sonu> bas.mp4` + eski videonun kalan kareleri + eski ses ile dik (tam render gerekmez).
  Google ön ödemeli kredi 12 klipte bitti; 'spend-based rate limit' 429'u yeni hesapta 5 paralelde çıktı → 3 paralel kullan.
- **2026-11-19 "Dünyayı Değiştiren Kutu":**
  - `gemini_omni` kaldırılmış, yerine `gemini_omni_flash_1_1` geldi.
  - Higgsfield CDN'i ağ listesinde yoktu, eklendi.
  - Mixed Media stili ve "üst üçte biri boş" talimatı kusursuz çalıştı.
  - Model istenmeyen nesne çizebilir (ayakkabı yerine oyuncak ayı). Etiketleri
    klibe bakarak seç.
- **v2 yükseltmesi:** 1080p, karaoke altyazı, darbe zoom'u, ducking'li müzik,
  kanca kartı, ilerleme çubuğu.
- **Kullanıcı TTS sesini beğenmedi.** Seslendirmeyi kendisi yapacak. Hat
  "kayıt → blok → klip" sırasına göre yeniden kuruldu.
- **Gürültülü kayıtta** ffmpeg `silenceremove` duraklamaları kaçırdı (1,4 sn
  kaldı). Kırpma whisper zamanlarıyla yapılmalı.
- **Açgözlü bölme** cümle ortasından kesiyordu, dinamik programlamaya geçildi.
  10 saniyeyi az farkla aşan cümleler için klip %6 esnetiliyor.
- **2026-11-20 "Cetvelle Çizilen Dünya" (emperyalizm, 130 sn, kullanıcı sesi ElevenLabs "Zeki"):**
  - Bölme cezaları yeniden ayarlandı: blok başı 4, cümle ortası 16–24 → tüm kesimler cümle sonunda.
  - Whisper Türkçe ekleri ayırıyor ("Kongo" + "'yu") → `merge_suffix` ile birleştir; özel isim/terim
    düzeltmelerini (kauçuk, kobalt, Leopold'dü) anlatim.json'da yap.
  - Gemini Flash batch'te 429 rate limit: başarısızları birkaç dakika sonra tekrar gönder.
  - **PIL önbelleğinde `id(im)` anahtarı KULLANMA**: çöp toplanan nesnenin id'si yeniden kullanılıp yanlış
    görüntü (hayalet etiket/altyazı) döndü.
  - Altyazı geçiş anında iki grup üst üste biniyordu → her karede yalnızca en yeni grup.
  - Kullanıcı kolaj stilini (katman katman eskimiş kâğıt + 3D kâğıt objeler) açıkça tercih etti.


## ⭐ META GEÇİŞ + PARÇACIK + KÜTÜPHANE (2026-11-21)
- **Geçişler (yeşil perde tam ekran):** `gecis/<ad>/NNNN.png` (30 fps, kırpmasız chroma_cut). Açma türü (yirtil, yan, sayfa, burus): yeni bloğun başında üstte oynar; önceki bloğun son 0.2 sn'sinde ilk karesi belirir. Örtme türü (murekkep, serit): önceki bloğun sonunda örter; serit yeni blokta TERS oynar, mürekkep karadan açılır. Kod: `ornek_osmanli_sinematik.py` içindeki `_meta_gecis` + `GECIS = {blok: "v_yirtil"...}`. Aksiyon aralığını kapsama eğrisinden bul (yeşil oranı / kare), 1.0 sn'ye sıkıştır.
- **Parçacıklar:** `PARCA = {blok: (ad, opaklık, başlangıç_kelimesi, bitiş_kelimesi)}`; 540x960, 15 fps döngü, `_cine_finish` içinde altyazıdan önce bindirilir.
- **Harita rotası:** yazısız harita zemini blok klibi olur; kırmızı kesikli rota + üstünde ilerleyen gemi objesi `y12` örneği.
- **Kütüphane:** `/home/user/videolar/KUTUPHANE/` (01_obje_sabit, 02_obje_hareketli, 03_insan, 04_sahne/<proje>, 05_gecis_parcacik, 06_zemin_arkaplan, KATALOG.md). Drive: Vox Videolar/Vox Kütüphane. **Drive bağlantısı dosya başına ~3.1 MB** — büyük videolar için kullanıcıya sor (GitHub deposu önerilir).
- **Çok katman kuralı:** her sahnede ≥1 ön plan kâğıt insan/obje (büyük, kenardan kesik, kelimeyle giriş) + gerekirse arka plan küçük figür + parçacık. Sahnede zaten olan nesneyi tekrar koyma.

## ⭐ HER ÜRETİMDEN SONRA OTOMATİK ARŞİV (kullanıcının kalıcı talimatı, 2026-11-21)
1. **GitHub (ana arşiv):** `gurkanzeki/vox-k-t-phane-` deposu, `Vox/` klasörü. Oturum başında `add_repo` (push) → `git clone --depth 1` → iş bitince:
   - Gelen her Meta görsel/videosu → `Vox/kutuphane/01_obje_sabit | 02_obje_hareketli | 03_insan | 04_sahne/<proje> | 05_gecis_parcacik | 06_zemin_arkaplan` (anlamlı ad, hatalıysa `_HATALI_<neden>`), kesilmiş PNG → `kutuphane/kesilmis_props/<proje>/`.
   - `Vox/kutuphane/KATALOG.md` + `Vox/KATALOG.md`'ye satır ekle (dosya | tür | açıklama | etiket | durum).
   - Proje: `Vox/projeler/NN_<konu>/` → kod/, metin_ses/, promptlar/, kapak_paket/, muzik_sfx/, meta_kurgu/, `izleme_kopyasi.mp4` (<95 MB; GitHub dosya sınırı 100 MB).
   - Klasör klasör commit + `git -c push.negotiate=true push` (büyük tek push yerine parça parça).
2. **Google Drive (yedek):** Vox Videolar → Vox Kütüphane (id `1Aj0xwMwABiPiY0ocSFkHYWMn7nglUWuq`; alt klasörler 01 `1PzyCF3jAv5bC4rY1bUQhMw79HbMA6qNo`, 02 `1BjurlbG24O6hJ1l1yVMW91KjQtWkNmj5`, 03 `1uPA-dOyil0bTH-7YrikgwXGX1FGVpNbh`, 04 `1tsneOiqG22cmecu9xbprhb5efc4Co7TD`, 06 `1Zf7v4W56ACk1zMSq4UNEAjEY5c9mJ95P`). **Bağlantı dosya başına ~3.1 MB** taşır: görseller, md, küçük videolar Drive'a; büyükler yalnız GitHub'da (kullanıcıya listele).
3. **Bilgisayar:** `list_computer_folders` → DESKTOP-C43VPD8 klasörleri "not_available" ise kullanıcıya Claude masaüstü uygulamasını güncellemesini ve Settings → Claude Code → Remote Control'den gizli olmayan bir klasör (ör. Belgeler\Vox) eklemesini söyle; olursa `request_computer_folder` ile bağlan ve final MP4'ü oraya da kopyala.
- **Ses çıkışı her zaman:** `-af "loudnorm=I=-14:TP=-1.5:LRA=11" -ar 48000 -c:a aac -b:a 192k`. `-ar 48000` unutulursa loudnorm sesi 96 kHz bırakır; bazı telefonlar/uygulamalar bunu farklı çalabiliyor (kullanıcı "sesim değişti mi" dedi).

## YENİ ÜRETİM FELSEFESİ (Kasım 2026'dan itibaren — her videoda uygula)
Sıra ŞART: 1) KURGU ÖNCE → 2) TOPLU İHTİYAÇ LİSTESİ → 3) TOPLU META ÜRETİMİ → 4) KESİM/KOMPOZİT → 5) SES/MÜZİK → 6) RENDER → 7) ARŞİV.
1. Kurgu dosyası (KURGU.md): metin gelince önce saniye saniye sahne planı yaz — her blok için: zemin (arka/orta/ön katman), 3D kâğıt objeler, insanlar (ön/arka plan, ne yapıyor), kamera hareketi (push-in, pan, parallax, dolly, whip), efekt/parçacık, geçiş, SFX, müzik vurgusu. Kullanıcı onaylamadan üretim listesi çıkarma.
2. Anlatım yükü 3D kâğıt OBJE + ORTAM + İNSAN katmanlarında; Meta sahne videoları sadece DESTEK (oran hedefi: ≥%60 kompozit katman, ≤%40 hazır Meta klibi).
3. "Ayakları yere basan" derinlik: her sahnede en az 3 düzlem (kâğıt zemin/backdrop + orta plan obje + ön plan bulanık kâğıt eleman), temas gölgesi, zemin çizgisi, ölçek tutarlılığı; havada yüzen obje yok (gerekçesi yoksa).
4. Kamera: her blokta yavaş hareket şart (statik kare yok); vurgu anlarında hızlı push-in/whip; parallax hızı katman derinliğine göre.
5. Efektler yerinde ve sanatsal: kâğıt yırtılma, mürekkep, toz, kül, ışık hüzmesi — konuyu destekliyorsa. Süs için efekt yok.
6. Ses: müzik dinamiği kurguya göre (gerilim/çözülme), her obje girişi/çıkışı ve kamera hareketi için kâğıt-foley SFX, sessizlik anları bilinçli.
7. Toplu prompt paketi tek seferde: 01_ZEMINLER (katmanlı backdrop'lar ayrı ayrı: arka/orta/ön), 02_OBJELER, 03_INSANLAR, 04_EFEKT_GECIS, 05_SFX_MUZIK listesi — her madde kurgu blok numarasıyla etiketli + META hata listesi/negatif prompt.

### Render + mastering dersleri (Satıh Kırılmaz)
- Uzun videoyu blok sınırlarında ~14 sn'lik parçalara böl, her parça ayrı süreç (`render_tam.sh`); bellek sızıntısı birikmez, kaldığı yerden devam eder. Kesim listesinin son satırını atlamamak için `done < <(cat kesim.txt; echo)` kullan, ilerleme çıktısını `>&2` ile listeden ayır.
- Seslendirme videodan kısaysa `apad=whole_dur` ile doldur, yoksa ses kısa kalır.
- Tek geçişli loudnorm -15.7 LUFS'ta kalıyor. Bunun yerine kazanç + 192 kHz'te alimiter (TP-0.6) uygula, -14 LUFS'a iteratif oturt. Sonuç -14.1 LUFS / -1.5 dBTP.
- Teslim için master'ı crf 19 slow ile yeniden kodla (~370 MB). GitHub'a 720p crf 26 `izleme_kopyasi.mp4` koy (<95 MB).

### İzleyici tutma dersleri (Satıh Kırılmaz verisi: 3 sn %66 → 20 sn %32 → 30 sn %27 → son %12)
Kayıp ilk 20 saniyede, 30. saniyeyi geçen izleyici büyük ölçüde sonuna kadar kalıyor. Metin ve kurgu planlanırken:
1. İlk 3 saniyede **ne + kim** olsun: sert kelimeler ve tanıdık bir siluet ya da obje ilk karede görünsün.
2. 10. saniyeden önce **"bu sana dokunuyor"** köprüsü gelsin (izleyicinin bugünü, "sen").
3. "Önce geriye gidelim", "hikâyeyi baştan alalım" gibi **erteleme cümlesi** kurma, uzun geri sarma animasyonu yapma (en fazla 1 sn).
4. Herkesin okulda öğrendiği bir sahne, anlatılmadan önce **farklı bir açıyla** sunulsun.
5. Shorts için hedef süre ~2:00–2:15.

### Fragman tarzı giriş SFX'i (kullanıcı tercihi: girişlerde ve hızlı açılışlarda HER ZAMAN kullan)
Dosyalar: `assets/sfx_trailer/` → boom, braam, subdrop, riser, whoosh_sert, gecis (sinematik sahne geçişi). Yeniden üretmek için: `scripts/trailer_sfx.py`. Metalik "metal" vuruşunu kullanıcı beğenmedi, onun yerine `gecis` kullan.
İlk ~15 sn için kalıp (Satıh Kırılmaz'da beğenildi). Her sert kelime ya da kart bir vuruş alır:
- t=0: braam (-5 dB) + boom (-1) + gecis (-6) + damga sesi.
- Her yeni sert kelime ya da kart: gecis vuruştan **0,45 sn önce** başlar (-6/-7), whoosh_sert ile karşılanır, boom (-2…0) + varsa damga, kâğıt yırtığı ya da makas sesi.
- En ağır vuruş (üçlünün sonuncusu): boom (0) + subdrop (-3), hemen ardından braam (-7) ile gerilim müziğine geçilir.
- Geri sarma ya da zaman atlaması: riser (-8) → boom (0) + subdrop (-3) + whoosh_sert.
- Müzik altta -18/-19 dB'de kalır, vuruşlar müziği değil sesi destekler. Final mastering -14 LUFS / TP -1,5.

### Kurulu araçlar (ortam kurulum betiğiyle her oturumda gelir)
- **bpy 5.3 (Blender, Python modülü):** Gerçek 3D kâğıt diorama, sadece Cycles CPU kullan (EEVEE yazılım GL'de yavaş). Çok katmanlı alfa sahnelerde `sc.cycles.transparent_max_bounces = 64` şart, yoksa kare SİYAH çıkar. Alfa yerine kâğıt şeklini gerçek mesh olarak kesmek çok daha hızlı. Şimdilik sahne başına birkaç "plaka" karesi üret, hareketi `katman.py` versin. Tam animasyon CPU'da çok yavaş (540x960 kare ~9 dk).
- **rembg** (`isnet-general-use` hızlı, `birefnet-general-lite` en temiz): Meta GÖRSELLERİNDE yeşil ekran zorunlu değil, doğal arka planlı görselden figürü kesebilir. Videolarda hız için chroma key devam.
- **opencv, scikit-image, shapely, opensimplex** (organik kâğıt ve dalga hareketi), **pedalboard** (SFX'e reverb ve distortion), **librosa** (müzik vuruşuna kesme), **trimesh**.
- **CLI-Anything** (`/cli-anything` eklentisi + `cli-anything-{blender,gimp,inkscape,audacity,kdenlive,shotcut}`): MCP'si olmayan uygulamaları komutla sürmek için. apt ile gelenler: blender 4.0 (harness için), gimp, inkscape, sox, melt.

### Yerel GPU standardı (kullanıcının PC'si: Windows, GTX 1650 4 GB, Blender 5.3)
3D kâğıt sahneler **kullanıcının bilgisayarında** render edilir, bulutta değil (bulut CPU ~70 kat yavaş). Test, kanıt ve komutlar: `Vox/araclar/blender_gpu_test/SONUCLAR.md`. Test betiği: `kagit3d_test.py`, kalite karşılaştırma: `karsilastir.py`.
1. **Blender:** `C:\Program Files\Blender Foundation\Blender 5.3\blender.exe -b -P betik.py -- ...`
2. **Cihaz: Cycles + CUDA.** OptiX bu kartta CUDA'dan biraz yavaş, kullanma. CPU 6 kat yavaş.
3. **Kâğıt şekilleri gerçek mesh** (bmesh poligon + solidify 0.012). Alfa dokulu düzlem değil, alfa ~5,7 kat yavaş. Kâğıt dokusu prosedürel (noise + voronoi → bump).
4. **Sample:** Plaka için **48 + OpenImageDenoise** (1080x1920 ≈ 30 sn). Taslak ve kamera animasyonu için 32 (≈ 24 sn). 96 sadece yoğun dokulu vitrin plakası için (≈ 45 sn). Ölçüm: 32/48 → 96'ya göre PSNR 54,9/55,5 dB, SSIM 0,999, gözle fark yok. İnce kırışık dokuda bir kez gözle kontrol et.
5. **Plaka yöntemi:** Blender'dan sahne başına TEK kare, ön/orta/arka plan **ayrı katman** (3 render), hareketi (paralaks, zoom) `katman.py` verir. Plaka başına ≈ 1,5 dk.
6. **Bir video (~2:00–2:15, 35–40 blok) için bütçe:**
   - Hafif: 8 plaka ≈ 12 dk. **Önerilen: 15 plaka ≈ 25 dk** (blokların ~%40'ı gerçek 3D). Dolu: 25 plaka ≈ 40 dk.
   - Gerçek Blender kamera hareketi ("vay be" anı): 3 sn = 90 kare × 24 sn (32 sample) ≈ 36 dk/an. Videoda en fazla **2 an**.
   - Toplam önerilen ≈ 1,5 saat render, arka planda çalışır.
7. Tam videoyu Blender'da render etme (~2:15 ≈ 4000 kare ≈ 27+ saat). Kalan bloklar: Meta (insanlar, karakter) + kod katmanları.
8. 4 GB VRAM bu ölçekte yetiyor. Sahne büyürse (yüksek çözünürlüklü dokular, çok obje) `--smp` aynı kalsın, doku çözünürlüğünü düşür.
9. PowerShell'de değişken adları büyük/küçük harf ayırmaz (`$S` = `$s`). Döngüde betik yolunu ezme.