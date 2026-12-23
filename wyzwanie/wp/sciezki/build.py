import re,sys
d='/home/user/JunoAI-Influencer/wyzwanie/wp/'
def sw(src,pat,new,out):
    s=open(d+src,encoding='utf-8').read(); n=len(re.findall(pat,s,flags=re.S)); assert n==1,(src,n)
    open(out,'w',encoding='utf-8').write(re.sub(pat,lambda m:new,s,flags=re.S))
sw('twoj-ruch-dzien-5.txt',r'<section class="section next5">.*?</section>',open(d+'sciezki/sciezki.html',encoding='utf-8').read(),sys.argv[1]+'/d5.html')
z=open(d+'twoj-ruch-zapisy.txt',encoding='utf-8').read()
sw('twoj-ruch-zapisy.txt',r'<section class="section why" id="szachy">.*?</section>',open(d+'sciezki/szachy.html',encoding='utf-8').read(),sys.argv[1]+'/z.html')
