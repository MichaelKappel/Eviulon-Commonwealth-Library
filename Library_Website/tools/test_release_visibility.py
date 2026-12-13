#!/usr/bin/env python3
"""Check version and public release history against the active package, without network."""
import json, os, subprocess
from pathlib import Path
root=Path(__file__).resolve().parents[1]
meta=json.loads((root/'VERSION.json').read_text())
status=json.loads((root/'release-status.json').read_text())
history=json.loads((root/'release-history.json').read_text())
assert meta['site_version']==status['site_version']
assert meta['site_build_id']==status['site_build_id']==(root/'SITE_BUILD_ID.txt').read_text().strip()
assert history[0]['version'].startswith(meta['site_version'])
assert status['official_books']==len(json.loads((root/'data/books.json').read_text()))
label='library v'+meta['site_version']+' · build '+meta['website_hotfix']
for route in ('/','/changelog/','/the-machine-economy/','/the-machine-diplomat/'):
    env=dict(os.environ,REQUEST_METHOD='GET',REQUEST_URI=route,EVIULON_MONITOR_ENABLED='0',QUERY_STRING='')
    page=subprocess.check_output(['php','index.php'],cwd=root,env=env).decode()
    assert label in page and 'href="/changelog/"' in page,route
for n in ('free-books.html','start-here.html','downloads/index.html'):
    assert label in (root/n).read_text(),n
for row in json.loads((root/'html-cache/manifest.json').read_text())['snapshots']:
    page=(root/row['relative_path']).read_text()
    assert label in page and 'href="/changelog/"' in page,row['url']
print('PASS release visibility, current version, history and all canonical reading snapshots')
