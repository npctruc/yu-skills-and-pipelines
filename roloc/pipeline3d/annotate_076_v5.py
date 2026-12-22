#!/usr/bin/env python3
"""076 v5 fixes from qc-v4-issues.md. Idempotent-ish: rewrites staging/shots/subtitles."""
import json, os, re
SRC = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(SRC, 'episodes', '076.json')
ep = json.load(open(path))

def dialogue_subtitles(narration):
    # "Nam: “...” Gương: “...” <action description>" -> timed dialogue cues only
    cues = []
    parts = re.split(r'(?=(?:Nam|Linh|Mẹ|Ông Tư|Gương(?: tiệm)?):)', narration)
    for part in parts:
        m = re.match(r'([^:]{1,14}):\s*“?([^”!?.]+[!?.])', part.strip())
        if m: cues.append(f"{m.group(1).strip()}: {m.group(2).strip()}")
    if not cues:
        return [{'at': 0.0, 'text': narration[:60]}]
    ats = [0.0, 0.42, 0.72][:len(cues)]
    return [{'at': a, 'text': t} for a, t in zip(ats, cues)]

# shot patterns: varied, no punch-zoom insert, cast+prop readable
PATTERNS = [
    [('wide',0),('medium',0),('close_prop',0),('medium',1),('close_face',0),('wide',0)],
    [('medium',0),('wide',0),('close_prop',0),('over_shoulder',0),('medium',0),('wide',0)],
    [('wide',0),('close_prop',0),('medium',0),('medium',1),('close_prop',0),('wide',0)],
    [('medium',1),('medium',0),('close_prop',0),('wide',0),('close_face',1),('medium',0)],
]
FRACS = [(0,.18),(.18,.24),(.42,.22),(.64,.16),(.8,.12),(.92,.08)]

for i, s in enumerate(ep['scenes']):
    s.pop('ruleCard', None)
    s['handheld'] = False
    s['subtitles'] = dialogue_subtitles(s['narration'])
    s['subtitle'] = s['subtitles'][0]['text']
    pat = PATTERNS[i % 4]
    s['shots'] = [{'preset': p, 'target': min(t, len(s['chars'])-1),
                   'at_frac': a, 'dur_frac': d} for (p, t), (a, d) in zip(pat, FRACS)]
    if s.get('event'):
        s['event']['label'] = ''  # one sign only

def ch(s, who): return next(c for c in s['chars'] if c['who'] == who)
S = ep['scenes']
# S1 contact + proud readable
ch(S[0],'nam').update(x=0.8, z=-1.5, ry=0.42, expr='proud', exprAt=0.45, expr2='shock')
ch(S[0],'linh').update(x=-1.35, z=-1.9, ry=0.25)
# S2 vui -> scared contrast
ch(S[1],'linh').update(x=0.75, z=-1.5, ry=0.4, expr='laugh', exprAt=0.45, expr2='scared')
ch(S[1],'nam').update(x=-1.5, z=-2.0, ry=0.3)
# S3 hands at cloth, cast in frame
ch(S[2],'ongTu').update(x=0.72, z=-1.45, ry=0.45)
ch(S[2],'nam').update(x=-1.15, z=-1.85, ry=0.3)
ch(S[2],'linh').update(x=-2.15, z=-2.4, ry=0.3)
# S4 both pull cloth
ch(S[3],'me').update(x=0.15, z=-1.45, ry=0.4, expr='determined')
ch(S[3],'nam').update(x=1.3, z=-1.7, ry=0.25, expr='determined')
# S5 actually walk past row
ch(S[4],'linh').update(x=-2.7, z=-1.35, toX=-0.7, toZ=-1.35)
ch(S[4],'nam').update(x=-3.6, z=-2.0, toX=-1.7, toZ=-2.0)
S[4]['event'].update(x=1.1)
# S6 raised hand clear
ch(S[5],'nam').update(x=0.35, z=-1.45, ry=-0.12, lookAtEvent=False)
ch(S[5],'linh').update(x=-1.5, z=-1.95, ry=0.3)
# S7 hand on dress (dress at mirror x-1.35=0.7)
ch(S[6],'me').update(x=-0.25, z=-1.4, ry=0.45, expr='smile', exprAt=0.45, expr2='angry')
ch(S[6],'linh').update(x=-1.95, z=-2.1, ry=0.3)
# S8
ch(S[7],'linh').update(x=0.7, z=-1.5, ry=0.42)
ch(S[7],'nam').update(x=-1.45, z=-2.0, ry=0.3)
# S9 turn away readable
ch(S[8],'nam').update(x=0.35, z=-1.35, ry=-0.55)
ch(S[8],'ongTu').update(x=-1.7, z=-1.8, ry=0.45)
# S10 kneel at shore, tense, no smiling closeup
ch(S[9],'linh').update(x=-0.85, z=-0.75, ry=0.3, expr='scared')
ch(S[9],'nam').update(x=0.35, z=-0.85, ry=0.2, expr='scared')
S[9]['event'].update(x=0.9, z=-2.35, scale=1.35)
S[9]['shots'] = [{'preset':p,'target':t,'at_frac':a,'dur_frac':d}
                 for (p,t),(a,d) in zip([('wide',0),('medium',0),('close_prop',0),('medium',1),('medium',0),('wide',0)], FRACS)]
