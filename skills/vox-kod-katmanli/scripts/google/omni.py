import json,base64,urllib.request,sys,time
img,prompt,out=sys.argv[1],sys.argv[2],sys.argv[3]
b=base64.b64encode(open(img,'rb').read()).decode()
body={"model":"gemini-omni-1.1-flash","input":[{"type":"image","data":b,"mime_type":"image/jpeg"},{"type":"text","text":prompt}],
 "response_modalities":["video"],"generation_config":{"video_config":{"task":"image_to_video"}}}
def req(url,data=None,method="POST"):
  r=urllib.request.Request(url,data=json.dumps(data).encode() if data else None,method=method,headers={"Content-Type":"application/json","x-goog-api-key":"dummy"})
  return json.load(urllib.request.urlopen(r,timeout=900))
try: d=req("https://generativelanguage.googleapis.com/v1beta/interactions",body)
except urllib.error.HTTPError as e: print("HTTP",e.code,e.read()[:800].decode()); sys.exit(1)
def dump(d): print(json.dumps({k:(v if k!="outputs" else [{kk:(str(vv)[:120]) for kk,vv in o.items()} for o in v]) for k,v in d.items()})[:1500])
dump(d)
iid=d.get("id"); n=0
while d.get("status") in ("in_progress","pending","queued") and n<120:
  time.sleep(10); n+=1; d=req(f"https://generativelanguage.googleapis.com/v1beta/interactions/{iid}",method="GET")
dump(d)
for o in d.get("outputs",[]):
  if o.get("type")=="video":
    if o.get("data"): open(out,'wb').write(base64.b64decode(o["data"])); print("saved",out)
    elif o.get("uri"): print("URI",o["uri"])
