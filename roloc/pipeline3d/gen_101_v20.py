#!/usr/bin/env python3
"""101 v20: dựng cảnh như hoạt hình kể chuyện (Ken 2026-12-14: vẫn thiếu chân thực).
Lỗi v19 tự chỉ ra: nhân vật xếp hàng ngang nhìn thẳng camera như chụp hình;
hành động không diễn ra theo nghĩa đen (dìu bà qua đường mà đứng yên);
không ai đi tới/ai trao/ai quay nhìn ai; đám đông + bảng chữ lấn khung.
Sửa: timeline hành động tuần tự (player.js cs.actions), nhân vật quay mặt
vào nhau (3/4), đi qua không gian, làm từng việc theo lời kể rồi mới phản ứng."""
import json, os, shutil
SRC = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(SRC, 'episodes/101.json')
shutil.copy(path, os.path.join(SRC, 'episodes/101_v19.json.bak'))
ep = json.load(open(path)); by = {s['id']: s for s in ep['scenes']}

def A(action, at, span, **kw):
    d = {'action': action, 'at': at, 'span': span}; d.update(kw); return d

def stage(sid, chars):
    s = by[sid]
    for c, upd in zip(s['chars'], chars):
        c.update(upd)
    return s

# s01 chợ: Nam khoe điểm chỉ bảng, Linh quay nhìn Nam lắc đầu
stage('s01', [
    {'x': -2.3, 'z': -1.55, 'ry': 0.55, 'actions': [A('cheer', 0.02, 0.4), A('point', 0.45, 0.4, endRy=0.55)]},
    {'x': -0.9, 'z': -1.9, 'ry': -0.55, 'actions': [A('idle', 0.02, 0.4), A('headshake', 0.45, 0.45)]},
    {'x': 0.35, 'z': -2.35, 'ry': -0.35, 'actions': [A('idle', 0.02, 0.5), A('nod', 0.55, 0.35)]},
])
# s02 mẹ bưng cháo đi vào, Nam quay lại nhìn mẹ
stage('s02', [
    {'x': -2.9, 'z': -1.6, 'ry': 0.6, 'actions': [A('walk', 0.02, 0.42, toX=-1.85, toZ=-1.6, endRy=0.45), A('talk', 0.48, 0.45, talk=True)]},
    {'x': -0.55, 'z': -1.95, 'ry': -0.6, 'actions': [A('idle', 0.02, 0.45), A('nod', 0.5, 0.4)]},
])
# s03 ông Tư giảng luật chỉ bảng, Nam giật mình rồi nghĩ
stage('s03', [
    {'x': -2.35, 'z': -1.7, 'ry': 0.6, 'actions': [A('talk', 0.02, 0.45, talk=True), A('point', 0.5, 0.42)]},
    {'x': -0.85, 'z': -1.8, 'ry': -0.55, 'actions': [A('recoil', 0.05, 0.35), A('think', 0.45, 0.45)]},
    {'x': 0.3, 'z': -2.3, 'ry': -0.4, 'actions': [A('idle', 0.02, 0.9)]},
])
# s04 dìu bà qua đường thật: nhìn quanh -> đi cùng bà qua khung -> quay lại
stage('s04', [
    {'x': -2.7, 'z': -1.5, 'ry': 0.5, 'actions': [A('headshake', 0.02, 0.25), A('walk', 0.3, 0.55, toX=0.1, toZ=-1.5, endRy=-0.7)]},
    {'x': -2.0, 'z': -1.75, 'ry': 0.5, 'actions': [A('idle', 0.02, 0.28), A('walk', 0.32, 0.58, toX=0.85, toZ=-1.75, endRy=-0.5)]},
    {'x': -1.2, 'z': -2.45, 'ry': 0.25, 'actions': [A('point', 0.1, 0.5), A('headshake', 0.62, 0.3)]},
])
# s05 nhặt ví -> đi tới trả người bán -> Linh hỏi, Nam im
stage('s05', [
    {'x': -2.6, 'z': -1.5, 'ry': 0.55, 'actions': [A('kneel_look', 0.02, 0.3), A('walk', 0.34, 0.28, toX=-1.45, toZ=-1.6, endRy=0.65), A('raise_hand', 0.65, 0.3)]},
    {'x': -0.55, 'z': -1.85, 'ry': -0.6, 'actions': [A('idle', 0.02, 0.6), A('bow', 0.65, 0.3)]},
    {'x': 0.55, 'z': -2.3, 'ry': -0.5, 'actions': [A('idle', 0.02, 0.62), A('talk', 0.66, 0.3, talk=True)]},
])
# s06 bạn ngã góc lớp, Nam/Linh quay lưng nhìn bảng, không ai đỡ
stage('s06', [
    {'x': -2.4, 'z': -1.8, 'ry': 0.75, 'actions': [A('idle', 0.02, 0.9)]},
    {'x': -1.35, 'z': -2.1, 'ry': 0.6, 'actions': [A('idle', 0.02, 0.55), A('headshake', 0.6, 0.3)]},
    {'x': 0.15, 'z': -1.35, 'ry': -0.4, 'actions': [A('walk', 0.02, 0.3, toX=0.55, toZ=-1.35, endRy=-0.4), A('fall', 0.36, 0.35, hold='end')]},
])
# s07 Nam xách giỏ đi cùng bà, mẹ hỏi
stage('s07', [
    {'x': -2.7, 'z': -1.55, 'ry': 0.55, 'actions': [A('hug', 0.02, 0.25, hold='full'), A('walk', 0.3, 0.45, toX=-1.15, toZ=-1.55, endRy=-0.55)]},
    {'x': -1.85, 'z': -1.95, 'ry': 0.5, 'actions': [A('walk', 0.3, 0.45, toX=-0.35, toZ=-1.95, endRy=-0.4), A('cheer', 0.78, 0.18)]},
    {'x': 0.65, 'z': -2.2, 'ry': -0.6, 'actions': [A('idle', 0.02, 0.55), A('talk', 0.6, 0.35, talk=True)]},
])
# s08 mẹ đi tới giường đắp chăn cho Nam đang ngồi
s = by['s08']
s['chars'][0].update({'x': -3.0, 'z': -1.5, 'ry': 0.65,
                      'actions': [A('walk', 0.02, 0.38, toX=-2.38, toZ=-1.58, endRy=0.45),
                                  A('tuck_blanket', 0.44, 0.5, hold='end')]})
