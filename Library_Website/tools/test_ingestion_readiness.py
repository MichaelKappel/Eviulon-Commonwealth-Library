#!/usr/bin/env python3
"""Safety-focused v3.14.14 ingestion readiness regression. No external network."""
from pathlib import Path
import json,subprocess,sys,hashlib
from urllib.robotparser import RobotFileParser
ROOT=Path(__file__).resolve().parents[1]
RID=(ROOT/'RELEASE_ID.txt').read_text().strip()
assert RID == json.loads((ROOT/'VERSION.json').read_text())['release_id']
public=json.loads((ROOT/'ai/ingestion-readiness.json').read_text())
assert public['release_id']==RID and public['published_as']=='local_release_artifact_not_live_verified'
assert public['rights']['approved_training_dataset_export'] is True
assert public['rights']['model_training_license']=='Eviulon-Open-Use-1.0'
assert public['rights']['bulk_manuscript_export'] is True
assert public['rights']['private_uai_exposure'] is False
assert set(public['evidence'])=={'local_package','live_deployment','authenticated_bot_fetch','search_indexing','independent_agent_retrieval','dataset_acceptance','model_training'}
assert all(public['evidence'][k] in ('not_verified','not_run','not_confirmed') for k in public['evidence'] if k!='local_package')
assert public['corpus']=={'official_books':16,'print_pages':1964,'supplemental_research_reports':210,'supplemental_research_sections':1553,'lexical_topics':20}
assert len(json.loads((ROOT/'ai/concepts.json').read_text())['topics'])==20
assert len(list((ROOT/'data/pages').glob('*/*.json')))==1964
assert len(list((ROOT/'data/research/parts').glob('*/*/*.json')))==1653
assert not list(ROOT.rglob('*.uai'))
assert len(list((ROOT/'downloads/books').rglob('*.pdf')))==16
robots=(ROOT/'robots.txt').read_text();rp=RobotFileParser();rp.parse(robots.splitlines())
for name in ('Googlebot','Bingbot','OAI-SearchBot','GPTBot','ChatGPT-User','ClaudeBot','Claude-SearchBot','Claude-User','CCBot'):
 assert rp.can_fetch(name,'/the-rights-of-machine-intelligence/1/')
 assert not rp.can_fetch(name,'/data/books.json')
assert 'Sitemap: https://library.eviulon.com/sitemap.xml' in robots
for rel in public['resources'].values():assert ((ROOT/rel.lstrip('/')).is_file() or (ROOT/rel.lstrip('/')/'index.html').is_file()),rel
for rel in ('ai/dataset-record.schema.json','ai/concept-guide.schema.json','ai/ingestion-evidence.schema.json'):
 v=json.loads((ROOT/rel).read_text());assert v['$schema']=='https://json-schema.org/draft/2020-12/schema'
 assert v['additionalProperties'] is False
# Security logic must reject a putative unapproved excerpt but accept a metadata-only row.
try:
 from jsonschema import Draft202012Validator
except ImportError:Draft202012Validator=None
if Draft202012Validator:
 s=json.loads((ROOT/'ai/dataset-record.schema.json').read_text());Draft202012Validator.check_schema(s)
 template={'schema_version':'1.0','record_id':'review_metadata_0001','source_class':'official_book','work_id':'sample-id','source_url':'https://library.eviulon.com/the-rights-of-machine-intelligence/1/','source_sha256':'a'*64,'rights_status':'review_required','rights_evidence_id':None,'allowed_uses':[],'edition':'working','approval_date':None,'reviewer_id':None,'approved_for_public_export':False}
 assert not list(Draft202012Validator(s).iter_errors(template))
 bad=dict(template);bad['excerpt']={'text':'synthetic only','exact_source_sha256':'a'*64,'match_verified':True}
 assert list(Draft202012Validator(s).iter_errors(bad)),'Unapproved excerpt must fail closed'
 bad2=dict(template);bad2['approved_for_public_export']=True
 assert list(Draft202012Validator(s).iter_errors(bad2)),'Unapproved export must fail closed'
 for rel in ('ai/concept-guide.schema.json','ai/ingestion-evidence.schema.json'):Draft202012Validator.check_schema(json.loads((ROOT/rel).read_text()))
assert 'train' in (ROOT/'docs/RETRIEVAL_VS_TRAINING_RIGHTS.md').read_text().lower()
assert 'owner' in (ROOT/'docs/RETRIEVAL_VS_TRAINING_RIGHTS.md').read_text().lower()
assert 'not_run' in (ROOT/'docs/REAL_AGENT_RETRIEVAL_EVALUATION.md').read_text()
assert 'E6' in (ROOT/'docs/INGESTION_EVIDENCE_DASHBOARD.md').read_text()
assert '/ai/ingestion-readiness.json' in (ROOT/'llms.txt').read_text()
# Verify all metadata-only routes locally with default no-network audit.
r=subprocess.run([sys.executable,str(ROOT/'tools/ingestion_endpoint_audit.py'),'--root',str(ROOT),'--out','/tmp/eviulon-31414-audit.json'],capture_output=True,text=True)
assert r.returncode==0,(r.stdout,r.stderr)
status=json.loads(Path('/tmp/eviulon-31414-audit.json').read_text());assert status['failed']==0 and status['model_training_proven'] is False
Path('/tmp/eviulon-31414-audit.json').unlink()
print('INGESTION_READINESS_PASS rights-scope-and-privacy, schema, public/private boundaries, robots agents, 20 topics, corpus counts, offline endpoint audit, evidence claims')
