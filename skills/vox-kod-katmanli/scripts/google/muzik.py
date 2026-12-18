import json,sys,base64,urllib.request
name,model,prompt=sys.argv[1],sys.argv[2],sys.argv[3]
body={"contents":[{"parts":[{"text":prompt}]}],"generationConfig":{"responseModalities":["AUDIO"]}}
req=urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",data=json.dumps(body).encode(),headers={"Content-Type":"application/json","x-goog-api-key":"dummy"})
try: d=json.load(urllib.request.urlopen(req,timeout=600))
except urllib.error.HTTPError as e: print("HTTP",e.code,e.read()[:500]); sys.exit()
for p in d["candidates"][0]["content"]["parts"]:
  if "inlineData" in p: open(name,"wb").write(base64.b64decode(p["inlineData"]["data"])); print(name,p["inlineData"]["mimeType"])
  elif "text" in p: print("text:",p["text"][:300])
