---
name: "senaryolu-çizgi-film-video-skin"
description: "Seslendirmeli, dikey (9:16), varsayılan 2–3 dakikalık animasyonlu çizgi film videosu üretir — YouTube Shorts, Reels, TikTok. 10 özgün hikâye fikri verir, viral formatta Türkçe senaryo yazar, kullanıcının seslendirmesinden altyazılı, müzikli ve efektli bitmiş MP4 çıkarır. Karakterler, 3D dünya, müzik ve efektler tamamen kodla üretilir; video üretici yapay zekâ, Blender veya kurgu programı gerekmez. \"Animasyon short yap\", \"çizgi film videosu\", \"hikâye animasyonu\", \"bu seslendirmeyi animasyona çevir\" isteklerinde kullan."
---

# Çizgi Short: fikir → senaryo → seslendirme → bitmiş MP4

**Görünüm:** Kocaman yuvarlak kafalı, çöp kollu/bacaklı düz 2D karakterler (kodla çizilmiş "karton kartlar"), renkli ve boyalı dokulu bir 3D dünyanın içinde. Siyah mürekkep konturlar, yumuşak gölgeler, alan derinliği (arka plan bulanık), sürekli süzülen kamera, ortada tek kelimelik altyazı. Çıktı 1080x1920, 30 fps, seslendirme kadar uzun (varsayılan 2–3 dakika).

Hazırlayan: **Burak Özer** (@burakozerweb). Paylaşırken bu krediyi koru.

