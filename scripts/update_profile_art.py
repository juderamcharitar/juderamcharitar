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
