#!/usr/bin/env python3
"""Bundle render 081-090 / 091-100 visualfix: chỉ episode của lô, manifest đúng lô."""
import json, os, shutil, zipfile
SRC = os.path.dirname(os.path.abspath(__file__))
for lo, hi in [(81, 90), (91, 100)]:
    manifest = []
    for f in (f'manifest_{lo:03d}_{hi:03d}.json',):
        manifest += json.load(open(os.path.join(SRC, f)))
    assert len(manifest) == 10, manifest
    out = os.path.join(SRC, f'bundle_{lo:03d}_{hi:03d}_visualfix')
    if os.path.exists(out): shutil.rmtree(out)
    os.makedirs(os.path.join(out, 'three', 'addons', 'geometries'))
    os.makedirs(os.path.join(out, 'episodes'))
    shutil.copy(os.path.join(SRC, 'node_modules/three/build/three.module.js'), os.path.join(out, 'three/three.module.js'))
    shutil.copy(os.path.join(SRC, 'node_modules/three/build/three.core.js'), os.path.join(out, 'three/three.core.js'))
    shutil.copy(os.path.join(SRC, 'node_modules/three/examples/jsm/geometries/RoundedBoxGeometry.js'),
                os.path.join(out, 'three/addons/geometries/RoundedBoxGeometry.js'))
    shutil.copy(os.path.join(SRC, 'node_modules/mp4-muxer/build/mp4-muxer.mjs'), os.path.join(out, 'mp4-muxer.mjs'))
    for f in ['character.js', 'envs.js', 'player.js', 'motion.js']:
        shutil.copy(os.path.join(SRC, f), os.path.join(out, f))
    shutil.copytree(os.path.join(SRC, 'vendor'), os.path.join(out, 'vendor'))
    for n in range(lo, hi + 1):
        shutil.copy(os.path.join(SRC, 'episodes', f'{n:03d}.json'), os.path.join(out, 'episodes', f'{n:03d}.json'))
    json.dump(manifest, open(os.path.join(out, 'manifest.json'), 'w'), ensure_ascii=False)
    html = open(os.path.join(SRC, 'play.html')).read()
    html = html.replace('./node_modules/three/build/three.module.js', './three/three.module.js')
    html = html.replace('./node_modules/three/examples/jsm/', './three/addons/')
    html = html.replace("st.textContent = 'READY';",
        """st.textContent = 'READY';
if (new URLSearchParams(location.search).get('queue') === '1') {
  window.renderQueue('manifest.json').catch(e => { st.textContent = 'QUEUE_ERROR ' + e.message; document.title = 'QUEUE_ERROR'; });
}""")
    open(os.path.join(out, 'play.html'), 'w').write(html)
    zpath = os.path.join(SRC, f'render-bundle_{lo:03d}_{hi:03d}_visualfix.zip')
    with zipfile.ZipFile(zpath, 'w', zipfile.ZIP_DEFLATED) as z:
        for root, _, files in os.walk(out):
            for f in files:
                p = os.path.join(root, f)
                z.write(p, os.path.relpath(p, out))
    with zipfile.ZipFile(zpath) as z:
        bad = z.testzip(); names = z.namelist()
    print(zpath, os.path.getsize(zpath), 'testzip', bad, 'files', len(names),
          'eps', sorted(n for n in names if n.startswith('episodes/')))
    shutil.rmtree(out)
