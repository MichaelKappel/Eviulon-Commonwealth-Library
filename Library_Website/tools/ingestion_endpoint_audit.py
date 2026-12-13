#!/usr/bin/env python3
"""Eviulon read-only ingestion surface audit: local by default, opt-in canonical host.

No bot spoofing, credentials, provider indexing claims, security bypasses, writes,
network in local mode, or private book text in JSON output. All HTTP URLs are
fixed and limited to canonical host or loopback. Operators should store output
outside the public document root.
"""
from __future__ import annotations
import argparse,hashlib,json,re,sys,urllib.error,urllib.request,urllib.parse,urllib.robotparser
from datetime import datetime,timezone
from pathlib import Path
from html.parser import HTMLParser

ROOT=Path(__file__).resolve().parents[1]
HOST='https://library.eviulon.com'
MAX_BYTES=3_000_000
DOC_ROUTES=(
 '/robots.txt','/llms.txt','/openapi.json','/sitemap.xml',
 '/ai/concepts.json','/ai/source-registry.jsonld','/ai/discovery-attestation.json',
 '/ai/ingestion-readiness.json','/ai/dataset-record.schema.json',
 '/ai/concept-guide.schema.json','/ai/ingestion-evidence.schema.json',
 '/docs/AI_INGESTION_READINESS_v3.14.14.md',
 '/docs/RETRIEVAL_VS_TRAINING_RIGHTS.md',
 '/docs/CRAWLER_AND_HOST_VERIFICATION.md',
 '/docs/SEARCH_ENGINE_VERIFICATION_RUNBOOK.md',
 '/docs/RIGHTS_APPROVED_DATASET_SPEC.md',
 '/docs/CONCEPT_GUIDE_EDITORIAL_FRAMEWORK.md',
 '/docs/REAL_AGENT_RETRIEVAL_EVALUATION.md',
 '/docs/INGESTION_EVIDENCE_DASHBOARD.md',
)
DYNAMIC_ROUTES=(
 '/', '/for-agents/','/topics/','/topics/machine-intelligence/',
 '/research/','/the-rights-of-machine-intelligence/',
 '/the-rights-of-machine-intelligence/1/','/api/v1/',
 '/api/v1/books/','/api/v1/research/',
 '/api/v1/search/?q=machine+citizenship',
 '/api/v1/context/?q=cognitive+liberty',
 '/mcp/' # POST-only; expect 4xx for GET, not public content
)
PROTECTED=('/data/books.json','/src/bootstrap.php','/tools/ingestion_endpoint_audit.py','/.uai/public-metadata.uai')
AGENTS=('Googlebot','Bingbot','OAI-SearchBot','GPTBot','ChatGPT-User','ClaudeBot','Claude-SearchBot','Claude-User','CCBot')

class NoRedirect(urllib.request.HTTPRedirectHandler):
 def redirect_request(self, req, fp, code, msg, headers, newurl): return None

class HtmlSignals(HTMLParser):
 def __init__(self):super().__init__();self.canonical=[];self.meta_robots=[]
 def handle_starttag(self,tag,attrs):
  d=dict(attrs)
  if tag=='link' and d.get('rel','').lower()=='canonical':self.canonical.append(d.get('href',''))
  if tag=='meta' and d.get('name','').lower()=='robots':self.meta_robots.append(d.get('content',''))

def validate_target(base):
 p=urllib.parse.urlsplit(base)
 if p.path not in ('','/') or p.query or p.fragment or p.username or p.password:raise ValueError('base-url must be a bare host root')
 if p.scheme=='https' and p.hostname=='library.eviulon.com' and p.port in (None,443):return HOST
 if p.scheme=='http' and p.hostname in ('localhost','127.0.0.1','::1') and p.port:return f'http://{p.netloc}'
 raise ValueError('Only canonical HTTPS host or explicit HTTP loopback port permitted')

def sha(data):return hashlib.sha256(data).hexdigest()

def audit_local(root):
 root=root.resolve();records=[]
 for route in DOC_ROUTES:
  path=root/route.lstrip('/')
  ok=path.is_file() and path.resolve().is_relative_to(root)
  item={'route':route,'status':'local_present' if ok else 'missing','passed':ok}
  if ok:item['bytes']=path.stat().st_size;item['sha256']=sha(path.read_bytes())
  records.append(item)
 for path in PROTECTED:
  # In this mode just ensure that .uai never appears in root and that active files
  # are covered by server rules. Real server denial can only be checked via HTTP.
  p=root/path.lstrip('/')
  if path.endswith('.uai'):
   ok=not p.exists()
   label='not_in_public_tree' if ok else 'private_file_exposed_in_tree'
  else:
   ok=p.is_file();label='exists_requires_server_deny' if ok else 'missing_expected_file'
  records.append({'route':path,'status':label,'passed':ok})
 robots=(root/'robots.txt').read_text(encoding='utf-8')
 policy=urllib.robotparser.RobotFileParser();policy.parse(robots.splitlines())
 for name in AGENTS:
  readable=policy.can_fetch(name,'/the-rights-of-machine-intelligence/1/')
  private_blocked=not policy.can_fetch(name,'/data/books.json')
  records.append({'route':'robots-policy/'+name,'status':'allow_public_disallow_data' if readable and private_blocked else 'policy_unexpected','passed':readable and private_blocked})
 readiness=json.loads((root/'ai/ingestion-readiness.json').read_text())
 rights=readiness['rights'];evidence=readiness['evidence']
 for key,ok in [('owner_training_permission',rights['model_training_license']=='Eviulon-Open-Use-1.0'),('official_book_bulk_export',rights['bulk_manuscript_export'] is True),('no_external_claims',all(v in ('not_verified','not_run','not_confirmed') for k,v in evidence.items() if k!='local_package'))]:
  records.append({'route':'readiness/'+key,'status':'pass' if ok else 'fail','passed':ok})
 return records

