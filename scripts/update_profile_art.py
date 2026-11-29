import os,json,urllib.request,datetime
from pathlib import Path
query='query($login:String!){user(login:$login){contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{contributionCount date}}}}}}'
req=urllib.request.Request('https://api.github.com/graphql',data=json.dumps({'query':query,'variables':{'login':'juderamcharitar'}}).encode(),headers={'Authorization':'Bearer '+os.environ['GH_TOKEN'],'Content-Type':'application/json','User-Agent':'profile-art'})
data=json.load(urllib.request.urlopen(req))
cal=data['data']['user']['contributionsCollection']['contributionCalendar']
total=cal['totalContributions']
s=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 290"><defs><linearGradient id="night" x2="1" y2="1"><stop stop-color="#06101e"/><stop offset="1" stop-color="#173754"/></linearGradient></defs><rect width="960" height="290" rx="16" fill="url(#night)"/><g font-family="monospace" fill="#cbe9ff">',f'<text x="28" y="35" font-size="18">CONTRIBUTION CITY / {total} contributions</text>']
for i,w in enumerate(cal['weeks']):
 for j,d in enumerate(w['contributionDays']):
  n=d['contributionCount']; x=60+i*16-j*5; y=170+j*11-i*.65; h=min(72,n*5)
  s.append(f'<path d="M{x} {y-h} l9 -4 9 4 -9 4Z" fill="{ "#9aeaff" if n else "#263d51"}"/>')
  if n:s.append(f'<path d="M{x} {y-h} l9 4 v{h} l-9 -4Z" fill="#347da9"/><path d="M{x+9} {y-h+4} l9 -4 v{h} l-9 4Z" fill="#163d64"/>')
s.append('<text x="28" y="268" font-size="12">LAST YEAR / DAILY ACTIVITY / HEIGHT CAPPED FOR LEGIBILITY</text></g></svg>')
Path('assets/v2-city.svg').write_text(''.join(s))
level=1 if total<100 else 2 if total<500 else 3 if total<1500 else 4
target=[100,500,1500,3000][level-1]
floor=[0,100,500,1500][level-1]
progress=590*min(1,max(0,(total-floor)/(target-floor)))
status='Maximum milestone reached' if total>=3000 else str(max(0,target-total))+' contributions to '+('elite milestone' if level==4 else 'next evolution')
dragon='<path d="M37 94 12 45 68 67 87 99M223 94 248 45 192 67 173 99" fill="#164870" stroke="#70cfff" stroke-width="2" opacity=".85"/><path d="M95 62 82 22 115 48 145 48 178 22 165 62 185 96 172 133 151 150 109 150 88 133 75 96Z" fill="#213c58" stroke="#83dfff" stroke-width="3"/><path d="M90 87l31 10-24 10ZM170 87l-31 10 24 10Z" fill="#71f0ff"/><path d="M109 116l21 13 21-13-7 25h-28Z" fill="#0b1829" stroke="#78b7da"/><path d="M112 150l-8 21m44-21 8 21M172 133q55 5 43 42" stroke="#72d7ff" fill="none" stroke-width="5" stroke-linecap="round"/><path d="M130 53v25" stroke="#bbdfff" stroke-width="3"/>'
if level==1:
 dragon=dragon.replace('opacity=".85"','opacity=".25"')
if level>=3:
 dragon+='<path d="M37 94 4 25 68 47 87 99M223 94 256 25 192 47 173 99" fill="none" stroke="#72d7ff" stroke-width="3"/>'
if level>=4:
 dragon+='<path d="M108 39 117 12 130 31 143 12 152 39" fill="none" stroke="#d8b4ff" stroke-width="4"/>'
Path('assets/v2-quark.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 220"><rect width="960" height="220" rx="16" fill="#0b1321"/><g transform="translate(20 10)">{dragon}</g><g font-family="monospace" fill="#cbe9ff"><text x="280" y="65" font-size="15" fill="#72d7ff">QUARK / CYBER DRAGON</text><text x="280" y="112" font-size="32">EVOLUTION LEVEL {level}</text><text x="280" y="150" font-size="18">{total} contributions in the last year</text><text x="280" y="180" font-size="13">{status}</text><rect x="280" y="190" width="590" height="6" rx="3" fill="#293d52"/><rect x="280" y="190" width="{progress}" height="6" rx="3" fill="#72d7ff"/></g></svg>')
