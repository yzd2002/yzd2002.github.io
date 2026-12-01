"""Original, bilingual illustrations of the three WSDM Findings contributions."""
from html import escape


def wsdm_showcase(zh, papers, pub):
    t = lambda en, cn: cn if zh else en
    authors = lambda key: ', '.join('<strong>Zida Yang</strong>' if a == 'Zida Yang' else escape(a)
                                  for a in next(p for p in papers if p['id'] == key)['authors'].split(', '))
    items = [('mechedit', '01', 'MechEdit-Agent', t('Edit the mechanism', '编辑机制')),
             ('exact', '02', 'EXACT-Bench', t('Separate the clocks', '区分时间')),
             ('copies', '03', 'CONSERVE', t('Count the evidence', '识别证据'))]
    tabs = ''.join(f'<button type="button" id="wsdm-tab-{key}" data-wsdm-tab="{key}"><span class="wsdm-number">{num}</span><span><b>{title}</b><small>{label}</small></span><i aria-hidden="true"></i></button>' for key, num, title, label in items)

    terrain = '''<svg class="twin-map" viewBox="0 0 560 225" aria-hidden="true">
      <defs><pattern id="map-grid" width="28" height="28" patternUnits="userSpaceOnUse"><path d="M28 0H0V28" fill="none" stroke="currentColor" stroke-width=".5"/></pattern><linearGradient id="river-light"><stop stop-color="#66dbe8" stop-opacity=".1"/><stop offset=".55" stop-color="#66dbe8" stop-opacity=".5"/><stop offset="1" stop-color="#66dbe8" stop-opacity=".1"/></linearGradient></defs>
      <rect width="560" height="225" fill="url(#map-grid)" opacity=".35"/>
      <path class="river" d="M-20 160C80 30 130 240 246 110S415 20 580 116" fill="none" stroke="url(#river-light)" stroke-width="30"/>
      <path class="river-flow" d="M-20 160C80 30 130 240 246 110S415 20 580 116" fill="none" stroke="#74d8e7" stroke-width="1.5" stroke-dasharray="7 14"/>
      <g class="map-building"><rect x="78" y="45" width="34" height="23"/><rect x="120" y="48" width="24" height="20"/><rect x="395" y="152" width="28" height="23"/><rect x="436" y="165" width="32" height="24"/><rect x="279" y="174" width="20" height="30"/></g>
      <path class="map-road" d="M90 90L215 55L405 74L465 135M90 90L140 190L340 160L465 135"/>
      <path class="route-path" d="M90 90L140 190L340 160L465 135"/>
      <g class="map-node"><circle cx="90" cy="90" r="7"/><circle cx="215" cy="55" r="7"/><circle cx="465" cy="135" r="7"/></g>
      <g class="shelter-node"><circle class="shelter-halo" cx="340" cy="160" r="22"/><rect x="331" y="151" width="18" height="18" rx="4"/><path d="M336 160h8m-4-4v8"/></g>
      <text x="74" y="115">A</text><text x="202" y="35">B</text><text x="478" y="140">C</text>
    </svg>'''
    mech_visual = f'''<div class="wsdm-demo twin-demo" data-action="baseline">
      <div class="experiment-label"><span class="signal-dot"></span>{t('MECHANISM EXPLORER', '机制探索器')}<span>01 / 03</span></div>
      <div class="map-caption">{t('One shared flood future.', '同一条洪水演化路径。')}<small>{t('Change only the declared action.', '只改变声明的动作。')}</small></div>{terrain}
      <div class="mechanism-ledger"><div><span>{t('Flood forcing','洪水驱动')}</span><b>{t('Fixed','固定')}</b></div><div><span>{t('Infrastructure model','基础设施模型')}</span><b>{t('Fixed','固定')}</b></div><div class="editable"><span>{t('Operational mechanism','运行机制')}</span><b data-mechanism>{t('No edit','未编辑')}</b></div></div>
      <div class="experiment-controls" aria-label="{t('Choose a declared intervention','选择声明的干预动作')}"><button data-action-choice="baseline" aria-pressed="true">{t('Baseline','基线')}</button><button data-action-choice="shelter" aria-pressed="false">{t('Open shelter','开放避难所')}</button><button data-action-choice="route" aria-pressed="false">{t('Reroute','调整路线')}</button></div>
      <p class="experiment-status" role="status" data-mechanism-status>{t('No intervention selected. The shared environment is unchanged.','尚未选择干预，共享环境保持不变。')}</p>
      <p class="experiment-note">{t('Conceptual map. No flood simulation or outcome prediction is run here.','地图为概念示意，此处不运行洪水仿真或结果预测。')}</p></div>'''

    cells = [ ('00', t('Original', '原状态'), t('Open', '开放')),
              ('10', t('Ex-ante abstention', '事前拒答'), t('Not yet knowable', '信息尚不可得')),
              ('01', t('Historical invariance', '历史不变性'), t('Still open', '仍为开放')),
              ('11', t('Knowledge reveal', '知识揭示'), t('Closed', '关闭')) ]
    grid = [f'<button type="button" data-clock-state="{key}" aria-pressed="{str(key=="00").lower()}" aria-label="{t("Target "+("Monday" if key[0]=="0" else "Tuesday")+", evidence cutoff "+("Monday" if key[1]=="0" else "Wednesday"),"查询"+("周一" if key[0]=="0" else "周二")+"状态，证据截止"+("周一" if key[1]=="0" else "周三"))}"><span>{label}</span><b>{answer}</b><i aria-hidden="true">{"?" if key=="10" else "✓"}</i></button>' for key,label,answer in cells]
    exact_visual = f'''<div class="wsdm-demo clock-demo" data-clock="00">
      <div class="experiment-label"><span class="signal-dot"></span>{t('TWO-CLOCK EXPLORER','双时间探索器')}<span>02 / 03</span></div>
      <div class="clock-story"><div><span>{t('MON','周一')}</span><b>{t('Open','开放')}</b></div><i></i><div><span>{t('TUE','周二')}</span><b>{t('Closes','关闭生效')}</b></div><i></i><div><span>{t('WED','周三')}</span><b>{t('Report arrives','报告可得')}</b></div></div>
      <p class="clock-prompt">{t('A bridge closes Tuesday. The report arrives Wednesday. Select a query below.','桥梁周二关闭，报告周三才可得。选择下方查询，观察回答。')}</p>
      <div class="clock-square"><span class="axis-corner">{t('Evidence cutoff ↓<br>Target day →','证据截止 ↓<br>查询日期 →')}</span><span class="axis-label">{t('Monday','周一')}</span><span class="axis-label">{t('Tuesday','周二')}</span><span class="axis-label row-label">{t('Monday','周一')}</span>{grid[0]}{grid[1]}<span class="axis-label row-label">{t('Wednesday','周三')}</span>{grid[2]}{grid[3]}</div>
      <p class="experiment-status" role="status" data-clock-status>{t('The target day and the available evidence both support the original state: open.','查询时间与可用证据均对应原始状态：开放。')}</p>
      <p class="experiment-note">{t('Illustrative retrieval contract. Future changes require evidence; they are not guessed from an earlier snapshot.','检索约定的概念示例：未来的变化必须有证据支持，不能由旧快照猜测。')}</p></div>'''

    cards = ''.join(f'<div class="copy-sheet" style="--i:{i}" data-copy="{i}"{(" hidden" if i>2 else "")}><span>{t("PAGE","页面")} {i+1:02d}</span><b>A</b><i></i><i></i><i></i><em>B</em></div>' for i in range(6))
    copies_visual = f'''<div class="wsdm-demo conserve-demo" data-distinct="false">
      <div class="experiment-label"><span class="signal-dot"></span>{t('EVIDENCE EXPLORER','证据探索器')}<span>03 / 03</span></div>
      <div class="conserve-heading"><span data-conserve-title>{t('Many pages. One fact.','多个页面，同一事实。')}</span><small>{t('Drag the slider. Watch what stays constant.','拖动滑杆，观察什么保持不变。')}</small></div>
      <div class="conserve-scene"><div class="copy-stack">{cards}</div><div class="conserve-channel"><span></span><span></span><span></span></div><div class="evidence-output"><span>{t('EVIDENCE STATES','证据状态')}</span><div class="fact-chip">A <i>✓</i></div><div class="fact-chip extra-fact" hidden>B <i>✓</i></div><b><output data-facts>1</output> {t('distinct','项独有证据')}</b></div></div>
      <label class="copy-control" for="copy-count"><span>{t('Pages carrying fact A','包含事实 A 的页面')}</span><output for="copy-count" data-pages>3</output></label><input id="copy-count" type="range" min="1" max="6" value="3" step="1">
      <button class="distinct-toggle" type="button" aria-pressed="false">{t('Add a distinct fact B','加入不同的事实 B')}</button>
      <p class="experiment-status" role="status" data-conserve-status>{t('3 pages repeat A. The evidence count stays at 1.','3 个页面重复 A，独有证据仍只有 1 项。')}</p>
      <p class="experiment-note">{t('Conceptual example of exact copies and a distinct fact, not a live run of CONSERVE.','精确复制与不同事实的概念示例，并非实时运行 CONSERVE。')}</p></div>'''

    copy = {
      'mechedit': (t('What changes when an agent acts?','智能体行动时，究竟改变什么？'),
        t('Separate the environment from the intervention. MechEdit-Agent makes operational mechanisms explicit, so actions edit designated factors and their consequences can be inspected.','分离环境与干预。MechEdit-Agent 显式描述运行机制，使动作只修改指定因素，让干预过程及其后果能够被检查。'),
        t('Typed actions · Local edits · Auditable rollouts','类型化动作 · 局部编辑 · 可审计推演'),
        t('Evidence boundary: evaluated within declared simulation mechanisms, without claiming real-world treatment effects.','证据边界：结论来自声明的仿真机制，不主张真实世界处理效应。'), mech_visual),
      'exact': (t('A fact has more than one clock.','一个事实，不止一个时间。'),
        t('When did it happen? When could we know? EXACT-Bench separates valid time from evidence availability, and tests whether retrieval respects both.','事实何时生效？我们何时能知道？EXACT-Bench 区分有效时间与证据可用时间，检验检索系统能否同时尊重这两种约束。'),
        t('Two time axes · Four query conditions · Explicit abstention','两条时间轴 · 四种查询条件 · 显式拒答'),
        t('Evidence boundary: a controlled unit test for bitemporal sensitivity. Generalization to natural text remains open.','证据边界：受控的双时间敏感性单元测试，自然文本泛化仍待解决。'), exact_visual),
      'copies': (t('Repetition is not corroboration.','重复，不等于新的佐证。'),
        t('Duplicated pages can inflate apparent support. CONSERVE works at the level of evidence states: keep the unique content, without counting the same fact again.','重复页面可能放大表面上的支持力度。CONSERVE 从证据状态出发，保留独有内容，避免将同一事实反复计分。'),
        t('Evidence states · Fixed budgets · Replication invariance','证据状态 · 固定预算 · 复制不变性'),
        t('Evidence boundary: theoretical results under stated credit rules, with controlled ECHO-WEB evaluations.','证据边界：理论结论有明确的计分规则前提，实验基于受控 ECHO-WEB 评测。'), copies_visual),
    }
    panels = ''
    for key, num, title, label in items:
        question, description, concepts, boundary, visual = copy[key]
        panels += f'''<article class="wsdm-panel" id="wsdm-{key}" data-wsdm-panel="{key}">
          <div class="wsdm-copy"><p class="wsdm-kicker">{num} / {t('FIRST-AUTHOR RESEARCH','第一作者研究')}</p><h3>{title}</h3><p class="wsdm-question">{question}</p><p class="wsdm-description">{description}</p><p class="wsdm-concepts">{concepts}</p><p class="wsdm-authors">{authors(key)}</p><a class="wsdm-details" href="{pub}#{key}">{t('Full title & research summary','完整标题与研究摘要')}<span aria-hidden="true">+</span></a><p class="wsdm-boundary">{boundary}</p></div>{visual}</article>'''
    return f'''<section class="wsdm-section" id="wsdm"><div class="wrap">
      <div class="wsdm-heading reveal"><div><p class="eyebrow">{t('NEW / WSDM 2027 FINDINGS','新近录用 / WSDM 2027 FINDINGS')}</p><h2>{t('Make intelligence<br><em>accountable.</em>','让智能的每一步<br><em>有据可查。</em>')}</h2></div><div class="wsdm-intro"><span class="wsdm-accepted"><i></i>{t('3 papers accepted · First author','3 篇录用 · 第一作者')}</span><p>{t('Three connected questions about AI: what changed, what was knowable, and what counts as evidence.','围绕 AI 的三个相连的问题：什么发生了变化，什么在当时可知，什么才算新的证据。')}</p></div></div>
      <div class="wsdm-exhibit reveal"><div class="wsdm-tabs" aria-label="{t('Explore WSDM research','探索 WSDM 研究')}" hidden>{tabs}</div>{panels}</div>
      <p class="wsdm-footer">{t('Explore the ideas above. Publication records include full author lists and the scope of each result.','操作上方演示，探索研究思想。完整作者名单与结论适用范围见各项成果记录。')}</p>
      </div></section>'''
