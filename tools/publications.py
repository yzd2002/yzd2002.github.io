"""Readable, filterable research library with progressive enhancement."""
from html import escape
from content import SCHOLAR, AUTHOR, ORCID, overview_group, publication_type
from research_metadata import TOPICS, READING
from journal_context import journal_context
from authorship import author_markup, authorship_markup, talk_label


def publications(zh, papers, assets):
    t = lambda en, cn: cn if zh else en
    pre = '../' if zh else './'
    e = lambda value: escape(str(value), quote=True)
    categories = {
        'papers': t('Published & accepted', '已发表与录用'),
        'proceedings': t('Conference papers', '会议论文'),
        'journal': t('Journal articles', '期刊论文'),
        'workshop': t('Workshop papers', '工作坊论文'),
        'supplement': t('Journal supplements', '期刊增刊'),
        'preprint': t('Preprints', '预印本'),
        'abstract': t('Conference abstracts', '会议摘要'),
    }
    a = lambda url, label, cls='textlink': f'<a href="{e(url)}" class="{cls}">{e(label)}</a>'
    topic_buttons = f'<button type="button" data-topic="all" aria-pressed="true"><span>{t("All research", "全部研究")}</span><small>{len(papers)}</small></button>'
    for topic, labels in TOPICS.items():
        count = sum(topic in READING[p['id']][0] for p in papers)
        topic_buttons += f'<button type="button" data-topic="{topic}" aria-pressed="false"><span>{labels[int(zh)]}</span><small>{count}</small></button>'
    options = f'<option value="all">{t("All publication types", "全部成果类型")}</option>'
    options += ''.join(f'<option value="{k}">{v}</option>' for k, v in categories.items())
    topic_options = f'<option value="all">{t("All research", "全部研究")}</option>'
    topic_options += ''.join(f'<option value="{key}">{labels[int(zh)]}</option>' for key, labels in TOPICS.items())
    tools = f'''<aside class="library-sidebar filters" hidden>
      <label class="search"><span aria-hidden="true">⌕</span><input id="search" type="search" autocomplete="off" aria-label="{t('Search research','搜索研究')}" placeholder="{t('Title, author, keyword…','标题、作者、关键词…')}"></label>
      <p class="filter-heading">{t('RESEARCH AREA','研究方向')}</p>
      <div class="topic-filters" role="group" aria-label="{t('Research area','研究方向')}">{topic_buttons}</div>
      <div class="topic-select-wrap"><label class="type-label" for="research-topic">{t('Research area','研究方向')}</label><select id="research-topic">{topic_options}</select></div>
      <div class="type-select-wrap"><label class="type-label" for="publication-type">{t('Publication type','成果类型')}</label><select id="publication-type">{options}</select></div>
      <button type="button" id="reset-filters">{t('Reset filters','重置筛选')}</button>
      <p class="library-key">{t('Published and accepted work includes conference and workshop papers, journal articles and supplements. Preprints and conference abstracts are separate.','已发表与录用包括会议论文、工作坊论文、期刊论文及增刊。预印本和会议摘要单列。')}</p>
    </aside>'''
    roles = {'Co-first & corresponding author':'共同第一作者、通讯作者', 'Co-first author':'共同第一作者', 'First author':'第一作者', 'Co-first author · Project lead':'共同第一作者 · 项目负责人', 'First author · Project lead':'第一作者 · 项目负责人', 'Second & corresponding author':'第二作者、通讯作者', 'First & corresponding author':'第一作者、通讯作者'}
    rows = ''
    for p in papers:
        topic_keys, en, cn = READING[p['id']]
        by = author_markup(p)
        author_notes = authorship_markup(p, zh)
        role = roles.get(p['role'], p['role']) if zh else p['role']
        role_html = f'<span class="role">{e(role)}</span>' if role else ''
        oral = talk_label(p, zh)
        title = a(p['url'], p['title'], '') if p['url'] else e(p['title'])
        labels = {'Record':t('Publication','成果记录'), 'Paper':t('Paper','论文'), 'Code':t('Code','代码'), 'Dataset':t('Dataset','数据集'), 'Reading list':t('Reading list','阅读清单'), 'Journal':t('Journal','期刊官网'), 'Issue contents':t('Issue contents','当期目录')}
        links = ([('Record', p['url'])] if p['url'] else []) + list(p['links'])
        links_html = ''.join(a(url, labels.get(label,label)) for label,url in links)
        note = p['cn'] if zh else p['note']
        detail = f'<details class="paper-detail"><summary>{t("Method & scope", "方法与适用范围")}</summary><p>{e(note)}</p></details>' if note else ''
        tags = ''.join(f'<span>{TOPICS[key][int(zh)]}</span>' for key in topic_keys)
        acceptance = f'<p class="acceptance-date">{t("Accepted on", "录用日期")} <time datetime="{p["accepted_on"]}">{p["accepted_on"]}</time> · {t("Awaiting publication", "待正式发表")}</p>' if p.get('accepted_on') and p['category']=='accepted' else ''
        if p.get('revision_note'):
            acceptance = f'<p class="publication-date">{e(p["revision_note"][int(zh)])}</p>'
        date_label = t('Published online','在线发表') if p.get('date_source')=='Sage Open' else t('Publication date in CNKI','知网所列发表日期')
        publication_date = f'<p class="publication-date">{date_label} · <time datetime="{p["published_on"]}">{p["published_on"]}</time></p>' if p.get('published_on') else ''
        english_title = f'<p class="translated-title" lang="en">{e(p["title_en"])}</p>' if p.get('title_en') and not zh else ''
        context = journal_context(zh) if p.get('journal') == 'sage-open' else ''
        cite = ''
        bibpath = assets/'citations'/(p['id']+'.bib')
        if bibpath.is_file():
            cite = f'<details class="cite"><summary>{t("Cite this paper","引用此文")}</summary><pre>{e(bibpath.read_text(encoding="utf-8").strip())}</pre><button class="copy-citation" type="button" hidden>{t("Copy BibTeX","复制 BibTeX")}</button>{a(pre+"assets/citations/"+p["id"]+".bib",t("Open .bib","查看 .bib"))}<span class="feedback" role="status"></span></details>'
        # The publisher moved SEAL-PR to the long-paper volume. Keep incoming links working.
        legacy_anchor = '<span id="2026.aacl-short.30"></span>' if p['id'] == '2026.aacl-long.289' else ''
        rows += f'''<article class="paper" id="{e(p['id'])}" data-cat="{p['category']}" data-type="{publication_type(p)}" data-group="{overview_group(p)}" data-topics="{' '.join(topic_keys)}" data-search="{e(p.get('authors_en',''))}">
          <div class="meta">{legacy_anchor}<span>{p['year']}</span><small>{categories[publication_type(p)]}</small></div>
          <div class="record"><div class="venue">{e(p['venue'])}{(' · '+t('Accepted','已录用')) if p['category']=='accepted' else ''}{oral}</div>
          <h3 lang="{p.get('language','en')}">{title}</h3>{english_title}<p class="by">{by}</p>{role_html}{author_notes}{acceptance}{publication_date}
          <p class="research-takeaway">{e(cn if zh else en)}</p><div class="paper-topics">{tags}</div>
          <div class="inline paper-links">{links_html}{a('#'+p['id'],t('Permalink','固定链接'))}</div>{detail}{cite}{context}</div></article>'''
    return f'''<div class="lib-hero"><div class="wrap"><p class="eyebrow">{t('THE RESEARCH LIBRARY','研究目录')}</p>
      <h1>{t('Research library.','研究与成果。')}</h1>
      <p>{t('Explore the questions, methods, and evidence behind my work.','从研究问题到方法与证据，了解我正在探索的方向。')}</p>
      <div class="library-sources">{a(SCHOLAR,'Google Scholar')}{a(AUTHOR,'ACL Anthology')}{a(ORCID,'ORCID')}</div>
      <div class="library-intro-line"><span>{t('Author order follows the source. Confirmed author roles are stated explicitly.','作者按原文顺序列示；已核实的同等贡献和通讯作者单独注明。')}</span><span>{t('Updated 31 Dec 2026','更新于 2026.12.31')}</span></div></div></div>
      <section class="wrap library-layout">{tools}<div class="library-main">
      <div class="library-toolbar"><p id="matches" aria-live="polite">{t(str(len(papers))+' records','共 '+str(len(papers))+' 项成果')}</p><div><button id="compact-view" aria-pressed="false" type="button" hidden>{t('Compact view','精简视图')}</button><button id="print-index" class="print-button" type="button" hidden>{t('Print','打印')}</button></div></div>
      <div id="records">{rows}</div><p id="empty" hidden>{t('No matching work. Reset the filters or try another keyword.','没有匹配成果，请重置筛选或尝试其他关键词。')}</p></div></section>'''
