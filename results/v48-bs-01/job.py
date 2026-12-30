import json,urllib.request,urllib.parse,re
h={"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36","Accept-Language":"zh-CN,zh;q=0.9,en;q=0.8"}
u="u=\"https://archive.org/advancedsearch.php?q=mediatype%3Amovies+AND+collection%3Afeature_films&fl%5B%5D=identifier&fl%5B%5D=title&fl%5B%5D=creator&fl%5B%5D=year&fl%5B%5D=downloads&rows=200&page=2&output=json\""
kw="AI"
try:
  d=json.loads(urllib.request.urlopen(urllib.request.Request(u,headers=h),timeout=45).read().decode("utf-8","ignore"))
  items=[{"id":x.get("identifier"),"title":x.get("title"),"author":x.get("creator"),"year":x.get("year"),"downloads":x.get("downloads"),"url":"https://archive.org/details/"+str(x.get("identifier"))} for x in ((d.get("response") or {}).get("docs") or [])]
  out={"lane":1,"domain":"video_archive","kw":kw,"url":u,"count":len(items),"items":items}
except Exception as e:
  out={"lane":1,"domain":"video_archive","kw":kw,"url":u,"count":0,"error":str(e)[:200],"items":[]}
json.dump(out,open("BLINDSPOT_SHARD.json","w"),ensure_ascii=False)
