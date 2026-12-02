# Final presentation, spoken script

This file is the source of the speaker notes in `slides/Mandadi_Khalsa_Presentation3.pptx`. Edit the
wording here, then run `python3 slides/build_deck3.py`: it puts each slide's text into that slide's
notes and prints the word count and the time at a normal pace.

How to use it:

- You do not have to say it word for word. Keep the numbers exact.
- Each slide in three beats: say the first line (it puts the title in plain words; don't read the title
  itself), point at one thing on the figure, say what it means.
  Never read a caption aloud.
- Say the first line of every slide: it links the slide to the one before.
- The "If asked" lines are for questions, not for the talk.
- Before the talk: check whether Census has published October 2026 trade data (due early December).
  If it has, slide 20 can show the first frozen list's result, as one list, not as evidence.

## Rahul: introduction and methods (slides 1 to 12)

### Slide 1. Title

Hi everyone, we're Rahul and Raunak. Our project is called Borrowed or Real.

When the U.S. puts a duty on a product from one country, imports from that country usually fall. Borrowed means buyers come back. Real means they don't. We ask which declines are real, and how an importer can tell early.

I'll take the introduction and methods; Raunak, the results and what they mean.

### Slide 2. A trade duty is a tax on one product from one country

First, what a trade duty is: a tariff on one product from one country.

When a foreign product is sold here below a fair price, or is subsidized by its government, U.S. producers can ask for one. The government investigates. We call each country it names a case.

The U.S. importer pays it, at the border, not the foreign seller. Months later, the International Trade Commission votes on whether U.S. producers were hurt. If yes, the duty stays. If not, it's lifted.

That country's product now costs more, so buyers may switch. And only that country is taxed, so countries without a duty show us what would have happened without it.

**If asked**
- Why not the 2025 tariffs on almost every country? Those tax everyone at once, so there is no untaxed country to compare with. That's why we study these narrower duties.

### Slide 3. One buyer's January 2025

Now meet the person this is for. Imagine a sourcing analyst at a U.S. coatings maker. Epoxy resin goes into its coatings, and some of it comes from Taiwan.

In September 2024, the U.S. put a duty on Taiwan's epoxy, and their company pays it.

In January, the latest data showed Taiwan's share at 42 percent of its 2023 level. Most of that slide began before the case. Borrowed or real?

Their decision: start qualifying a second supplier now, an approval that can take 18 months, or wait and see. Hold that question. We'll come back to Taiwan with the answer.

**If asked**
- Is the buyer real? No, it's a made-up buyer. The duty, the shares and the January 2025 list are real.
- A second supplier from where? Not Korea or Thailand: they were in the same case and got duties too. From the U.S. producers, Olin and Westlake, or from countries without a duty.
- How long does switching take? Purchasers require certification for specific blends, and one importer told the ITC the qualification process is long, difficult and costly (ITC, 2024). Standard grades can be swapped between suppliers already approved.
- Who asked for the duty? Two U.S. producers, Olin and Westlake, petitioned in April 2024.
- Why September 2024? That's the first duty, a countervailing duty against Taiwan's subsidies, published September 13. The antidumping duty followed in November.
- Why this case? It shows every step in one product. That month, the two orders did about equally well overall; slide 16 is the test across all 44 months.

### Slide 4. The domain problem

That buyer was made up, but the job is real. Floor & Decor, the flooring retailer, had already started moving its tile buying away from China when the first duties came in.

The decision is: check a drop now, or wait. Checking means asking whether your supply from that country is at risk, higher prices or less shipped, and if so, lining up another supplier. Wait on a real drop, and an approval that can take 18 months starts late. Check a borrowed one, and the check is wasted.

Our list is national: every decline in the U.S. that month, each one product from one country. In January 2025 it held 36. Someone watching many products, like a large importer or a supply-risk service, had time for about 7 checks. Which 7? Hold that thought.

