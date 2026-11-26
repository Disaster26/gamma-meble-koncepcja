# skladanie index.html ze src.html + znak wykonawcy
import re
b=open(r'C:\Users\Admin\Downloads\Wylinka\strona\public\znak\badge.html',encoding='utf-8').read()
styl=re.search(r'<!-- Fragment do wklejenia.*?<style>(.*?)</style>',b,re.S).group(1).strip()
link=re.search(r'<footer class="stopka ciemna">.*?(<a class="wylinka-badge".*?</a>)',b,re.S).group(1)
link=link.replace('utm_source=przykladowa-firma.pl','utm_source=gamma-meble.pl')
s=open('src.html',encoding='utf-8').read().replace('%%BADGE_STYLE%%',styl).replace('%%BADGE_LINK%%',link)
open('index.html','w',encoding='utf-8',newline='\n').write(s)
print('ok',len(s))
