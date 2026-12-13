#!/usr/bin/env python3
"""Regression: source-grounded topic directory must not inherit the 56px page index."""
from html.parser import HTMLParser
from pathlib import Path
import json,re,subprocess,os
ROOT=Path(__file__).resolve().parents[1]
class TopicCards(HTMLParser):
 def __init__(self):super().__init__();self.inside=False;self.depth=0;self.links=[];self.names=0;self.stats=0;self.aria=None
 def handle_starttag(self,tag,attrs):
  d=dict(attrs)
  if tag=='ol' and 'topic-directory' in d.get('class','').split():
   assert not self.inside;self.inside=True;self.depth=1;self.aria=d.get('aria-labelledby');return
  if not self.inside:return
  if tag=='ol':self.depth+=1
  if tag=='a' and d.get('href','').startswith('/topics/'):self.links.append(d['href'])
  if tag=='span' and d.get('class')=='topic-card-name':self.names+=1
  if tag=='span' and d.get('class')=='topic-card-stats':self.stats+=1
 def handle_endtag(self,tag):
  if self.inside and tag=='ol':
   self.depth-=1
   if self.depth==0:self.inside=False
catalog=json.loads((ROOT/'ai/concepts.json').read_text())
raw=(ROOT/'topics-cache/index.html').read_text()
p=TopicCards();p.feed(raw)
assert p.aria=='browse-topics'
assert p.links==[t['url'] for t in catalog['topics']],p.links
assert p.names==p.stats==20
assert 'page-index' not in raw
assert '/assets/style.css?v=3.16.1' in raw
css=(ROOT/'assets/style.css').read_text()
assert re.search(r'\.page-index\{[^}]*minmax\(56px,1fr\)',css)
assert re.search(r'\.topic-directory\{[^}]*minmax\(min\(100%,255px\),1fr\)',css)
assert '.topic-directory a:focus-visible' in css
assert 'prefers-reduced-motion:reduce' in css
for topic in catalog['topics']:
 page=(ROOT/'topics-cache'/f"{topic['slug']}.html").read_text()
 assert len(re.findall('class="topic-evidence-list"',page))==2,topic['slug']
 assert f'<h1>{topic["name"]}</h1>' in page,topic['slug']
 assert '/assets/style.css?v=3.16.1' in page
assert len(catalog['topics'])==20
print('TOPIC_READABILITY_PASS 20 cards, 21 static topic pages, semantic counts, keyboard focus, reduced motion, isolated page-index')
