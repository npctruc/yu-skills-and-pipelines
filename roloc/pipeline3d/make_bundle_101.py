#!/usr/bin/env python3
import json, os, shutil, zipfile
SRC=os.path.dirname(os.path.abspath(__file__))
info=json.load(open(os.path.join(SRC,'work/101_bang-diem-tu-te/info.json')))
manifest=[{'ep':'episodes/101.json','durations':info['durations'],'out':info['slug']+'.webm'}]
json.dump(manifest,open(os.path.join(SRC,'manifest_101.json'),'w'),ensure_ascii=False,indent=1)
out=os.path.join(SRC,'bundle_101_visualfix')
if os.path.exists(out): shutil.rmtree(out)
os.makedirs(os.path.join(out,'three','addons','geometries')); os.makedirs(os.path.join(out,'episodes'))
shutil.copy(os.path.join(SRC,'node_modules/three/build/three.module.js'),os.path.join(out,'three/three.module.js'))
shutil.copy(os.path.join(SRC,'node_modules/three/build/three.core.js'),os.path.join(out,'three/three.core.js'))
shutil.copy(os.path.join(SRC,'node_modules/three/examples/jsm/geometries/RoundedBoxGeometry.js'),os.path.join(out,'three/addons/geometries/RoundedBoxGeometry.js'))
shutil.copy(os.path.join(SRC,'node_modules/mp4-muxer/build/mp4-muxer.mjs'),os.path.join(out,'mp4-muxer.mjs'))
for f in ['character.js','envs.js','player.js','motion.js']: shutil.copy(os.path.join(SRC,f),os.path.join(out,f))
shutil.copytree(os.path.join(SRC,'vendor'),os.path.join(out,'vendor'))
shutil.copy(os.path.join(SRC,'episodes/101.json'),os.path.join(out,'episodes/101.json'))
json.dump(manifest,open(os.path.join(out,'manifest.json'),'w'),ensure_ascii=False)
html=open(os.path.join(SRC,'play.html')).read()
html=html.replace('./node_modules/three/build/three.module.js','./three/three.module.js')
html=html.replace('./node_modules/three/examples/jsm/','./three/addons/')
html=html.replace("st.textContent = 'READY';","""st.textContent = 'READY';
if (new URLSearchParams(location.search).get('queue') === '1') {
  window.renderQueue('manifest.json').catch(e => { st.textContent = 'QUEUE_ERROR ' + e.message; document.title = 'QUEUE_ERROR'; });
}""")
open(os.path.join(out,'play.html'),'w').write(html)
zpath=os.path.join(SRC,'render-bundle_101_visualfix.zip')
with zipfile.ZipFile(zpath,'w',zipfile.ZIP_DEFLATED) as z:
    for root,_,files in os.walk(out):
        for f in files:
            p=os.path.join(root,f); z.write(p,os.path.relpath(p,out))
with zipfile.ZipFile(zpath) as z: print(zpath,os.path.getsize(zpath),'testzip',z.testzip(),[n for n in z.namelist() if n.startswith('episodes/')])
shutil.rmtree(out)
mpath=os.path.join(SRC,'mix_101.zip')
with zipfile.ZipFile(mpath,'w',zipfile.ZIP_DEFLATED) as z:
    z.write(info['mix'],info['slug']+'.wav')
with zipfile.ZipFile(mpath) as z: print(mpath,os.path.getsize(mpath),'testzip',z.testzip(),z.namelist())
print('total',info['total'])
