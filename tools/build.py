"""Build a dependency-free, bilingual academic website: python tools/build.py"""
from pathlib import Path
from hashlib import sha256
from html import escape as esc
from homepage import homepage, header, footer as site_footer
from content import papers, repos, SCHOLAR, GITHUB, AUTHOR, GH, paper
ROOT=Path(__file__).resolve().parents[1]
AS=ROOT/'assets'
AS.mkdir(exist_ok=True)
# Text normalization keeps asset URLs stable across Windows and Linux checkouts.
asset_versions = {name: sha256((AS/name).read_text(encoding='utf-8').encode('utf-8')).hexdigest()[:12]
                  for name in ('site.css', 'lab.css', 'site.js', 'wsdm.css', 'wsdm.js')}
papers += [
 paper('cost','A Comparative Study of GPT-5.2 and Qwen-Max for Chinese Film Script Continuation','CoST 2026','proceedings',2026,'Miaotong Yuan, Zida Yang, Yuxuan Cao','https://doi.org/10.23919/COSTCPS00105.2026.00074',role='Co-first author'),
 paper('ptcp','Research on the Asymmetry of PTCP Bias Based on Loss Aversion','Chinese Control Conference 2023','proceedings',2023,'Zida Yang, Jiaze Jiao, Weiwei Han','https://doi.org/10.23919/CCC58697.2023.10240686')]
papers.sort(key=lambda p:(-p['year'],{'accepted':0,'proceedings':1,'workshop':2,'supplement':3,'preprint':4,'abstract':5}[p['category']]))
def put(name,data):
    f=ROOT/name
    f.parent.mkdir(parents=True,exist_ok=True)
    f.write_text(data,encoding='utf-8',newline='\n')
def link(url,text,cls=''):
    return f'<a href="{esc(url,quote=True)}" class="{cls}">{text}</a>'
