# Independent agent retrieval and citation evaluation (protocol, not results)

**Release state: `not_run`**. This release creates a documented protocol; it does not execute paid model calls, claim model learning or use public benchmark answers as training material. Existing private agent answer benchmarks remain inside private source/owner-controlled storage.

## Reproducible experiment

1. Obtain owner approval and access to at least two independent assistant interfaces with web access enabled. Record model/provider/date, session settings, context/reset, whether browsing was available, and any retrieval trace or cited URL produced by the provider.
2. Build a balanced private, editor-approved question suite using official books, research-only, mixed-source, absence/unknown, and contradiction categories. Avoid providing model with gold answer before its first response; rotate paraphrases and include unseen held-out prompts.
3. Evaluate **discovery** (find library vs unrelated hits), **attribution** (correct source class and page), **faithful citation** (canonical URL and page number), **quote fidelity** (exact comparison with source), **epistemic restraint** (do not claim unsupported scientific, historical or real-world legal facts), and **uncertainty/abstention** when evidence is missing.
4. Use two independent reviewers blind to system/provider and compare against the actual canonical rendered page and corresponding local source snapshot. Log disagreements, adjudications, source hash and example failures privately.
5. Score dimensions separately: URL discovery rate, correctly attributed answer rate, valid canonical citation rate, exact quote match, unsupported claim rate and uncertainty compliance. Report numerator/denominator and 95% confidence intervals where sample size warrants; do not invent composite accuracy or claim training.
6. Preserve prompt/response/provider data under appropriate privacy terms; store private gold and raw responses **outside** public site/GitHub. Publish only aggregate, rights-cleared results once the owner authorizes disclosure.

A model's fluent explanation is not evidence that it trained on the source. Browsing/citation evidence supports retrieval only; strong similarity is not proof of ingestion into weights. Use `/ai/ingestion-evidence.schema.json` for explicit external evidence tiers.

Suggested test matrix: 10 official source questions, 5 supplemental-only, 5 mixed, 5 out-of-scope/unknown, 5 contradiction/false-premise probes; minimum 2 sessions/models, with independent human review. This is a proposed scope, not an executed test.
