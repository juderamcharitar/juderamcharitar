import os,json,urllib.request,datetime
from pathlib import Path
query='query($login:String!){user(login:$login){contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{contributionCount date}}}}}}'
req=urllib.request.Request('https://api.github.com/graphql',data=json.dumps({'query':query,'variables':{'login':'juderamcharitar'}}).encode(),headers={'Authorization':'Bearer '+os.environ['GH_TOKEN'],'Content-Type':'application/json','User-Agent':'profile-art'})
data=json.load(urllib.request.urlopen(req))
cal=data['data']['user']['contributionsCollection']['contributionCalendar']
total=cal['totalContributions']
s=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 290"><rect width="960" height="290" rx="16" fill="#0b1321"/><g font-family="monospace" fill="#cbe9ff">',f'<text x="28" y="35" font-size="18">CONTRIBUTION CITY / {total} contributions</text>']
for i,w in enumerate(cal['weeks']):
 for j,d in enumerate(w['contributionDays']):
  n=d['contributionCount']; x=60+i*16-j*5; y=170+j*11-i*.65; h=min(72,n*5)
  s.append(f'<path d="M{x} {y-h} l9 -4 9 4 -9 4Z" fill="{ "#65c9ff" if n else "#25384b"}"/>')
  if n:s.append(f'<path d="M{x} {y-h} l9 4 v{h} l-9 -4Z" fill="#28699b"/><path d="M{x+9} {y-h+4} l9 -4 v{h} l-9 4Z" fill="#153d66"/>')
s.append('<text x="28" y="268" font-size="12">LAST YEAR / EACH BLOCK REPRESENTS ONE DAY</text></g></svg>')
Path('assets/activity-city-live.svg').write_text(''.join(s))
level=1 if total<100 else 2 if total<500 else 3 if total<1500 else 4
wings='<path d="M95 90 28 58 54 115 95 132 M165 90 232 58 206 115 165 132" fill="#256b9e" stroke="#72d7ff" stroke-width="3"/>' if level>=3 else ''
horns='<path d="M101 74 87 35 125 66 M159 74 173 35 135 66" fill="#b2dfff"/>' if level>=2 else ''
Path('assets/quark-live.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 220"><rect width="960" height="220" rx="16" fill="#0b1321"/><g transform="translate(20 5)">{wings}{horns}<rect x="85" y="65" width="90" height="90" rx="26" fill="#173e62" stroke="#72d7ff" stroke-width="3"/><rect x="105" y="92" width="12" height="18" rx="4" fill="#8deaff"/><rect x="143" y="92" width="12" height="18" rx="4" fill="#8deaff"/><path d="M119 126h22" stroke="#8deaff" stroke-width="3"/><path d="M103 155v15m54-15v15" stroke="#72d7ff" stroke-width="6"/></g><g font-family="monospace" fill="#cbe9ff"><text x="280" y="65" font-size="15" fill="#72d7ff">CODE COMPANION / QUARK</text><text x="280" y="112" font-size="32">EVOLUTION LEVEL {level}</text><text x="280" y="150" font-size="18">{total} contributions in the last year</text><text x="280" y="180" font-size="13">Activity-based evolution / refreshed weekly</text></g></svg>')