## Kurallar
- Hikâye, karakter ve çekimler her zaman **özgün** olur. Başka bir kanalın videosunu sahne sahne kopyalama. Aynı fikre kendi yorumunu getir.
- Yaşayan gerçek kişileri karakter yapma, marka maskotu ya da logo kullanma. Tarihî kişiler isim etiketiyle temsilî karakter olur, birebir benzetilmez.
- **Gerçek diye sunulan her bilgiyi** önce web aramasıyla doğrula. Efsaneyi gerçek gibi anlatma: "rivayete göre" de.
- Seslendirmeyi asla kesme, hızlandırma ya da yeniden zamanlama. Görüntü sese göre zamanlanır; her görsel tepki kelimesinden 0–3 kare önce gelir.
- Altyazı varsayılan olarak açık: tek kelime, normal yazım (BÜYÜK HARF değil), ekranın %65 yüksekliğinde.
- Müzik seslendirmenin ~15 dB altında, efektler daha da altında. Sesin üstüne çıkan hiçbir şey olmaz.
- Kullanıcıyı görev listesiyle bilgilendir. Uzun render'dan önce **kare önizleme sayfasını (kontak sayfası) gönder**.
- Claude sesi duyamaz. Zamanlama senaryo metni + ses dalgası ile yapılır. Bu yüzden kullanıcıdan **son okunan metni** mutlaka al.
- **Kapak kuralı:** 9:16 kapakta başlık ve tüm yazılar ortalanır ve dikey kapağın ortasındaki kare alanda kalır (1080×1920'de yaklaşık y 420–1500). Profil ızgarası ve akış kapağı kare ya da 4:5 kırptığı için bu alanın dışındaki yazı kesilir. Başlık karenin üst yarısına, ana karakter/espri görseli alt yarısına gelsin; gerekirse arka plan karesini aşağı kaydır. Kapağı altyazısız bir kareden üret (meta.captions:false ile still al) ve teslimden önce kare + 4:5 kırpım önizlemesiyle kontrol et.

## Aşama 1: Başlangıç (her zaman önce)
Ses dosyası ekliyse doğrudan Aşama 4'e geç (metin de verdiyse onu kullan). Değilse tek soru sor (AskUserQuestion; yoksa düz metin): **"Nereden başlıyoruz?"**
- **Seslendirmem hazır** → dosyayı ve okunan metni iste → Aşama 4.
- **Metnim var, seslendirme lazım** → metni Aşama 3'e göre sıkılaştır, kayıt ipuçlarıyla geri ver → ses gelince Aşama 4.
- **Fikir + senaryo lazım** → Aşama 2.
- **Sessiz mod (kullanıcının tercihi "önce seslendirmesiz, altyazılı" ise):** Senaryoyu ve sadece okunacak metni içeren ayrı bir `.txt` ver. Ses yokken tahmini `work/words.json` üret: hece hızı ~7 hece/sn; duraklar nokta 0,32 sn, virgül 0,15 sn, satır sonu 0,06 sn, paragraf 0,3 sn. Aynı uzunlukta sessiz bir `work/voice.wav` koy (`ffmpeg -f lavfi -i anullsrc=r=48000:cl=mono -t <sn>`) ve videoyu altyazı + müzik + efektle kur. Ses gelince whisper ile gerçek zamanlamaya geç. Zamanlama kayacağı için bu durumda kareler yeniden çizilir; ses birkaç saat içinde gelecekse uzun render'dan önce bekle.
Süre varsayılanı **2–3 dakika** (hedef ~2 dk 10 sn – 2 dk 50 sn; 3 dakikayı geçmesin, çünkü Shorts/Reels sınırı 3 dk). Kullanıcı açıkça kısa isterse 25–60 sn de olur; bunu ayrıca sormana gerek yok.

## Aşama 2: 10 fikir
Tek mesajda tam 10 numaralı fikir ver, kullanıcıdan numara (ya da "başka") iste. Her fikirde:
- **Başlık** (4–8 kelime, merak uyandıran).
- **Kanca cümlesi**: ilk okunan cümle; gerçek gibi söylenen bir paradoks ("Bir adam Mona Lisa'yı çaldı. Tablo bu yüzden ünlü oldu.").
- **Ters köşe**: videoyu bitiren ironik son, tek satır.
- **Neden iyi canlanır**: 2–3 büyük görsel an (çöküş, ortaya çıkış, kovalamaca).
- **Gerçek mi efsane mi**: belgelenmiş / tartışmalı / rivayet.
İyi fikrin özellikleri: gösterilebilir bir sebep–sonuç; sıradan bir kahraman; tırmanan gerilim; son satırda ters köşe; basit şekillerden kurulabilen mekân (kasaba, saray, liman, müze, laboratuvar, çöl, gemi). 10 fikri dönemlere ve temalara yay: antik, Osmanlı, 1800'ler, modern, bilim, hayvanlar, icatlar, garip yasalar, şans eseri buluşlar. Siyaset, kan, gerçek kişiyle alay yok.

## Aşama 3: Senaryo (seçimden sonra)
Sadece okunacak metni yaz (sahne tarifi yok). Türkçede ~2,6 kelime/sn: 2 dk ≈ 310 kelime, 2,5 dk ≈ 390, 3 dk ≈ 470. Varsayılan hedef **340–440 kelime** (2 dk'nın üstünde, 3 dk'nın altında kalsın). Kısa istenirse: 30 sn ≈ 80, 60 sn ≈ 155. Formül:
1. **Kanca** (ilk cümle, girişsiz): absürt gerçek.
2. **Zemin** (1–2 cümle): ne zaman, nerede, kim, somut bir detay.
3. **Tırmanış** (2–3 dakikada 6–10 vuruş, her biri büyük): başkaları şüphelenir ya da güler; abartı espriler. Uzun videoda izleyici ortada kopar; bu yüzden her ~30–40 saniyede bir **yeni kanca** koy ("Ama asıl tuhaf kısım bu değil.", küçük bir sır, sayı ya da soru). Hikâyeye 1–2 yan karakter ya da ikinci mekân ekleyerek tempoyu tazele.
4. **Dönüş**: "Ama..." / "Çünkü..." ile asıl mekanizma.
5. **Ters köşe**: kısa, ironik, videonun son kelimeleri.
Kısa konuşma cümleleri (6–14 kelime), rakamlar yazıyla ("bin dokuz yüz on bir"), izleyicinin zaten gördüğünü tarif etme. Yabancı adları seslendirmenin doğru okuyacağı şekilde ayrıca not et.
Sonra şunu gönder:
- Kopyalanabilir blokta senaryo + kelime sayısı + tahmini süre.
- Tek paragraf görsel plan (canlandıracağın çekimler).
- Kayıt ipuçları: tek, sıcak, hikâye anlatan ses; ElevenLabs'te bir anlatıcı sesi (Stability ~%45–55, hız 1.0–1.1); cümle sonlarında doğal duraklar; müziksiz, mp3/wav.
- İstek: **"Seslendirmeyi yükle, videonun tamamını ben yapayım."**
Son metni sakla: zamanlamayı o yönetir.

## Aşama 4: Videoyu kur (ses yüklendikten sonra)
Buradan sonra durmadan çalış. Sadece zamanlama çözülemezse sor.

### 4.0 Kurulum
Skill klasörünü bul: `find / -name SKILL.md -path "*cizgi-short*" 2>/dev/null` → `<skill>/kit` salt okunur.
`python3 <skill>/kit/tools/new_project.py ~/cizgi/<kisa-ad>` → proje kurulur (engine, three.js, font, araçlar dahil; internet gerekmez).
Gereksinimler: Python 3 + numpy + Pillow, ffmpeg (yoksa `pip install imageio-ffmpeg`), Playwright + Chromium (`python3 -c "import playwright"`; yoksa `pip install playwright && python3 -m playwright install chromium`). Playwright "Executable doesn't exist / playwright install" hatası verirse ve makinede hazır Chromium varsa (ör. `/opt/pw-browsers/chromium`), indirmek yerine `CHROME=<yol>` ortam değişkeniyle render et: `CHROME=/opt/pw-browsers/chromium python3 tools/render.py ...`. GPU yoksa render CPU'da (SwiftShader) kare başına ~2–8 sn sürer; bu normal.
Sesi `work/voice.mp3` (veya .wav), okunan metni `script.txt` olarak koy.

### 4.1 Zamanlama
`python3 tools/timing.py .` → `work/words.json` (kelime başı/sonu) + `work/phrases.json`. Çıktıdaki cümle parçası listesi (P00, P01... kare aralıklarıyla) çekim planının iskeletidir. Duraklar cümle sonlarına düşmeli; düşmüyorsa script.txt'yi okunan metinle eşitle.

### 4.2 Çekim planı (`work/PLAN.md`, koddan önce)
Her çekim için tek satır: kare aralığı, kelimeler, mekân, ışık, kamera hareketi, karakterler/poz/ifade, efekt ve ses efekti.
- Kare 0 zaten kanca görüntüsüdür (boş açılış yok).
- Genelde cümle parçası başına bir çekim; çok kısa parçaları birleştir. Çekim 1,5–5 sn; 2–3 dakikalık videoda bu ~40–70 çekim eder. Hepsini sıfırdan kurma: 3–5 ana mekânı `build` içinde bir kez kur, çekimleri kamera açısı, ışık ve kadraj boyuyla çeşitlendir.
- Her cümleyi birebir canlandır. Esprileri objeler taşır (tabela, gazete, para çantası).
- Çekim boylarını değiştir: kanca yakın plan → geniş açılış → iki kişilik → objeye yakın insert → tepki yakın planı → final için çevre hareketi.
- Işıkla vurgula: normal = `day`, gerilim/düşüş = `golden` veya `dramatic`, açıklama = `night` ya da `interior`. Zaman atlaması 6 karelik beyaz flaş.
- Ters köşe satırında müzik kesilir, düşük vuruş (sting) gelir, kamera itilir.

### 4.3 story.js yaz (motor API'si)
`story.js` üç şey dışa verir: `meta`, `build(E)`, `frame(f, E)`. `frame` saf fonksiyondur: aynı f → aynı sahne.
```js
export const meta = { fps: 30 };              // frames boşsa sesten hesaplanır; captions:false altyazıyı kapatır
export function build(E) {                       // bir kez: dünyayı ve karakterleri kur
  const { S, T } = E;                            // S = hazır setler, T = dokular
  E.ground(T.grass(), 300, 0.2);
  S.street({ len: 140 }); S.row(-60, 60, -10.6, { seed: 4 }); S.row(-60, 60, 10.6, { seed: 8, rot: Math.PI });
  S.hills(); S.clouds();
  E.actor("ali", { shirt: "#3f6fb5", jacket: "#2b2633", tie: "#b8262e", hat: "tophat", moustache: "#3a2a20", seed: 3 });
}
export function frame(f, E) {                    // her kare: kamera + ışık + karakter durumları
  const cam = E.camAt(f, [{ f: 0, pos: [0, 1.7, 6], look: [0, 1.5, 0], fov: 38 }, { f: 90, pos: [1, 1.6, 4.5], look: [0, 1.6, 0] }]);
  return { cam, light: "day", dof: { focus: [0, 1.5, 0], amount: 10 },
    actors: [{ id: "ali", pos: [0, 0, 0], st: { face: "smug", arms: "present", blink: E.blink(f, 1), ...E.idle(f, 1), talk: 0 } }],
    fx: [{ kind: "exclaim", pos: [0.6, 2.6, 0], size: 0.7 }] };
}
```
**Dünya (metre):** `E.box(w,h,d, renk|malzeme|[6 malzeme], [x,y,z], {rot, texel, parent})` (y = tabanı) · `E.cyl(rTop,rBot,h,...)` · `E.sphere(r,...,{scale})` · `E.cone(r,h,...)` · `E.plane(w,h,mat,[x,y,z],{rot})` · `E.group(parent,[x,y,z],rotY)` · `E.mat("#renk",{map, emissive, glow})` (toon malzeme) · `E.flat(...)` (ışıksız) · `E.ground(tex, boyut, tekrar)` · `E.label(T.sign("YAZI",{bg,fg,sub}), w, h, [x,y,z])` · `E.cloud(x,y,z,s,seed)`.
**Dokular `T`:** planks, wood, stone, cobble, grass, dirt, sand, brick, plaster, roof, tiles(a,b,n), wallpaper(a,b,"stripe|dots|diamond"), carpet, marble, metal, water, facade({wall,win,shutter,floors,cols,door,brick,shop:{text}}), sign(text,{bg,fg,size,sub}), newspaper(başlık,{paper,date,col}), painting("landscape|portrait"), cloud.
**Setler `S`:** building(x,z,{w,d,floors,wall,roof,rot,shop,awning,flatRoof}) · row(x0,x1,z,{seed,rot}) · street({len,width,z}) · tree(x,z,{type:"round|pine|cypress|palm",s}) · bush · hills · mountains · clouds · lamp(x,z,{on}) · fence · bench · room({w,d,h,wall,floor,window,door,night}) · window · door · table · chair · desk · shelf · crate · barrel · sack · counter · frame(x,y,z,{w,h,kind,tex}) · rug · hangLamp · signpost(x,z,"YAZI") · paper(x,y,z,tex) · car · water · boat. Özel yapı (kule, köprü, saray) gerekirse kutu/silindir/koniden kur; parçaları `group` ile topla, hareketli parçayı `frame` içinde `rotation/position` ile oynat (`build` içinde referansını sakla).
**Karakter spec:** `{ skin, shirt, pants, shoes, jacket, tie, dress, apron, buttons, belt, hat: tophat|bowler|fedora|cap|beret|crown|helmet|chef|hardhat|fez|police|turban|kavuk, hatCol, hatBand, hair: short|part|long|bun|spiky, hairCol, moustache, beard, glasses, wings, wingCol, wingTip, build: adult|kid|stout, seed }`. `E.actor(id, spec, {h, wide})` (kanatlı karakter için `wide: 2`; kanat açısı `st.flap`).
**Karakter durumu `st`:** `face`: neutral smug happy laugh grin shock angry sad nervous sly think sleep determined wow talk scared · `arms`: hang hip up shrug point wave hold holdR chin whisper cheer present facepalm cross think reach count (veya `[[üst,ön],[üst,ön]]` derece) · `legs`: stand walk run sit + `phase` (adım, 0..1 döngü) · `look` (-1..1 göz) · `blink` · `talk` (0..1 ağız) · `tilt`, `headTilt`, `bob`, `lean` · `sweat`, `blush` · `prop: {kind: paper|money|bag|phone|cup|key|coin|briefcase|letter|sign|magnifier|pen|scroll|laptop|ticket, hand: "l"|"r", text}`.
Aktör yerleşimi: `{ id, pos:[x,y,z], st, yaw?, flip?, scale?, roll?, tint? }` (yaw verilmezse kameraya döner).
**Efektler `fx`:** question exclaim zzz sweat idea stars burst(opt.text) puff hearts money anger lines dust sparkle skull check cross · `{kind, pos, size, t (0..1 animasyon), rot, opt}`.
**Hareket yardımcıları:** `E.camAt(f, keys, {creep})` (yumuşak geçiş + duruşta hafif süzülme) · `E.shake(f, f0, amp, dur)` · `E.idle(f, seed)` (bob/tilt/headTilt) · `E.blink(f, seed)` · `E.talk(f, f0, f1)` (konuşan ağız) · `E.W(n)` (n. kelimenin karesi) · `E.at("kelime")` (kelimenin ilk geçtiği kare) · `E.X.keyed(f, [[f,v],...])`, `E.X.smooth/easeOut/back/spring/span(f,f0,f1)`.
**Kare çıktısı (`frame` dönüşü):** `cam` · `light`: day|golden|night|interior|dramatic veya geçiş `["day","golden",t]` · `dof: {focus: [x,y,z]|mesafe, amount: 0–16 px, range}` · `actors` · `fx` · `flash` (0..1) · `fade` (0..1) · `focusPt` (gölge merkezi) · `caption:false` · `overlay(g,w,h)` (2D çizim).
İpuçları: dikey kadraj dardır (4 m mesafede yatayda ±0,8 m görünür) → karakterleri derinlikte diz. Geniş planda kamera 2,5–6 m yüksekte, yakın planda göz hizasında (1,5–1,7 m). Kamera duvar/çatı/ağaç içinden geçmesin. Her duruşta bir şey hareket etsin (idle, blink, bulut, efekt).

### 4.4 Görünüm kontrolü (uzun render'dan önce)
Her çekimin ortasından + geçişlerden kare al: `python3 tools/render.py . stills 15,60,120,...` → `python3 tools/sheet.py stills stills/sheet.jpg`. Sayfaya **bak** ve düzelt: kamera duvar içinde mi, yüz kadrajda mı, yazı ters mi, karakter direk arkasında mı, kadraj boş mu. Sayfayı kullanıcıya tek satır çekim özetiyle gönder, sonra tam render'a geç.

### 4.5 Ses (`sound.json` → `tools/audio.py`)
```json
{"voice": "work/voice.mp3",
 "music": {"style": "mischief", "bpm": 112, "start": 0, "stop": 27.4, "sting": true, "level_db": -15},
 "sfx": [{"t": 0.2, "kind": "whoosh"}, {"t": 6.1, "kind": "cash"}, {"t": 11.3, "kind": "stamp", "gain_db": -3}]}
```
Müzik stilleri: mischief (sinsi/dolandırıcı), march, mystery, happy, tense, epic. Efektler: whoosh swish pop boing thud stamp impact crash ding bell cash coin paper click tick door footsteps splash glass magic buzz success riser sting drumroll zip typing. Zamanlar saniye; görsel olayın karesi/30. `python3 tools/audio.py .` → `out/mix.wav` ve ölçülen seviyeler. Resim zamanlaması değişirse sesi yeniden üret.

### 4.6 Render + bitir
- 2–3 dakika = 3.600–5.400 kare. GPU'suz ortamda kare başına 2–8 sn ile bu **birkaç saat** sürebilir; kullanıcıya baştan tahmini süreyi söyle (önce 30 karelik deneme parçasıyla kare süresini ölç, sonra toplamı hesapla).
- **Paralel render:** 2 çekirdekli sandbox'ta tek render çekirdekleri doldurmaz; aynı komut içinde 3 render.py sürecini farklı kare aralıklarıyla (her biri ~180 kare, `--resume`) aynı anda başlatıp hepsinin bitmesini beklemek toplam süreyi yaklaşık yarıya indirir. Alt ajan açmaya gerek yok, aynı makineyi paylaşırlar.
- **claude.ai / sandbox ortamında arka plan süreçleri komut bitince kapanır.** Render'ı arka plana atma; **ön planda, parça parça** çalıştır: her komutta ~150–250 kare (bir komutun zaman aşımına uğramayacağı kadar) → `python3 tools/render.py . frames 0-199 --resume`, sonra `200-399`, … Kullanıcıya her parçadan sonra kısa ilerleme yaz ve **durmadan** bir sonraki parçaya geç; "devam edeyim mi" diye sorma.
- Kendi bilgisayarında (Claude Code) tek komut yeter: `python3 tools/render.py . frames` (kesilirse `--resume`).
- Sonra `python3 tools/finish.py . "Başlık"` → `out/<Başlık>.mp4` (-14 LUFS, H.264) + donma/siyah kare kontrolü + `out/qa_sheet.jpg`. QA sayfasına bak; ≥0,4 sn donma veya siyah kare varsa düzelt.
- MP4'ü kullanıcıya ver, her çekimin ne gösterdiğini birkaç satırda yaz. Altyazı stili, çekim değişikliği ya da listeden sıradaki fikri öner.

### 4.7 Yayın paketi (zorunlu, istenmeden, her teslimde)
Video her bittiğinde ve kullanıcının sesiyle her yeniden senkronlandığında paketi **eksiksiz** ve yeniden ver. Bu adım asla atlanmaz:
1. **Kapak görseli** (1080×1920 JPG): altyazısız bir kareden üretilir. Kapak kuralına uyulur: yazılar ortadaki kare alanda kalır, kare ve 4:5 kırpımı kontrol edilir.
2. **Başlık:** bir önerilen ve 2–3 alternatif. 60 karakterin altında, merak açan, içeriğin karşılayamayacağı söz vermeyen.
3. **Açıklama:** ilk iki satır kanca, sonra 2–3 kısa paragraf ve konuya özel yorum sorusu.
4. **Etiketler:** tam **5 hashtag**, `#` ile ve tek satırda. Videoyla doğrudan ilgili ve en popüler olanlar seçilir: 1–2 geniş ve popüler (#shorts, #animasyon, #keşfet gibi), 2–3 konuya özel ve aranan (ör. #tarih, #diktatör). Web araması ya da Metricool/analitik bağlayıcısı varsa popülerliği oradan doğrula. Açıklamanın sonuna da aynı 5 etiketi koy.
5. **Sabit yorum:** konuya özel tek soru.
Paketi `yayin_paketi.txt` olarak ver. Kapakla birlikte Drive › Claude altındaki proje klasörüne yükle; yeni sürümleri `_v2`, `_v3` ekiyle kaydet. Mesajın sonunda başlığı ve 5 etiketi kopyalanabilir şekilde ayrıca yaz.

## Efekt paketi (kullanıcının onayladığı stil — her videoda kullan)
Kullanıcı ekstra renkli sahneler, izleyeni bağlayan geçişler ve infografikler istiyor. "Kral Haklı Birinci" videosunda onaylanan 2D katman efektleri aşağıda. `story.js`'in başına kopyala, `frame` içinde bir `OV` dizisine `(g,w,h)=>...` olarak ekle ve dönüşte birleştir:
`const overlay = OV.length ? (g, w, h, s) => OV.forEach((fn) => fn(g, w, h, s)) : null;`

```js
const INK = "#1b1622", FONT = "CizgiFont, Nunito, Arial, sans-serif";
// Lastik damga ("İÇERİ!", "ERİŞİM ENGELİ"): büyükten çarparak gelir. t = olaydan beri kare.
function stamp(g, w, h, text, t, o = {}) {
  if (t < 0) return; const k = w / 1080, col = o.col || "#e0283a";
  const s = t < 6 ? 2.4 - 1.4 * (t / 6) : 1 + 0.04 * Math.sin(t / 3) * Math.exp(-t / 20);
  g.save(); g.translate(w * (o.x ?? 0.5), h * (o.y ?? 0.27)); g.rotate(o.rot ?? -0.16); g.scale(s, s); g.globalAlpha = Math.min(1, t / 3);
  const fs = (o.size || 120) * k; g.font = `900 ${fs}px ${FONT}`; const tw = g.measureText(text).width + 70 * k, th = fs * 1.45;
  g.fillStyle = "rgba(255,255,255,.9)"; g.beginPath(); g.roundRect(-tw / 2, -th / 2, tw, th, 22 * k); g.fill();
  g.lineWidth = 14 * k; g.strokeStyle = col; g.beginPath(); g.roundRect(-tw / 2, -th / 2, tw, th, 22 * k); g.stroke();
  g.lineWidth = 4 * k; g.beginPath(); g.roundRect(-tw / 2 + 16 * k, -th / 2 + 16 * k, tw - 32 * k, th - 32 * k, 14 * k); g.stroke();
  g.fillStyle = col; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(text, 0, 6 * k); g.restore();
}
// İsim kartı: soldan kayar, altyazının hemen altında (y=1390/1920).
function nameCard(g, w, h, title, sub, t, y = 1390) {
  if (t < 0) return; const k = w / 1080, a = Math.min(1, t / 8), x = (70 - 400 * (1 - a) ** 3) * k, yy = y * k;
  g.save(); g.font = `900 ${50 * k}px ${FONT}`; const t1 = g.measureText(title).width; g.font = `700 ${32 * k}px ${FONT}`; const pw = Math.max(t1, g.measureText(sub).width) + 80 * k;
  g.fillStyle = "rgba(24,14,34,.9)"; g.beginPath(); g.roundRect(x, yy, pw, 122 * k, 24 * k); g.fill();
  const gr = g.createLinearGradient(x, 0, x + pw, 0); gr.addColorStop(0, "#ffcf4a"); gr.addColorStop(1, "#ff5a8a"); g.fillStyle = gr; g.fillRect(x, yy, 12 * k, 122 * k);
  g.font = `900 ${50 * k}px ${FONT}`; g.fillStyle = "#fff"; g.textBaseline = "middle"; g.fillText(title, x + 36 * k, yy + 44 * k);
  g.font = `700 ${32 * k}px ${FONT}`; g.fillStyle = "#ffcf4a"; g.fillText(sub, x + 36 * k, yy + 90 * k); g.restore();
}
// Renkli şerit geçişi: mekân değişen her çekimin ilk 10 karesinde wipe(g,w,h,t/10).
function wipe(g, w, h, t) {
  if (t >= 1) return; const cols = ["#ff5a8a", "#ffcf4a", "#3fd0c9", "#7b5ac9", "#3f8fe0"];
  g.save(); g.translate(w / 2, h / 2); g.rotate(-0.5);
  for (let i = 0; i < 5; i++) { const d = Math.max(0, Math.min(1, t * 1.6 - i * 0.12)); const bw = h * 0.42; const x = -h + i * bw * 0.9 + d * h * 2.6; g.fillStyle = cols[i]; g.fillRect(x - bw, -h * 1.2, bw, h * 2.4); }
  g.restore();
}
// Rozet (chip): kısa espri notu, ekranın üst kısmında (y 0.05–0.35), yaylanarak açılır.
function chip(g, w, h, text, x, y, t, col = "#ff5a8a") {
  if (t < 0) return; const k = w / 1080, s = t < 5 ? 0.4 + 0.66 * Math.sin((t / 5) * Math.PI / 2) : 1;
  g.save(); g.translate(x * w, y * h); g.scale(s, s); g.font = `900 ${54 * k}px ${FONT}`; const tw = g.measureText(text).width + 60 * k;
  g.fillStyle = col; g.beginPath(); g.roundRect(-tw / 2, -46 * k, tw, 92 * k, 46 * k); g.fill(); g.lineWidth = 6 * k; g.strokeStyle = INK; g.stroke();
  g.fillStyle = "#fff"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText(text, 0, 4 * k); g.restore();
}
// Ortalı kart (alıntı / kapanış sorusu): bg krem = alıntı, sarı = kapanış; pulse=true nefes alır.
function card(g, w, h, lines, sub, t, o = {}) {
  if (t < 0) return; const k = w / 1080, a = Math.min(1, t / 10), b = o.pulse ? 1 + 0.04 * Math.sin(t / 4) : 1;
  g.save(); g.globalAlpha = a; g.translate(w / 2, (o.y || 330) * k + (1 - a) * 40 * k); g.scale(b, b);
  const hh = (90 * lines.length + 110) * k; g.fillStyle = o.bg || "#ffcf4a"; g.beginPath(); g.roundRect(-440 * k, -hh / 2, 880 * k, hh, 50 * k); g.fill(); g.lineWidth = 10 * k; g.strokeStyle = INK; g.stroke();
  g.textAlign = "center"; g.font = `900 ${66 * k}px ${FONT}`;
  lines.forEach((l, i) => { g.fillStyle = i === lines.length - 1 && o.accent ? o.accent : INK; g.fillText(l, 0, -hh / 2 + (100 + i * 88) * k); });
  g.font = `800 ${38 * k}px ${FONT}`; g.fillStyle = "#7b2a9a"; g.fillText(sub, 0, hh / 2 - 40 * k); g.restore();
}
// Atmosfer: yağmur ve eski film (sepya + çizik + toz + vinyet), geçmiş/anı sahneleri için.
function rain(g, w, h, f, amt = 1) {
  g.save(); g.strokeStyle = "rgba(200,220,255,.55)"; g.lineWidth = 3 * w / 1080;
  for (let i = 0; i < 140 * amt; i++) { const x = ((i * 97.3) % w + f * 9) % w, y = ((i * 211.7) % h + f * 55) % h; g.beginPath(); g.moveTo(x, y); g.lineTo(x - 12, y + 46); g.stroke(); }
  g.fillStyle = "rgba(40,60,90,.18)"; g.fillRect(0, 0, w, h); g.restore();
}
function oldFilm(g, w, h, f) {
  g.save(); g.globalCompositeOperation = "multiply"; g.fillStyle = "rgba(196,150,90,.55)"; g.fillRect(0, 0, w, h); g.globalCompositeOperation = "source-over";
  const vg = g.createRadialGradient(w / 2, h / 2, h * 0.25, w / 2, h / 2, h * 0.7); vg.addColorStop(0, "rgba(0,0,0,0)"); vg.addColorStop(1, "rgba(40,20,5,.65)"); g.fillStyle = vg; g.fillRect(0, 0, w, h);
  g.strokeStyle = "rgba(255,240,210,.35)"; g.lineWidth = 2; for (let i = 0; i < 3; i++) { const x = ((f * 37 + i * 311) % 97) / 97 * w; g.beginPath(); g.moveTo(x, 0); g.lineTo(x + 8, h); g.stroke(); }
  g.fillStyle = "rgba(255,240,210,.25)"; for (let i = 0; i < 40; i++) { const x = ((f * 13 + i * 71) % 211) / 211 * w, y = ((f * 29 + i * 53) % 197) / 197 * h; g.fillRect(x, y, 3, 3); }
  g.restore();
}
```
**Kullanım kuralları**
- Geçiş: mekân değişen her çekimde `wipe` + ses efekti `swish` (-6 dB).
- Damga: yasak, ceza, hüküm anlarında ("İÇERİ!"). Tam kelimenin karesinde vurur; ses efekti `stamp`. Aynı anda en fazla bir büyük damga.
- Rozet: görselin esprisini tek sözle pekiştirir ("Harika efendim!", "her ofiste"). Renk paleti: #ff5a8a, #ffcf4a, #3fd0c9, #7b5ac9, #3f8fe0, #e07a2a.
- İsim kartı: her yeni karakter ilk göründüğünde; alt satır esprili ("kelime dağarcığı: 2").
- İnfografik: sayı geçen her yerde canvas'la çiz (pasta, çubuk, sayan rakam). Sayı 0'dan hedefe ~50 karede `1-(1-p)^3` ile saymalı; arka planda sarı ışın (sunburst) ara sayfası kullanılır. Ses efekti `drumroll` + `success`.
- Ara sayfa: sunburst düzlem + dönerek gelen gazete (`T.newspaper`) ya da kitap kapağı (canvas doku). Haber/kitap/belge anlarında.
- Konuşan obje: espriyi güçlendirmek için objeye canvas yüzü ver (göz, ağız, ter, çatlak). Ağızı `E.talk(f, a, b)` ile sese bağla. Dokuyu sadece durum değişince yeniden çiz.
- Kapanış: alıntı kartı (krem, mor ikinci satır), ardından sarı `card(..., {pulse:true})` ile yorum çağrısı.
- Yazılar altyazı bandına (y ≈ %60–70) binmez; rozet ve damgalar üstte, isim kartı altında durur.

**Bilinen tuzaklar (çözüldü)**
- Su/sel düzlemi için `transparent` malzeme kullanma, görünmez oluyor. Opak `E.mat("#ffffff", {map: suDokusu})` kullan ve `noink` verme ki arkasındaki konturlar sızmasın. Su seviyesini karakterin boynuna ayarla.
- `st.lean` gövdede çubuk gibi bir hata çiziyor; kullanma.
- Aktöre kameraya dik `yaw` verme, kart yandan görünüp kayboluyor. Yaw'ı boş bırak.
- Zindan/gece sahneleri `"night"` ile çok karanlık kalıyor; `["night", "interior", 0.4]` karışımı kullan. Dramatik sahnede `["dramatic", "interior", 0.45]`.
- Yakın planda yan objeyi (tabela) kameraya çok yakın koyma; karakterle aynı derinliğe al, kamerayı geri çek.
- `S.bush(x, z, s)` üçüncü parametre sayıdır, obje değil.
- Ses sonradan gelirse (kullanıcı bir bölümü yeniden okur): eski sesi kelime bitişinden kes, 0,4 sn sessizlik ekle, yeni parçayı ekle. Yeni parçayı whisper ile zamanla, `words.json`'a ofsetle ekle ve sadece etkilenen kareleri sil-yeniden çiz. Kayıtta sözcük değişmişse (ör. "vardı" → "varmış") altyazıyı okunana uydur.
- Whisper: `pip install --break-system-packages faster-whisper`. Sesi ffmpeg ile 16 kHz f32 diziye çevirip numpy dizisi olarak ver; dosya yolu av sürümü yüzünden hata veriyor.
- Drive'a referansla yükleme sadece çalışma klasöründeki (pwd) dosyalarla ve küçük dosyalarla çalışıyor. 60 MB+ videoyu `SendUserFile` ile ver ve Drive'a kendisinin atmasını söyle. Teslim için CRF 21 kopya (~60 MB) üret.

## İmza: kullanıcının karikatür kolajı (her videonun giriş ve çıkışında)
Kullanıcı her videoda imza olarak kendi karikatür sticker'ını istiyor. Sticker girişte ve çıkışta, konuya ve temaya uygun bir aksesuarla kolajlanır. Yeni karikatür çizme; hazır sticker'ları kullan.
- **Nerede:** Google Drive › Claude › "Karikatur (imza stickerlari)" klasörü. Şeffaf PNG'ler: begendim (başparmak), dikkat (işaret parmağı yukarı), guc (yumruk), havali (güneş gözlüğü, beyaz gömlek), isaret-sana (izleyiciyi işaret, gülümseyen), kahve ("Kahve Şart!" kupa), kendinden-emin (kollar bağlı), kollar-bagli-ceket (kot ceket), laptop, mikrofon (tam boy, sahne), saskin (şişme mont), sessiz (şşş, parmak dudakta), yana-isaret.
- **İndirme:** Drive bağlayıcısıyla klasörü ara (`title contains 'Karikatur'`), gereken PNG'leri `download_file_content` ile indir, projede `assets/` klasörüne koy. Bulunamazsa kullanıcıdan sticker setini iste.
- **Poz seçimi:** Girişte konunun havasına uyan poz kullanılır: susturma/gizem → sessiz, uyarı/bilgi → dikkat, şaşkın gerçek → saskin, söyleşi/hikaye → mikrofon, ekonomi/teknoloji → laptop. Çıkışta yorum çağrısının yanında varsayılan isaret-sana ya da begendim kullanılır.
- **Tema aksesuarı:** Kodla çizilen kâğıt kesik görünümünde, sticker'ın üstüne/yanına konur. Örnekler: kral/diktatör → kâğıt taç; Osmanlı/tarih → kavuk ya da fes; ekonomi → hesap makinesi ya da boş cüzdan; hayvan/veteriner → stetoskop; bilim → deney tüpü; gece/gizem → fener. Yanında konuya uygun esprili bir rozet (chip) çıkar (ör. "şşş… burada sorun yok").
- **Yerleşim:** Girişte sticker sağ alt köşeden (x≈0.76, alt kenar 1.0, genişlik ~400 px), ilk ~5 saniyede girip çıkar. Kancayı ve ana karakteri örtmez. Çıkışta kapanış kartının altında soldan (x≈0.3, ~460 px) gelir. Altyazı bandına (y %60–70) binmez; rozet sol altta (y≈0.83) durur. Bantlar yüze ve ele değil, başın sol üst köşesine ve sağ omuza yapışır.
- **Ses:** Girişte `pop` + hafif `magic`, çıkarırken `swish`; çıkışta `whoosh`. Ekstra süre eklenmez, seslendirmenin üstüne bindirilir.

```js
const HOST = {}; // build() içinde: build'i async yap
// for (const n of ["sessiz", "isaret-sana"]) { const im = new Image(); im.src = "../assets/" + n + ".png"; await im.decode(); HOST[n] = im; }
function tape(g, x, y, ang, k) { g.save(); g.translate(x, y); g.rotate(ang); g.fillStyle = "rgba(245,232,200,.82)"; g.fillRect(-70 * k, -20 * k, 140 * k, 40 * k); g.strokeStyle = "rgba(120,100,60,.35)"; g.lineWidth = 2 * k; g.strokeRect(-70 * k, -20 * k, 140 * k, 40 * k); g.restore(); }
function paperCrown(g, cx, cy, wd, rot) { // tema aksesuarı örneği; diğerlerini aynı kâğıt-kesik stilde çiz
  g.save(); g.translate(cx, cy); g.rotate(rot); const s = wd / 200;
  g.beginPath(); g.moveTo(-100 * s, 40 * s); g.lineTo(-100 * s, -30 * s); g.lineTo(-60 * s, 5 * s); g.lineTo(-25 * s, -55 * s); g.lineTo(0, 0); g.lineTo(25 * s, -55 * s); g.lineTo(60 * s, 5 * s); g.lineTo(100 * s, -30 * s); g.lineTo(100 * s, 40 * s); g.closePath();
  g.fillStyle = "#ffcf4a"; g.fill(); g.lineWidth = 7 * s; g.strokeStyle = INK; g.stroke(); g.restore();
}
// t: girişten beri kare, dur: toplam kare. o: {x, bottom, width, rot, from: "right"|"left"|"bottom", accessory: (g, W, H, t) => {}}
function hostSticker(g, w, h, img, t, dur, o = {}) {
  if (!img || t < 0 || t > dur) return; const k = w / 1080;
  const inP = Math.min(1, t / 12), outP = Math.max(0, (t - (dur - 9)) / 9);
  const back = (x) => { const c = 1.7; return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2; };
  const e = back(inP) * (1 - outP * outP), W = (o.width || 400) * k, H = W * img.height / img.width;
  const off = (1 - e) * (o.from === "left" ? -w * 0.8 : o.from === "bottom" ? 0 : w * 0.8), offY = o.from === "bottom" ? (1 - e) * h * 0.5 : 0;
  g.save(); g.translate((o.x ?? 0.76) * w + off, (o.bottom ?? 1.0) * h + offY); g.rotate((o.rot ?? -0.06) + 0.025 * Math.sin(t / 9));
  g.shadowColor = "rgba(0,0,0,.45)"; g.shadowBlur = 26 * k; g.shadowOffsetX = 10 * k; g.shadowOffsetY = 14 * k;
  g.drawImage(img, -W / 2, -H, W, H); g.shadowColor = "transparent";
  if (o.accessory) o.accessory(g, W, H, t);   // ör. (g, W, H, t) => paperCrown(g, -W * 0.06, -H * 0.93, W * 0.5, -0.12)
  tape(g, -W * 0.33, -H * 0.9, -0.6, k * 0.8); tape(g, W * 0.42, -H * 0.36, 0.75, k * 0.8);
  g.restore();
}
// frame(): if (f >= 6 && f < 166) OV.push((g, w, h) => hostSticker(g, w, h, HOST.sessiz, f - 6, 160, { accessory: ... }));
//          if (f >= cikisKaresi) OV.push((g, w, h) => hostSticker(g, w, h, HOST["isaret-sana"], f - cikisKaresi, 200, { x: 0.3, width: 460, from: "left", rot: 0.05 }));
```
Uzun render'dan önce giriş ve çıkıştan birer kareyi kontak sayfasına ekle. Sticker'ın altyazıya, ana karaktere ya da kapanış kartına binmediğini kontrol et.

## Mimari (kiti düzenlemek için)
`engine/index.html` → `engine.js` (renderer, toon malzeme, renk → normal/derinlik → mürekkep+renk → alan derinliği → 2D altyazı katmanı; `window.renderFrame(f)`), `cast.js` (karakter + efekt çizimi, Canvas 2D), `paint.js` (boyalı dokular), `sets.js` (hazır setler). `tools/`: new_project, timing, audio, render (Playwright), sheet, finish. three.js r160 `vendor/` içinde (MIT). Font: Nunito (SIL OFL).
Mürekkep: derinlik sıçramasının yakın tarafına + normal kıvrımlarına çizilir; kartlar düz normal yazar, kendi konturları vardır. Alan derinliği: 40 örnekli, örnek başına bulanıklık testiyle (ön plan taşmaz).

Örnek proje: `kit/example/` (Mona Lisa, 35 sn, 15 çekim). Yeni `story.js` yazarken önce ona bak.

Teşekkür: çizgi-film-3D-short tekniğine ilham veren açık kaynak çalışma github.com/mromidev/claude-animated-shorts (MIT). Bu kitin kodu sıfırdan yazılmıştır.