"""Bilingual reading aids; publication facts remain in content.py.

Topics are editorial groupings, not venue classifications. Short descriptions
summarize the linked papers; they do not claim personal task-level contributions.
"""

TOPICS = {
    'evidence': ('Reliable language models', '可靠语言模型'),
    'retrieval': ('Retrieval & decisions', '检索与决策'),
    'embodied': ('Embodied AI & world models', '具身智能与世界模型'),
    'people': ('AI & people', 'AI 与人'),
}

# id: (topic keys, English reading aid, Chinese reading aid)
READING = {
    'script-ethics-cn': (('people',), 'Examines how AI-generated screenplays intersect with screen ethics and representations of national identity.', '讨论 AI 生成剧本与影视伦理、国家形象建构之间的关系。'),
    'script-comparison-cn': (('people','evidence'), 'Compare Chinese screenplay continuations through narrative structure, text quality, and culturally specific expression.', '从叙事结构、文本质量与文化表达等维度，对比大语言模型的中文剧本续写表现。'),
    'sage-screenwriting': (('people','evidence'), 'Distinguish narrative consistency from authorship judgments through a reproducible benchmark audit and a review of attribution studies.', '通过可复现的基准审计与作者归属研究综述，区分剧本叙事一致性和读者对创作者的判断。'),
    'beyond-vote': (('evidence','retrieval'), 'Score each review against fixed questions and extracted evidence, independently of the candidate pool.', '依据固定问题与抽取证据为评论评分，使同一评论的分数不随候选池变化。'),
    'mechedit': (('retrieval',), 'Compare declared emergency interventions through an auditable, mechanism-editable event twin.', '通过可审计、可编辑机制的事件孪生，比较显式声明的应急干预方案。'),
    'exact': (('retrieval',), 'Separate when a fact applies from when its evidence becomes available, and test for hindsight leakage.', '区分事实生效时间与证据可得时间，检验检索系统是否使用了当时尚未知晓的信息。'),
    'copies': (('retrieval','evidence'), 'Preserve distinct evidence without letting duplicate or overlapping documents manufacture support.', '保留独有证据，避免重复或部分重叠的文档人为增加支持强度。'),
    '2026.aacl-short.30': (('evidence',), 'Isolate manuscript instructions from scientific evidence, and bind AI-review critiques to admissible spans.', '隔离稿件中的指令与科学证据，使 AI 评审意见对应经过筛查的证据片段。'),
    '2026.findings-aacl.136': (('evidence',), 'Treat prompt rewrites as explicit output transformations; measure correctness and transformation consistency separately.', '将提示改写视为显式的输出变换，分别检验答案正确性与变换一致性。'),
    '2026.emnlp-main.1205': (('evidence',), 'Verify emergency instructions against protocol-grounded hazards while measuring unnecessary refusals.', '依据应急规程识别指令风险，同时衡量对安全建议的误拦。'),
    '2026.emnlp-main.1494': (('evidence','retrieval'), 'Test whether RAG answers respond correctly to removed, conflicting, reordered, or distracting evidence.', '通过删除、冲突、重排与干扰证据，检验 RAG 回答的行为是否符合预期。'),
    '2026.emnlp-main.1270': (('evidence','retrieval'), 'Use a frozen rubric and antisymmetric scoring to make argument judgments invariant to speaker order.', '通过固定评分标准与反对称计分，检验论证判断对陈述顺序的稳定性。'),
    '2026.groundlm-1.18': (('evidence','retrieval'), 'Audit whether a citation remains valid at the target time, then answer, warn, retrieve, or abstain.', '核查引用在目标时间是否仍有效，再选择回答、警示、继续检索或拒答。'),
    '2026.groundlm-1.24': (('evidence','retrieval'), 'Expose solver-verified evidence in scheduling dialogue, distinguishing encoded feasibility from user intent.', '在排程对话中提供求解器验证证据，区分编码约束的可行性与用户真实意图。'),
    '2026.groundlm-1.77': (('evidence',), 'Evaluate targeted post-training gains together with complementary abstraction regression, retention, and drift.', '联合评估后训练的目标收益、互补抽象能力退化、能力保留与预测漂移。'),
    'sage-pair': (('retrieval',), 'Adapt a frozen recommender to sparse feedback through source-pretrained residuals and user-conditioned routing.', '利用源域预训练残差与用户条件路由，使冻结的推荐模型适应稀疏反馈。'),
    'evovla': (('embodied',), 'Combine progress-aware rewards, exploration, and selective memory for self-evolving vision–language–action models.', '结合进度感知奖励、探索与选择性记忆，研究自进化视觉语言动作模型。'),
    'mobile': (('embodied',), 'Align reasoning with actions and use reinforcement learning for vision–language navigation on mobile robots.', '结合推理与动作对齐及强化学习，研究移动机器人的视觉语言导航。'),
    'geometry': (('embodied',), 'Organize video world models around geometric consistency across views, time, and physical interactions.', '围绕跨视角、跨时间与物理交互的几何一致性，梳理视频世界模型。'),
    'teacher-stress': (('people',), 'Examine vocational-teacher stress through the job demands–resources model and AI intervention.', '结合工作要求—资源模型与 AI 干预，讨论职业教师的心理压力。'),
    'indl-lineage': (('people',), 'Explore worker-verified traceability as infrastructure for human-centric AI supply chains.', '探讨以劳动者核验的可追溯机制支撑以人为本的 AI 供应链。'),
    'indl-lbom': (('people',), 'Explore a Labour Bill of Materials to make human work visible in AI supply-chain governance.', '探讨通过劳动材料清单，让 AI 供应链治理中的人类劳动变得可见。'),
    'cost': (('people',), 'Compare GPT-5.2 and Qwen-Max on Chinese film-script continuation.', '比较 GPT-5.2 与 Qwen-Max 在中文电影剧本续写任务中的表现。'),
    'ptcp': (('people',), 'Study asymmetry in PTCP bias through the lens of loss aversion.', '从损失厌恶角度研究 PTCP 偏差的非对称性。'),
}
