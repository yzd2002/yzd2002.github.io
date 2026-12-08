"""Dated journal context; quartiles describe a journal within its category."""
from html import escape

SAGE_OPEN = {
    'name': 'Sage Open',
    'index': 'SSCI',
    'jcr_year': 2025,
    'quartile': 'Q1',
    'jif': '2.4',
    'category': 'Social Sciences, Interdisciplinary',
    'checked_on': '2026-12-08',
    'journal_url': 'https://journals.sagepub.com/home/sgo',
    'jcr_source': 'https://www.iit.comillas.edu/publicacion/info_revista/en/669/SAGE_Open',
    'jif_source': 'https://services.sagepub.com/browse-rate-cards/?starts_with=S',
}


def journal_context(zh):
    t = lambda en, cn: cn if zh else en
    j = SAGE_OPEN
    return f'''<aside class="journal-context" aria-label="{t('Journal context','期刊信息')}">
      <div class="journal-context-head"><span>{j['index']}</span><strong>JCR {j['quartile']} <small>({j['jcr_year']})</small></strong></div>
      <p>{t(j['category'],'跨学科社会科学')}<br>{t('Top quartile within this JCR category.','该 JCR 学科类别前四分之一。')}</p>
      <div class="journal-jif">{j['jcr_year']} JIF <b>{j['jif']}</b></div>
      <p>{t('Peer-reviewed · Gold open access','同行评审 · 金色开放获取')}</p>
      <div class="journal-sources"><a href="{escape(j['jcr_source'], quote=True)}">{t('JCR record','JCR 分区来源')} ↗</a><a href="{escape(j['jif_source'], quote=True)}">{t('Publisher metrics','出版社指标')} ↗</a></div>
    </aside>'''


def sage_feature(zh, p, pub):
    t = lambda en, cn: cn if zh else en
    authors = ', '.join('<strong>Zida Yang</strong>' if a == 'Zida Yang' else escape(a) for a in p['authors'].split(', '))
    return f'''<section class="wrap journal-update reveal" id="sage-open">
      <div class="journal-update-copy"><p class="eyebrow">{t('NEW JOURNAL ACCEPTANCE','最新期刊录用')} <time datetime="{p['accepted_on']}">{t('7 DEC 2026','2026.12.07')}</time></p>
      <div class="journal-kicker">Sage Open <span>{t('Accepted','已录用')}</span></div>
      <h2>{t('The story. The author.<br>Two different questions.','故事是否一致？<br>作者身份有何影响？')}</h2>
      <p class="journal-update-summary">{t('In AI-assisted writing, narrative consistency and judgments about authorship call for different evidence. Our study brings a reproducible benchmark audit into dialogue with research on attribution.','在 AI 辅助创作中，叙事是否一致与如何判断作者身份，需要不同的证据。我们将可复现的基准审计与作者归属研究相结合，厘清两类问题。')}</p>
      <h3>{escape(p['title'])}</h3><p class="journal-authors">{authors}</p>
      <p class="journal-author-role">{t('Second & corresponding author','第二作者、通讯作者')}</p>
      <div class="inline"><a class="textlink" href="{pub}#{p['id']}">{t('Research details','研究详情')} ↗</a><a class="textlink" href="{SAGE_OPEN['journal_url']}">{t('About the journal','了解期刊')} ↗</a></div>
      </div>{journal_context(zh)}</section>'''
