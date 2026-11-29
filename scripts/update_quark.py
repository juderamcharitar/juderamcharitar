"""Quark: permanent, conservative GitHub contribution XP."""
import os, json, datetime as dt, urllib.request, html, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
Q=ROOT/'quark'
CFG=json.loads((Q/'config.json').read_text())
def load(name,default):
    p=Q/name
    return json.loads(p.read_text()) if p.exists() else default
def save(name,value):
    (Q/name).write_text(json.dumps(value,indent=2,sort_keys=True)+'\n')
def evolve(xp):
    return max(i for i,s in enumerate(CFG['stages']) if xp>=s['xp'])+1
def streak(days):
    best=cur=0
    prev=None
    for day in sorted(k for k,v in days.items() if v>0):
        d=dt.date.fromisoformat(day)
        cur=cur+1 if prev and (d-prev).days==1 else 1
        best=max(best,cur);prev=d
    return best
def reconcile(state,days,repos,now):
    # Seed once: the published 446 is a legacy balance, not 446 invented events.
    # First successful calendar query establishes the deduplication baseline.
    ledger=dict(state.get('days',{}))
    old=int(state.get('xp',CFG['baseline_xp']))
    if not state.get('initialized'):
        xp=max(old,sum(days.values()))
        ledger.update(days)
    else:
        xp=old
        for day,n in days.items():
            previous=ledger.get(day,0)
            if n>previous:
                xp+=n-previous
                ledger[day]=n
    stage=evolve(xp)
    history=dict(state.get('history',{}))
    for i in range(1,stage+1):
        history.setdefault(str(i),None if not state.get('initialized') else now)
    best=max(state.get('best_streak',0),streak(ledger))
    repos_seen=sorted(set(state.get('repos',[]))|set(repos))
    criteria={'First Spark':xp>=1,'Century':xp>=100,'Half Millennium':xp>=500,'Millennium':xp>=1000,'Relentless':best>=7,'Unbroken':best>=30,'Architect':len(repos_seen)>=10,'Systems Builder':len(repos_seen)>=25,'Legendary':xp>=5000,'Transcendence':stage==10}
    ach=dict(state.get('achievements',{}))
    for name,passed in criteria.items():
        if passed: ach.setdefault(name,None if not state.get('initialized') else now)
    rare=dict(state.get('rare',{}))
    for name,r in CFG['rare_forms'].items():
        if xp>=r.get('xp',0) and best>=r.get('streak',0):
            rare.setdefault(name,None if not state.get('initialized') else now)
    return dict(initialized=True,xp=xp,stage=stage,days=ledger,history=history,achievements=ach,rare=rare,best_streak=best,repos=repos_seen)
def fetch():
    query="""query($login:String!){user(login:$login){contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{date contributionCount}}} commitContributionsByRepository(maxRepositories:100){repository{nameWithOwner isPrivate}}}}}"""
    req=urllib.request.Request('https://api.github.com/graphql',data=json.dumps({'query':query,'variables':{'login':CFG['login']}}).encode(),headers={'Authorization':'Bearer '+os.environ['GH_TOKEN'],'Content-Type':'application/json','User-Agent':'quark-profile'})
    with urllib.request.urlopen(req,timeout=30) as response: data=json.load(response)
    if data.get('errors'): raise RuntimeError('GitHub GraphQL query failed')
    c=data['data']['user']['contributionsCollection']
    cal=c['contributionCalendar']
    days={d['date']:d['contributionCount'] for w in cal['weeks'] for d in w['contributionDays']}
    if not days or sum(days.values())!=cal['totalContributions']: raise RuntimeError('Incomplete calendar')
    # Only public repository names are persisted. GitHub's user calendar excludes
    # commits attributed to github-actions[bot]; user-attributed bots are not distinguishable.
    repos=[r['repository']['nameWithOwner'] for r in c['commitContributionsByRepository'] if not r['repository']['isPrivate']]
    return days,repos
