# Final presentation, spoken script

This file is the source of the speaker notes in `slides/Mandadi_Khalsa_Presentation3.pptx`. Edit the
wording here, then run `python3 slides/build_deck3.py`: it puts each slide's text into that slide's
notes and prints the word count and the time at a normal pace.

How to use it:

- This is word for word, like a teleprompter: read it as written. Numbers are written the way you say them.
- Don't read the slide titles. Each slide's first line says the same thing in plain words.
- The lines in *italics* are rehearsal cues for where to point. They stay in this file only: the speaker notes and the reading copy show the spoken words alone.
- The "If asked" lines are for questions, not for the talk.
- `slides/P3_READING_COPY.md` is the teleprompter copy: spoken words only, with each slide's time and a running clock.
- The talk is on December 4, 2026. Census schedules the October 2026 trade data for December 8 (https://www.census.gov/foreign-trade/schedule.html), after the talk, so slide 20 stays in the future tense: no frozen list can be scored yet.

Three lines that must land:

1. "So a model that always says 'it lasts' would be sixty-two percent accurate. And completely useless." (slide 6)
2. "For every ten checks, random order finds about six declines that lasted. Biggest drop first finds seven. And the model finds about eight." (slide 16)
3. "The lasting fall shows up where the duty stayed, not just where a case was opened." (slide 13)

## Rahul: introduction and methods (slides 1 to 11)

### Slide 1. Title

Hi, I'm Rahul, and this is Raunak. Our project is called Borrowed or Real.

After a trade duty, imports from that country often fall. Sometimes they bounce back. Sometimes they stay down. For a buyer, the practical question is simple. Do I wait, or do I start approving another supplier?

*Look at the room, not the screen. Nobody needs the slide for this.*

### Slide 2. A trade duty is a tax on one product from one country

First, a quick definition. We're studying a tariff on one product from one country. U.S. companies can ask for one in two cases. A foreign product is sold here too cheap. Or a foreign government is paying to make it cheap. The government investigates. Then a U.S. agency votes. Were U.S. companies hurt? Should the duty stay?

The U.S. importer pays the duty at the border. That makes the product more expensive, so buyers may switch. Other countries selling the same product aren't taxed. That gives us a comparison.

*Move across the three boxes as you explain who pays, what the duty does, and the comparison it gives us.*

**If asked**
- Why not the 2025 tariffs on almost every country? Those tax everyone at once, so there is no untaxed country to compare with. That's why we study these narrower duties.

### Slide 3. One buyer's January 2025

Let's make that decision concrete. Imagine a sourcing analyst at a U.S. coatings company. Epoxy resin goes into its coatings, and some of it comes from Taiwan.

A duty on Taiwan's epoxy began in September 2024. By January, Taiwan's share of these imports was down to forty-two percent of its usual level. And most of that decline had already started before the investigation.

So the analyst has a choice. Start approving another supplier, or wait for more data. Approval is slow. The buyer has to test and certify each blend. Buyers told the government it can take up to eighteen months.

We made up this buyer, but the case and the trade numbers are real. We'll come back to Taiwan after we look at the full test.

*Read down the dates on the right. Stop on Decision and let it sit for a second.*

**If asked**
- Is the buyer real? No, it's a made-up buyer. The duty, the shares and the January 2025 list are real.
- A second supplier from where? Not Korea or Thailand: they were in the same case and got duties too. From the U.S. producers, Olin and Westlake, or from countries without a duty.
- How long does switching take? Purchasers require certification for specific blends, and one importer told the ITC the qualification process is long, difficult and costly (ITC, 2024). Standard grades can be swapped between suppliers already approved.
- Who asked for the duty? Two U.S. producers, Olin and Westlake, petitioned in April 2024.
- Why September 2024? That's the first duty, a countervailing duty against Taiwan's subsidies, published September 13. The antidumping duty followed in November.
- Why this case? It shows every step in one product. That month, the two orders did about equally well overall; slide 16 is the test across all 44 months.

### Slide 4. The domain problem

That buyer is fictional, but the business problem is real. Take Floor and Decor, the flooring retailer. It was already moving its tile buying out of China when the first duties came in.

A company's own orders show its own suppliers. They don't show whether buyers across the U.S. are leaving a country. The national data does. If the drop lasts, waiting puts you behind. If it doesn't, checking was wasted time.

In January 2025, there were thirty-six declines. Each is one product from one country. Someone tracking that list might have time to check about seven. So which seven do you check first?

*Don't read the bullets. Say 36 and 7 slowly: they come back at the end.*

**If asked**
- Is the list per company? No, it's every decline in the U.S. that month. A buyer of a few products can check all of theirs; the order matters for whoever watches many, like a large importer or a supply-risk service.
- Can't the buyer see this in their own orders? Their orders show their supplier, not whether buyers across the U.S. are leaving that country. The national data shows that.
- Where does 17 billion come from? Imports from the named country in the named products in the 12 months before each duty, 2016 to 2025, averaged by year. It's an upper bound, because a product code can include goods the duty exempts, and it leaves out one very broad 2024 aluminum case. A typical case is about 90 million.
- Did you talk to any importer? No. The decision comes from public records. Floor & Decor's annual report says it had already begun moving its Chinese tile sourcing when preliminary duties came in. And purchasers told the International Trade Commission that qualifying a new supplier takes anywhere from days to 18 months. Testing it with a real importer is the pilot on slide 20.

### Slide 5. Borrowed or real: mattresses

Here's a case where the answer is fairly clear. After the 2020 mattress duties, Indonesia's share dipped. Then it climbed back above where it was. Vietnam, Thailand and Cambodia all fell sharply. Thailand and Cambodia stayed near zero. Vietnam came back only partway, and late.

A drop that comes back, we call borrowed. A drop that stays, we call real. So Indonesia's drop was borrowed, and the other three were real. Some of these duties were several hundred percent, so the answer is easy to see. Most cases are less obvious. Our job is to sort those out early, with public data.

*Point at the grey line first, then sweep the three red lines down to zero.*

**If asked**
- Why aren't the lines at 100 when the duty starts? The chart begins at the duty. By then shares had already moved from where they were 18 to 13 months before; we show only what came after.
- Why this one product code? Mattresses span several codes, and this one shows all four countries. In foam mattresses, the largest code, Vietnam also fell and stayed down, and Indonesia never fell.
- What about the 2025 copper tariffs? They taxed every country, so there's no untaxed country to compare with. That's why we study these narrower duties.

### Slide 6. The data science problem

That gives us a prediction problem. At month four after a duty, we use only public data. Can we tell if a decline will still be there at month eighteen? Why eighteen? Because that's how long a new supplier can take. If it's still there then, a buyer who waited is too late.

The model gives each decline a probability. We rank each month's list by it. The measure that matters is precision. Of the declines someone checks, how many really lasted?

Accuracy would be misleading here. About sixty-two percent of the declines on these lists last anyway. So a model that always says "it lasts" would be sixty-two percent accurate. And completely useless.

Earlier studies estimate the average effect of a duty on trade. We ask a more specific question. Which declines look likely to last, while there's still time to act?

That leaves us with three questions. Does a duty cut imports? Do the declines last? And can we tell early which ones will?

*Point at the three questions in the last line as you say them.*

**If asked**
- Which studies? Prusa found antidumping duties cut imports from the named countries by about 30 to 50 percent (2001). Besedeš and Prusa found these duties end trade relationships faster (2017). Staiger and Wolak found the investigation itself restricts trade, before any duty (1994).

### Slide 7. Our methods in five steps

To answer them, we set a definition, build the cases, compare them with untaxed countries, train a model, and test it on past monthly lists. I'll walk through those five steps quickly.

*Tap each box as you name it. This one should take fifteen seconds.*

### Slide 8. How we decide a drop lasted

Before any modeling, we need a label we can defend. We track a country's share of U.S. imports, not dollars. That way, a drop in demand for the whole product doesn't fool us.

Its before level is its average share over six months, ending about a year before the duty. If the share drops below eighty percent of that level within six months, we call it a fall. And it only counts as recovered once it's back at its before level for three months in a row.

At month four, we rank the declines that have already started but haven't recovered. Then we wait until month eighteen to learn whether each one lasted.

*Point at the grey band, then the 80 line, then months 4 and 18 on the axis.*

**If asked**
- The exact rule? Before level: the average share 18 to 13 months before the duty. Fell: below 80 percent of it within six months. Recovered: back at it three months in a row by month 18.
- How do you know the before level is from before the case was public? A typical case opens about 4.6 months before its duty, so months 18 to 13 come well before that.
- How few come back late? Of the countries that fell, 23 percent recovered within a year of falling and 25 percent within 18 months of falling. That's counted from the fall, not from the duty, so it isn't the 17 percent on slide 14.
- Does the result depend on those months? We moved them as late as 12 to 7 months before the duty. 54 to 57 percent still lasted, and the model still led by 10 to 13 points (Table 2, backup Table B2).
- Why 80 percent? With 90 or 70 percent instead, 60 or 54 percent of cases lasted.

### Slide 9. The data

Next, the data. We pulled duty notices from the Federal Register, the government's daily journal. Then we matched their product codes to monthly Census import records.

Each case is one country named in one investigation. Some cases cover several products. Each country and product pair can be its own decline on the list.

We started with five hundred and two cases. Three hundred and eighty-one of them have untaxed countries to compare against and enough data after the duty.

*Follow the boxes left to right and land on 381.*

**If asked**
- How many notices and records? 10,730 duty notices since 2015, 687 that start a new duty, 502 cases; 15.9 million monthly import records.
- The counts? 10,730 duty notices since 2015, 687 that start a new duty, 502 cases. 15.9 million import records. 381 cases have trade before the duty, a rival, and 18 months after.
- How was the matching checked? 919 of the 935 product codes named by the kept notices appear in the Census data. Every step is in backup Fig. B2.
- Is the data inflation-adjusted? No, it's in current dollars. But a price change shared by every country selling the product cancels in our comparison. A price change in one country alone would not.

### Slide 10. Rivals and the fake date

A decline could come from a recession or weaker demand, not the duty. So we compare the named country with untaxed countries selling the same product in the same month. A recession hits both. We call them rivals, and they're our control group.

We also give every case a fake date, two years earlier, when there was no duty. Then we repeat the whole analysis. If we saw the same drop there, the method would be inventing drops. That's our placebo test.

*Left box for the control group, right box for the placebo.*

**If asked**
- Are the rivals really untaxed? Countries named on the same product by another case, from 36 months before to 18 months after, are left out, so the comparison group isn't itself under a new duty.
- What's the comparison, exactly? Month by month, the country's imports against its rivals' in the same product, relative to months 18 to 13 before the duty, averaged over cases. Standard errors are over investigation groups; the shading on slide 13 is the 95 percent interval.
- Do rivals gain when the taxed country loses? Some, yes, so the gap against rivals is bigger than the country's own fall. That's why the label on slide 8 uses the country's own share against its own before level.
- Does this prove the duty caused the drop? Not on its own. The trade commission's vote also looks at import trends, so cases that end in a duty may differ. The comparison removes what hits the whole product, and the fake date shows the method doesn't invent drops.

### Slide 11. The model

The model uses twenty-three inputs, in four groups. The market before the case. The details of the duty. The fall so far, including the latest published share. And timing. Everything it uses at month four is public. The commission's vote comes later, so at month four the model doesn't use it.

We use gradient boosting. It builds many small decision trees. Each new tree fixes the mistakes of the ones before. It gives each decline a chance of staying down. And unlike a straight line, it can learn when a deeper drop stops mattering.

At later months, the model can also use new trade data and the commission's vote. Raunak will show you how we tested the rankings.

*Point at the fall-so-far row when you say latest share.*

**If asked**
- What are retroactive duties and the China input? Retroactive: the case found a buying rush, which lets duties reach back before the preliminary decision. China: cases against China set rates by a different method.
- Why month 4? By then Census has usually published two months of trade after the duty, and the model ranks better at month 4 than at month 3.
- How was it tuned? Shallow trees, depth 2, because we have only a few hundred training cases. The number of trees was chosen by cross-validation inside the older cases, keeping each investigation in one fold.
- What about the trade commission's vote? It's an input, but it's never public by month 4, so it only matters at later months.

## Raunak: the test, results and discussion (slides 12 to 21)

### Slide 12. The test

Thanks, Rahul. I'll show you how we tested it. We replayed every month from June 2020 to June 2025 that had new declines to rank. That's forty-four monthly lists.

For each month, the model only used cases whose month-eighteen outcome was already known. That keeps the future out of the ranking.

We assume an analyst has time to check the top fifth of the list. In January 2025, that means seven of the thirty-six declines. That's our working assumption, so we also tried cutoffs from five to fifty percent.

Then we compare the model with two simple baselines, biggest drop first, and random order. Here's what happened.

*Point at the red bar: the 44 lists sitting inside the full data.*

**If asked**
- Is the baseline rule fair? Biggest drop first uses only public data, the latest published share, so anyone could run it.
- How do you keep the future out? For the 2023 lists, for example, the model learned only from cases whose month 18 was published before January 2023. The lists run June 2020 to June 2025.
- Are the 44 lists comparable? They differ in size: from 1 entry to 313, with a median of 8. The 313 is September 2024, almost all the aluminum extrusions case. We pool every check across the 44 lists, so a big month counts more. That's why we also checked the result without that case: 89 against 77.
- Why one fifth? It's our assumption about an analyst's time, not a number from an importer. That's why we tried 5 to 50 percent: the model led at every share.
- Why do the case counts change? 502 cases. 381 have a rival and 18 months after: the main comparison. 380 of those could be labeled, and 326 of the 381 kept their duty. The test uses the 198 cases with a decline on a 2020 to 2025 list: 936 entries, one product from one country each.
- What does "public by month 4" mean? Census runs about two months behind, so at month 4 we use trade through month 2, and notices published by then.

### Slide 13. Where the duty stayed

First, the broad pattern. When duties stayed in place, imports from those countries averaged about thirty-one percent below their untaxed rivals over the next eighteen months.

That gap doesn't show up on the fake date, two years earlier. And it doesn't show up in the forty-five cases where the commission lifted the duty. The lasting fall shows up where the duty stayed, not just where a case was opened.

This isn't a randomized experiment. But the pattern is consistent with the duty contributing to the decline.

*Trace the red line down after month 0, then point at the grey and black lines staying flat.*

**If asked**
- Why is the red line a little above zero before the duty? It stays inside its shading, so it's noise around the before level; the break comes at month 0.
- Why 95 percent here and 90 on the list results? The import comparison uses 95 percent intervals; every forecast result uses 90.
- Why does the fake-date line drift up, with no band? Over months 0 to 18 it averages plus 6 percent, standard error 3, so it is close to zero; the band is left off to keep the chart readable.
- 326 and 45 make 371; where are the other 10 of the 381? The notices don't show how those 10 ended, so they're in neither group.
- How many cases? 326 where the duty stayed.
- Was there a rush to buy before the duty? In the six months before, imports rose only about 2 percent against rivals. No widespread rush.
- Does the lifted group prove the duty caused the fall? Not alone: the commission's vote looks at import trends, so the two groups may differ. It is consistent with the duty doing the damage.
- The exact estimate? Minus 0.37 log points, which is about minus 31 percent. By the last six months, about minus 37 percent.

### Slide 14. More than half did not recover

Next, did those drops bounce back? Of the three hundred and eighty cases we could label, about a quarter never fell. Another seventeen percent fell and recovered. And in fifty-seven percent, the country fell and still hadn't recovered by month eighteen.

On the fake date, twenty-one percent met the same "still down" definition. That gives us a sense of how often these declines happen without any duty at all.

One quick check on the numbers. The fifty-seven percent counts cases, one per case. The sixty-two percent from earlier counts entries on the monthly lists, which only hold declines that were already down at month four.

*Point at the red segment of each bar: 57, then 21.*

**If asked**
- Is 57 against 21 like for like? On the 277 cases the fake date covers, the real figure is 55 percent, against 21.
- Why only 277 cases on the fake date? It needs trade data two years before the duty, and the earliest cases don't have it.
- How far did some fall? In 16 percent of cases, the country sold none of the product here in months 13 to 18.

### Slide 15. Taiwan

Now back to Taiwan. In January 2025, the model ranked Taiwan's epoxy second out of thirty-six. Sorting by the biggest drop put it twentieth.

The red part of the chart is what the analyst could see then. Taiwan was at forty-two percent of its before level, using data through November. The grey part came later. By month eighteen, it was down to twenty-six percent of its before level. It was already falling before the duty, so this one case can't tell us what caused the decline.

If the analyst had acted in January, supplier qualification could have been underway about fourteen months before we knew the month-eighteen outcome. To be fair, in January the model and the biggest-drop rule did about equally well overall. Taiwan shows why their rankings differ, not that the model wins every time.

*Point at the red dot, then follow the grey dashes to the black dot at month 18.*

**If asked**
- Taiwan was already falling before the duty. Was it the duty? Its share started slipping about a year before, before the case was public. One case can't say what caused it; across all cases, the rivals comparison and the fake date test that. What the analyst needed in January was whether it would come back, and it didn't.
- The exact numbers? With data through November, Taiwan's share had gone from 10.3 percent of these imports to 4.35, 42 percent of its before level. By month 18 it was at 26 percent.
- How well did each order do that month? 6 of the model's top 7 had not recovered. One in five of 36 is 7.2 checks, and rank 8 recovered, so that's 83 percent, against 80 percent for biggest drop first. The full top 7 is backup Table B1.
- Why did the model move Taiwan up? Once a share is down about 40 percent, a deeper drop tells the model little more. Then the case and the market decide the order.

### Slide 16. The result across 44 lists

Now the main result, across all forty-four lists. For every ten checks, random order finds about six declines that lasted. Biggest drop first finds seven. And the model finds about eight.

Across roughly a hundred and eighty-seven checks, that's about twenty-two more lasting declines with the model than with the biggest-drop rule. To see how much that lead might move, we resampled the sixty-six investigation groups. The ninety percent uncertainty range was three point nine to fifteen point seven points, so it stayed above zero. And the model stayed ahead whether we checked five percent of each list, or fifty.

*Point at the three numbers on the dashed line, 62, 70, 82, then run your finger along the red line.*

**If asked**
- Why is the interval lopsided, 3.9 to 15.7 around 12? It comes from resampling the investigations, and the lead's spread isn't symmetric.
- The exact numbers? 187 checks in all at one in five. The model 82 percent, about 154 lasting declines; biggest drop first 70 percent, about 132. The lead is 12 points, and the model stays ahead from 5 to 50 percent of the list.
- The interval? The lead is 12.0 points, 90 percent interval 3.9 to 15.7. We resampled the 66 investigation groups 1,000 times, so cases from the same investigation move together.
- AUC? 0.795. Take one decline that lasted and one that passed: the model ranks the lasting one higher about 8 times in 10.
- Recall? The model's checks found 26 percent of all lasting declines. Even perfect picks would find only about 32 percent, because the analyst checks one in five.

### Slide 17. The checks

Then we asked whether that lead depends on any one choice. It held when we removed the biggest case, when we made predictions later, when we tried other kinds of model, and when we changed the months used for the before level.

One result helps explain why the model's order differs from biggest drop first. The latest published share matters most. But once a share is down around forty percent, a deeper fall adds less information, so the case and the market start to shape the ranking. That's why Taiwan moved from twentieth by drop to second in the model.

*Go down the table rows. Don't read the numbers, they're on screen.*

**If asked**
- The exact numbers? Without aluminum extrusions, 89 against 77. At month 6, 88 against 76; at month 8, 89 against 81. Four kinds of model, 81 to 84 percent, against 70 for biggest drop first.
- How much does the latest share matter? About five times the next input. Case and market facts alone give 71 percent; adding the latest share gives 83.
- Would a simpler or calibrated model do? Logistic regression does about as well, so an analyst could use it. Recalibrating halves the 6.5-point gap, to 3.4, and leaves every month-4 list in the same order.
- The random forest scored 84; why keep boosting? We fixed boosting before the list test, and the gap is inside the uncertainty. None of the other models differs from boosting beyond its 90 percent range.
- Were these checks planned? The leave-out and window checks were added after we saw the results, as checks.

### Slide 18. Our recommendation

So what would we do with this? In the January example, you'd check the top seven first, and Taiwan is second on that list. The buyer would then check its own records. Do we buy this product from this country? Is our supplier covered by the duty? Have our shipments slowed? If the answers point to a risk, they can start qualifying another supplier. Then refresh the list next month. And this is for duties on one country, like ours.

I'd use the ranking, not the model's exact probabilities. Those overstate the chance a decline lasts by about six and a half percentage points on average. In the historical lists, the model cut wasted checks from about three in ten to fewer than two in ten. The next question is whether that holds up in a real company's supply chain.

*Point at Taiwan's row, then the four lines on the right.*

**If asked**
- Why trust the order but not the percentages? The model's chances of lasting run about 6.5 points high: on average, declines recovered 6.5 points more often than the chances said. The order is still good.
- How much wasted effort does it save? A wasted check is one on a decline that comes back by itself. With biggest drop first, about 3 in 10 checks are wasted (29.7 percent). With the model, fewer than 2 in 10 (17.7 percent). That's about 40 percent fewer wasted calls to buyers.
- Where do the 30 fewer checks come from? To find the same 154 lasting declines, biggest drop first needs about 217 checks; the model needs 187. That's over five years of all U.S. duty cases.
- Can you put a dollar figure on it? Not without an importer's cost per check and per missed loss. That's what a pilot would measure. For scale, McKinsey estimates that supply disruptions cost the average company about 44 percent of one year's profit over a decade (McKinsey Global Institute, 2020).
- Why does warning time matter so much? Yossi Sheffi at MIT calls it detection lead time: the time between seeing a disruption coming and its full impact is what lets a company prepare (MIT Sloan Management Review, 2015). Our list is meant to add that time.
- Is it 57 or 62 percent that last? Two counts. 57 percent is the 380 cases, every year, one count per case, including cases that never fell. 62 percent is the 936 entries on the 2020 to 2025 lists, which hold only declines still down at month 4.
- How do I get from the country to my supplier? Three questions: do we buy this product from this country, does our supplier have its own lower rate in the duty notice, and are our shipments slowing? How often the answer is yes is what the pilot measures.
- Why is Brazil's ferrosilicon on the list twice? It's two product codes, each its own decline. They're one investigation, so the resampling behind every interval keeps them together.
- What about a small importer? One that buys only a few of the listed products can simply check them all. The order matters when the list is long.

### Slide 19. The limits

There are a few important limits. We chose month four and the model after looking at these years, so eighty-two percent may be optimistic. The test isn't randomized, so cases where the duty stayed may differ from cases where it was lifted.

The list works at the country level. It tells a buyer where to look, not whether their own supplier is exposed. Customs data also can't show goods rerouted through another country. And we haven't tested the ranking with a real importer yet.

*Count them off on your fingers. Keep it brisk, they're on screen.*

### Slide 20. The frozen forecast

That last limit is the next thing we want to address. On November fifteenth, we froze rankings for a hundred and ninety-seven declines. A hundred and eighty-four of them still have outcomes we can score as new data comes in.

The first list has thirty-seven declines, and it depends on the October 2026 trade data, which Census has scheduled for December eighth. Once that's out, we can score that one list. It's an early checkpoint, not evidence of overall performance.

After that, the more useful test is a six-month pilot with one importer. Do the top-fifth checks actually find the company's own supply at risk?

*Left to right: frozen, scored, pilot.*

**If asked**
- How many will be scored, and when? 184 of the 197. The first list, 37 declines, resolves with October 2026 data, currently scheduled for December 8.
- Why 184 and not 197? One month's list, 13 declines, already had its outcome public when we froze it.

### Slide 21. Three questions, three answers

So let me bring it back to our three questions.

Did imports fall where duties stayed? Yes. Relative to rivals, by about thirty-one percent on average. And we don't see the same pattern on a fake date, or where the duty was lifted.

Did the declines last? More than half the cases we could label were still down at month eighteen, compared with twenty-one percent on the fake date.

Can we prioritize what to check? In the historical lists, the model found more lasting declines per check than biggest drop first, about eight in ten versus seven.

So our proposal is to refresh the list every month, check the top fifth, and test it with a real importer before relying on it. Thank you. We'd be happy to take questions.

*Stop. Leave this slide up for the questions.*

**If asked**
- What's the one thing to remember? Most of these declines are real, and public data at month 4 is enough to rank which to check first.
