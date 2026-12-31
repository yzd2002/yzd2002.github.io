"""Generate the GitHub profile from the same bibliography as the website."""
from pathlib import Path
from content import papers, SCHOLAR, AUTHOR, overview_group, publication_type

ROOT=Path(__file__).resolve().parents[1]
WEB='https://yzd2002.github.io/'

def record_link(p):
    return WEB+'publications.html#'+p['id']

def profile():
    counts = {key: sum(overview_group(p)==key for p in papers) for key in ('papers','preprint','abstract')}
    text=f'''# Zida Yang · 杨子达

**AI research · Peking University**

I am a Ph.D. student in Management Science and Information Systems at the **Guanghua School of Management, Peking University**. I turn theories of human choice into rules that AI systems can learn and test. I study which evidence should change a decision and how to detect shortcuts in model behavior.

[Academic website]({WEB}) · [中文主页]({WEB}zh/) · [All research]({WEB}publications.html) · [Google Scholar]({SCHOLAR}) · [ACL Anthology]({AUTHOR}) · [OpenReview](https://openreview.net/profile?id=~Zida_Yang1) · [ORCID](https://orcid.org/0009-0000-2386-2533) · [Email](mailto:2401111090@stu.pku.edu.cn)

## Research questions

- **When should an AI answer be trusted?** Behavioral contracts, protocol-grounded verification, and evidence-based evaluation. [Explore reliable language models]({WEB}publications.html?topic=evidence).
- **What evidence can a decision use?** Time-aware retrieval, evidence conservation, and explicit intervention mechanisms. [Explore retrieval and decisions]({WEB}publications.html?topic=retrieval).
- **How does perception become reliable action?** Vision–language–action learning and geometrically consistent world models. [Explore embodied intelligence]({WEB}publications.html?topic=embodied).

## Research highlights

- **[Sage Open 16(4)](https://doi.org/10.1177/21582440261518235)** · Published online **29 December 2026**. I am the second and corresponding author of [Evaluating Narrative Consistency and Authorship Attribution in AI Assisted Screenwriting]({WEB}publications.html#sage-screenwriting). [2025 JCR Q1, Social Sciences, Interdisciplinary](https://www.iit.comillas.edu/publicacion/info_revista/en/669/SAGE_Open).
- **IJCV** · Major revision requested for our [video world models survey]({WEB}publications.html#geometry) with Hao Tang, Ling Shao and colleagues. The public version is an SSRN preprint.
- **AAAI 2027** · [Beyond Vote-NDCG]({WEB}publications.html#beyond-vote) accepted. Co-first author and project lead.
- **WSDM 2027 Findings** · Three first-author papers accepted. [MechEdit-Agent]({WEB}publications.html#mechedit), [EXACT-Bench]({WEB}publications.html#exact) and [Copies Should Not Create Evidence]({WEB}publications.html#copies).

## Selected published work

**[EMER-Guard](https://aclanthology.org/2026.emnlp-main.1205/)** — EMNLP 2026 · Poster<br>
Verify emergency instructions against protocols while measuring both missed hazards and unnecessary refusals. Co-first author and project lead.

**[Beyond Static Grounding](https://aclanthology.org/2026.emnlp-main.1494/)** — EMNLP 2026 · Virtual presentation<br>
Test whether a RAG system responds correctly when supporting evidence changes. Co-first and corresponding author.

**[EvoVLA](https://aigeeksgroup.github.io/EvoVLA/)** — ECCV 2026<br>
Study progress-aware learning for long-horizon robot manipulation. Co-first author.

[![EvoVLA team experiment: a robot arm stacking blocks]({WEB}assets/evovla-stacking.gif)]({WEB}#robot-demo)

*A real robot experiment from the collaborative EvoVLA project, shown at 3× speed. [Paper, code, model and data](https://aigeeksgroup.github.io/EvoVLA/). [Try the website’s interactive research explanations]({WEB}#lab).*

## Complete research record

[**{counts['papers']} published or accepted works**]({WEB}publications.html?type=papers) · [{counts['preprint']} preprints]({WEB}publications.html?type=preprint) · [{counts['abstract']} conference abstracts]({WEB}publications.html?type=abstract)

<details>
<summary><b>Browse all {len(papers)} entries, with author order and confirmed roles</b> · updated 31 December 2026</summary>

'''
    categories=[('proceedings','Conference papers, published and accepted'),('journal','Published journal articles'),('workshop','Published workshop papers'),('supplement','Journal supplement'),('preprint','Preprints'),('abstract','Oral conference abstracts')]
    for key,label in categories:
        text+=f'### {label}\n\n'
        for p in sorted((p for p in papers if publication_type(p)==key),key=lambda p:-p['year']):
            names=p['authors'].replace('Zida Yang','**Zida Yang**').replace('杨子达','**杨子达**')
            text+=f'- **[{p["title"]}]({record_link(p)})**<br>\n  {names}. *{p["venue"]}*'
            if p['category']=='accepted': text+=' · Accepted'
            if p['id']=='sage-screenwriting': text+=' · [Published 29 Dec 2026](https://doi.org/10.1177/21582440261518235)'
            if p.get('revision_note'): text+=' · IJCV major revision requested'
            if p['presentation']: text+=' · '+p['presentation']
            text+='.'
            if p['role']: text+=' '+p['role']+'.'
            if p.get('equal'): text+=' Equal contribution: '+', '.join(p['equal'])+'.'
            if p.get('corresponding'): text+=' Corresponding author(s): '+', '.join(p['corresponding'])+'.'
            text+='\n\n'
    text+='''Author order follows the publication or supplied acceptance record. Equal-contribution and corresponding-author roles are stated only when confirmed. Journal quartiles are year- and category-specific; they are not used to label conference papers.

</details>

## Open research

- [Semantic COUNT audit](https://github.com/yzd2002/semantic-aggregation-audit-icde2027): reproducible fidelity checks, complete execution costs, and replay of recorded results.
- [EvoVLA](https://github.com/AIGeeksGroup/EvoVLA) and [MobileVLA-R1](https://github.com/AIGeeksGroup/MobileVLA-R1): collaborative research on embodied intelligence.
- [Geometry-consistent world models](https://github.com/AIGeeksGroup/Awesome-GC-VWM): a structured research reading list.

I welcome conversations about trustworthy AI, retrieval, and embodied intelligence — especially where a clear research question can become a testable system.
'''
    return text

if __name__=='__main__':
    target=ROOT/'profile'/'README.md'
    target.parent.mkdir(exist_ok=True)
    target.write_text(profile(),encoding='utf-8',newline='\n')
