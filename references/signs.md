# Signs of AI writing: the full list

**Source:** Wikipedia, "Wikipedia:Signs of AI writing" (advice page of WikiProject AI Cleanup), https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing, read on 2026-12-15 (the page itself says "As of December 2026"). Wikipedia text is under CC BY-SA 4.0; this file is a summary in plain English, with short quotes and the page's "words to watch" lists. The page is updated often; check it for newer signs.

## 0. Read this first (the page's own warnings)

- The list is **descriptive, not rules**. A sign only *suggests* AI; human writers (editorials, blogs, fan fiction, press releases) use many of these patterns too, because the models learned from human writing.
- **Do not just "fix the signs"**, the page says: that only makes detection harder. The real problem behind most signs is vague, puffed-up or unsupported content. Fix the content.
- **AI detectors** (GPTZero, Pangram and others) do better than chance but have real error rates. Paraphrasing, spacing and markup changes, and new models can fool them.
- **People are bad at spotting AI text.** One 2025 study found people no better than chance; a study on German theses found 57% recognition for AI texts and 64% for human texts. Expert annotators who use LLMs a lot found 90% of AI texts (and wrongly flagged 3.3% of human texts).
- Human writing is slowly picking up LLM habits, but LLM output is not becoming more human.
- **Why AI text looks like this:** a model picks the most statistically likely wording, so it "regresses to the mean". It drops specific, unusual facts and replaces them with generic, positive, important-sounding statements. The text becomes *less specific and more exaggerated* at the same time (example: "inventor of the first train-coupling device" becomes "a revolutionary titan of industry").

**Most common signs in new AI text (December 2026), according to the page:** Markdown formatting, AI-written edit summaries, hedging disclaimers about sources and how to use them, vague "connected with / associated with" wording, stressing that a source "identifies" or "lists" the subject, and chatbot notes left in hidden comments.

---

## A. Content

### 1. Puffing up significance, legacy and broader trends
The text claims that an ordinary detail represents or contributes to something bigger.
- **Words to watch:** *stands/serves as, is a testament/reminder, a crucial/pivotal/vital/significant/key role/moment, underscores/highlights its importance/significance, reflects broader, symbolizing its ongoing/enduring/lasting, contributing to the, setting the stage for, marking/shaping the, represents/marks a shift, key turning point, evolving landscape, focal point, indelible mark, deeply rooted, forms part of the wider, distinction matters/is important because*.
- Happens even for dull facts (place-name origins, population numbers). Sometimes it first admits the subject is minor, then praises its importance anyway.
- For animals and plants: overstated links to "the wider ecosystem" and long talk about conservation status even when none is known.
- Since mid-2026 it often comes with disclaimers or "the source identifies..." wording (see 4 and 18), e.g. "the episode indicates that... regarded... as a serious threat".
- Example: "established in 1989, marking a pivotal moment in the evolution of regional statistics".

### 2. "This has shaped discussions about..."
- **Words to watch:** *has/have shaped conversations/discussions/debate about*.
- Places the subject inside broad "debates" or "public discussions", often as a triple: "generated debate about authenticity, consent, and the psychological effects of...".

### 3. Over-stressing notability, attribution and media coverage
- **Words to watch:** *independent coverage, local/regional/national/[country] media outlets, music/business/tech outlets, trade publications, cited/featured/profiled in*.
- Lists the outlets that covered the subject and what kind of outlets they are, instead of saying what they reported. Often credits its own shallow analysis to a source. Most common in tools from mid-2025 to mid-2026.

### 4. Over-stressing what primary or tertiary sources "identify" (2026 on)
- **Words to watch:** *databases/records/listings/filings/materials identify/list/describe [subject] as..., was identified by [source] as..., is listed in, their professional profile lists*.
- Stiff, formulaic sentences about how a CV, database, website or newspaper *identified* the subject, repeated again and again.
- Example: "His parliamentary biography records that he served as...".

### 5. "Maintains an active social media presence"
- **Words to watch:** *maintains an active / a strong digital presence, social media presence*. Rare in human writing before about 2024.

### 6. Superficial analysis, often as an "-ing" tail
- **Words to watch:** *highlighting/underscoring/emphasizing..., ensuring..., reflecting/symbolizing..., contributing to..., cultivating/fostering..., encompassing..., enhancing..., valuable insights, align/resonate with*.
- A participle phrase is tacked onto the end of a sentence to comment on significance or impact ("..., further enhancing its significance as a dynamic hub"). Web-searching chatbots may pin these comments on a named source that never said it.