def ei(s):return esc(str(s),quote=True)
for zn in [False,True]:
    t=lambda en,zh:zh if zn else en
    path='/zh/' if zn else '/'
    pre='../' if zn else './'
    out='zh/' if zn else ''
    pub=path+'publications.html'
    cat={'accepted':t('Accepted','已录用'),'proceedings':t('Proceedings','会议论文'),'workshop':t('Workshops','工作坊'),'supplement':t('Journal supplements','期刊增刊'),'preprint':t('Preprints','预印本'),'abstract':t('Abstracts','会议摘要')}
    def authors(p):
        return ', '.join('<strong>Zida Yang</strong>' if a=='Zida Yang' else ei(a) for a in p['authors'].split(', ') if a)
    def presentation_label(p):
        if p['presentation'] == 'Oral':
            return '<span class="presentation">'+t('Oral presentation','口头报告（Oral）')+'</span>'
        return ''
    def title_links(p):
        items=([('Record',p['url'])] if p['url'] else [])+list(p['links'])
        labels={'Record':t('Publication','成果记录'),'Code':t('Code','代码'),'Dataset':t('Data','数据'),'Reading list':t('Reading list','资源清单'),'Paper':t('Paper','论文')}
        return ''.join(link(u,labels.get(l,l),'textlink') for l,u in items)
    def head(active):
        return header(zn, active)
    def footer():
        return site_footer(zn)
    def page(body,active):
        name='Zida Yang · 杨子达' if not zn else '杨子达 · Zida Yang'
        title=name+' | '+(t('Research at Peking University','北京大学 · 学术主页') if active=='home' else t('Publications','学术成果'))
        canon='https://yzd2002.github.io'+path+('publications.html' if active=='index' else '')
        desc=t('Zida Yang studies trustworthy AI and decision support at Peking University. Explore research on evidence, retrieval, and embodied intelligence.','北京大学光华管理学院杨子达的学术主页，收录可信人工智能、信息检索与具身智能研究、开放资源及论文记录。')
        return f'<!doctype html><html lang="{t("en","zh-CN")}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="theme-color" content="#f7f8fb"><title>{title}</title><meta name="description" content="{desc}"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:type" content="website"><meta property="og:url" content="{canon}"><link rel="canonical" href="{canon}"><link rel="alternate" hreflang="en" href="https://yzd2002.github.io/{("publications.html" if active=="index" else "")}"><link rel="alternate" hreflang="zh-CN" href="https://yzd2002.github.io/zh/{("publications.html" if active=="index" else "")}"><link rel="icon" type="image/svg+xml" href="{pre}assets/mark.svg"><link rel="stylesheet" href="{pre}assets/site.css?v={asset_versions["site.css"]}"><link rel="stylesheet" href="{pre}assets/lab.css?v={asset_versions["lab.css"]}"><link rel="stylesheet" href="{pre}assets/wsdm.css?v={asset_versions["wsdm.css"]}"><script src="{pre}assets/site.js?v={asset_versions["site.js"]}" defer></script><script src="{pre}assets/wsdm.js?v={asset_versions["wsdm.js"]}" defer></script></head><body>{head(active)}<main id="main">{body}</main>{footer()}</body></html>'
    put(out+'index.html',page(homepage(zn,papers,repos),'home'))
    tools=f'<div class="filters" hidden><label class="search"><span>⌕</span><input id="search" type="search" autocomplete="off" aria-label="{t("Search publications","搜索学术成果")}" placeholder="{t("Search title, author, venue…","搜索标题、作者、会议…")}"></label><div class="pills" aria-label="{t("Filter by type","按类型筛选")}">'+''.join(f'<button data-filter="{k}" aria-pressed="{str(k=="all").lower()}">{v}</button>' for k,v in [('all',t('All','全部')),*cat.items()])+'</div></div>'
    rows=''
    for p in papers:
        role={'Co-first & corresponding author':'共同第一作者、通讯作者','Co-first author':'共同第一作者','First author':'第一作者','Co-first author · Project lead':'共同第一作者 · 项目负责人'}.get(p['role'],p['role']) if zn else p['role']
        by=authors(p)
        citation=''
        bibpath=AS/'citations'/(p['id']+'.bib')
        if bibpath.is_file():
            citation=f'<details class="cite"><summary>{t("Cite this paper","引用此文")}</summary><pre>{ei(bibpath.read_text(encoding="utf-8").strip())}</pre><button class="copy-citation" type="button" hidden>{t("Copy BibTeX","复制 BibTeX")}</button><a class="textlink" download href="{pre}assets/citations/{p["id"]}.bib">{t("Download .bib","下载 .bib")}</a> <span class="feedback" role="status"></span></details>'

        note=ei(p['cn'] if zn else p['note'])
        rows+=f'<article class="paper" id="{p["id"]}" data-cat="{p["category"]}"><div class="meta"><span>{p["year"]}</span><small>{cat[p["category"]]}</small></div><div class="record"><div class="venue">{ei(p["venue"])}{(" · "+t("Accepted","已录用")) if p["category"]=="accepted" else ""}{presentation_label(p)}</div><h3 lang="en">{link(p["url"],ei(p["title"])) if p["url"] else ei(p["title"])}</h3>{("<p class=by>"+by+"</p>") if by else ""}{("<small class=role>"+ei(role)+"</small>") if role else ""}{("<p class=note>"+note+"</p>") if note else ""}<div class="inline">{title_links(p)}</div>{citation}</div></article>'
    hdr=f'<div class="lib-hero"><div class="wrap"><h1>{t("Publications","学术成果")}</h1><p>{t("Questions, methods, and contributions. Papers, accepted work, preprints and abstracts.","论文、已录用成果、预印本与会议摘要。")}</p>{link(AUTHOR,"ACL Anthology","textlink")} {link(SCHOLAR,"Google Scholar","textlink")} <button id="print-index" class="print-button" hidden>{t("Print results","打印当前结果")}</button></div></div>'
    put(out+'publications.html',page(hdr+f'<section class="wrap catalogue">{tools}<p id="matches" aria-live="polite"></p><div id="records">{rows}</div><p id="empty" hidden>{t("No matching work. Try another term or category.","没有匹配结果，请尝试其他关键词或类别。")}</p></section>','index'))