# S11 march actually moves left->right, arrows big
ch(S[10],'nam').update(x=-2.5, z=-1.4, toX=-0.5, toZ=-1.4)
ch(S[10],'linh').update(x=-3.3, z=-2.2, ry=0.3)
# S12 real hug, mother concerned
ch(S[11],'me').update(x=-0.25, z=-1.55, ry=0.55, expr='sad')
ch(S[11],'linh').update(x=0.72, z=-1.65, ry=-0.35)
# S13 idea visible in medium shots
ch(S[12],'ongTu').update(x=-1.3, z=-1.6, ry=0.3)
ch(S[12],'nam').update(x=0.35, z=-1.85, ry=0.25)
ch(S[12],'linh').update(x=1.75, z=-2.45, ry=0.1)
# S14 continuity: uncover the covered mirror on screen
S[13]['event'].update(mode='uncover', clothColor=8014494)
ch(S[13],'nam').update(x=0.72, z=-1.5, ry=0.42, expr='sad', exprAt=0.5, expr2='laugh')
ch(S[13],'linh').update(x=-1.45, z=-2.0, ry=0.3)
# S15 mic in hand at mouth
ch(S[14],'linh').update(x=-0.1, z=-1.45, ry=0.35)
S[14]['micX'] = 0.28
ch(S[14],'nam').update(x=-1.85, z=-2.15, ry=0.3)
# S16 scared avoidance
ch(S[15],'me').update(x=-2.25, z=-1.8, ry=0.45)
ch(S[15],'nam').update(x=-0.95, z=-1.5, ry=0.35, expr='scared')
ch(S[15],'linh').update(x=0.25, z=-1.65, ry=0.3, expr='scared')
ch(S[15],'ongTu').update(x=1.35, z=-2.35, ry=0.15)
# S17/S18 cast spread, mirror in frame
ch(S[16],'nam').update(x=-0.75, z=-1.5, ry=0.4)
ch(S[16],'linh').update(x=0.35, z=-1.65, ry=0.3)
ch(S[17],'linh').update(x=-0.95, z=-1.5, ry=0.3)
ch(S[17],'nam').update(x=0.3, z=-1.65, ry=0.25)
ch(S[17],'me').update(x=1.55, z=-2.35, ry=0.1)
ch(S[17],'ongTu').update(x=-2.25, z=-2.4, ry=0.3)
# S19 second mirror + Linh visible
S[18]['event'].update(x=1.75)
ch(S[18],'nam').update(x=0.45, z=-1.5, ry=0.42)
ch(S[18],'linh').update(x=-1.05, z=-1.8, ry=0.35)
# S20 point at camera/audience
ch(S[19],'linh').update(x=0.3, z=-1.4, ry=0.0, expr='smile', lookAtEvent=False)
ch(S[19],'nam').update(x=-1.35, z=-1.9, ry=0.15, lookAtEvent=False)
# foley cues (contact sounds) — existing synth names
FOLEY = {3:[('whoosh',.35),('knock',.82)], 4:[('whoosh',.32),('knock',.84)],
         11:[('tick',.3),('tick',.5),('tick',.7)], 12:[('whisper',.5)],
         14:[('whoosh',.4)], 15:[('ding',.55)], 18:[('whoosh',.45),('ding',.6)]}
for n, cues in FOLEY.items():
    S[n-1]['sfx'] = [{'name': a, 'at_frac': b} for a, b in cues]

json.dump(ep, open(path, 'w'), ensure_ascii=False, indent=1)
print('076 v5 annotated', len(S), 'scenes')
