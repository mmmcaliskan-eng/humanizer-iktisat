# LLM writing patterns in English economics papers

Examples are fictional and show style only. Each Before contains every fact in its After; edits add no facts.

## Content patterns

### 1. Significance inflation
Signs: "plays a pivotal/crucial role", "in the evolving landscape of", "underscores the critical importance", "a key driver", "of paramount importance".
Before: Exchange rate pass-through plays a pivotal role in the evolving landscape of monetary policy in emerging markets.
After: When exchange rate pass-through is high, interest rate decisions have a weaker effect on inflation in emerging markets.
Fix: Say why it matters. If the reason is not in the text, just remove the ornament.

### 2. Vague attribution and flattened evidence
Signs: "Studies have shown", "A growing body of literature", "Experts argue" with one citation or none.
Before: A growing body of literature has shown that reserve accumulation reduces vulnerability (Aizenman and Lee, 2007).
After: Aizenman and Lee (2007) found that reserve accumulation reduces vulnerability.
Fix: One citation: name it, past tense. Several: "several studies report". Conflicting: set them against each other. Mechanisms: "may".

### 3. Superficial -ing tails
Signs: "..., highlighting the importance of", "..., underscoring the need for", "..., reflecting the complex interplay of".
Fix: Delete the tail. If it carried a real point, give that point its own sentence with its own subject.

### 4. Promotional and novelty language
Signs: "novel", "groundbreaking", "first-of-its-kind", "sheds new light", "fills a critical gap", "offers valuable insights".
Fix: State the contribution concretely: which data, period, method or result is new.

### 5. Content-free evaluation and empty previews
Signs: "This is a noteworthy finding.", "This result has important implications.", "Understanding X requires careful consideration of Y."
Fix: Delete; let the next sentence carry the point, or state the concrete reason.

### 6. Formulaic limitations and conclusions
Signs: "Despite these limitations, the study offers...", "Future research should explore...", "The findings have important policy implications."
Fix: Name the specific limitation (sample period, identification, data frequency) and the specific implication.

## Language patterns

### 7. AI vocabulary (candidates, read in context)
delve, intricate, interplay, landscape, tapestry, realm, pivotal, crucial, paramount, underscore, showcase, highlight (as filler), foster, leverage (verb, outside finance), navigate (metaphor), multifaceted, nuanced, holistic, comprehensive (as praise), meticulous, commendable, notably (stacked), robust (decorative), seamless, unprecedented, shed light, pave the way, a testament to.
Note: "leverage" as a balance-sheet term, "robust standard errors" and "robustness checks" are technical and stay.

### 8. Copula avoidance
Signs: "serves as", "stands as", "represents", "functions as" where "is" works.

### 9. Not only X but also Y
Fix: "X and Y", unless the contrast is the point. At most once per paragraph.

### 10. Forced triplets
Signs: "efficiency, transparency, and accountability" where the paper studies two of them.
Fix: List what the paper actually covers.

### 11. Stacked hedging
Signs: "may potentially suggest", "could possibly contribute", "suggesting that X may be associated with Y".
Fix: One hedge per claim.

### 12. Filler phrases
"In order to" to "To"; "Due to the fact that" to "Because"; "It is worth noting that" deleted; "In the context of" often deleted.

### 13. Independent clauses chained with ", and"
Signs: ", and this...", ", and it...", one subject carrying three predicates separated by statistics.
Fix: Name the relation (because, whereas, most strongly for) or split the sentence.

### 14. Repeated replacement phrase
When a model avoids "statistically significant" it often repeats one substitute ("excluded zero", "carried the effect") across paragraphs. Use standard terms; vary only non-technical wording.

### 15. Defined-term drift
One name per defined variable, shock, channel, regime or sample. "Pass-through", "transmission" and "spillover" are not interchangeable once one is defined.

## Style

### 16. Em dashes
A known LLM marker. In model-drafted text replace them with commas, parentheses or periods. In the author's own text one or two per page may stay.

### 17. Title Case headings and curly quotes
Follow the journal style; most economics journals use sentence case for subsections.

## Not LLM markers in economics (keep)

"via" (transmission via the credit channel), "yield" (bond yield, yield curve, and "yields an estimate" in econometrics), "linked to", "However", "In contrast", "Thus", "Moreover" used sparingly, "we find", passive voice in data and estimation descriptions, "robust standard errors", "Granger-causes", functional adverbs (approximately, slightly, consistently).