**If asked**
- Is the list per company? No, it's every decline in the U.S. that month. A buyer of a few products can check all of theirs; the order matters for whoever watches many, like a large importer or a supply-risk service.
- Can't the buyer see this in their own orders? Their orders show their supplier, not whether buyers across the U.S. are leaving that country. The national data shows that.
- Where does 17 billion come from? Imports from the named country in the named products in the 12 months before each duty, 2016 to 2025, averaged by year. It's an upper bound, because a product code can include goods the duty exempts, and it leaves out one very broad 2024 aluminum case. A typical case is about 90 million.
- Did you talk to any importer? No. The decision comes from public records. Floor & Decor's annual report says it had already begun moving its Chinese tile sourcing when preliminary duties came in. And purchasers told the International Trade Commission that qualifying a new supplier takes anywhere from days to 18 months. Testing it with a real importer is the pilot on slide 20.

### Slide 5. Borrowed or real: mattresses

Not every decline is real, though. In 2020 the U.S. put duties on mattresses from seven countries, each its own case.

In Figure 1, each line is a country's share of U.S. mattress imports. 100 is where it stood before the case; the lines start off 100 because shares had already moved by the time the duty began.

Grey is Indonesia, with a 2.6 percent duty. It dipped, then came back above its old level. Borrowed.

In red, Vietnam, Thailand and Cambodia, with duties of 250 to 990 percent. They fell to almost nothing. Vietnam came partway back late, not all the way. Real.

Here the rates make it easy to guess. Usually it isn't. That's what we classify: borrowed or real.

**If asked**
- Why aren't the lines at 100 when the duty starts? The chart begins at the duty. By then shares had already moved from where they were 18 to 13 months before; we show only what came after.
- Why this one product code? Mattresses span several codes, and this one shows all four countries. In foam mattresses, the largest code, Vietnam also fell and stayed down, and Indonesia never fell.
- What about the 2025 copper tariffs? They taxed every country, so there's no untaxed country to compare with. That's why we study these narrower duties.

### Slide 6. The data science problem

That gives us the data science problem: a yes-or-no classification. Four months after the duty, from public data only, will this decline still not have recovered at month 18?

The model gives each decline a chance it won't recover. We sort each month's declines by it, and that's the list.

We score it the way the analyst works: precision. Of the declines checked, how many really lasted?

Not accuracy: 62 percent of the declines on our lists last anyway, so always saying "it lasts" is 62 percent accurate, and useless.

What's new: earlier studies estimate average effects. We forecast each case, from what's public at month 4.

So, three questions: does a duty cut imports, do the cuts last, and can we tell early which ones will?

**If asked**
- Which studies? Prusa found antidumping duties cut imports from the named countries by about 30 to 50 percent (2001). Besedeš and Prusa found these duties end trade relationships faster (2017). Staiger and Wolak found the investigation itself restricts trade, before any duty (1994).

### Slide 7. Our methods in five steps

Our methods, how we pick the 7, in five steps, one slide each: define "lasted", build the cases, test it's the duty, train the model, and replay 44 past months.

### Slide 8. How we decide a drop lasted

Step one: what "lasted" means. Figure 2 is a drawing, not data.

We use share, not dollars, because demand rises and falls for every country at once. 100 is the before level, its usual share: the average 18 to 13 months before the duty, the grey band, before anyone knew about the case.

A country fell if, within six months, it dropped below 80. It recovered if it got back to 100 for three months in a row, so one good month doesn't count.

We forecast at month 4, the first month with two months of published trade, for every decline already showing a fall and no recovery. We learn the answer at month 18, because that's the longest supplier approval buyers report.

**If asked**
- The exact rule? Before level: the average share 18 to 13 months before the duty. Fell: below 80 percent of it within six months. Recovered: back at it three months in a row by month 18.
- How do you know the before level is from before the case was public? A typical case opens about 4.6 months before its duty, so months 18 to 13 come well before that.
- How few come back late? Of the countries that fell, 23 percent recovered within a year of falling and 25 percent within 18 months of falling. That's counted from the fall, not from the duty, so it isn't the 17 percent on slide 14.
- Does the result depend on those months? We moved them as late as 12 to 7 months before the duty. 54 to 57 percent still lasted, and the model still led by 10 to 13 points (Table 2, backup Table B2).
- Why 80 percent? With 90 or 70 percent instead, 60 or 54 percent of cases lasted.

