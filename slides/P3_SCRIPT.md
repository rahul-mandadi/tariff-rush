# Final presentation, spoken script

This file is the source of the speaker notes in `slides/Mandadi_Khalsa_Presentation3.pptx`. Edit the
wording here, then run `python3 slides/build_deck3.py`: it puts each slide's text into that slide's
notes and prints the word count and the time at a normal pace.

How to use it:

- You do not have to say it word for word. Keep the numbers exact.
- Each slide in three beats: read the title, point at one thing on the figure, say what it means.
  Never read a caption aloud.
- Say the first line of every slide: it links the slide to the one before.
- The "If asked" lines are for questions, not for the talk.
- Before the talk: check whether Census has published October 2026 trade data (due early December).
  If it has, slide 18 can show the first frozen list's result, as one list, not as evidence.

## Rahul: introduction and methods (slides 1 to 10)

### Slide 1. Title

Hi everyone, we're Rahul and Raunak. Our project is called Borrowed or Real.

When the U.S. puts a duty on a product from one country, imports from that country usually fall. Borrowed means the decline passes and buyers come back. Real means it lasts. We ask which ones are real, and how an importer can tell early which ones to check first. By the end, we'll answer the title.

I'll take the introduction and methods; Raunak, the results and what they mean.

### Slide 2. A trade duty is a tax on one product from one country

First, what a trade duty is.

What it's for: when a foreign product is sold here below a fair price, or is subsidized by its government, U.S. producers can ask for a duty. The government investigates. We call each country it names a case.

Who pays: the U.S. importer, at the border. Not the foreign seller. A few months later, a U.S. agency, the International Trade Commission, votes on whether U.S. producers were hurt. If yes, the duty stays. If not, it's lifted.

What it does: that country's product now costs more here, so buyers may switch to another country.

And here's the part that matters for us: only one country is taxed. Take mattresses from Vietnam. Mattresses from countries without a duty aren't taxed, so they show us what would have happened without the duty.

**If asked**
- Why not the 2025 tariffs on almost every country? Those tax everyone at once, so there is no untaxed country to compare with. That's why we study these narrower duties.

### Slide 3. Borrowed or real: mattresses

Here's what that looks like. In 2020 the U.S. put duties on mattresses from seven countries, each its own case with its own rate.

We follow each country's share: its part of U.S. imports of that product. 100 is where it stood before the case.

The grey line is Indonesia, with a 2.6 percent duty. Its share dipped, then came back above where it was before. Borrowed.

In red: Vietnam, Thailand and Cambodia, with duties from 250 to 990 percent. They fell to almost nothing. Vietnam came partway back late, but not to where it was. Real.

Here the rates make it easy to guess. Usually it isn't that easy. That's what we classify: is a decline borrowed or real? And someone has to tell early.

**If asked**
- Why this one product code? Mattresses span several codes, and this one shows all four countries. In foam mattresses, the largest code, Vietnam also fell and stayed down, and Indonesia never fell.
- What about the 2025 copper tariffs? They taxed every country, so there's no untaxed country to compare with. That's why we study these narrower duties.

### Slide 4. The domain problem

So who needs to know whether a decline lasts? Picture a sourcing analyst at a U.S. company that imports. Floor & Decor, the flooring retailer, is one: it had already started moving its tile buying away from China when the first duties came in.

Their company pays the duty. So when imports of something they buy drop, they have a decision: check it now, or wait.

They can see their own orders. What they can't see is the market: are buyers across the U.S. leaving that country for good, or coming back?

Checking means asking: are our own shipments from that country slowing too? And if so, starting to line up another supplier.

Why early? Because approving a new supplier can take up to 18 months. Wait on a drop that's real, and you start that clock late. Check one that's borrowed, and the check was wasted.

But each month brings many declines, and time for only a few checks. In January 2025, for example, there were 36 declines and time for about 7 checks. Which 7? Hold that thought.

The stakes: these duties cover up to about 17 billion dollars of U.S. imports a year.

**If asked**
- Where does 17 billion come from? Imports from the named country in the named products in the 12 months before each duty, 2016 to 2025, averaged by year. It's an upper bound, because a product code can include goods the duty exempts, and it leaves out one very broad 2024 aluminum case. A typical case is about 90 million.
- Did you talk to any importer? No. The decision comes from public records. Floor & Decor's annual report says it had already begun moving its Chinese tile sourcing when preliminary duties came in. And purchasers told the International Trade Commission that qualifying a new supplier takes anywhere from days to 18 months. Testing it with a real importer is the pilot on slide 17.

