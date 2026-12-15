# AI Writing Check

**Find the sentences that make a draft read as AI-written, and see why.** An agent skill for Claude, Codex, ChatGPT and other AI assistants, built on Wikipedia's field guide [Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) (December 2026 version).

```
npx skills add umairsultan/ai-writing-check
```

[Claude Code](#claude-code) · [Codex](#codex) · [Claude.ai and Claude Desktop](#claudeai-and-claude-desktop) · [ChatGPT](#chatgpt) · [Other agents](#other-agents)

**No install?** Open [SKILL.md](SKILL.md) and [references/signs.md](references/signs.md), paste both into your chat, then paste your draft underneath.

## What it does

You give it a thesis chapter, paper, report, essay, article or email. It:

1. runs a small scanner ([scripts/scan.py](scripts/scan.py)) that counts the watch-words and phrases for each sign, the dashes, and how even the sentence lengths are;
2. reads the text for what a word count cannot catch: puffed-up significance, "not X but Y" contrasts, tacked-on "-ing" comments, vague "experts say" claims, formula endings;
3. returns a table of findings, strongest first, each tied to a numbered sign in [references/signs.md](references/signs.md), with a suggested fix;
4. rewrites only if you ask, and then keeps every number, name, citation and claim.

It never says "this was written by AI" and never gives a percentage. A sign is a reason to look again, not proof: people use all of these patterns too, and both AI detectors and human readers make many mistakes.

## Example

The draft:

> Remote work plays a pivotal role in the modern workplace, highlighting the importance of flexibility. Our survey is not just large, but also representative of the wider landscape. Additionally, experts argue that hybrid teams are more productive. These findings should be treated as indicative rather than conclusive. Overall, this study underscores the evolving nature of work.

The scanner (real output, abridged):

```
Sign  Name                                       Strength             Hits
  11  AI vocabulary                              strong in clusters      5
   1  puffed significance                        strong                  2
   6  '-ing' comment tail                        strong                  1
   8  vague attribution                          medium                  1
  13  contrast (negative parallelism)            strong                  2
  18  hedging disclaimer                         strong                  1
  44  summary closer                             medium                  1
```

The review (abridged):

| Where | Quote | Sign | Why it reads as AI | Suggested fix |
|---|---|---|---|---|
| S1 | "plays a pivotal role in the modern workplace" | 1, 11 | Claims importance without saying what was found | Start with the finding: "Of the [n] people surveyed, [x]% worked from home at least two days a week." |
| S1 | ", highlighting the importance of flexibility" | 6 | A comment tacked onto the end of the sentence | Cut it, or give the evidence for it |
| S2 | "not just large, but also representative" | 13 | Answers a doubt nobody raised | "The [n] respondents match the national workforce by age and sector." |
| S3 | "Additionally, experts argue" | 8, 11 | Unnamed authority, no citation | Name the study and cite it, or cut the sentence |
| S4 | "should be treated as indicative rather than conclusive" | 18 | The 2026 hedging formula | State the limit itself: "The survey ran online only, so people without internet access are missing." |
| S5 | "Overall, this study underscores the evolving nature of work" | 44, 1, 11 | Summary closer that adds nothing | Cut it |

The brackets are on purpose: the skill does not invent facts. Where a sentence needs a detail the draft does not have, it asks for it.

## Usage

| What you want | What to ask |
|---|---|
| A review, no changes | `Check this for signs of AI writing. Don't rewrite it.` then the text |
| A file review | `Check chapter3.docx for signs of AI writing.` |
| Fixes | `Fix the strong signs in section 2. Keep every number and citation.` |
| The scanner alone | `python scripts/scan.py draft.docx` (`--all` shows every hit, `--no-hits` only the summary) |

In Claude Code you can type `/ai-writing-check`; in Codex, `$ai-writing-check`. The scanner reads `.md`, `.txt` and `.docx` files and needs only Python 3 (no packages).

This skill checks. To rewrite a whole text in a more natural voice, pair it with [Humanizer](https://github.com/blader/humanizer).

## Installation

### Claude Code

```
npx skills add umairsultan/ai-writing-check --global --agent claude-code
```

Or copy the repository into your skills folder:

```
git clone https://github.com/umairsultan/ai-writing-check ~/.claude/skills/ai-writing-check
```

Start a new session afterwards.

### Codex

```
npx skills add umairsultan/ai-writing-check --global --agent codex
```

Or clone it into `~/.agents/skills/ai-writing-check` (older Codex versions read `~/.codex/skills/`). Restart Codex, then mention `$ai-writing-check`.

### Claude.ai and Claude Desktop

Choose **Code → Download ZIP** on this page and upload the ZIP as a skill in Settings. The scanner runs when code execution is turned on.

### ChatGPT

- **Custom GPT:** paste [SKILL.md](SKILL.md) into the Instructions box (everything from `# AI writing check` down), upload [references/signs.md](references/signs.md) and [scripts/scan.py](scripts/scan.py) as Knowledge files, and turn on Code Interpreter so it can run the scanner.
- **One chat or a Project:** upload `SKILL.md`, `references/signs.md` and your draft, then write: `Follow SKILL.md and check my draft.`

### Other agents

```
npx skills add umairsultan/ai-writing-check --global --agent '*'
```

This installs it for every agent the Skills CLI supports (Cursor, Gemini CLI, GitHub Copilot, Windsurf and others). Leave out `--global` to install it only in the current project. You can also copy the folder into your agent's skills folder by hand.

## What it checks

[references/signs.md](references/signs.md) lists 49 numbered signs with words to watch and examples, in these groups:

| Group | Signs | Examples |
|---|---|---|
| A. Content | 1 to 10 | puffed significance, "shaped discussions about", vague "associated with", formula "Despite its challenges" endings |
| B. Language | 11 to 15 | AI vocabulary by model era (2023 to 2026), "serves as" for "is", "not X but Y" and "Y rather than X", rule of three |
| C. Formatting | 16 | Title Case headings, bold everywhere, emoji headings, curly quotes |
| D. Chatbot leftovers | 17 to 20 | "I hope this helps", hedging disclaimers about sources, unfilled `[Name]` placeholders, notes to the editor |
| E. Markup | 21 | Markdown where it does not belong, exposed citation codes such as `oaicite` |
| F. Citations | 22 to 28 | dead links, DOIs that lead to other papers, `utm_source=chatgpt.com` |
| G, H. Comments and edit summaries | 29 to 34 | mostly for Wikipedia and wiki text |
| I. Other | 35 to 41 | sudden change of style, differences between models |
| J. Older signs | 42 to 49 | promotional tone, "As an AI language model", em dashes, "In conclusion" |

It also lists signs of human writing, signs that do **not** work (perfect grammar, formal style, transition words on their own), and a 10-point checklist for academic writing.

## Keep in mind

- No automatic tool or reader can tell for sure who wrote a text. Use the findings to make sentences more specific and better supported, never as evidence against a person.
- Wikipedia's guide warns that hiding the signs is not the goal: most signs come from vague or unsupported sentences, and the cure is a specific, supported sentence.
- The guide changes as models change. The words to watch here are from December 2026.

## Credits and licence

Based on the Wikipedia advice page [Wikipedia:Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) by the editors of WikiProject AI Cleanup, read on 15 December 2026. Changes: summarised and reorganised, examples shortened, an academic checklist, review workflow and scanner script added.

Wikipedia text is licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), so this repository is shared under the same licence ([LICENSE](LICENSE)). You may share and adapt it if you give credit and share your version under the same licence.