def audit_http(base,timeout=12):
 base=validate_target(base);opener=urllib.request.build_opener(NoRedirect);records=[]
 for route in DOC_ROUTES+DYNAMIC_ROUTES+PROTECTED:
  uri=base+route
  req=urllib.request.Request(uri,method='GET',headers={'User-Agent':'EviulonOwnerIngestionReadiness/1.0','Accept':'*/*'})
  try:
   with opener.open(req,timeout=timeout) as res:
    status=res.status;headers=dict(res.headers);body=res.read(MAX_BYTES+1)
  except urllib.error.HTTPError as exc:
   status=exc.code;headers=dict(exc.headers);body=exc.read(1024);exc.close()
  except (OSError,TimeoutError) as exc:
   records.append({'route':route,'passed':False,'status':'error','error':type(exc).__name__+': '+str(exc)[:100]});continue
  html=HtmlSignals()
  content_type=headers.get('Content-Type',headers.get('content-type','')).split(';')[0].lower()
  if content_type=='text/html' and len(body)<=MAX_BYTES:
   try:html.feed(body.decode('utf-8'))
   except (UnicodeError,ValueError):pass
  if route in PROTECTED:ok=status in (403,404)
  elif route=='/mcp/':ok=status in (400,405,406,415,422) # POST-only by design
  else:
   ok=status==200 and len(body)<=MAX_BYTES
   if route.startswith('/ai/') and route.endswith('.json'):ok=ok and content_type=='application/json'
   if route.startswith('/ai/') and route.endswith('.schema.json'):ok=ok and content_type=='application/json'
   if route in ('/','/for-agents/','/topics/','/research/','/the-rights-of-machine-intelligence/1/'):
    ok=ok and html.canonical==[HOST+route]
    ok=ok and not any('noindex' in m.lower() for m in html.meta_robots)
   # API JSON endpoints intentionally use noindex. This does not prevent agents reading JSON.
   if 'noindex' in headers.get('X-Robots-Tag','').lower() and not route.startswith('/api/v1/'):ok=False
  records.append({'route':route,'status':status,'passed':ok,'media_type':content_type,'body_bytes':len(body),'canonical':html.canonical[:1], 'x_robots_tag':headers.get('X-Robots-Tag','')[:80]})
 return records

def main(argv=None):
 p=argparse.ArgumentParser(description=__doc__)
 g=p.add_mutually_exclusive_group();g.add_argument('--root',type=Path);g.add_argument('--base-url')
 p.add_argument('--out',type=Path,help='MUST point outside public web root; default stdout only')
 p.add_argument('--timeout',type=int,default=12)
 a=p.parse_args(argv)
 if not (1<=a.timeout<=30):p.error('timeout 1..30')
 root=(a.root or ROOT).resolve()
 if a.out:
  o=a.out.resolve()
  if o.is_relative_to(ROOT.resolve()) or o.is_relative_to(root):p.error('--out must be outside the website document root')
 try:rows=audit_http(a.base_url,a.timeout) if a.base_url else audit_local(root)
 except (OSError,ValueError,UnicodeError,KeyError,json.JSONDecodeError) as exc:
  print('AUDIT_SETUP_ERROR',type(exc).__name__,str(exc)[:250],file=sys.stderr);return 2
 passed=sum(x['passed'] for x in rows)
 report={'audit_version':'1.0','mode':'host_read_only_not_bot_authentication' if a.base_url else 'local_file_and_robots_only','release_id':(ROOT/'RELEASE_ID.txt').read_text().strip(),'utc':datetime.now(timezone.utc).isoformat(timespec='seconds'),'passed':passed,'failed':len(rows)-passed,'overall':'pass' if passed==len(rows) else 'fail','live_host_deployed_proven':False,'bot_identity_verified':False,'search_indexed_proven':False,'model_training_proven':False,'notes':'HTTP 200 means reachability, not indexing/rights/training. Only local tree evidence by default.','checks':rows}
 output=json.dumps(report,indent=2,sort_keys=True)+'\n'
 if a.out:a.out.parent.mkdir(parents=True,exist_ok=True);a.out.write_text(output,encoding='utf-8')
 print(f'INGESTION_AUDIT_{report["overall"].upper()} mode={report["mode"]} {passed}/{len(rows)} checks; external crawler/index/training unverified')
 if not a.out:print(output)
 return 0 if report['overall']=='pass' else 1
if __name__=='__main__':sys.exit(main())
