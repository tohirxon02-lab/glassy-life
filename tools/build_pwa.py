# web/index.html -> docs/ (GitHub Pages PWA for iPhone): local fonts, manifest, service worker, iOS meta
import re, os, json, glob
VER='1.2.0'
s=open('web/index.html',encoding='utf-8').read()
ff=''.join(f"@font-face{{font-family:Manrope;font-weight:{w};font-display:swap;src:url(fonts/manrope-latin-{w}-normal.woff2) format('woff2')}}\n" for w in (400,500,600,700,800))
ff+=''.join(f"@font-face{{font-family:Sora;font-weight:{w};font-display:swap;src:url(fonts/sora-latin-{w}-normal.woff2) format('woff2')}}\n" for w in (500,600,700))
s=re.sub(r'<link rel="preconnect"[^\n]*\n<link href="https://fonts.googleapis.com[^\n]*\n','',s)
s=s.replace('<meta name="viewport" content="width=device-width,initial-scale=1">','<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">')
head='''<script>window.GL_PWA=true</script>
<link rel="manifest" href="manifest.webmanifest">
<meta name="theme-color" content="#060A17">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<meta name="apple-mobile-web-app-title" content="Glassy Life">
<link rel="apple-touch-icon" href="icons/apple-touch-icon.png">
<link rel="icon" type="image/png" sizes="192x192" href="icons/icon-192.png">
'''
s=s.replace('<style>\n',head+'<style>\n'+ff,1)
s=s.replace('</body>',"<script>if('serviceWorker' in navigator)addEventListener('load',()=>navigator.serviceWorker.register('sw.js').catch(()=>{}))</script>\n</body>")
assert 'googleapis' not in s and 'GL_PWA' in s
open('docs/index.html','w',encoding='utf-8').write(s)
json.dump({"name":"Glassy Life","short_name":"Glassy Life","description":"Vazifalar, Pomodoro fokus, odatlar va mukofotlar — bitta chiroyli ilovada","lang":"uz","start_url":"./","scope":"./","display":"standalone","orientation":"any","background_color":"#060A17","theme_color":"#060A17","categories":["productivity"],
 "icons":[{"src":"icons/icon-192.png","sizes":"192x192","type":"image/png"},{"src":"icons/icon-512.png","sizes":"512x512","type":"image/png"},{"src":"icons/maskable-512.png","sizes":"512x512","type":"image/png","purpose":"maskable"}]},open('docs/manifest.webmanifest','w',encoding='utf-8'),ensure_ascii=False,indent=1)
files=['./','index.html','manifest.webmanifest']+['fonts/'+os.path.basename(p) for p in sorted(glob.glob('docs/fonts/*.woff2'))]+['icons/'+os.path.basename(p) for p in sorted(glob.glob('docs/icons/*.png'))]
open('docs/sw.js','w').write(f'''// Glassy Life service worker — oflayn ishlash
const CACHE='glassy-life-{VER}';
const FILES={json.dumps(files)};
self.addEventListener('install',e=>{{e.waitUntil(caches.open(CACHE).then(c=>c.addAll(FILES)).then(()=>self.skipWaiting()))}});
self.addEventListener('activate',e=>{{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==CACHE).map(k=>caches.delete(k)))).then(()=>self.clients.claim()))}});
self.addEventListener('fetch',e=>{{
  const r=e.request;if(r.method!=='GET'||new URL(r.url).origin!==location.origin)return;
  if(r.mode==='navigate'){{  // yangilanishni olish uchun avval tarmoq, internet bo'lmasa kesh
    e.respondWith(fetch(r).then(res=>{{const c=res.clone();caches.open(CACHE).then(k=>k.put('index.html',c));return res}}).catch(()=>caches.match('index.html')));return}}
  e.respondWith(caches.match(r).then(m=>m||fetch(r).then(res=>{{const c=res.clone();caches.open(CACHE).then(k=>k.put(r,c));return res}})));
}});
''')
print('pwa ok',len(files),'files')