### Slide 9. The data

Step two: the data. From the Federal Register, the government's daily journal, we built 502 duty cases since 2015, each one country in one investigation.

Census gives monthly imports of each product, by its 8-digit customs code, from each country. The notices list those codes, so we can match the two.

We keep the 381 cases with a rival and 18 months after. One case can cover several product codes. Each product from that country is one decline, and declines are what the list ranks.

**If asked**
- How many notices and records? 10,730 duty notices since 2015, 687 that start a new duty, 502 cases; 15.9 million monthly import records.
- The counts? 10,730 duty notices since 2015, 687 that start a new duty, 502 cases. 15.9 million import records. 381 cases have trade before the duty, a rival, and 18 months after.
- How was the matching checked? 919 of the 935 product codes named by the kept notices appear in the Census data. Every step is in backup Fig. B2.
- Is the data inflation-adjusted? No, it's in current dollars. But a price change shared by every country selling the product cancels in our comparison. A price change in one country alone would not.

### Slide 10. Rivals and the fake date

Step three: is it the duty? Prices, demand or a recession move imports too.

So we compare each country with its untaxed rivals, selling the same product in the same month. Anything that hits the whole product moves the rivals too, so it cancels out. That's our control group.

And a placebo, the fake date: we rerun every step two years before the duty, when there was none. A drop there would mean our method invents drops.

**If asked**
- Are the rivals really untaxed? Countries named on the same product by another case, from 36 months before to 18 months after, are left out, so the comparison group isn't itself under a new duty.
- What's the comparison, exactly? Month by month, the country's imports against its rivals' in the same product, relative to months 18 to 13 before the duty, averaged over cases. Standard errors are over investigation groups; the shading on slide 13 is the 95 percent interval.
- Do rivals gain when the taxed country loses? Some, yes, so the gap against rivals is bigger than the country's own fall. That's why the label on slide 8 uses the country's own share against its own before level.
- Does this prove the duty caused the drop? Not on its own. The trade commission's vote also looks at import trends, so cases that end in a duty may differ. The comparison removes what hits the whole product, and the fake date shows the method doesn't invent drops.

### Slide 11. The model

Step four: the model that sorts the list.

It uses 23 public inputs in four groups, Table 1. The market before the case, like how many rivals. The case, like the duty rate. The fall so far, like the latest published share. And timing, like months since the duty, so the same model can also rank at months 6 or 8.

It's gradient boosting: many small decision trees, each fixing the last one's mistakes. Its output is the chance a decline won't recover.

Why boosting? It can learn that past a point, a deeper drop tells you little more.

**If asked**
- What are retroactive duties and the China input? Retroactive: the case found a buying rush, which lets duties reach back before the preliminary decision. China: cases against China set rates by a different method.
- Why month 4? By then Census has usually published two months of trade after the duty, and the model ranks better at month 4 than at month 3.
- How was it tuned? Shallow trees, depth 2, because we have only a few hundred training cases. The number of trees was chosen by cross-validation inside the older cases, keeping each investigation in one fold.
- What about the trade commission's vote? It's an input, but it's never public by month 4, so it only matters at later months.

### Slide 12. The test

Step five: the test. We replay history. For each month from 2020 to 2025 with new declines, we rebuild the list the analyst would have seen: 44 lists.

Each is ranked by a model trained only on cases whose month 18 was already published. So it never sees the answers before the exam.

The analyst checks the top fifth by the model's chance: in January 2025, 7 of 36. One fifth is our assumption about an analyst's time, so we also tried 5 to 50 percent.

We compare with two simple orders: biggest drop first, which anyone could do, and random.

Raunak, with what we found.