### Slide 5. The data science problem

That gives us the data science problem.

A yes-or-no classification: four months after the duty, using only public data, will this decline still not have recovered at month 18?

The model gives each decline a chance that it won't recover. We sort each month's declines by that chance. That's the list, and the analyst checks the top.

So we score it the way the analyst experiences it: precision. Of the declines the analyst checks, how many really lasted?

Why not accuracy? Because about 62 percent of these declines last anyway. A model that always says "it lasts" would be 62 percent accurate, and completely useless.

And what's new: earlier studies measure the average fall. We ask which falls will last, from what's public at month 4.

**If asked**
- Which studies? Prusa found antidumping duties cut imports from the named countries by about 30 to 50 percent (2001). Besedeš and Prusa found these duties end trade relationships faster (2017). Staiger and Wolak found the investigation itself restricts trade, before any duty (1994).

### Slide 6. How we decide a drop lasted

Now our methods: how we pick the 7. First, we have to say what "lasted" means.

This is a drawing, not real data. It shows the share again.

The before level, 100 on this chart, is its average share 18 to 13 months before the duty. That's before anyone knew about the case.

A country fell if, within six months, its share dropped below 80 percent of that level. It recovered if it got back to the before level and stayed there three months in a row, by month 18.

We make the forecast at month 4. We learn the answer at month 18.

Why 18 months? The longest supplier approval buyers report.

**If asked**
- How do you know the before level is from before the case was public? A typical case opens about 4.6 months before its duty, so months 18 to 13 come well before that.
- How few come back late? Of the countries that fell, 23 percent recovered within a year and 25 percent within 18 months.
- Does the result depend on those months? We moved them as late as 12 to 7 months before the duty. 54 to 57 percent still lasted, and the model still led by 10 to 13 points (Table 2, backup Table B2).
- Why 80 percent? With 90 or 70 percent instead, 60 or 54 percent of cases lasted.

### Slide 7. The data

To learn which drops last, we need every past case.

Two public sources. The Federal Register, the government's daily journal. From 10,730 duty notices since 2015, we built 502 cases: one country in one investigation.

Then Census import records: each product, by the 8-digit code importers declare at customs, from each country, every month. 15.9 million records. The notices list the product codes, so we can match the two.

381 of the cases have trade before the duty, a rival, meaning another country selling the same product, and 18 months after.

**If asked**
- How was the matching checked? 919 of the 935 product codes named by the kept notices appear in the Census data. Every step is in backup Fig. B2.
- Is the data inflation-adjusted? No, it's in current dollars. But a price change shared by every country selling the product cancels in our comparison. A price change in one country alone would not.

### Slide 8. Rivals and the fake date

But a drop only matters if the duty caused it.

Lots of things move imports: prices, demand, a recession. So we compare each country with its rivals, the other countries selling the same product in the same month. Anything that hits the whole product moves the rivals too, so it cancels out. The rivals are our control group.

Second check: the fake date, a placebo test. We move every duty date back two years, when there was no duty yet, and run exactly the same steps. If we found a drop there, our method would be inventing drops.

**If asked**
- Does this prove the duty caused the drop? Not on its own. The trade commission's vote also looks at import trends, so cases that end in a duty may differ. The comparison removes what hits the whole product, and the fake date shows the method doesn't invent drops.

### Slide 9. The model

Now the ranking itself: the model that sorts the 36.

It uses 23 public inputs, in four groups, Table 1. The market before the case, like how many rivals there were. The case itself, like the duty rate. The fall so far, like the latest share Census has published. And the month.

The model is gradient boosting: many small decision trees, each fixing the last one's mistakes. We train it on older cases, where we already know the answer. Its output is the chance this decline won't recover by month 18.

We compared it with logistic regression.

**If asked**
- Why month 4? By then Census has usually published two months of trade after the duty, and the model ranks better at month 4 than at month 3.
- How was it tuned? Shallow trees, depth 2, because we have only a few hundred training cases. The number of trees was chosen by cross-validation inside the older cases, keeping each investigation in one fold.
- What about the trade commission's vote? It's an input, but it's never public by month 4, so it only matters at later months.

### Slide 10. The test

And to trust its 7 over the obvious 7, we test it on history.

We replay history. For every month from June 2020 to June 2025 that had new declines to rank, we rebuild the list the analyst would have seen. That's 44 lists.

Each year's lists are ranked by a model trained only on cases that had already finished. For the 2023 lists, for example, the model learned only from cases whose month 18 was published before January 2023. So the model never sees the answers before the exam.

