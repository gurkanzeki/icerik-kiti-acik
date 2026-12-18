import json,sys,base64,urllib.request,time,os,concurrent.futures as cf
STYLE=("Vox-documentary style editorial mixed-media collage diorama: layered torn paper cut-outs with rough hand-torn deckled white edges and visible paper fibers, "
"halftone-printed archival black-and-white 1910s-1930s photographs cut out and pasted as elements, aged sepia newsprint, cream cardstock and kraft paper layers "
"stacked in real depth casting soft shadows, masking-tape strips, a real handmade tabletop paper diorama photographed with a 50mm lens and shallow depth of field, "
"cinematic warm side light, palette of sepia, ink black, oxblood red and faded teal, subtle film grain, museum-quality, extremely detailed. "
"ABSOLUTELY NO readable text, no letters, no words, no numbers, no captions, no logos, no signatures anywhere — any printed matter is illegible blur.")
NEG=" Keep the upper third of the frame a calm, mostly empty aged-paper area (negative space for titles)."
PROP=("A single handmade 3D paper-craft object built from aged newsprint, sepia cardstock and halftone archival photo paper with torn deckled edges, "
"tabletop miniature, soft studio light, isolated and centered on a flat pure chroma-key green (#00FF00) background, no floor, no cast shadow on the background, "
"nothing else in frame, no text, no letters, no numbers.")
J=json.load(open('istemler.json'))
def gen(item):
  name,ar,size,prompt=item
  out=f"gorsel/{name}.png"
  if os.path.exists(out): return name+" var"
  body={"contents":[{"parts":[{"text":prompt}]}],"generationConfig":{"responseModalities":["IMAGE"],"imageConfig":{"aspectRatio":ar,"imageSize":size}}}
  for k in range(6):
    try:
      req=urllib.request.Request("https://generativelanguage.googleapis.com/v1beta/models/gemini-3-pro-image:generateContent",
        data=json.dumps(body).encode(),headers={"Content-Type":"application/json","x-goog-api-key":"dummy"})
      d=json.load(urllib.request.urlopen(req,timeout=400))
      for p in d["candidates"][0]["content"]["parts"]:
        if "inlineData" in p: open(out,"wb").write(base64.b64decode(p["inlineData"]["data"])); return name+" ok"
      err="no image"
    except urllib.error.HTTPError as e: err=f"HTTP {e.code} {e.read()[:150]}"
    except Exception as e: err=repr(e)[:150]
    time.sleep(15*(k+1))
  return name+" FAIL "+err
items=[]
for n,p in J["sahne"].items(): items.append((n,"9:16","4K",f"SCENE: {p}{NEG} {STYLE}"))
for n,p in J["sayfa"].items(): items.append((n,"9:16","4K",p))
for n,p in J["obje"].items(): items.append((n,"1:1","2K",f"OBJECT: {p}. {PROP}"))
sel=sys.argv[1:]
if sel: items=[i for i in items if i[0] in sel]
with cf.ThreadPoolExecutor(6) as ex:
  for r in ex.map(gen,items): print(r,flush=True)
