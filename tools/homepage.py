"""Editorial homepage and shared navigation; all interactive data is local."""
from authorship import talk_label
from html import escape
from research_lab import research_lab
from wsdm_showcase import wsdm_showcase
from content import overview_group, GITHUB, SCHOLAR, AUTHOR, GH, ORCID
from journal_context import sage_feature

def link(url, text, cls=''):
    return f'<a href="{escape(url, quote=True)}" class="{cls}">{text}</a>'

def icon(name):
    paths = {'book':'<path d="M3 4h7l2 2 2-2h7v15h-7l-2 2-2-2H3zM12 6v15"/>',
             'code':'<path d="m8 7-5 5 5 5m8-10 5 5-5 5M14 4l-4 16"/>',
             'mail':'<rect x="3" y="5" width="18" height="14" rx="3"/><path d="m3 6 9 7 9-7"/>',
             'pause':'<path d="M8 5v14M16 5v14"/>',
             'spark':'<path d="m12 2 2.5 7.5L22 12l-7.5 2.5L12 22l-2.5-7.5L2 12l7.5-2.5z"/>'}
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{paths[name]}</svg>'

def header(zh, active):
    t = lambda en, cn: cn if zh else en
    path = '/zh/' if zh else '/'
    other = ('/' if zh else '/zh/')+('publications.html' if active=='index' else '')
    return f'''<a href="#main" class="skip">{t('Skip to content','跳至正文')}</a><header class="top"><div class="wrap nav">
    <a class="brand" href="{path}" aria-label="Zida Yang home"><span class="stamp">zy<span>.</span></span><span class="brand-sub">{t('AI RESEARCH','人工智能研究')}</span></a>
    <nav aria-label="{t('Main navigation','主导航')}">{link(path+'#research-atlas',t('Research','研究'))}{link(path+'publications.html',t('Publications','成果'),'active' if active=='index' else '')}{link(path+'#projects',t('Open source','开源'))}{link(path+'#about',t('About','关于'))}</nav>
    <div class="nav-tools"><button class="motion-toggle" type="button" aria-pressed="false" hidden>{icon('pause')}<span>{t('Pause motion','暂停动效')}</span></button><a class="lang" href="{other}" lang="{t('zh-CN','en')}">{t('中文','EN')}</a></div></div></header>'''

def footer(zh):
    t = lambda en, cn: cn if zh else en
    return f'''<footer><div class="wrap footer-main"><div class="footer-name">Zida Yang<span>杨子达</span></div><div>{t('Curiosity, made testable.','让好奇心，经得起检验。')}<div class="footer-links">{link(GITHUB,'GitHub')}{link(SCHOLAR,'Google Scholar')}{link(AUTHOR,'ACL Anthology')}</div></div></div><div class="wrap footer-bottom"><span>{t('Peking University · Guanghua School of Management','北京大学 · 光华管理学院')}</span><span>{t('Updated December 2026','更新于 2026 年 12 月')}</span><a href="#main">{t('Back to top','返回顶部')}</a></div></footer>'''

