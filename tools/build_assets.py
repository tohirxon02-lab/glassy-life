# web/index.html -> app/src/main/assets/index.html (local fonts, no Google Fonts)
import re
s=open('web/index.html',encoding='utf-8').read()
ff=''.join(f"@font-face{{font-family:Manrope;font-weight:{w};font-display:swap;src:url(fonts/manrope-latin-{w}-normal.woff2) format('woff2')}}\n" for w in (400,500,600,700,800))
ff+=''.join(f"@font-face{{font-family:Sora;font-weight:{w};font-display:swap;src:url(fonts/sora-latin-{w}-normal.woff2) format('woff2')}}\n" for w in (500,600,700))
a=re.sub(r'<link rel="preconnect"[^\n]*\n<link href="https://fonts.googleapis.com[^\n]*\n','',s).replace('<style>\n','<style>\n'+ff,1)
assert 'googleapis' not in a
open('app/src/main/assets/index.html','w',encoding='utf-8').write(a)
print('assets ok')
