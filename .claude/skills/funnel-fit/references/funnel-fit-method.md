---
title: Funnel fit method - which stage an ad creative belongs to
type: method
status: active
updated: 2026-12-29
---

The one fixed scoring file for sorting any ad idea, script or creative into TOF, MOF or BOF: three scores out of 10, one verdict, the format, what to make first, variations and gaps. The `funnel-fit-checker` agent reads this file, not the creator's transcripts, so the scores stay the same from run to run. No brand is written here: each brand's facts sit in its funnel card, `<brand>-funnel-card.md`, beside its brand file.
Up: [Shared layer](README.md) · Team: [ads and creative team](Brain-Team-Workflows/ads-creative-team.md) · How to run: skill `funnel-fit`

## 1. The one question

**What does the viewer already know when this ad reaches them?** The stage follows from that, not from how the ad looks.

| Stage | The viewer | The ad's one job | It fails when |
|---|---|---|---|
| TOF | Never heard of the brand. May not know the problem | Teach one new thing: a problem, the product, or who makes it | It needs the viewer to know the brand, a product name or a price first |
| MOF | Knows the brand (visited, engaged, watched) but has not chosen | Remove one doubt | It only repeats what they saw, or answers no doubt |
| BOF | Chose a product (cart or checkout) and did not pay | Give one reason to finish now | It teaches from zero, or asks them to choose again |

## 2. Score the three stages

Each creative gets a score out of 10 for TOF, for MOF and for BOF. Each stage has five questions. Mark every question **2** (yes), **1** (partly, or yes after trimming words) or **0** (no). Add the five marks.

The question is the creator's rule, with its source in the last column (keys in "Sources"). The mark of 0, 1 or 2 is our own judgement.

An idea with versions A and B gets one row per version (`11A`, `11B`). They may land in different stages.

| Id | TOF question | Source |
|---|---|---|
| T1 | Does it make sense, alone, to a person who has never seen the brand? | C2 |
| T2 | Does it teach one new thing: a problem they had not noticed, what the product is, or who makes it? | C2, C3 |
| T3 | Is its content type in the TOF rows of section 3? | C1, C3, C4 |
| T4 | Does it speak to many kinds of people, not only to those with one product or one doubt in mind? | C2 |
| T5 | Would it still do its job if the viewer is not ready to buy today? | C4 |

| Id | MOF question | Source |
|---|---|---|
| M1 | Does it expect the viewer to know the product or the brand already? | C2 |
| M2 | Does it remove one named doubt or belief? | C2 |
| M3 | Is its content type in the MOF rows of section 3? | C1, C2, C3 |
| M4 | Does it show how the product works, or why this brand and not another option? | C1, C2 |
| M5 | Does it build trust or help to choose, with the sale not the main message? | C2 |

| Id | BOF question | Source |
|---|---|---|
| B1 | Does it speak to a person who has picked a product, come back more than once, or has a cart? | C2, C3 |
| B2 | Is its content type in the BOF rows of section 3? | C1, C2, C3 |
| B3 | Does it give the reason to finish now: the full offer or bill, a bundle, a real deadline, or the last answer? | C2, C3 |
| B4 | Does it carry proof from outside the brand, or remove the last risk of regret? | C2 |
| B5 | Does it ask for one direct action, with nothing new to choose? | C2, C3 |

The content type questions (T3, M3, B2): 2 when the creative's type is in that stage's rows, 1 when it clearly carries a second type from that stage, 0 otherwise.

**From scores to stage**

1. **Creator's stage** = the stage with the highest score. Equal top scores: the stage of its content type in section 3, if that stage is one of them; otherwise the earliest of them. Highest score under 5: `none`.
2. **Brand's stage.** Read the brand's funnel card. If it says at which stage this doubt bites, or shows this same ad already worked at a stage, that stage is the final one, as long as the creative scores 5 or more there. A new version keeps an old ad's result only if it keeps the same job and the same place, such as first card of the catalog. Write both stages and the reason. The brand's rule stands, because own data wins.
3. No card rule applies: the final stage is the creator's stage.
4. **Also fits**: any other stage with a score of 5 or more.

`none` is a real answer. Do not force a creative into a stage.

## 3. Content types and their stage