### 7. Vague "connection" or "association"
- **Words to watch:** *in connection with/to, connected with/to, in association with, associated with* (also *particularly/widely associated*).
- Says two things are "associated" instead of stating the relationship. "He later became associated with musical education in Knokke-Heist" instead of "He taught music in Knokke-Heist".

### 8. Vague attributions and overgeneralized opinions (weasel words)
- **Words to watch:** *industry reports, observers have cited, experts argue, some critics argue, several sources/publications* (when only a few are cited), *such as* (before a list that is actually complete).
- Presents one or two sources as a widely held view, mentions "scholars" while citing one person, or implies a list is longer than the sources show. (The page marks its examples as getting old.)

### 9. Formula endings about challenges and the future
- **Words to watch:** *Despite its... faces several challenges..., Despite these challenges, Challenges and Legacy, Future Outlook*.
- A rigid "Challenges" section: "Despite its [praise], X faces challenges..." then a vaguely positive ending or speculation about future initiatives; often followed by "Future Prospects". The sign is the formula, not any mention of challenges.

### 10. "Awards and recognition" sections and "X and Y" headings
- Headings shaped "X and Y" are common; "Awards and recognition" (or just "Recognition") is nearly universal in AI-made articles.

---

## B. Language and grammar

### 11. Many "AI vocabulary" words
- **Words to watch:** *Additionally* (especially starting a sentence), *align with, boasts* (meaning "has"), *bolstered, crucial, deep dive, delve, emphasizing, enduring, enhance, fostering, garner, highlight* (verb), *interplay, intricate/intricacies, landscape* (abstract noun), *meticulous/meticulously, pivotal, robust, showcase, tapestry* (abstract noun), *testament, underscore* (verb), *valuable, vibrant*.
- One or two may be chance; **many of them in one passage is one of the strongest signs**. They tend to appear together.
- The words change with each model generation:

| Period (model) | Typical words |
|---|---|
| 2023 to mid-2024 (GPT-4) | Additionally, boasts, bolstered, crucial, delve, emphasizing, enduring, garner, intricate/intricacies, interplay, key, landscape, meticulously, pivotal, underscore, tapestry, testament, valuable, vibrant |
| Mid-2024 to mid-2025 (GPT-4o) | align with, bolstered, crucial, emphasizing, enhance, enduring, fostering, highlighting, pivotal, showcasing, underscore, vibrant |
| Mid-2025 to mid-2026 (GPT-5) | emphasizing, enhance, highlighting, showcasing, plus the notability and media-coverage words of item 3 |
| Mid-2026 on (GPT-6) | challenge, clearer, dependable, echoed, foster, leverage, matters, multifaceted, practical, prioritize, quietly, steady, universally; also many more full stops and commas, and short sentences held to about 8 to 20 words (the page flags this source as possibly unreliable) |

- Grok overuses "scientific" words: *causal, empirical, correlate*, and still *underscore* in 2026.
- Take the list literally: synonyms are not automatically suspicious, and context counts ("underscore" can mean a real underline or film music).

### 12. Avoiding plain "is" / "are" / "has"
- **Words to watch:** *serves as / stands as / marks / functions as / operates as / represents [a], boasts / features / maintains / offers [a], refers to*.
- "Gallery 825 serves as LAAA's exhibition space... The gallery features four separate spaces" instead of "is" and "has". One study found "is" and "are" fell by over 10% in academic writing in 2023. AI copy-edits make this change a lot.
- Newer forms: "ventured into politics as a candidate" for "was a candidate"; "began his career as" for "was".

### 13. Negative parallelisms (contrasts)
- **Not just X, but also Y:** "not only... but...", "It is not just..., it's...", "doesn't just X; it Y".
- **Not X, but Y:** says the subject lacks the first quality at all: "It's not..., it's...", "not a mirror but a portal", "no..., no..., just...". Also across sentences ("This dispersal is not dissolution. Rather, it...").
- **Y rather than X:** the reversed form, very common in recent output ("acts as an interface... rather than a replacement for...").
- It reads as if correcting a misconception nobody stated.

### 14. Defining a list or broad title as if it were a thing
- "Historic churches of Lamont County refers to the historic churches...", "The 'List of songs about Mexico' is a curated compilation...".

