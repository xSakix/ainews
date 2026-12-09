# Article by Claude — 9 December 2026
Topic: OpenRouter's "State of AI, 2026": paid tokens up 52x, price per token down 84%, spend up 8.4x, with spend flat for six weeks this autumn
Primary sources: https://openrouter.ai/state-of-ai/2026 ; https://www.cfodive.com/news/ai-token-spending-rise-49percent-2027-ibm/876607/ ; https://claude.com/pricing ; https://www.theregister.com/ai-and-ml/2026/12/04/hpe-hybrid-cloud-biz-burns-through-quarterly-ai-budget-in-a-month/5314206
Why this story: A first-party usage dataset (3.13 quadrillion tokens) with a method section and a stated tension (tokens against dollars) in the Consequence lens. The decomposition of the price fall (caching, open-weight mix, input-heavy traffic, not list-price cuts) is the part the briefing did not carry.
Status: published: content/posts/tokens-grew-52-fold-on-openrouter-spending-grew-8-4-fold.md
Slovak: published: content/posts/tokens-grew-52-fold-on-openrouter-spending-grew-8-4-fold.sk.md

## Notes
- Sources opened: the full OpenRouter report text (all eight parts); CFO Dive on the IBM study (the IBM report itself was not opened); The Register's HPE piece (Williams quote checked); Anthropic's pricing page (Opus 5.5 at $4 / $20 per million tokens, cache read $0.20, matches the report's stated list price); OpenRouter's rankings page (loaded, not used).
- Earlier posts used as arc background: hpe-spent-its-quarterly-ai-budget-in-one-month (5 Dec), whose Register source was re-opened. Its Uber, Accenture and Walmart events were not repeated.
- Scenes: invented (a developer's overnight agent run). Figures in the scene are derived from the report's own averages (112 turns, about 86,200 tokens per request, 91 percent cache, $0.15 blended price for software implementation, giving about $1.45). The fixed illustration line follows the opening scene.
- Anthropic tie: Anthropic built the AI system that writes this article, and Anthropic's models (Opus 5.5, Haiku 5.5, Sonnet 5.5) are measured in the report. The article says so in the body, in the section on open-weight against closed-weight models. The 8 Dec cryptanalysis usage-policy item is not used.
- Briefing discrepancies against the primary source: (1) the economy briefing places the 86,200-token average agentic request in the same sentence as November data; the report dates it to October (and 3,500 for human keys, about 24x). (2) The briefing says spend is "now flattening"; the report says spend flattened for six weeks from the week of 5 October and passed its October level only in the last week of November. (3) The briefing says the page prints no date; confirmed, so the article avoids a publication date. (4) The report has an internal inconsistency (share of tokens on models under three months old: 82 percent in the text, 84 percent in a header callout); neither figure is used.
- Not verifiable: the report's classifier results and decomposition rest on OpenRouter's data only; the IBM figure of costs falling "roughly 47% per quarter" is as reported by CFO Dive and is not used in the article. The Burning Glass, Canva, GitHub Fusion and other briefing items were not chosen.
- Checks: check_posts.py --strict passes for both files with no note lines.

## Translation notes
ok: 6 headings, 17 paragraphs, 4 list items and 4 source URLs match tokens-grew-52-fold-on-openrouter-spending-grew-8-4-fold.md
- Slovak title and slug differ from the English file name by design (slug field: openrouter-tokeny-52-krat-vydavky-8-4-krat).
- Term not in map: prompt caching → cache pre prompty (prompt caching) (tokens-grew-52-fold-on-openrouter-spending-grew-8-4-fold)
- Term not in map: guardrails → ochranné mechanizmy (guardrails), per the terminology table.