# s09 Nam hứa với Linh, chỉ bảng; Linh lắc đầu
stage('s09', [
    {'x': -2.2, 'z': -1.65, 'ry': 0.65, 'actions': [A('talk', 0.02, 0.45, talk=True), A('point', 0.5, 0.4)]},
    {'x': -0.75, 'z': -1.9, 'ry': -0.65, 'actions': [A('idle', 0.02, 0.48), A('headshake', 0.52, 0.4)]},
])
# s10 Nam quỳ sửa xe, bác cúi cảm ơn, Nam đứng dậy chỉ nhìn bảng
stage('s10', [
    {'x': -2.2, 'z': -1.55, 'ry': 0.6, 'actions': [A('kneel_look', 0.02, 0.5), A('point', 0.56, 0.38)]},
    {'x': -0.7, 'z': -1.95, 'ry': -0.6, 'actions': [A('idle', 0.02, 0.5), A('bow', 0.55, 0.35)]},
])
# s11 Nam đi tới, giật mình, nhìn quanh; Linh quỳ xuống với em bé
stage('s11', [
    {'x': -3.0, 'z': -1.6, 'ry': 0.6, 'actions': [A('walk', 0.02, 0.32, toX=-2.15, toZ=-1.6, endRy=0.5), A('headshake', 0.38, 0.3), A('recoil', 0.7, 0.25)]},
    {'x': -1.15, 'z': -1.85, 'ry': 0.45, 'actions': [A('walk', 0.05, 0.3, toX=-0.95, toZ=-1.7, endRy=0.5), A('kneel_look', 0.4, 0.5, hold='end')]},
    {'x': -0.25, 'z': -1.65, 'ry': -0.5, 'actions': [A('cry', 0.02, 0.9)]},
])
# s12 Linh ôm em bé, Nam lùi lại quay về phía chợ
stage('s12', [
    {'x': -1.35, 'z': -1.7, 'ry': 0.4, 'actions': [A('hug', 0.02, 0.92, hold='full')]},
    {'x': -2.5, 'z': -1.6, 'ry': -0.3, 'actions': [A('back_away', 0.05, 0.4, dist=0.7), A('turn', 0.5, 0.35, toRy=-1.15)]},
    {'x': -0.75, 'z': -1.6, 'ry': -0.4, 'actions': [A('idle', 0.02, 0.92)]},
])
# s13 Nam chạy vào chợ, xếp thùng, reo; ông Tư quay mặt đi
stage('s13', [
    {'x': -3.2, 'z': -1.55, 'ry': 0.7, 'actions': [A('run', 0.02, 0.34, toX=-1.9, toZ=-1.55, endRy=0.6), A('kneel_look', 0.4, 0.3), A('cheer', 0.72, 0.24)]},
    {'x': -0.55, 'z': -2.15, 'ry': -0.4, 'actions': [A('idle', 0.02, 0.55), A('turn', 0.6, 0.35, toRy=2.6)]},
])
# s14 Linh ôm em bé chờ trong mưa
stage('s14', [
    {'x': -1.6, 'z': -1.7, 'ry': 0.35, 'actions': [A('hug', 0.02, 0.92, hold='full')]},
    {'x': -1.0, 'z': -1.6, 'ry': -0.4, 'actions': [A('idle', 0.02, 0.92)]},
])
# s15 ông Tư kể, Nam đi lại gần nghe
stage('s15', [
    {'x': -2.3, 'z': -1.75, 'ry': 0.6, 'actions': [A('talk', 0.02, 0.55, talk=True), A('headshake', 0.6, 0.32)]},
    {'x': -0.2, 'z': -1.9, 'ry': -0.6, 'actions': [A('walk', 0.05, 0.35, toX=-1.0, toZ=-1.85, endRy=-0.6), A('nod', 0.55, 0.35)]},
])
# s16 Nam quay lại, khựng, quỳ nhìn em bé
stage('s16', [
    {'x': -3.1, 'z': -1.55, 'ry': 0.65, 'actions': [A('run', 0.02, 0.3, toX=-2.1, toZ=-1.55, endRy=0.55), A('freeze', 0.36, 0.28), A('kneel_look', 0.68, 0.28, hold='end')]},
    {'x': -1.2, 'z': -1.8, 'ry': 0.35, 'actions': [A('hug', 0.02, 0.92, hold='full')]},
    {'x': -0.65, 'z': -1.65, 'ry': -0.45, 'actions': [A('idle', 0.02, 0.92)]},
])
# s17 Nam ôm em bé chạy qua hẻm (em bé đi cùng nhịp)
stage('s17', [
    {'x': -2.6, 'z': -1.55, 'ry': 0.65, 'actions': [A('hug', 0.02, 0.22, hold='full'), A('run', 0.26, 0.66, toX=0.5, toZ=-1.55, endRy=0.65)]},
    {'x': -2.05, 'z': -1.5, 'ry': 0.5, 'actions': [A('idle', 0.02, 0.22), A('run', 0.26, 0.66, toX=1.05, toZ=-1.5, endRy=0.5)]},
])
# s18 Nam đưa em bé tới, mẹ ôm con, Nam lùi nhìn cổng chợ
stage('s18', [
    {'x': -2.9, 'z': -1.6, 'ry': 0.6, 'actions': [A('walk', 0.02, 0.38, toX=-1.95, toZ=-1.6, endRy=0.55), A('back_away', 0.55, 0.35, dist=0.55)]},
    {'x': -0.95, 'z': -1.75, 'ry': -0.55, 'actions': [A('idle', 0.02, 0.38), A('hug', 0.44, 0.5, hold='full')]},
    {'x': -1.45, 'z': -1.55, 'ry': 0.4, 'actions': [A('walk', 0.02, 0.38, toX=-1.25, toZ=-1.6, endRy=0.2), A('hug', 0.44, 0.5, hold='full')]},
])
# s19 mẹ múc cháo đưa Nam, Linh ngồi cạnh
stage('s19', [
    {'x': -2.5, 'z': -1.65, 'ry': 0.6, 'actions': [A('talk', 0.02, 0.4, talk=True), A('walk', 0.45, 0.25, toX=-1.95, toZ=-1.65, endRy=0.6), A('raise_hand', 0.72, 0.24)]},
    {'x': -1.05, 'z': -1.8, 'ry': -0.6, 'actions': [A('idle', 0.02, 0.65), A('hug', 0.7, 0.26, hold='full')]},
    {'x': 0.05, 'z': -2.15, 'ry': -0.5, 'actions': [A('idle', 0.02, 0.6), A('nod', 0.65, 0.3)]},
])
# s20 Nam hỏi khán giả (nhìn camera có chủ đích), Linh vẫy, ông Tư gật
stage('s20', [
    {'x': -2.1, 'z': -1.6, 'ry': 0.15, 'actions': [A('talk', 0.02, 0.6, talk=True), A('point', 0.65, 0.3)]},
    {'x': -0.85, 'z': -1.9, 'ry': -0.2, 'actions': [A('wave', 0.05, 0.85)]},
    {'x': 0.3, 'z': -2.3, 'ry': -0.35, 'actions': [A('nod', 0.1, 0.7)]},
])

json.dump(ep, open(path, 'w'), ensure_ascii=False, indent=1)
print('v20 staged', sum(len(s['chars']) for s in ep['scenes']), 'chars')
