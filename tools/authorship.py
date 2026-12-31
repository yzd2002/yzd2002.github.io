"""Author roles transcribed from title pages, not inferred from author position.

Reviewed 2026-12-31. Empty/missing fields mean not independently confirmed.
See docs/bibliography-audit-2026-12-08.md for source scope.
"""
AUTHORSHIP = {
    'beyond-vote': dict(equal=['Zida Yang','Guquan You'], corresponding=['Jiexin Zheng'], role='Co-first author · Project lead'),
    'sage-screenwriting': dict(corresponding=['Zida Yang']),
    'sage-pair': dict(corresponding=['Cong Wang']),
    '2026.aacl-long.289': dict(equal=['Zida Yang','Guquan You'], corresponding=['Yu Zheng']),
    '2026.findings-aacl.136': dict(corresponding=['Yu Zheng']),
    '2026.emnlp-main.1205': dict(equal=['Zida Yang','Guquan You'], corresponding=['Yu Zheng']),
    '2026.emnlp-main.1494': dict(equal=['Weiqing Zeng','Zida Yang'], corresponding=['Zida Yang']),
    '2026.emnlp-main.1270': dict(equal=['Zida Yang','Weiqing Zeng'], corresponding=['Jiexin Zheng'], role='Co-first author · Project lead'),
    '2026.groundlm-1.18': dict(equal=['Zida Yang','Guquan You','Jiexin Zheng'], corresponding=['Yijie Peng'], role='Co-first author · Project lead'),
    '2026.groundlm-1.24': dict(corresponding=['Minhao Zou','Yijie Peng'], role='First author'),
    '2026.groundlm-1.77': dict(equal=['Zida Yang','Guquan You','Jiexin Zheng'], corresponding=['Yijie Peng'], role='Co-first author · Project lead'),
    'evovla': dict(equal=['Zeting Liu','Zida Yang','Zeyu Zhang'], corresponding=['Hao Tang']),
    'mobile': dict(equal=['Ting Huang','Dongjian Li','Rui Yang','Zeyu Zhang'], corresponding=['Hao Tang']),
    'indl-lineage': dict(corresponding=['Zida Yang'], role='First & corresponding author'),
    'indl-lbom': dict(corresponding=['Zida Yang'], role='First & corresponding author'),
    'script-comparison-cn': dict(corresponding=['王晔']),
}


def apply_authorship(papers):
    for p in papers:
        p.update(AUTHORSHIP.get(p['id'], {}))


def author_markup(p):
    """Keep source order; expose roles in accessible text, not unexplained stars."""
    from html import escape
    names=[]
    for name in p['authors'].split(', '):
        value=escape(name)
        if name in ('Zida Yang','杨子达'):
            value=f'<strong>{value}</strong>'
        names.append(value)
    return ', '.join(names)


def authorship_markup(p, zh):
    from html import escape
    rows=[]
    for key, en, cn in [('equal','Equal contribution','同等贡献'),('corresponding','Corresponding author(s)','通讯作者')]:
        if p.get(key):
            names=', '.join(p[key])
            rows.append(f'<span><b>{cn if zh else en}:</b> {escape(names)}</span>')
    return '<div class="authorship-notes">'+''.join(rows)+'</div>' if rows else ''


def talk_label(p, zh):
    labels={'Oral': ('Oral', '口头报告'), 'Poster': ('Poster', '海报展示'), 'Virtual presentation': ('Virtual presentation', '线上展示')}
    label=labels.get(p.get('presentation'))
    return f'<span class="presentation">{label[int(zh)]}</span>' if label else ''
