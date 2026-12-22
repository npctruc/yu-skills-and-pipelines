import os, zipfile
SRC = os.path.dirname(os.path.abspath(__file__))
bundle = os.path.join(SRC, 'bundle')
out = os.path.join(SRC, 'render-bundle_101_visualfix.zip')
with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as z:
    for root, _, files in os.walk(bundle):
        for f in files:
            p = os.path.join(root, f)
            rel = os.path.relpath(p, bundle)
            if rel.startswith('episodes' + os.sep) and rel != os.path.join('episodes', '101.json'):
                continue
            z.write(p, rel)
z = zipfile.ZipFile(out)
print(out, os.path.getsize(out), 'files', len(z.namelist()), 'testzip', z.testzip())
print([n for n in z.namelist() if n.startswith('episodes')])
