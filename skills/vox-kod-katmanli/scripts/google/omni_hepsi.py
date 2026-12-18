import json,base64,urllib.request,sys,os,time,concurrent.futures as cf
from PIL import Image
STY=" Handmade paper-craft diorama brought to life in subtle stop-motion style; cut-paper elements move gently, paper dust floats in warm light. Keep the upper third calm and empty. Vertical framing. About 10 seconds. AUDIO: matching quiet ambience and paper sounds, no voice, no music. NEGATIVE: readable text, letters, numbers, symbols, morphing faces, photorealism."
M={
 1:("s01_fatura","Slow push-in toward the wax-sealed envelope and bond stack; the brass lamp light flickers softly, the red string slightly sways, a bond certificate edge lifts in a draft."),
 2:("s02_iki_savas","Smoke from the burning invoice curls upward and drifts across both halves; the trench soldiers shift slightly, embers glow at the paper edge; slow upward tilt."),
 3:("s03_aynali_salon","The paper diplomats slowly turn toward the treaty table, the chandeliers sway gently, foil mirrors shimmer with moving reflections; slow dolly forward down the hall."),
 4:("s04_antlasma","An unseen hand slowly tears the jagged piece off the paper map of Germany; the long shadows of standing figures lean over the treaty; candle-like light flickers; slow push-in to the pen."),
 5:("s05_somurge_ordu","Colony shapes peel off the paper world map and flutter away like leaves; the row of tiny soldiers shrinks back; a few gold coins slide off the pile; slow pan right."),
 6:("s06_hali","The paper broom sweeps crumpled documents, the medal and cracked crown under the lifted rug corner, then the rug corner slowly falls back down; lamp light dims slightly."),
 7:("s07_brandenburg","Columns of paper soldiers march slowly through the Brandenburg Gate toward camera, the halftone crowd waves, grey paper clouds drift; slow push-in."),
 8:("s08_hancer","The red side light pulses slowly, the soldier's long shadow stretches and trembles on the newspaper floor, torn paper scraps drift; ominous slow push-in on the dagger."),
 9:("s09_ruhr","Paper smokestacks puff slow grey cut-paper smoke, soldiers stand guard with subtle breathing motion, idle workers shift their weight; slow pan left."),
 11:("s11_isizler","The queue of paper unemployed men inches forward slowly, rain streaks of cellophane fall, foil puddles ripple with reflections; slow push-in along the queue."),
 12:("s12_ren","A column of paper soldiers marches steadily across the bridge, the tissue-paper Rhine ripples, dawn light grows warmer behind the cathedral; slow dolly-in."),
 13:("s13_kum_saati","Sand trickles steadily through the paper hourglass, the pocket watch hands tick, crumpled telegrams tremble, nervous light flickers; slow tense push-in."),
 14:("s14_munih","The paper figure lifts the small sheet of paper higher, the crowd cheers and waves, propellers of the paper airliner turn slowly, overcast clouds drift; gentle push-in."),
 16:("s16_takvim","Calendar pages tear off one by one and fly away in a swirl, paper tanks roll slowly across the torn map, smoke columns rise; slow push-in toward the map."),
 17:("s17_final","Papers slowly spill out from under the bulging rug, the mound breathes and grows, the envelope on top slides slightly, the lamp light dims; slow pull-back."),
}
def one(i):
  n,mv=M[i]; out=f"omni/o{i}.mp4"
  if os.path.exists(out): return f"{i} var"
  jp=f"omni/{n}.jpg"
  Image.open(f"gorsel/{n}.png").convert("RGB").resize((1440,2580),Image.LANCZOS).save(jp,quality=92)
  b=base64.b64encode(open(jp,'rb').read()).decode()
  body={"model":"gemini-omni-1.1-flash","input":[{"type":"image","data":b,"mime_type":"image/jpeg"},{"type":"text","text":mv+STY}],
        "response_modalities":["video"],"generation_config":{"video_config":{"task":"image_to_video"}}}
  for k in range(4):
    try:
      r=urllib.request.Request("https://generativelanguage.googleapis.com/v1beta/interactions",data=json.dumps(body).encode(),headers={"Content-Type":"application/json","x-goog-api-key":"dummy"})
      d=json.load(urllib.request.urlopen(r,timeout=900))
      for st in d.get("steps",[]):
        for c in st.get("content",[]) or []:
          if c.get("type")=="video": open(out,'wb').write(base64.b64decode(c["data"])); return f"{i} ok"
      err="video yok "+str(d.get("status"))
    except urllib.error.HTTPError as e: err=f"HTTP {e.code} {e.read()[:200]}"
    except Exception as e: err=repr(e)[:200]
    time.sleep(20*(k+1))
  return f"{i} FAIL {err}"
ids=[int(x) for x in sys.argv[1:]] or list(M)
with cf.ThreadPoolExecutor(5) as ex:
  for r in ex.map(one,ids): print(r,flush=True)
