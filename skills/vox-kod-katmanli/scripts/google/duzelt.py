import json
d=json.load(open('anlatim.json'))
fix={"Versaillesarayı.":"Versay Sarayı.","Versaysarayı.":"Versay Sarayı.","Ewert,":"Ebert,","Ewert":"Ebert,","ruhru":"Ruhr'u","ekmeye":"ekmeğe","Rennes'e":"Ren'e","Münich.":"Münih.","Versailles":"Versay","Maréchal":"Mareşal","%37'ye":"yüzde 37'ye","%37'e":"yüzde 37'ye","çağırılmadı":"çağrılmadı","çağırıldı.":"çağrıldı.","kağıt":"kâğıt","kağıtla":"kâğıtla","at":"ad","hiçbir":"\"Hiçbir","Zamanımız":"\"Zamanımız","barış.":"barış.\"","hayatımın":"\"Hayatımın","saatiydi":"saatiydi\""}
for b in d['blocks']:
  out=[]
  for w in b['words']:
    w[0]=fix.get(w[0],w[0])
    if out and out[-1][0]=="%2" and w[0].startswith(","): out[-1]=["yüzde 2,6'sını",out[-1][1],w[2]]; continue
    if out and out[-1][0]=="ateş" and w[0]=="kes.": out[-1]=["ateşkes.",out[-1][1],w[2]]; continue
    out.append(w)
  b['words']=out; b['text']=' '.join(w[0] for w in out)
json.dump(d,open('anlatim.json','w'),ensure_ascii=False,indent=1)
for i,b in enumerate(d['blocks']): print(i+1,b['text'])