**If asked**
- Is the baseline rule fair? Biggest drop first uses only public data, the latest published share, so anyone could run it.
- How do you keep the future out? For the 2023 lists, for example, the model learned only from cases whose month 18 was published before January 2023. The lists run June 2020 to June 2025.
- Are the 44 lists comparable? They differ in size: from 1 entry to 313, with a median of 8. The 313 is September 2024, almost all the aluminum extrusions case. We pool every check across the 44 lists, so a big month counts more. That's why we also checked the result without that case: 89 against 77.
- Why one fifth? It's our assumption about an analyst's time, not a number from an importer. That's why we tried 5 to 50 percent: the model led at every share.
- Why do the case counts change? 502 cases. 381 have a rival and 18 months after: the main comparison. 380 of those could be labeled, and 326 of the 381 kept their duty. The test uses the 198 cases with a decline on a 2020 to 2025 list: 936 entries, one product from one country each.
- What does "public by month 4" mean? Census runs about two months behind, so at month 4 we use trade through month 2, and notices published by then.

## Raunak: results and discussion (slides 13 to 21)

### Slide 13. Where the duty stayed

Thanks, Rahul. Question one: does a duty cut imports at all? In Figure 5, each country is compared with its rivals. Zero is where it stood against them before the case, just off the left edge.

The red line is the cases where the duty stayed: over 18 months they averaged about 31 percent below rivals. The shading is our uncertainty.

The grey dashed line is the fake date, the same steps two years before the duty: no drop, so our method isn't creating the drop.

And the black line is the 45 cases where the trade commission lifted the duty: no lasting fall either. The fall comes with the duty staying, not with the investigation alone.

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

Question two: do the cuts last? Figure 6 goes case by case, using the labels Rahul showed. Top bar: 380 of the 381 cases. About a quarter never fell. 17 percent fell and recovered: borrowed. 57 percent fell and had not recovered by month 18: real.

On the fake date, 21 percent, because shares move on their own. The last slide averaged those ups and downs out; this one counts them. The duty's effect is roughly the gap: 57 against 21.

This 57 counts cases, including ones that never fell; the 62 on slide 6 counts products on the lists.

More than half the time, waiting is the wrong call. But which ones? That's the model's job.

**If asked**
- Is 57 against 21 like for like? On the 277 cases the fake date covers, the real figure is 55 percent, against 21.
- Why only 277 cases on the fake date? It needs trade data two years before the duty, and the earliest cases don't have it.
- How far did some fall? In 16 percent of cases, the country sold none of the product here in months 13 to 18.

### Slide 15. Taiwan

Question three: can we tell early which ones will last? Start with our buyer. That January, the model ranked Taiwan 2nd of 36; biggest drop first put it 20th.

In Figure 7, the red line is what the analyst saw. Census runs two months behind, so it ends in November, at 42 percent of the before level. It was already slipping a year before the duty. One case can't say why; the rivals and the fake date test that across all cases.

The grey line is what came next: 26 percent at month 18. Real. So the buyer who acted in January started an 18-month approval 14 months before the answer was known.

That month, the model and biggest drop first did about equally well overall. Taiwan shows why they differ, not that the model wins every month. So, all of them.

**If asked**
- Taiwan was already falling before the duty. Was it the duty? Its share started slipping about a year before, before the case was public. One case can't say what caused it; across all cases, the rivals comparison and the fake date test that. What the analyst needed in January was whether it would come back, and it didn't.
- The exact numbers? With data through November, Taiwan's share had gone from 10.3 percent of these imports to 4.35, 42 percent of its before level. By month 18 it was at 26 percent.
- How well did each order do that month? 6 of the model's top 7 had not recovered. One in five of 36 is 7.2 checks, and rank 8 recovered, so that's 83 percent, against 80 percent for biggest drop first. The full top 7 is backup Table B1.
- Why did the model move Taiwan up? Once a share is down about 40 percent, a deeper drop tells the model little more. Then the case and the market decide the order.

### Slide 16. The result across 44 lists

All 44 lists. In Figure 8, across the bottom is how much of each list gets checked. The dashed line is one in five, about 187 checks.

Of every 10 checks, random order finds 6 lasting declines: the 62 from slide 6. Biggest drop first finds 7. The model finds 8 still down at month 18.

For the same 187 checks, that's about 22 more lasting declines. Resampling the 66 investigations 1,000 times, the range on the lead stays above zero, so it's unlikely to be luck. It stays on top from 5 to 50 percent.