### 15. Rule of three
- Overused triples: "adjective, adjective, adjective" or "short phrase, short phrase, and short phrase", used to make a shallow point look complete ("contemporary values, modern aesthetics, and digital animation technology"). Stronger sign where nobody would bother with style, such as edit summaries.

---

## C. Style and formatting

### 16. Formatting habits
- Title Case in headings instead of sentence case.
- Too much **bold** in running text (sometimes as literal asterisks).
- Vertical lists where each item starts with a bold inline header ("**Standard Rotary Saws**: Typically used for...").
- Wrong heading levels (article title as a level 1 heading, several level 1 headings).
- Emoji at the start of headings or list items.
- Curly quotes and apostrophes (" " ') instead of straight ones.

---

## D. Text meant for the chatbot user, left in by mistake

### 17. Chatbot conversation pasted into the text
- **Words to watch:** *a Wikipedia-style article, I hope this helps, Of course!, Certainly!, You're absolutely right!, Would you like..., is there anything else, let me know, more detailed breakdown, here is a...*
- Replies, advice or pre-writing pasted in as if they were content, sometimes hidden in comments.

### 18. Hedging disclaimers about sources and how to use them
- **Words to watch:** *[claim] should be treated/presented as... rather than..., based on available information, ...does not [by itself] establish that..., while specific details are limited/scarce, not widely available/documented/disclosed, ...in the provided/available sources / search results...*
- **Mid-2026 to now** (about since GPT-5.6, July 2026; very rare before that):
  - "X should be treated as [speculative / symbolic / partial] rather than [definitive / verified]" ("claims... should be treated as religious tradition rather than as an archaeological explanation").
  - "The available information does not establish [a firm conclusion]".
  - "X should not be confused with Y" (a weaker sign).
- **2024 to 2025:** "aren't widely documented", "is limited in the provided search results, the mountain likely supports...", followed by guesses about what the missing facts "likely" are; for people, "maintains a low profile" or "keeps personal details private".
- **2023 to 2024:** didactic "it's important to note that..." warnings and safety advice to an imagined reader.

### 19. Fill-in-the-blank templates and placeholders
- Unfilled brackets: "[Describe the specific section...]", "[Entertainer's Name]", "Founded in [Year] by [Founder Names]", "(Add your channel URL here)", "Evidence to be supplied: [...]".
- **Date placeholders:** "2025-XX-XX" in citation dates or access dates.
- **URL placeholders:** "INSERT_SOURCE_URL_30", "INSERT_WEBSITE_URL_HERE", "URL", links to "example.com/source1" or "example.com/article".

### 20. Editing instructions left in hidden comments
- **Words to watch:** *[Add/Check/Verify/Confirm]... before [publishing/submitting], editor/drafting/submission note, ...after the draft is accepted, ...once confirmed/available, source audit*.
- Notes telling the human to fact-check, add sources or follow steps before submitting, sometimes long and with their own headings ("Delete this section before submission"). Their presence suggests nobody followed them.

---

## E. Markup errors

### 21. Wrong markup
- Markdown where the target uses something else: `**bold**`, `#` headings, `---` dividers, Markdown links, and (most certain of all) text wrapped in triple-backtick code blocks, often labelled "wikitext".
- The chatbot's internal citation codes showing in the text, e.g. `contentReference[oaicite:1]` from ChatGPT. **Certain sign.**
- Categories or templates that do not exist.

---

## F. Citations

### 22. Several broken links
- Several dead links in a new text, not found in the Internet Archive either, suggest the links never existed. (Allow for paywalled library links, links damaged by bots, and half-copied URLs.)

### 23. Invalid DOIs and ISBNs
- A DOI that does not resolve or an ISBN with a wrong checksum can mean an invented reference.

### 24. DOIs that point to a different paper
- Invented references with real-looking DOIs that belong to unrelated papers. The page's example: two made-up *Proceedings of the IEEE* references on Ohm's law, one "by" an author who had been dead for over 30 years.

### 25. Book citations with no page number or link
- A general, often-cited book with no page number cannot verify anything. Some include page numbers, but the page does not support the claim (a search of the book finds nothing).

### 26. Odd use of references
- Wrong reference-reuse syntax repeated after every sentence; irrelevant PubMed IDs (pubmed/3); footnotes with the "↩" back-arrow character from chat interfaces.

### 27. Tracking tags in URLs
- `utm_source=chatgpt.com` or `utm_source=openai` (ChatGPT), `utm_source=copilot.com` (Copilot), `referrer=grok.com` (Grok). Gemini and Claude add these less often. This proves the chatbot found the link, not that it wrote the text.

### 28. References defined but never cited
- References listed in the reference section but not used in the body (or used but never defined). (Examples getting old.)

---

## G. Talk-page comments (discussion text)

### 29. Signs in comments
People who paste chatbot text into discussions also tend to:
- misquote policies or cite rules and shortcuts that do not exist;
- post long comments split into titled sections;
- play down their AI use ("I only used it to organise my thoughts");
- ask critics to tell them exactly what to fix;
- call AI concerns "speculation" without "concrete evidence", and urge others to focus on content instead.
- Overall tone of a clerk or customer-service agent: "I have carefully reviewed...", "apologies for any inconvenience I may have caused", "If there are specific issues, please point them out and I will try to resolve them".

---

## H. Edit summaries (short notes describing a change)

The more a summary follows a rigid formula, the more likely it is AI. Short human abbreviations ("ce" for copy edit) point the other way. Older AI summaries: first person, AI vocabulary, emoji, Markdown ("**Concise edit summary:** Improved clarity, flow, and readability..."). Newer ones: long, procedural, stressing rule-following.

### 30. Canned assurance that rules were followed
- **Words to watch:** *ensured that... adheres to, refined, enhanced, enriched, streamlined, improved, in compliance/complies with, Wikipedia [guidelines/style/standards], revised, verifiability, neutrality, neutral tone, encyclopedic tone, clarity, flow*. The more stacked in one summary, the stronger the sign.

### 31. Saying what was *kept* or *avoided*
- **Words to watch:** *preserved/preserving, retained/retaining, avoided/avoiding, ensured/ensuring, aimed/aiming to*. Pattern: "Revised [section] to improve [neutrality] while preserving [the original meaning]". A human rarely reports what they did not change.

### 32. Stressing that content is "sourced" or "verified"
- **Words to watch:** *with sourced [information/content/details], added verified [information], with [independent/reliable/secondary/third-party/peer-reviewed] sources*, often listing the sources and their types.

### 33. Listing parameter and template names
- Itemised names of fields and templates, with their markup, in the summary.

### 34. "Addressed reviewer feedback"
- Saying the obvious: "Addressed reviewer feedback by improving sourcing, formatting, and neutrality."

---

## I. Other signs

### 35. Sudden change in writing style
- Flawless grammar in new text compared with the person's other writing (especially writing from before November 2022). Long-term AI users' style drifts with the model of each year. The reverse holds too: a style unchanged since before 2022 argues against AI.

### 36. "Submission statements" or "reviewer notes"
- A note to the reviewer explaining why the text meets all the rules ("All references are from independent, reliable sources... It meets WP:RS and WP:BLP...").

### 37. Pre-placed status or maintenance tags
- A draft that already carries a "submission declined" tag with no reviewer reason (the chatbot added it), or maintenance tags that make no sense on a new page.

### 38. Canned profile pages
- Rigid "Welcome To My User Page!", "About Me", "My Interests", "Let's Connect!" headings, emoji, bold text.

### 39. Permissions gaming
- Many quick, harmless-looking AI rewrites across unrelated pages to raise an edit count. Use only one way: rapid AI edits alone do not prove gaming.

### 40. Different models write differently
- Each model has its own habits. ChatGPT and Grok (2024-25 versions) focus more on "broader context" than Gemini and Claude; Gemini and Claude are more concise.

### 41. Bias in content
- Bias from training data (e.g. towards Western sources) and more invented facts for less-used languages.

---

## J. Older signs (common in earlier models, rarer now; still useful for older text)

### 42. Promotional, travel-brochure language (2023 to 2025)
- **Words to watch:** *boasts a, vibrant, rich, profound, enhancing, showcasing, exemplifies, commitment to, natural beauty, nestled, in the heart of, groundbreaking, renowned, featuring, diverse array*. Example: "Nestled within the breathtaking region of...". Less common since 2024 unless the user asks for it.

### 43. Knowledge-cutoff statements (2022 to 2023)
- "As of my last knowledge update in January 2022...", "Up to my last training update...".

### 44. Summary endings (still seen, less often)
- **Words to watch:** *In summary, In conclusion, Overall*. "Conclusion" sections, and paragraphs that end by restating their main idea.

### 45. Refusals
- "As an AI language model, I can't...", "I cannot offer medical advice, but I can...", "I'm sorry...".

### 46. Too many em dashes (2022 to September 2026)
- LLMs use em dashes far more than non-professional writers, in places where people use commas, brackets or colons, often to punch up a clause or a contrast, and usually with spaces around them. Use only together with other signs; it shows more in discussions than in articles.
- A July 2026 study found that among current models **only Claude still used em dashes more than professional writers**; ChatGPT used fewer.
- **New reverse sign (September 2026 on):** the newest models are often set to use no dashes at all, and then avoid other punctuation too. Text that uses almost only commas and full stops, with little variety in punctuation, is now itself a sign (the page marks this claim "citation needed").

### 47. Text that stops abruptly
- Older chatbots cut off long answers mid-sentence (needing "continue generating"). Could also be a bad copy-paste or copied text.

### 48. Old access dates
- Citations with access dates a year before the edit (e.g. a December 2025 article with "accessed 12 December 2024"). Rare in new chatbots; can also be legitimate.

### 49. "Elegant variation" (avoiding repeated words)
- A repetition penalty made older models keep swapping synonyms ("Soviet artistic constraints", "state-imposed artistic norms", "the constraints imposed by the Soviet regime"). Note: many non-native writers are taught to avoid repetition too (the page mentions Italian schools).

---

## K. Signs of human writing

- **Date:** text written before ChatGPT's public launch on **30 November 2022** can be treated as human.
- **The writer can explain their choices**, for example how a wrong link happened, and can show the real source passage.
- **Syntax humans use more than AI** (over 25 years of Wikipedia text):
  - simple *is / has* phrases (*there is a, it has a*);
  - plain words instead of stiff ones: *wrote* (not *authored*), *moved* (not *relocated*), *used* (not *utilized*), *tried* (not *attempted*), *died* (not *passed away*);
  - superlative or definite claims: *one of the best, is the only, was the first*;
  - qualifiers and intensifiers: *very, perhaps, tends to*;
  - odd wordy bits: *as a result of, in order to, all of the, a part of, the fact that*.

## L. Signs that do NOT work (they can even point the other way)

- Perfect grammar (many people write well).
- Mixing casual and formal registers, or "clinical" plus "emotional" language.
- "Bland" or "robotic" prose (AI output is mostly positive and wordy, not robotic).
- "Fancy", "academic" or "formal" prose in general (only *specific* words are overused, not formal style as a whole).
- Transition words on their own (*Additionally, Consequently, Notably*): only a few are AI-typical, and essay writers use them.
- Missing citations (most uncited articles predate LLMs; AI text now often has citations, though not always accurate ones).
- Strange markup errors (more often editor or tool bugs) and correct markup.

---

## M. Checklist for academic writing (thesis, papers, reports)

Added to the summary for academic use; not part of the Wikipedia page. The Wikipedia-specific signs (edit summaries, wikitext, user pages) do not apply to academic text. The ones that do:

1. **AI words** (item 11), above all clusters of *crucial, pivotal, robust* (outside the technical sense), *enhance, highlight, underscore, showcase, foster, landscape, valuable, notably, additionally*, and the 2026 set *matters, practical, clearer, steady, quietly, leverage, multifaceted, prioritize*.
2. **Puffed significance and "-ing" tails** (items 1 and 6): "..., highlighting the importance of fairness". State the finding and its number instead.
3. **Contrasts** (item 13): "not only... but also", "not X but Y", "Y rather than X". Keep one only when the reader really holds the wrong belief.
4. **Disclaimers** (item 18): "should be treated as... rather than...", "does not establish...", "it is important to note". In a results or limitations section, state the limit directly once ("only 16 cases were available, so the interval is wide").
5. **Triples** (item 15) and **summary closers** (item 44: "In summary", "Overall").
6. **"serves as", "features", "represents"** for plain *is / has* (item 12); prefer *used, wrote, tried* over *utilized, authored, attempted* (section K).
7. **Weasel attributions** (item 8): "studies have shown", "experts argue" without the citation.
8. **Punctuation:** avoid em dashes (item 46: Claude still overuses them), but also avoid prose made only of short, same-length sentences with commas and full stops. Vary sentence length and use colons, semicolons and brackets where they fit.
9. **References** (items 22 to 25): open every DOI and check that it leads to the right paper; give page numbers for book citations.
10. **Formatting** (item 16): sentence case in headings, little bold in running text, no bold-header bullet lists in the body of a paper.

Remember the page's main warning: removing the signs is not the goal; making every sentence specific and supported is.
