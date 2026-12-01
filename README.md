# Zida Yang · 杨子达

Bilingual academic website for Zida Yang, a doctoral student at Guanghua School of Management, Peking University.

- [English homepage](https://yzd2002.github.io/)
- [中文主页](https://yzd2002.github.io/zh/)
- [Research index](https://yzd2002.github.io/publications.html)

## Editing the site

Edit publication and repository entries in `tools/content.py`. Bilingual homepage copy and navigation live in `tools/homepage.py`; the complete research index is rendered by `tools/build.py`. Run `python tools/build.py` and commit the generated pages. Preview from the repository root with `python -m http.server`.

GitHub Pages serves the committed HTML from the root of the main branch. The site works without third-party fonts, analytics, or a runtime API key.

The research constellation is an original canvas illustration with three geometric states. The candidate-pool, evidence-conflict, and temporal-retrieval interactions use illustrative inputs, not experimental measurements. Motion can be paused; the site also honors `prefers-reduced-motion`. Canvas animation stops when outside the viewport or when the document is hidden. Publication content remains available without JavaScript.

EvoVLA video and model figures are credited to the [team project](https://aigeeksgroup.github.io/EvoVLA/). The stacking clip is the complete external-camera sequence at 3× playback speed, with an MP4 for accessible playback and a GIF for sharing. Citation files are the original ACL Anthology BibTeX records. JS and CSS URLs contain content fingerprints to prevent incompatible cached assets.

## December 2026 content update

- Added Beyond Vote-NDCG with AAAI 2027 acceptance and author order supplied by the author. Its summary is based on the supplied manuscript. The anonymous submission and review materials are not distributed by this site; no public paper URL has been invented.
- WSDM 2027 Findings entries preserve the author-supplied acceptance status. Conference abstracts, workshops, preprints, and proceedings remain separate categories.
- Preserved Oral labels for EMNLP, GroundLM, and INDL-9 entries, as confirmed by the author.
- EMER-Guard's co-first-author and project-leader credit is verified against the [published PDF](https://aclanthology.org/2026.emnlp-main.1205.pdf). Beyond Static Grounding's co-first and corresponding-author credit is verified against its [published PDF](https://aclanthology.org/2026.emnlp-main.1494.pdf).
- Updated the public repository directory, including the semantic COUNT audit artifact and the T3 Code fork. A repository name containing a conference name is not treated as acceptance evidence.

Design research: the clear research hierarchy of [Andrej Karpathy](https://karpathy.ai/), the editorial project presentation of [Brittany Chiang](https://brittanychiang.com/), and the exploratory interactions of [Bruno Simon](https://bruno-simon.com/). This site uses an original layout, illustrations, and implementation.