def homepage(zh, papers, repos):
    t = lambda en, cn: cn if zh else en
    pre = '../' if zh else './'
    path = '/zh/' if zh else '/'
    pub = path+'publications.html'
    themes = [
        ('Evidence','证据','What makes a decision trustworthy?','怎样的判断值得信任？','Fixed criteria. Traceable evidence. Testable behavior.','固定标准，可追溯证据，可检验行为。'),
        ('Retrieval','检索','What could we know at that moment?','在那一刻，我们能知道什么？','Time-aware knowledge. Independent sources. Auditable answers.','时间可用性，独立来源，可审计回答。'),
        ('Embodied AI','具身智能','How does an agent know it made progress?','智能体如何知道自己取得了进展？','Perception, memory, and action in the physical world.','连接真实世界中的感知、记忆与行动。')]
    buttons = ''.join(f'<button type="button" data-theme="{i}" aria-pressed="{str(i==0).lower()}" data-question="{t(q,cq)}" data-detail="{t(d,cd)}">{t(en,cn)}</button>' for i,(en,cn,q,cq,d,cd) in enumerate(themes))
    hero = f'''<section class="hero wrap"><div class="hero-copy">
    <div class="identity"><img src="{pre}assets/zida-yang.jpg" alt="{t('Zida Yang','杨子达')}" width="60" height="60"><div><span class="eyebrow">PEKING UNIVERSITY</span><span>{t('Ph.D. student · Guanghua School of Management','光华管理学院 · 博士研究生')}</span></div></div>
    <h1>Zida Yang<span lang="zh">杨子达</span></h1><p class="hero-statement">{t('Building AI<br><span>worth trusting.</span>','让人工智能<br><span>更值得信任。</span>')}</p>
    <p class="hero-description">{t('I turn theories of human choice into rules that AI systems can learn and test. I study how people weigh evidence, how decisions change with context and how to tell when a model has learned the wrong lesson.','我研究如何用领域理论增强 AI 的决策能力。人们依据什么做选择？情境改变时，哪些判断应该跟着变？我把这些问题写成模型可以学习的规则，再设计实验，检验它究竟学到了什么。')}</p>
    <div class="actions">{link('#research-atlas',icon('book')+t('Explore research','探索研究'),'btn')}{link(pub,t('All publications','全部成果'),'btn btn-secondary')}</div>
    <div class="profile-links" aria-label="{t('Academic profiles and contact','学术资料与联系')}">{link(SCHOLAR,'Google Scholar')}{link(GITHUB,'GitHub')}{link(ORCID,'ORCID')}{link('https://openreview.net/profile?id=~Zida_Yang1','OpenReview')}{link('mailto:2401111090@stu.pku.edu.cn',t('Email','邮件'))}</div>
    <p class="hero-footnote">{t('Management Science & Information Systems · Ph.D. since 2024','管理科学与信息系统 · 2024 级博士研究生')}</p></div>
    <div class="hero-visual"><div class="visual-top"><span class="live-dot"></span><span>{t('A RESEARCH CONSTELLATION','研究星图')}</span><span class="visual-coordinate">E / R / A</span></div>
    <div class="constellation"><canvas id="constellation" aria-label="{t('Animated visualization of three interconnected research directions','三组相互关联的研究方向动画')}" role="img"></canvas><div class="orbit-label label-e">{t('Evidence','证据')}</div><div class="orbit-label label-r">{t('Reasoning','推理')}</div><div class="orbit-label label-a">{t('Action','行动')}</div><div class="orb-core">{icon('spark')}</div></div>
    <div class="visual-bottom"><div class="theme-tabs" aria-label="{t('Explore research directions','探索研究方向')}">{buttons}</div><div class="theme-caption" aria-live="polite"><h2 id="theme-question">{t(themes[0][2],themes[0][3])}</h2><p id="theme-detail">{t(themes[0][4],themes[0][5])}</p></div></div></div>
    <aside class="news"><span class="news-label">{t('LATEST RESEARCH','研究近况')}</span><div class="news-updates"><a href="#wsdm"><span class="accept-dot"></span><strong>WSDM 2027 Findings</strong><span>{t('3 first-author papers accepted','3 篇第一作者论文获录用')}</span></a><a href="{pub}#beyond-vote"><span class="accept-dot"></span><strong>AAAI 2027</strong><span>{t('Beyond Vote-NDCG accepted','Beyond Vote-NDCG 获录用')}</span></a><a href="#sage-open"><span class="accept-dot"></span><strong>Sage Open</strong><span>{t('Published · 29 Dec 2026 · JCR Q1','已发表 · 2026.12.29 · JCR Q1')}</span></a></div></aside></section>'''

    demo = f'''<div class="ranking-demo"><div class="demo-top"><span>{t('INTERACTIVE CONCEPT','交互概念演示')}</span><span class="fixed-pill">{t('Fixed rubric','固定评分标准')}</span></div><h3>{t('Change the pool.<br>Keep the evidence.','改变候选集合，<br>保持证据不变。')}</h3><div class="score-row"><span>{t('Review A','评论 A')}</span><div class="score-track"><i style="--score:72%"></i></div><b>7.2</b><span class="stable">{t('Fixed','不变')}</span></div><div class="score-row"><span>{t('Review B','评论 B')}</span><div class="score-track"><i style="--score:54%"></i></div><b>5.4</b><span></span></div><div class="score-row new-candidate"><span>{t('Review C','评论 C')}</span><div class="score-track"><i style="--score:88%"></i></div><b>8.8</b><span class="stable">{t('New','新增')}</span></div><div class="pool-result" role="status">{t('Review A: rank 1 of 2. Score: 7.2.','评论 A：2 项中排名第 1，分数 7.2。')}</div><button type="button" class="pool-toggle" aria-pressed="false">{t('Add a stronger candidate','加入更强的候选')}</button><p class="demo-disclaimer">{t('Illustrative scores, not experimental results. Ranks can change; the same evidence receives the same score.','分数仅为概念示例，并非实验结果。排名可以改变，同一证据的分数保持不变。')}</p></div>'''
    featured = f'''<section class="section wrap" id="research"><div class="section-head reveal"><div><p class="eyebrow">{t('QUESTIONS INTO CONTRIBUTIONS','从问题到研究贡献')}</p><h2>{t('Selected research<span>.</span>','代表研究<span>。</span>')}</h2></div>{link(pub,t('All publications','全部学术成果'),'textlink')}</div>
    <article class="flagship reveal"><div class="flagship-copy"><div class="badges"><span>AAAI 2027</span><span>{t('Accepted','已录用')}</span><span>{t('Co-first author · Project lead','共同第一作者 · 项目负责人')}</span></div><h3>Beyond<br> Vote-NDCG</h3><p class="flagship-subtitle">{t('A review ranking should stand on its evidence.','让评论排序建立在证据之上。')}</p><p>{t('We fix the buyer questions before reading the candidate reviews, then score extracted text and image evidence. The result is an interface for testing what a ranking depends on — and what it should stay independent of.','在读取候选评论之前固定买家问题，再依据抽取的文本与图像证据评分。通过可检验的接口，明确排序依赖什么，以及不应受什么影响。')}</p>{link(pub+'#beyond-vote',t('Research details','研究详情'),'textlink')}</div>{demo}</article>'''
    cards = ''
    for id,name,visual in [('2026.emnlp-main.1205','EMER-Guard','guard'),('2026.emnlp-main.1494','Beyond Static Grounding','grounding'),('evovla','EvoVLA','robot')]:
        p = next(x for x in papers if x['id']==id)
        if visual=='robot':
            cover = f'<img loading="lazy" src="{pre}assets/evovla-stacking.jpg" width="640" height="360" alt="{t("EvoVLA robot stacking blocks","EvoVLA 机械臂堆叠积木")}"><span class="media-label">{t("REAL ROBOT EXPERIMENT","真实机器人实验")}</span>'
        elif visual=='guard':
            cover = f'<div class="protocol-visual"><div class="protocol-doc"><span></span><i></i><i></i><i></i></div><div class="protocol-check">✓</div><div class="protocol-caption">{t("INSTRUCTION → VERIFICATION","指令 → 规程核验")}</div><div class="scan-line"></div></div>'
        else:
            cover = f'<div class="grounding-visual"><div class="source-node n1">{t("Source A","证据 A")}</div><div class="source-node n2">{t("Source B","证据 B")}</div><div class="source-node n3">{t("Answer","回答")}</div><svg viewBox="0 0 400 220" aria-hidden="true"><path d="M90 70C180 70 180 110 295 110M90 150C180 150 180 110 295 110"/></svg><span class="grounding-label">{t("TEST THE CONNECTION","检验证据与回答的关系")}</span></div>'
        presentation = talk_label(p, zh)
        role = t('Co-first author','共同第一作者') if id=='evovla' else (t('Co-first & corresponding author','共同第一作者、通讯作者') if id=='2026.emnlp-main.1494' else t('Co-first author · Project lead','共同第一作者 · 项目负责人'))
        cards += f'<article class="research-card reveal"><a class="card-visual {visual}" href="{p["url"]}" aria-label="{name}">{cover}</a><div class="card-copy"><div class="card-meta">{p["venue"]}{presentation}</div><h3>{link(p["url"],name)}</h3><p>{escape(p["cn"] if zh else p["note"])}</p><div class="card-foot"><span>{role}</span>{link(p["url"],t("Read research","阅读研究"),"textlink")}</div></div></article>'
    featured += f'<div class="research-grid">{cards}</div></section>'

    # The research map provides a quick reading path before the deeper exhibits.
    directions = [
      ('evidence','01',t('Reliable language models','可靠语言模型'),t('When should an answer be trusted?','一个回答，何时值得信任？'),t('Behavioral contracts, evidence audits, and evaluation protocols that make model failures inspectable.','通过行为契约、证据审计与评测协议，让模型的失效方式可被检查。'),[('EMER-Guard','2026.emnlp-main.1205'),('SEAL-PR','2026.aacl-long.289')]),
      ('retrieval','02',t('Retrieval & decisions','检索与决策'),t('What evidence can a decision use?','一个决策，能使用哪些证据？'),t('Time-aware retrieval, evidence conservation, and adaptation or planning under explicit constraints.','研究时间感知检索、证据守恒，以及明确约束下的适应与规划。'),[('EXACT-Bench','exact'),('SAGE-PAIR','sage-pair')]),
      ('embodied','03',t('Embodied intelligence','具身智能'),t('How does perception become reliable action?','如何从感知走向可靠行动？'),t('Vision–language–action learning and geometric world models that connect reasoning to physical tasks.','通过视觉语言动作学习与几何世界模型，连接推理和物理任务。'),[('EvoVLA','evovla'),('MobileVLA-R1','mobile')]),
    ]
    direction_cards = ''
    for topic, number, title, question, description, examples in directions:
        example_links = ''.join(link(pub+'#'+pid,name) for name,pid in examples)
        direction_cards += f'<article class="direction direction-{topic} reveal"><div class="direction-top"><span>{number}</span><svg viewBox="0 0 100 40" aria-hidden="true"><path d="M2 30Q25 30 35 20T65 20T98 6"/><path d="M2 10Q25 10 35 20T65 20T98 34"/><circle cx="35" cy="20" r="4"/><circle cx="65" cy="20" r="4"/></svg></div><h3>{title}</h3><p class="direction-question">{question}</p><p>{description}</p><div class="direction-examples">{example_links}</div>{link(pub+"?topic="+topic,t("Explore this direction","查看这一方向"),"direction-link")}</article>'
    atlas = f'<section class="section wrap research-atlas" id="research-atlas"><div class="section-head reveal"><div><p class="eyebrow">{t("MY RESEARCH AGENDA","我的研究主线")}</p><h2>{t("Three connected directions<span>.</span>","三个方向，一条研究主线<span>。</span>")}</h2></div><p class="atlas-intro">{t("Making AI behavior understandable, testable, and useful.","让 AI 的行为可理解、可检验，并在真实问题中发挥作用。")}</p></div><div class="direction-grid">{direction_cards}</div><div class="atlas-foot"><span>{t("Also exploring the human side of AI.","同时关注 AI 背后的人与社会。")}</span>{link(pub+"?topic=people",t("AI & people","AI 与人"),"textlink")}</div></section>'
    recent = wsdm_showcase(zh, papers, pub)
    demos = f'<section class="lab-section" id="lab"><div class="wrap lab-grid"><div class="lab-intro reveal"><p class="eyebrow">{t("EXPLORE, DON’T JUST READ","亲手试一试")}</p><h2>{t("Research<br>in motion<span>.</span>","让研究<br>动起来<span>。</span>")}</h2><p>{t("A small change can reveal a lot about an AI system. Alter a source, move a decision through time, or watch a robot complete a real task.","一个微小的变化，就可能揭示 AI 系统的行为。改变一份证据，移动决策时间，或观看机器人完成真实任务。")}</p><div class="lab-legend"><span></span>{t("Two conceptual demos. One real experiment.","两组概念演示，一段真实实验。")}</div></div>{research_lab(zh,pre,pub)}</div></section>'

    projects = [
        ('Semantic COUNT audit',GH+'yzd2002/semantic-aggregation-audit-icde2027',t('Reproducible artifact','可复现实验'),t('Batch-fidelity checks, complete execution costs, and CPU replay of recorded results.','批量保真度检验、完整执行成本，以及基于记录结果的 CPU 复现。')),
        ('EvoVLA',GH+'AIGeeksGroup/EvoVLA',t('Collaborative research','合作研究'),t('Code and data for self-evolving vision–language–action models.','自进化视觉语言动作模型的代码与数据。')),
        ('MobileVLA-R1',GH+'AIGeeksGroup/MobileVLA-R1',t('Collaborative research','合作研究'),t('Reinforcement learning for mobile robot navigation and action.','用于移动机器人导航与行动的强化学习研究。')),
        ('Geometry-consistent worlds',GH+'AIGeeksGroup/Awesome-GC-VWM',t('Survey & reading list','综述与阅读清单'),t('With Hao Tang and Ling Shao, I study how video world models preserve geometry across views and time. IJCV requested a major revision.','与唐浩、邵岭等合作者梳理视频世界模型的跨视角与时序一致性。期刊稿获 IJCV 大修。'))]
    pcards = ''.join(f'<a href="{url}" class="project-card reveal"><div>{icon("code")}<span>{kind}</span></div><h3>{name}</h3><p>{desc}</p><span class="project-link">{t("Explore repository","浏览仓库")}</span></a>' for name,url,kind,desc in projects)
    kinds = {'Research fork':'合作研究 · Fork','Fork':'Fork','Repository':'研究仓库','Project':'项目','Profile':'个人资料','Website':'网站'}
    directory = ''.join(f'<li>{link(GITHUB+"/"+name,escape(name))}<span>{kinds[k] if zh else k}</span><p>{cn if zh else en}</p></li>' for name,k,en,cn in repos)
    resources = f'<section class="section wrap" id="projects"><div class="section-head reveal"><div><p class="eyebrow">{t("IDEAS YOU CAN BUILD ON","让研究可以被继续构建")}</p><h2>{t("Open by design<span>.</span>","开放研究<span>。</span>")}</h2></div>{link(GITHUB,"GitHub / yzd2002","textlink")}</div><div class="project-grid">{pcards}</div><details class="repos"><summary>{t("All public repositories","全部公开仓库")}<span>{len(repos)}</span><i aria-hidden="true">+</i></summary><ul>{directory}</ul></details></section>'
    about = f'''<section class="about-section" id="about"><div class="wrap about-grid"><div class="about-photo reveal"><img loading="lazy" src="{pre}assets/zida-yang.jpg" alt="{t('Portrait of Zida Yang','杨子达肖像')}" width="192" height="256"><span>杨子达 / Zida Yang</span></div><div class="about-copy reveal"><p class="eyebrow">{t('THE PERSON BEHIND THE QUESTIONS','问题背后的人')}</p><h2>{t('Curiosity.<br>Rigor. Real-world impact.','保持好奇，<br>严谨求证，走向现实。')}</h2><p>{t('I am a Ph.D. student at the Guanghua School of Management, Peking University, where I began my doctoral studies in 2024. My research sits at the intersection of artificial intelligence and management science and information systems.','我于 2024 年进入北京大学光华管理学院攻读博士学位，研究方向为管理科学与信息系统，关注人工智能与管理科学的交叉问题。')}</p><p>{t('I am drawn to the gap between a system that appears capable and one whose behavior we can actually understand. I work on making evidence, constraints, and decision processes explicit — and on bringing those ideas into retrieval systems and embodied agents.','我尤其关注看起来表现良好的系统，其行为是否真正能够被理解和检验。我尝试让证据、约束和决策过程变得明确，并将这些想法用于检索系统与具身智能体。')}</p><p>{t('Beyond models, I study the people behind AI. Two conference abstracts accepted for oral presentation at INDL-9 explore worker-verified traceability and worker participation in AI supply-chain governance.','在模型之外，我也关注 AI 背后的劳动者。两篇获 INDL-9 口头报告录用的会议摘要，分别探讨劳动者核验的可追溯性，以及劳动者参与 AI 供应链治理。')}</p><div class="inline">{link('https://indl-9.sciencesconf.org/736729',t('INDL-9 · Traceability · Oral','INDL-9 · 可追溯性 · Oral'),'textlink')}{link('https://indl-9.sciencesconf.org/736739',t('INDL-9 · Governance · Oral','INDL-9 · 治理 · Oral'),'textlink')}</div></div></div></section>
    <section class="contact wrap reveal"><div><p class="eyebrow">{t('LET’S COMPARE QUESTIONS','从一个好问题开始交流')}</p><h2>{t('Good research starts<br>with a conversation.','期待与您交流，<br>让好问题成为好研究。')}</h2></div><div><p>{t('Interested in trustworthy AI, retrieval, or embodied intelligence? I’d be glad to connect.','如果您也关注可信 AI、信息检索或具身智能，欢迎交流研究与合作想法。')}</p>{link('mailto:2401111090@stu.pku.edu.cn',icon('mail')+t('Get in touch','联系我'),'btn')}<span class="email">2401111090@stu.pku.edu.cn</span></div></section>'''
    journal = sage_feature(zh, next(p for p in papers if p['id']=='sage-screenwriting'), pub)
    # Direct reading paths keep the long-form exhibits optional for busy readers.
    entries = [('all', t('All records','完整目录'), len(papers))]
    for key, label in [('papers', t('Published & accepted','已发表与录用')),
                       ('preprint', t('Preprints','预印本')),
                       ('abstract', t('Conference abstracts','会议摘要'))]:
        entries.append((key, label, sum(overview_group(p)==key for p in papers)))
    entry_links = ''.join(f'<a href="{pub}{"" if key=="all" else "?type="+key}"><span>{label}</span><b>{count:02d}</b></a>' for key,label,count in entries)
    entry = f'<section class="wrap research-entry" aria-label="{t("Browse publication records","浏览成果目录")}"><div><p class="eyebrow">{t("THE FULL RECORD","研究全貌")}</p><p>{t("Explore my<br>research record.","研究成果<br>分类浏览")}</p></div><nav>{entry_links}</nav></section>'
    return hero+entry+atlas+featured+recent+journal+demos+resources+about