def dragon(stage,color):
    # Different anatomy, wing pairs, armor, horns and effects per stage.
    c=color
    if stage==1:
        return f'<g><ellipse cx="240" cy="210" rx="85" ry="116" fill="#142a42" stroke="{c}" stroke-width="4"/><path d="M240 106l-20 52 32 34-42 37 35 64" fill="none" stroke="{c}" stroke-width="5"/><ellipse cx="240" cy="210" rx="32" ry="40" fill="{c}" opacity=".55"><animate attributeName="opacity" values=".3;.9;.3" dur="3s" repeatCount="indefinite"/></ellipse></g>'
    # Full body side/front hybrid: stage-specific geometry.
    wings=['','', 'M190 205L112 136 130 229 180 254','M180 220L40 62 82 240 164 284','M180 220L18 28 65 170 40 245 165 286','M180 220L28 52 56 180 25 265 170 290','M180 220L12 15 76 132 30 240 156 297','M180 220L5 52 85 140 30 250 166 292','M180 220L10 12 64 170 20 254 165 292','M180 220L5 8 80 115 12 244 166 300']
    wing=wings[stage-1]
    g=[f'<g stroke="{c}" stroke-width="3" stroke-linejoin="round">']
    if stage>=7:
        g.append(f'<ellipse cx="240" cy="205" rx="205" ry="120" transform="rotate(-24 240 205)" fill="none" opacity=".4" stroke-dasharray="7 10"><animate attributeName="stroke-dashoffset" from="0" to="34" dur="4s" repeatCount="indefinite"/></ellipse>')
    if wing:
        for mirror in ['', ' transform="translate(480 0) scale(-1 1)"']:
            g.append(f'<g{mirror}><path d="{wing}Z" fill="#183450"/><path d="M180 220L80 150 135 245" fill="none" opacity=".7"/></g>')
    if stage>=8:
        for mirror in ['', ' transform="translate(480 0) scale(-1 1)"']:
            g.append(f'<path{mirror} d="M185 250L48 190 85 318 186 289Z" fill="#122b43" opacity=".85"/>')
    size=0.66 if stage==2 else .84 if stage==3 else 1
    g.append(f'<g transform="translate({240*(1-size)} {200*(1-size)}) scale({size})">')
    g.append('<path d="M245 282Q348 336 395 279T450 300" fill="none" stroke-width="16" stroke-linecap="round"/><path d="M245 282Q348 336 395 279T450 300" fill="none" stroke="#142d46" stroke-width="10"/>')
    g.append('<path d="M192 204L166 258 180 304 151 327 189 332 215 293 265 293 291 332 329 327 300 304 314 258 288 204Z" fill="#19344f"/>')
    g.append('<path d="M206 210L240 228 274 210 265 275 240 298 215 275Z" fill="#0f1f33"/>')
    horns=24 if stage==2 else 62 if stage<6 else 82
    g.append(f'<path d="M181 140L155 {140-horns} 205 112 275 112 325 {140-horns} 299 140 318 185 283 224 197 224 162 185Z" fill="#213d58"/>')
    g.append(f'<path d="M182 157l45 13-39 12ZM298 157l-45 13 39 12Z" fill="{c}" stroke="none"><animate attributeName="opacity" values="1;1;.15;1;1" keyTimes="0;.45;.48;.51;1" dur="7s" repeatCount="indefinite"/></path>')
    g.append('<path d="M207 196L240 208 273 196 263 220 217 220Z" fill="#091422"/>')
    if stage>=4:
        g.append(f'<path d="M240 115l-13 27 17-7-8 24 27-35-18 6 9-15Z" fill="{c}" stroke="none"/><path d="M95 92l-15 45 24-8-22 43M385 92l15 45-24-8 22 43" fill="none"><animate attributeName="opacity" values=".15;1;.15" dur="1.7s" repeatCount="indefinite"/></path>')
    if stage>=6:
        for x,y in [(240,252),(189,247),(291,247)]:
            g.append(f'<circle cx="{x}" cy="{y}" r="12" fill="{c}" opacity=".75"><animate attributeName="r" values="10;14;10" dur="2.5s" repeatCount="indefinite"/></circle>')
        g.append('<path d="M168 185L197 192 207 215M312 185L283 192 273 215M175 264L198 278M305 264L282 278" fill="none" stroke-width="5"/>')
    if stage>=9:
        g.append('<path d="M195 112L182 65 217 87 240 48 263 87 298 65 285 112Z" fill="#6c5421" stroke="#fbbf24"/>')
    if stage==10:
        for x,y in [(45,40),(435,48),(70,340),(410,350),(240,20),(130,70),(355,66)]:
            g.append(f'<path d="M{x-7} {y}h14M{x} {y-7}v14" stroke="#fff"><animate attributeName="opacity" values=".2;1;.2" dur="3s" repeatCount="indefinite"/></path>')
    g.append('</g></g>')
    return ''.join(g)
