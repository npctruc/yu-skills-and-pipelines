import os, shutil, zipfile
SRC = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(SRC, 'bundle')
if os.path.exists(OUT): shutil.rmtree(OUT)
os.makedirs(os.path.join(OUT, 'three', 'addons', 'geometries'))
os.makedirs(os.path.join(OUT, 'episodes'))
shutil.copy(os.path.join(SRC, 'node_modules/three/build/three.module.js'), os.path.join(OUT, 'three/three.module.js'))
shutil.copy(os.path.join(SRC, 'node_modules/three/build/three.core.js'), os.path.join(OUT, 'three/three.core.js'))
shutil.copy(os.path.join(SRC, 'node_modules/three/examples/jsm/geometries/RoundedBoxGeometry.js'),
            os.path.join(OUT, 'three/addons/geometries/RoundedBoxGeometry.js'))
shutil.copy(os.path.join(SRC, 'node_modules/mp4-muxer/build/mp4-muxer.mjs'), os.path.join(OUT, 'mp4-muxer.mjs'))
for f in ['character.js', 'envs.js', 'player.js', 'motion.js']:
    shutil.copy(os.path.join(SRC, f), os.path.join(OUT, f))
shutil.copytree(os.path.join(SRC, 'vendor'), os.path.join(OUT, 'vendor'))
for f in os.listdir(os.path.join(SRC, 'episodes')):
    shutil.copy(os.path.join(SRC, 'episodes', f), os.path.join(OUT, 'episodes', f))
if os.path.exists(os.path.join(SRC, 'manifest.json')):
    shutil.copy(os.path.join(SRC, 'manifest.json'), os.path.join(OUT, 'manifest.json'))
html = open(os.path.join(SRC, 'play.html')).read()
html = html.replace('./node_modules/three/build/three.module.js', './three/three.module.js')
html = html.replace('./node_modules/three/examples/jsm/', './three/addons/')
# auto-run queue when ?queue=1
html = html.replace("st.textContent = 'READY';",
"""st.textContent = 'READY';
if (new URLSearchParams(location.search).get('queue') === '1') {
  window.renderQueue('manifest.json').catch(e => { st.textContent = 'QUEUE_ERROR ' + e.message; document.title = 'QUEUE_ERROR'; });
}""")
open(os.path.join(OUT, 'play.html'), 'w').write(html)
zpath = os.path.join(SRC, 'render-bundle.zip')
with zipfile.ZipFile(zpath, 'w', zipfile.ZIP_DEFLATED) as z:
    for root, _, files in os.walk(OUT):
        for f in files:
            p = os.path.join(root, f)
            z.write(p, os.path.relpath(p, SRC))
print(zpath, os.path.getsize(zpath))