The analyst checks the top fifth of each list; we also tried 5 to 50 percent. We compare with two simple orders. The obvious rule, biggest drop first: check the largest falls first, which anyone could do from public data. And random order.

Now Raunak, with what we found.

**If asked**
- Are the 44 lists comparable? They differ in size: from 1 entry to 313, with a median of 8. The 313 is September 2024, almost all the aluminum extrusions case. We pool every check across the 44 lists, so a big month counts more. That's why we also checked the result without that case: 89 against 77.
- Why one fifth? It's our assumption about an analyst's time, not a number from an importer. That's why we tried 5 to 50 percent: the model led at every share.
- Why do the case counts change? 502 cases. 381 have a rival and 18 months after: the main comparison. 380 of those could be labeled, and 326 of the 381 kept their duty. The test uses the 198 cases with a decline on a 2020 to 2025 list: 936 entries, one product from one country each.
- What does "public by month 4" mean? Census runs about two months behind, so at month 4 we use trade through month 2, and notices published by then.

## Raunak: results and discussion (slides 11 to 18)

### Slide 11. Where the duty stayed

Thanks, Rahul. Before which ones: are these drops real at all?

Zero on this chart is where the country stood against its rivals before the duty. The red line is the 326 cases where the duty stayed. Over the 18 months after, the country averaged about 31 percent below its rivals. The shading shows our uncertainty.

The grey dashed line is the fake date, two years earlier: no drop. So the drop isn't something our method creates.

That fits the 30 to 50 percent earlier studies found.

**If asked**
- Was there a rush to buy before the duty? In the six months before, imports rose only about 2 percent against rivals. No widespread rush.
- What about cases where the duty was lifted? 45 cases, and no lasting fall.
- The exact estimate? Minus 0.37 log points, which is about minus 31 percent. By the last six months, about minus 37 percent.

### Slide 12. More than half did not recover

That was the average. Now case by case, using the labels Rahul showed.

Top bar: the 380 cases we could classify. 26 percent never fell. 17 percent fell and recovered. And 57 percent fell and had not recovered by month 18.

Bottom bar, the fake date: only 21 percent.

So more than half the time, waiting is the wrong call.

But which ones? That's the model's job.

**If asked**
- How far did some fall? In 16 percent of cases, the country sold none of the product here in months 13 to 18.

### Slide 13. Taiwan

Remember January 2025: 36 declines, and time for 7 checks. Which 7? Here's one of them. A duty on epoxy resins from Taiwan started in September 2024.

In January 2025, month 4, the analyst could see data through November: the red line. Taiwan's share had dropped from 10.3 percent of these imports to 4.35. That's 42 percent of its before level.

If you start with the biggest drops, Taiwan is 20th, so you never check it. Other products had fallen further, some to zero. The model put Taiwan 2nd.

The grey line is what happened next. By month 18, Taiwan was at 26 percent. It never came back.

To be fair, that month both orders did about equally well. One month is an example, not proof. So let's look at all of them.

**If asked**
- How well did each order do that month? 6 of the model's top 7 had not recovered. One in five of 36 is 7.2 checks, and rank 8 recovered, so that's 83 percent, against 80 percent for biggest drop first. The full top 7 is backup Table B1.
- Why did the model move Taiwan up? Once a share is down about 40 percent, a deeper drop tells the model little more. Then the case and the market decide the order.

### Slide 14. The result across 44 lists

Now all 44 lists, not one month. The dashed line is checking one in five, about 187 checks in total.

Check in random order, and about 6 in 10 checks find a decline that lasts. That's the 62 percent from earlier. It's not the 57 percent of all cases, because the lists hold only declines still down at month 4. Start with the biggest drops: 7 in 10. Use the model's order: about 8 in 10, 82 percent.

For the same 187 checks, the model finds about 154 lasting declines, the biggest-drop rule about 132. That's about 22 more for the same work.

The lead is 12 points, and its uncertainty range stays above zero. It stays ahead from 5 to 50 percent of the list.

**If asked**
- The interval? The lead is 12.0 points, 90 percent interval 3.9 to 15.7. We resampled the 66 investigation groups 1,000 times, so cases from the same investigation move together.
- AUC? 0.795. Take one decline that lasted and one that passed: the model ranks the lasting one higher about 8 times in 10.
- Recall? The model's checks found 26 percent of all lasting declines. Even perfect picks would find only about 32 percent, because the analyst checks one in five.

