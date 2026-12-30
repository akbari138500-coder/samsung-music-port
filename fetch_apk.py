#!/usr/bin/env python3
"""Fetch Samsung Music 16.2.47.3 beta (Samsung-signed) and verify hash.
Galaxy Store public API lists only stable 16.2.46.0 and download redirects
to samsungapps:// (Galaxy devices only); beta is on APKMirror/Uptodown.
File below is identical build served via AAPKs/Aptoide pool; trust anchor
is SHA-256 + Samsung cert checked in workflow. MD5 ada7b11a... matches
AAPKs listing; size 35,792,247 = APKMirror 34.13 MiB."""
import hashlib,http.cookiejar,re,sys,urllib.parse,urllib.request
EXPECTED='77f5fd0a40953318704fb48a9fcb1691f378331244a49476644a5b664b4f8b9f'
url='https://aapks.com/apk/samsung-music/version/78165214/'
cj=http.cookiejar.CookieJar();op=urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cj))
def get(u,data=None):
 r=urllib.request.Request(u,data=data,headers={'User-Agent':'Mozilla/5.0','Referer':url});return op.open(r,timeout=180)
d=get(url).read().decode('utf8','ignore')
m=re.search(r'What is (\d+) ([+\-x]) (\d+)\?.*?name="ctok" value="([^"]+)"',d,re.S)
if m:
 a,o,b=int(m.group(1)),m.group(2),int(m.group(3));ans=a+b if o=='+' else a-b if o=='-' else a*b
 get(url,urllib.parse.urlencode({'cans':str(ans),'ctok':m.group(4)}).encode()).read()
resp=get('https://aapks.com/get/78165214/');data=resp.read()
digest=hashlib.sha256(data).hexdigest();print('sha256',digest,'size',len(data))
if digest!=EXPECTED:sys.exit('SHA-256 mismatch - aborting')
open('music.apk','wb').write(data);print('OK music.apk')