The types come from the creator, with the source in the last column. His examples are wigs, gummies and coffee; the types carry over, the wording does not.

| Stage | Content type | What it does | Source |
|---|---|---|---|
| TOF | Unnoticed problem | Shows a problem the viewer has but did not name | C2, C3 |
| TOF | Fact or number that teaches | One true, sourced fact that makes the problem real | C3 |
| TOF | Founder or maker story | Who makes it and why; a person, not a logo | C1, C3 |
| TOF | Product discovery | "This exists": what the product is and that people use it | C2 |
| TOF | Problem then solution | A person shows the problem, then the product solving it | C1 |
| TOF | First-time offer | An offer for people buying the first time | C4 |
| MOF | How it works, demo, how to use | Shows the steps, so the product feels easy | C1, C2 |
| MOF | Use cases | More ways or places to use it | C2 |
| MOF | Us against other options | Why this and not the other ways to solve it | C1, C3 |
| MOF | Features and benefits | What it has and what that gives | C2, C3 |
| MOF | Price doubt | Answers "it costs too much" or "what is the real cost" | C2 |
| MOF | Before and after | The same place or person, before and after | C1, C3 |
| MOF | Common questions | Several questions answered in one ad | C2 |
| MOF | Reviews and social proof | What buyers say, what others buy | C1, C3 |
| MOF | Help to choose between our own options | Which of our products fits which need | ours |
| BOF | Offer or bundle | The deal, stated plainly | C2, C3 |
| BOF | Real deadline | Only when the offer truly ends | C1, C2 |
| BOF | Cart reminder | "You left this", with the product they picked | C3 |
| BOF | Last question | The final thing they must decide: size, colour, how to check out | C2 |
| BOF | Proof from a buyer or creator | A person outside the brand who has it and shows it | C2, C3 |
| BOF | Direct ask | "Here is the offer, buy now", for people who know everything | C3 |

One type per creative: the one that matches its main job. Size is in two rows: "how to measure", in general words that name no product, is How it works; "which size do I order" is Last question.

A type marked `ours` is our own row; no creator names it. A type not in the table: decide by section 1 and label it `judgement`.

## 4. Format

Label: `judgement`. The brand's own results win where they disagree.

| Format | Use it when | Not when |
|---|---|---|
| Video | The idea needs time or a person: a story, steps, a demo, before and after, someone talking | The whole message is one number or one line |
| Image | The viewer can take it in within 2 seconds: one price, one comparison, one review, 2 or 3 choices | It needs more than about 15 words on the picture |
| Catalog | The product itself is the message: the range for new people, or the exact product they viewed or left | The idea is a doubt, a story or a how-to |
| Carousel | Several items of equal weight: options, steps, rooms | One item is the point |

- A claim about look, colour, darkness, size or fit needs a real photo or real video. An AI picture cannot prove it.
- Give one format. If a second would be a fair test, give it as a variation.
- A picture with more than about 15 words: say what to move to the text above. Trimming is not a change to the idea. If it cannot be trimmed, the format is carousel or video.

## 5. Verdict and what to make first

**Brand check first.** Read the card's "What an ad may not say". `blocked` means the creative cannot be made today without breaking a rule: a missing permission from a third person, a claim nobody can prove. A rule that a check can meet, such as reading a price nobody has read yet or fetching the verified review, is not a block: list the check under what is needed. A price the input says was already read on the store counts as existing. In short: an "unless" that our own work can meet (a real photo, a real clip, a price read) is a need, not a block; one that needs another person's yes is a block. If a type already failed for this brand, use the change the card names; if it names none, write your own and label it `judgement`.

**One verdict per creative**, with the reason, the question or type behind it, and an evidence label.

| Verdict | When |
|---|---|
| `make` | Final stage scores 7 or more, nothing to change except trimming words, and not blocked |
| `fix` | Final stage scores 5 or 6; or a line, an opening, a version or the format must change, even if it is one of several test lines that breaks the card; or it is blocked and something named would unblock it |
| `drop` | No stage reaches 5 and no single small change would lift one; or it is blocked with no way to unblock |

A creative with the same job as a stronger one in the same stage is not dropped: name the stronger one (the higher Fit + Evidence + Ready, as in the Gap rule), and the Gap score below moves it down.