### Slide 15. The checks

Is that result fragile? Table 2 lists the questions a skeptic would ask.

Is it one big case? Aluminum extrusions is about half of all the declines on the lists. Without it: 89 against 77.

Is it just month 4? It holds at months 6 and 8.

Is it just this model? Four kinds of model all land between 81 and 84 percent, all above 70.

Does it depend on which months set the before level? No, the model still leads.

Where does the gain come from? Permutation importance: shuffle one input and see how much worse the forecast gets. The latest published share matters most.

**If asked**
- How much does the latest share matter? About five times the next input. Case and market facts alone give 71 percent; adding the latest share gives 83.
- The random forest scored 84; why keep boosting? We fixed boosting before the list test, and the gap is inside the uncertainty. None of the other models differs from boosting beyond its 90 percent range.
- Were these checks planned? The leave-out and window checks were added after we saw the results, as checks.

### Slide 16. The limits

Before we recommend anything, the limits.

First, we chose month 4 and the model after looking at these years, so 82 percent may be optimistic.

Second, the list works at the country level. It tells you where to look. Your own records tell you whether your supplier is hit.

Third, import records show the declared origin. Goods rerouted through another country look like that country's, and we can't see that.

And fourth, no importer has used the list yet. The first real test is on the next slide.

### Slide 17. The frozen forecast

How will we know it works on new cases?

On November 15 we froze a forecast: 197 declines, ranked before anyone knew how they'd turn out. 184 of them will be scored as Census releases new data. The first list, 37 declines, resolves with October 2026 data, due in early December.

After that, a pilot: one importer, six months, and we count how often its top-fifth checks find its own supply slowing.

Until then, the evidence is the 44 past lists. So what do we recommend today?

**If asked**
- Why 184 and not 197? One month's list, 13 declines, already had its outcome public when we froze it.

### Slide 18. Our recommendation

Here's what lands on the analyst's desk. This is the real list for January 2025, the month we started with. Remember: 36 declines, and time for 7 checks. Which 7? These 7. Taiwan is second.

Our recommendation, in plain English. Each month, check the top fifth of the list now. For each one, ask your buyers: are our own shipments from that country slowing? If so, start qualifying another supplier, because that can take up to 18 months.

Wait on the rest, and look again next month, when Census updates the list.

And trust the order, not the percentages.

This is for duties on one country, like ours. With no list at all, assume a decline lasts. Most do.

Done this way, of every 10 declines you check, guess at random and 6 turn out to be lasting losses. Start with the biggest drops, 7. Use the model, 8. Or the same finds with about 30 fewer checks.

So, borrowed or real? For these duties, mostly real: 57 percent never recovered. And for the data scientists: the model does this from public data alone, in a test where it never saw the future, and it's now frozen on cases nobody has seen yet.

Thank you. We're happy to take questions.

**If asked**
- Why trust the order but not the percentages? The model's chances of lasting run about 6.5 points high: on average, declines recovered 6.5 points more often than the chances said. The order is still good.
- How much wasted effort does it save? A wasted check is one on a decline that comes back by itself. With biggest drop first, about 3 in 10 checks are wasted (29.7 percent). With the model, fewer than 2 in 10 (17.7 percent). That's about 40 percent fewer wasted calls to buyers.
- Where do the 30 fewer checks come from? To find the same 154 lasting declines, biggest drop first needs about 217 checks; the model needs 187. That's over five years of all U.S. duty cases.
- Can you put a dollar figure on it? Not without an importer's cost per check and per missed loss. That's what a pilot would measure. For scale, McKinsey estimates that supply disruptions cost the average company about 44 percent of one year's profit over a decade (McKinsey Global Institute, 2020).
- Why does warning time matter so much? Yossi Sheffi at MIT calls it detection lead time: the time between seeing a disruption coming and its full impact is what lets a company prepare (MIT Sloan Management Review, 2015). Our list is meant to add that time.
- Is it 57 or 62 percent that last? Two counts. 57 percent is the 380 cases, every year, one count per case, including cases that never fell. 62 percent is the 936 entries on the 2020 to 2025 lists, which hold only declines still down at month 4.
- How do I get from the country to my supplier? Three questions: do we buy this product from this country, does our supplier have its own lower rate in the duty notice, and are our shipments slowing? How often the answer is yes is what the pilot measures.
- Why is Brazil's ferrosilicon on the list twice? It's two product codes, each its own decline.
- What about a small importer? One that buys only a few of the listed products can simply check them all. The order matters when the list is long.
