"""Build a dependency-free, bilingual academic website: python tools/build.py"""
from pathlib import Path
from hashlib import sha256
from homepage import homepage, header, footer as site_footer
from content import papers, repos
from publications import publications
ROOT=Path(__file__).resolve().parents[1]
AS=ROOT/'assets'
AS.mkdir(exist_ok=True)
# Text normalization keeps asset URLs stable across Windows and Linux checkouts.
asset_versions = {name: sha256((AS/name).read_text(encoding='utf-8').encode('utf-8')).hexdigest()[:12]
                  for name in ('editorial.css', 'site.css', 'lab.css', 'site.js', 'wsdm.css', 'wsdm.js')}
papers.sort(key=lambda p:(-p['year'],{'accepted':0,'proceedings':1,'journal':2,'workshop':3,'supplement':4,'preprint':5,'abstract':6}[p['category']]))
def put(name,data):
    f=ROOT/name
    f.parent.mkdir(parents=True,exist_ok=True)
    f.write_text(data,encoding='utf-8',newline='\n')
for zn in [False,True]:
    t=lambda en,zh:zh if zn else en
    path='/zh/' if zn else '/'
    pre='../' if zn else './'
    out='zh/' if zn else ''
    def head(active):
        return header(zn, active)
    def footer():
        return site_footer(zn)
    def page(body,active):
        name='Zida Yang · 杨子达' if not zn else '杨子达 · Zida Yang'
        title=name+' | '+(t('Research at Peking University','北京大学 · 学术主页') if active=='home' else t('Publications','学术成果'))
        canon='https://yzd2002.github.io'+path+('publications.html' if active=='index' else '')
        desc=t('Zida Yang studies trustworthy AI and decision support at Peking University. Explore research on evidence, retrieval, and embodied intelligence.','北京大学光华管理学院杨子达的学术主页，收录可信人工智能、信息检索与具身智能研究、开放资源及论文记录。')
        return f'<!doctype html><html lang="{t("en","zh-CN")}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="theme-color" content="#f7f8fb"><title>{title}</title><meta name="description" content="{desc}"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:type" content="website"><meta property="og:url" content="{canon}"><link rel="canonical" href="{canon}"><link rel="alternate" hreflang="en" href="https://yzd2002.github.io/{("publications.html" if active=="index" else "")}"><link rel="alternate" hreflang="zh-CN" href="https://yzd2002.github.io/zh/{("publications.html" if active=="index" else "")}"><link rel="icon" type="image/svg+xml" href="{pre}assets/mark.svg"><link rel="stylesheet" href="{pre}assets/site.css?v={asset_versions["site.css"]}"><link rel="stylesheet" href="{pre}assets/lab.css?v={asset_versions["lab.css"]}"><link rel="stylesheet" href="{pre}assets/wsdm.css?v={asset_versions["wsdm.css"]}"><link rel="stylesheet" href="{pre}assets/editorial.css?v={asset_versions["editorial.css"]}"><script src="{pre}assets/site.js?v={asset_versions["site.js"]}" defer></script><script src="{pre}assets/wsdm.js?v={asset_versions["wsdm.js"]}" defer></script></head><body>{head(active)}<main id="main">{body}</main>{footer()}</body></html>'
    put(out+'index.html',page(homepage(zn,papers,repos),'home'))
    put(out+'publications.html',page(publications(zn,papers,AS),'index'))