**Make order.** Score every `make` and `fix` that is not blocked. 0, 1 or 2 on each line, 8 in all.

| Score | 2 | 1 | 0 |
|---|---|---|---|
| Fit | Final stage scores 8 to 10 and nothing must change | Final stage scores 5 to 7, or something must change first | Still unclear |
| Evidence | The brand's own data shows this doubt or result directly: 3 or more buyers, or counts from carts and orders | Own data that is thin (under 3 cases, spend too low to judge, a past result below the brand's goal, a number that does not prove the cause), or only competitors or a creator | No evidence |
| Gap | The strongest creative of its content type in that stage | The second | The third or more |
| Ready | Can be made today from what exists. Design work and AI clips still to be made count as making, not as missing | Needs one answer or check that a person can give in a message | Needs a real shoot, or another person's work |

- Gap: "strongest" is the highest Fit + Evidence + Ready among creatives of the same type in the same stage. Equal: the earlier one in the input.
- Equal totals: higher Evidence first, then higher Ready, then the earlier one in the input.
- The order is the order to make and test. It does not say which ad will win; only a test shows that.

**What each creative needs.** Four lines, each a short phrase or `none`: proof (a review, a photo, a number, a permission), footage (shots or clips to make), offer (a price or deal that must be live), page (where the click lands and what must be on it).

## 6. Variations, mix, gaps and new ideas

**Variations.** Every `make` and `fix` gets 2 or 3. Each changes one thing only: the opening, the format, or the stage (what it would take to work one stage earlier or later). Each names its stage, format and what it needs. A variation must pass the card's "What an ad may not say". Variations are ideas, labelled `judgement`: `creative-strategist` turns chosen ones into concept cards, and `creative-reviewer` sees every finished ad.

**Mix.** Count the `make` and `fix` creatives by final stage and compare with three lines:

| Line | TOF | MOF | BOF | Source |
|---|---|---|---|---|
| The brand's target | on its funnel card | | | owner |
| Creator's usual mix | 5 | 5 | 5 | C3, C4 |
| Creator's mix when the same people see the ads too often | 10 | 3 | 2 | C4 |

The brand's target stands. Show the creator's lines beside it.

**Gaps.** For each stage, name the content types of section 3 that no creative covers. Pick the 1 to 3 that matter most, with the evidence.

**New ideas.** For those gaps, at most 3 ideas per stage. Each: content type, the idea in one line, a first line, the format, the evidence, and what it needs. Same limits as variations.

## 7. What this method does not decide

- Campaign structure. The creator runs all stages in one ad set and lets Meta pick the order (C2, C3); separate campaigns per stage also work (C4). The stage of a creative is the same in both.
- Whether the finished ad is good enough: `creative-reviewer`.
- Audiences, budgets and stop rules: the brand's ads defaults and rules card.
- Which ad will win. The scores say where a creative fits, not how it will sell.

## Sources

Chase Chappell. Transcripts in `00-Shared/research-raw-content/creator-research/chasechappell/transcripts/`, read 29 Dec 2026.

| Key | Video | Date | Link | What we took |
|---|---|---|---|---|
| C1 | Give me 13 hours and I'll teach you marketing (course) | 2 Jan 2026 | https://www.youtube.com/watch?v=8AAIf5PWJik | Founder story and education on top; reviews, before and after, comparisons and demos in the middle; offer and urgency at the bottom |
| C2 | I studied 1,460 Meta ad creatives | 1 May 2026 | https://www.youtube.com/watch?v=-cRZ3-puVcs | Three sequences: education and discovery, breaking buyer beliefs, permission to buy; all in one ad set |
| C3 | How to win with Facebook ad creatives in 2027 | 26 Jun 2026 | https://www.youtube.com/watch?v=jDt1eCJpfO0 | Awareness stages; 5 top, 5 middle, 5 bottom; us against them, social proof, limited-time offers, direct ads |
| C4 | If you watch one Facebook ad video | 1 Aug 2026 | https://www.youtube.com/watch?v=42uhZYnyEXU | 10, 3, 2 mix when frequency is high; first-time offers at the top; direct ads burn out |

Sections 4 and 5 (format, verdict, make order) are our own judgement, not his.
