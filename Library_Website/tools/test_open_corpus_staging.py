#!/usr/bin/env python3
"""Independent open-source exact-text and public/private boundary test."""
from pathlib import Path
from jsonschema import Draft202012Validator
import json,hashlib,fitz,zipfile
ROOT=Path(__file__).resolve().parents[1]; BASE=ROOT.parent;P=BASE/'PRIVATE_SOURCE';G=BASE/'GITHUB_PUBLIC'
def sha(b):return hashlib.sha256(b).hexdigest()
rid=(ROOT/'RELEASE_ID.txt').read_text().strip();assert rid==json.loads((ROOT/'VERSION.json').read_text())['release_id']
books=json.loads((ROOT/'data/books.json').read_text());cat=json.loads((ROOT/'downloads/catalog.json').read_text());status=json.loads((ROOT/'ai/open-corpus-status.json').read_text());manifest=json.loads((ROOT/'datasets/manifest.json').read_text())
assert len(cat['books'])==len(books)==manifest['record_count']==16
assert status['full_text_downloads_in_deploy_bundle'] is True and status['owner_approved_training_corpus_in_deploy_bundle'] is True
assert status['public_full_text_downloads_available'] is False and status['approved_training_dataset_published'] is False
assert status['human_or_ai_training_confirmed'] is False
assert cat['ai_training_permitted_for_owner_controlled_text'] is True
assert 'machine learning' in (ROOT/'datasets/LICENSE-OPEN-USE.md').read_text()
rows=[json.loads(x) for x in (ROOT/'datasets/eviulon-official-books-v1.jsonl').read_text().splitlines()]
assert len(rows)==16
schema=json.loads((ROOT/'ai/open-corpus-record.schema.json').read_text());Draft202012Validator.check_schema(schema)
if P.exists() and (P/'RUNIC_MEMORY_MANIFEST.json').exists():
 memory=json.loads((P/'RUNIC_MEMORY_MANIFEST.json').read_text());assert memory['count']==len(memory['files']) and memory['count']>=294
 for path,meta in memory['files'].items():assert sha((P/path).read_bytes())==meta['encoded_sha256']
for b in books:
 slug=b['slug'];entry=next(x for x in cat['books'] if x['slug']==slug);row=next(x for x in rows if x['work_id']==slug)
 for ext in ('md','pdf','epub'):
  f=ROOT/entry['formats'][ext].lstrip('/')
  assert f.is_file() and sha(f.read_bytes())==entry['sha256'][ext]
  if (P/'open_distribution_staging/books'/slug/(slug+'.'+ext)).is_file():
   assert f.read_bytes()==(P/'open_distribution_staging/books'/slug/(slug+'.'+ext)).read_bytes()
 assert row['text']==(ROOT/entry['formats']['md'].lstrip('/')).read_text(encoding='utf8')
 assert row['source_manuscript_sha256']==entry['sha256']['md']
 assert row['source_pdf_sha256']==b['source_sha256']==entry['sha256']['pdf']
 assert not list(Draft202012Validator(schema).iter_errors(row)),slug
 pdf=fitz.open(ROOT/entry['formats']['pdf'].lstrip('/'))
 assert len(pdf)==b['page_count'] and any(len(pg.get_text().strip())>100 for pg in list(pdf)[:3])
 with zipfile.ZipFile(ROOT/entry['formats']['epub'].lstrip('/')) as z:assert z.testzip() is None
assert not any(ROOT.rglob('*.uai'))
# Current-state master stores the public overlay as a ZIP, not a historical tree.
archives=list((BASE/'PUBLIC_DISTRIBUTION').glob('*GitHub*zip'))
if archives:
 assert len(archives)==1
 with zipfile.ZipFile(archives[0]) as g:
  assert g.testzip() is None
  assert not any('.uai' in n.lower() or n.lower().endswith(('.pdf','.epub')) or 'private_source/' in n.lower() for n in g.namelist())
  assert len([n for n in g.namelist() if n.startswith('Library_Website/downloads/books/') and n.endswith('.md')])==16
  assert g.read('Library_Website/datasets/eviulon-official-books-v1.jsonl')==(ROOT/'datasets/eviulon-official-books-v1.jsonl').read_bytes()
else:
 assert not any(G.rglob('*.uai')) and not any(G.rglob('*.epub')) and not any(G.rglob('*.pdf'))
 assert len(list((G/'Library_Website/downloads/books').rglob('*.md')))==16
 assert (G/'Library_Website/datasets/eviulon-official-books-v1.jsonl').read_bytes()==(ROOT/'datasets/eviulon-official-books-v1.jsonl').read_bytes()
# Bundle, catalog and exact public downloads must match.
bundle=ROOT/cat['bundle']['url'].lstrip('/')
assert sha(bundle.read_bytes())==cat['bundle']['sha256']
assert manifest['jsonl_sha256']==sha((ROOT/'datasets/eviulon-official-books-v1.jsonl').read_bytes())
with zipfile.ZipFile(bundle) as z:
 assert z.testzip() is None
 for entry in cat['books']:
  for ext, url in entry['formats'].items():
   assert z.read(url.removeprefix('/downloads/'))==(ROOT/url.lstrip('/')).read_bytes()
links=json.loads((ROOT/'ai/support-links.json').read_text());assert len(links['books'])==4 and links['collection']['asin']=='B0HRDSDFJZ'
assert all(row['url'].startswith('https://www.amazon.com/gp/product/B0') for row in links['books'])
assert cat['free_to_download'] is True
print('OPEN_CORPUS_PASS 16/16 exact MD/PDF/EPUB, validated JSONL, owner training permission, validated memory records, 4+1 optional Amazon links, no .uai leakage')
