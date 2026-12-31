# Zida Yang · 杨子达

Bilingual academic website for Zida Yang, a doctoral student at Guanghua School of Management, Peking University.

- [English homepage](https://yzd2002.github.io/)
- [中文主页](https://yzd2002.github.io/zh/)
- [Research index](https://yzd2002.github.io/publications.html)

## Editing the site

Edit publication and repository entries in `tools/content.py`. Bilingual homepage copy and navigation live in `tools/homepage.py`; the WSDM exhibit is in `tools/wsdm_showcase.py`. The complete research index is rendered by `tools/publications.py`; `tools/research_metadata.py` contains bilingual reading aids and topic assignments. `tools/build.py` generates all four pages. Run `python tools/build.py` and commit the generated pages. Preview from the repository root with `python -m http.server`.

GitHub Pages serves the committed HTML from the root of the main branch. The site works without third-party fonts, analytics, or a runtime API key.

The research constellation is an original canvas illustration with three geometric states. The candidate-pool, evidence-conflict, and temporal-retrieval interactions use illustrative inputs, not experimental measurements. Motion can be paused; the site also honors `prefers-reduced-motion`. Canvas animation stops when outside the viewport or when the document is hidden. Publication content remains available without JavaScript.

EvoVLA video and model figures are credited to the [team project](https://aigeeksgroup.github.io/EvoVLA/). The stacking clip is the complete external-camera sequence at 3× playback speed, with an MP4 for accessible playback and a GIF for sharing. ACL citation files are the original ACL Anthology BibTeX records; the SAGE-PAIR BibTeX is transcribed from its arXiv metadata. JS and CSS URLs contain content fingerprints to prevent incompatible cached assets.

## December 2026 content update

- Added Beyond Vote-NDCG with AAAI 2027 acceptance and author order supplied by the author. Its summary is based on the supplied manuscript. The anonymous submission and review materials are not distributed by this site; no public paper URL has been invented.
- WSDM 2027 Findings entries preserve the author-supplied acceptance status. The three papers' full author lists, first-author credit, and research summaries were updated from the author's CMT submission summaries on December 1, 2026. The official [WSDM call](https://wsdm-conference.org/2027/cffp.html) distinguishes the submission track from the Findings publication track; a Main Track submission is not reported as a main-track acceptance. Conference abstracts, workshops, preprints, and proceedings remain separate categories.
- The EMNLP main conference entries distinguish posters and virtual presentation. GroundLM oral papers and INDL-9 oral abstracts retain their separate categories.
- EMER-Guard's co-first-author and project-leader credit is verified against the [published PDF](https://aclanthology.org/2026.emnlp-main.1205.pdf). Beyond Static Grounding's co-first and corresponding-author credit is verified against its [published PDF](https://aclanthology.org/2026.emnlp-main.1494.pdf).
- Updated the public repository directory, including the semantic COUNT audit artifact and the T3 Code fork. A repository name containing a conference name is not treated as acceptance evidence.

Design research: the clear research hierarchy of [Andrej Karpathy](https://karpathy.ai/), the editorial project presentation of [Brittany Chiang](https://brittanychiang.com/), and the exploratory interactions of [Bruno Simon](https://bruno-simon.com/). This site uses an original layout, illustrations, and implementation.

The WSDM update also draws on the interactive explanations of [Bartosz Ciechanowski](https://ciechanow.ski/) and the purposeful interface motion of [Josh W. Comeau](https://www.joshwcomeau.com/). No source code or visual assets were copied from these sites.

### WSDM exhibit behavior

- **MechEdit-Agent:** switch a declared operational action while the shared environment remains fixed. The map is conceptual and performs no flood simulation or real-world outcome prediction.
- **EXACT-Bench:** select among four combinations of target date and evidence cutoff. The illustration distinguishes historical invariance, unavailable future evidence, and newly available evidence. It illustrates a retrieval contract, not general forecasting ability.
- **CONSERVE:** vary exact copies from one to six and optionally add a distinct fact to one page. Repetition preserves the unique evidence count; new content changes it. No runtime claim of implementing or benchmarking CONSERVE is made.
- Tabs support arrow keys, Home, End, focus indication, accessible panel names, and direct section links. Motion respects the global pause setting and reduced-motion preference. All publication descriptions remain readable without JavaScript.

## Bibliography and reading experience audit

The [1 December 2026 reconciliation](docs/bibliography-audit-2026-12-01.md) maps every record from the complete Google Scholar profile to its disposition. That snapshot contains 21 distinct records: 15 authored Scholar records, four author-confirmed acceptances, and two conference abstracts. A whole-workshop proceedings record is not counted as a personally authored paper.

The research library supports topic, publication-type and keyword filters, shareable filter URLs, bilingual navigation with filter preservation, a compact reading mode, print styles, and BibTeX copying. A paper permalink clears incompatible filters so the requested paper remains reachable. On phones, native topic/type selectors replace the desktop sidebar. All records remain readable with JavaScript disabled.

The homepage introduces three research directions with representative papers, direct academic profile links, and concise contribution summaries. Publication titles and author order remain authoritative; topic groupings are editorial reading aids. Mobile layouts prioritize identity, research links and current work before the animated constellation. Visual motion remains pausable and honors system reduced-motion settings.

## Publication update, 31 December 2026

[Sage Open 16(4)](https://doi.org/10.1177/21582440261518235) published the screenwriting article online on 29 December 2026. The [publisher deposit](https://api.crossref.org/works/10.1177/21582440261518235) records its DOI, author order and online date. The 2025 JCR context is documented in the [journal note](docs/sage-open-2026-12-08.md).

The bilingual index contains **24 distinct records**, with **20 published or accepted works** (13 conference papers including Findings, 3 journal articles, 3 workshop papers and 1 journal supplement), plus 2 preprints and 2 conference abstracts. The journal revision of the video world model survey shares one entry with the SSRN preprint. A revision request is not an acceptance.

Run `python tools/profile.py` after rebuilding the site. The generated `profile/README.md` is also used in the [GitHub profile repository](https://github.com/yzd2002/yzd2002).

## Publication maintenance

The bibliography lives in `tools/content.py`, with verified author-role annotations in `tools/authorship.py`. Run `python tools/build.py` for the bilingual website and `python tools/profile.py` for the matching GitHub profile copy in `profile/README.md`. Update both outputs together. Source scope and unresolved details are documented in `docs/bibliography-audit-2026-12-08.md`.