**If asked**
- Why is the interval lopsided, 3.9 to 15.7 around 12? It comes from resampling the investigations, and the lead's spread isn't symmetric.
- The exact numbers? 187 checks in all at one in five. The model 82 percent, about 154 lasting declines; biggest drop first 70 percent, about 132. The lead is 12 points, and the model stays ahead from 5 to 50 percent of the list.
- The interval? The lead is 12.0 points, 90 percent interval 3.9 to 15.7. We resampled the 66 investigation groups 1,000 times, so cases from the same investigation move together.
- AUC? 0.795. Take one decline that lasted and one that passed: the model ranks the lasting one higher about 8 times in 10.
- Recall? The model's checks found 26 percent of all lasting declines. Even perfect picks would find only about 32 percent, because the analyst checks one in five.

### Slide 17. The checks

Is that fragile? Table 2. Without aluminum extrusions, about half the declines, the model still leads by 12 points. It holds at months 6 and 8, with four kinds of model, logistic regression included, and with other before levels.

Where does the gain come from? Permutation importance: shuffle one input and see how much worse the forecast gets. The latest published share matters most. But past about 40 percent down, a deeper drop adds little, and the case and market decide the order. That's how Taiwan, 20th by drop, came 2nd, and why the list is redone every month.

**If asked**
- The exact numbers? Without aluminum extrusions, 89 against 77. At month 6, 88 against 76; at month 8, 89 against 81. Four kinds of model, 81 to 84 percent, against 70 for biggest drop first.
- How much does the latest share matter? About five times the next input. Case and market facts alone give 71 percent; adding the latest share gives 83.
- Would a simpler or calibrated model do? Logistic regression does about as well, so an analyst could use it. Recalibrating halves the 6.5-point gap, to 3.4, and leaves every month-4 list in the same order.
- The random forest scored 84; why keep boosting? We fixed boosting before the list test, and the gap is inside the uncertainty. None of the other models differs from boosting beyond its 90 percent range.
- Were these checks planned? The leave-out and window checks were added after we saw the results, as checks.

### Slide 18. Our recommendation

Back to the 36 declines from slide 4. Here's the real January 2025 list. Which 7? These 7. Taiwan is second.

Our recommendation: each month, check the top fifth now. Ask your purchasing team whether your supply from that country is at risk, and if so, start qualifying another supplier. Wait on the rest until Census updates the list.

Trust the order, not the model's exact chances, which run about 6.5 points high. This is for duties on one country.

Done this way, wasted checks fall from about 3 in 10 to under 2 in 10. How far can you trust that?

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

Five limits. We chose month 4 and the model after seeing these years, so 82 percent may be optimistic.

It isn't a randomized test: the commission's vote looks at import trends, so cases that kept the duty may differ.

The list works at the country level. It tells you where to look; your own records tell you whether your supplier is hit.

Import records show the declared origin, so goods rerouted through another country look like that country's, and we can't see that.

And no importer has used the list yet. The first real test is next.

### Slide 20. The frozen forecast

How will we know it works on new cases? On November 15 we froze a forecast: 197 declines, ranked before anyone knew how they'd turn out. We score 184 of them as Census publishes. The first list resolves with October data, due in early December.

Then a pilot: one importer, six months, counting how often its top-fifth checks find its own supply at risk.

**If asked**
- How many will be scored, and when? 184 of the 197. The first list, 37 declines, resolves with October 2026 data, due in early December.
- Why 184 and not 197? One month's list, 13 declines, already had its outcome public when we froze it.

### Slide 21. Three questions, three answers

So, the three questions.

Does a duty cut imports? As far as we can test, yes: 31 percent below rivals where it stayed, and no drop on a fake date or where it was lifted.

Do the cuts last? Mostly: 57 percent had not recovered by month 18, against 21 on a fake date.

Can we tell early which ones? Better than biggest drop first: 8 checks in 10 found a lasting decline, against 7.

So: check the top fifth each month, and wait on the rest.

Thank you. We're happy to take questions.

**If asked**
- What's the one thing to remember? Most of these declines are real, and public data at month 4 is enough to rank which to check first.
