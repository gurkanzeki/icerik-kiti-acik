# Meta'da 3D kâğıt obje ve insan üretimi (yeşil perde)

Ben bunları **kesip (chroma key), derinliğe ve sahneye yerleştiriyorum**: z-derinlik, paralaks kamera, temas gölgesi,
giriş animasyonu (düşme / dönerek gelme / kayma), yürüyenlerde adım zıplaması, durağanlarda nefes-salınım.

## Kurallar (yeşil perde bozulmasın diye)
- Görsel: **dikey 9:16**, tek obje/kişi, **tam ortada, tamamı kadrajda (ayaklar dahil)**, arka plan **düz saf yeşil #00FF00**,
  zemin yok, gölge yok, başka hiçbir şey yok.
- Video (hareketli olanlar): aynı görseli Meta'da **Animate**; kamera **tamamen sabit**, arka plan **değişmeden yeşil**,
  figür **yerinde** hareket etsin (yürüme döngüsü, sallanma) — kadrajdan çıkmasın. 4–10 sn yeter; döngüyü ben yaparım.
- Dosya adı: `obje_ad.png` (sabit) / `obje_ad.mp4` (hareketli).

## Ortak görsel kuyruğu (her promptun sonuna)
```
Handmade 3D paper-craft figure built from aged newsprint, sepia cardstock and halftone archival 1910s photo paper with hand-torn deckled edges, soft studio light, centered, whole figure visible head to feet, isolated on a completely flat solid pure chroma-key green (#00FF00) background, no floor, no cast shadow, no other objects, no text, no letters. Vertical 9:16.
```
## Ortak video kuyruğu
```
Locked-off static camera, the camera does not move at all. The flat pure green background stays completely unchanged, no shadows, no floor appears. The figure stays centered in frame and never leaves it. Subtle paper stop-motion feel. No text, no new objects.
```

---

## İNSANLAR (hareketli → video)
### insan_osmanli_asker — yürüyen Osmanlı askeri
Görsel: `A full-body cut-out halftone photo figure of a 1914 Ottoman infantry soldier in a khaki uniform and a cloth kabalak helmet, rifle on shoulder, mid-stride walking pose facing right, mounted on cardboard like a paper puppet.` + kuyruk
Video: `The soldier walks in place in a steady marching loop, legs and arms swinging, rifle bobbing slightly.` + video kuyruğu

### insan_gocmen_kadin — bohçalı göçmen kadın
Görsel: `A full-body cut-out halftone photo figure of an Ottoman Balkan refugee woman in a headscarf and long dark dress carrying a cloth bundle on her back, walking pose facing right.` + kuyruk
Video: `The woman walks in place slowly and wearily, the bundle swaying.` + video kuyruğu

### insan_alman_denizci — fesli Alman denizci
Görsel: `A full-body cut-out halftone photo figure of a 1914 sailor with a European face wearing a red fez and a navy sailor uniform, standing, hands behind his back.` + kuyruk
Video: `The sailor shifts his weight, adjusts his fez with one hand, then looks to the side.` + video kuyruğu

### insan_pasa — fesli devlet adamı (yüzü belirsiz, kimseye benzemeyen)
Görsel: `A full-body cut-out halftone photo figure of an anonymous Ottoman statesman in a red fez and dark frock coat holding a folded paper, standing in profile, face partly in shadow, not resembling any real person.` + kuyruk
Video: `The man slowly raises the folded paper and lowers it, breathing gently.` + video kuyruğu

### insan_kalabalik — alkışlayan küçük kalabalık
Görsel: `A small group of five cut-out halftone photo figures of 1914 Istanbul townspeople in fezzes and headscarves cheering with raised hands, standing together.` + kuyruk
Video: `The group cheers and waves their hands in a loop.` + video kuyruğu

## OBJELER (sabit → sadece görsel, ben canlandırırım)
### obje_fes — kırmızı fes
`A single red Ottoman fez with a black tassel, made of red felt-textured paper.` + kuyruk
### obje_zar — fildişi zar
`A single large ivory die with black pips, slightly worn paper texture.` + kuyruk
### obje_zirhli — kâğıt zırhlı maketi (yandan)
`A grey paper-craft 1914 dreadnought battleship model seen exactly from the side, flat bottom, small red flag.` + kuyruk (bu objede "head to feet" yerine "whole ship visible")
### obje_telgraf — mühürlü telgraf
`A folded old telegram paper with a red wax seal.` + kuyruk
### obje_bagis_kutusu — bağış kutusu
`A small wooden donation box with a coin slot and a little battleship drawing on the front.` + kuyruk
### obje_madalya — kırık madalya
`A cracked bronze military medal on a faded red ribbon.` + kuyruk

## Hareketli obje (isteğe bağlı → video)
### obje_gemi_dalga — dalgada sallanan gemi
Görsel: obje_zirhli. Video: `The paper battleship rocks gently up and down as if on waves, smoke puffs from its funnels.` + video kuyruğu