def svg(stage,xp=None,state=None):
    s=CFG['stages'][stage-1]; color=s['color']
    state=state or {}
    form=CFG.get('active_form')
    if form in state.get('rare',{}): color=CFG['rare_forms'][form]['color']
    esc=lambda v:html.escape(str(v))
    if xp is None:
        return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 420"><rect width="480" height="420" rx="16" fill="#081321"/>{dragon(stage,color)}<text x="240" y="390" fill="{color}" text-anchor="middle" font-family="monospace" font-size="20">{stage:02d} / {esc(s["name"])}</text></svg>'
    floor=s['xp']; target=CFG['stages'][stage]['xp'] if stage<10 else floor
    pct=(xp-floor)/(target-floor) if stage<10 else 1
    pct=max(0,min(1,pct))
    next_name=CFG['stages'][stage]['name'] if stage<10 else 'MAXIMUM EVOLUTION'
    progress='MAXIMUM EVOLUTION' if stage==10 else f'{target-xp:,} XP to {next_name}'
    marks=''.join(f'<rect x="{513+i*42}" y="302" width="34" height="27" rx="5" fill="{color if i<stage else "#22354a"}"/><text x="{530+i*42}" y="321" font-size="12" text-anchor="middle" fill="{ "#091422" if i<stage else "#9cb2c8"}">{i+1}</text>' for i in range(10))
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 390"><defs><radialGradient id="bg"><stop stop-color="#1a344c"/><stop offset="1" stop-color="#081321"/></radialGradient></defs><rect width="960" height="390" rx="18" fill="url(#bg)"/><rect x="1" y="1" width="958" height="388" rx="18" fill="none" stroke="#304b62"/><g transform="translate(0 8) scale(.99)">{dragon(stage,color)}</g><g font-family="monospace" fill="#dbeeff"><text x="513" y="42" font-size="14" fill="{color}">QUARK SYSTEM / ONLINE</text><text x="513" y="78" font-size="16">STAGE {stage:02d} / 10</text><text x="513" y="121" font-size="31" font-weight="bold" fill="{color}">{esc(s["name"].upper())}</text><text x="513" y="159" font-size="21">{xp:,} LIFETIME XP</text><text x="513" y="189" font-size="14">{esc(progress)}</text><rect x="513" y="213" width="412" height="10" rx="5" fill="#24384e"/><rect x="513" y="213" width="{412*pct:.1f}" height="10" rx="5" fill="{color}"/><text x="513" y="250" font-size="14">{pct*100:.1f}% / STAGE PROGRESS</text><text x="513" y="280" font-size="13">{len(state.get("achievements",{}))}/10 achievements · {state.get("best_streak",0)}d best streak</text>{marks}<text x="513" y="357" font-size="12" fill="#9cb2c8">PERMANENT XP / NO AUTOMATED BOT XP</text></g></svg>'
def render(state):
    art=Q/'artwork';art.mkdir(exist_ok=True)
    for i in range(1,11): (art/f'stage-{i:02d}.svg').write_text(svg(i))
    (ROOT/'assets'/'quark-dashboard.svg').write_text(svg(state['stage'],state['xp'],state))
def main():
    state=load('state.json',dict(initialized=False,xp=CFG['baseline_xp'],stage=evolve(CFG['baseline_xp'])))
    if '--render-only' not in sys.argv:
        days,repos=fetch()
        state=reconcile(state,days,repos,dt.datetime.now(dt.timezone.utc).isoformat())
        save('state.json',state)
        save('xp-ledger.json',state['days'])
        save('evolution-history.json',state['history'])
        save('achievements.json',state['achievements'])
    render(state)
if __name__=='__main__': main()
