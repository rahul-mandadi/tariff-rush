## 1. Title

**RAHUL · 0:24 · clock at end 0:24**

Hi, I'm Rahul, and this is Raunak. Our project is called Borrowed or Real.

After a trade duty, imports from that country often fall. Sometimes they bounce back. Sometimes they stay down. For a buyer, the practical question is simple. Do I wait, or do I start approving another supplier?

---

## 2. A trade duty is a tax on one product from one country

**RAHUL · 0:40 · clock at end 1:04**

First, a quick definition. We're studying a tariff on one product from one country. U.S. companies can ask for one in two cases. A foreign product is sold here too cheap. Or a foreign government is paying to make it cheap. The government investigates. Then a U.S. agency votes. Were U.S. companies hurt? Should the duty stay?

The U.S. importer pays the duty at the border. That makes the product more expensive, so buyers may switch. Other countries selling the same product aren't taxed. That gives us a comparison.

---

## 3. One buyer's January 2025

**RAHUL · 0:56 · clock at end 1:59**

Let's make that decision concrete. Imagine a sourcing analyst at a U.S. coatings company. Epoxy resin goes into its coatings, and some of it comes from Taiwan.

A duty on Taiwan's epoxy began in September 2024. By January, Taiwan's share of these imports was down to forty-two percent of its usual level. And most of that decline had already started before the investigation.

So the analyst has a choice. Start approving another supplier, or wait for more data. Approval is slow. The buyer has to test and certify each blend. Buyers told the government it can take up to eighteen months.

We made up this buyer, but the case and the trade numbers are real. We'll come back to Taiwan after we look at the full test.

---

## 4. The domain problem

**RAHUL · 0:46 · clock at end 2:45**

That buyer is fictional, but the business problem is real. Take Floor and Decor, the flooring retailer. It was already moving its tile buying out of China when the first duties came in.

A company's own orders show its own suppliers. They don't show whether buyers across the U.S. are leaving a country. The national data does. If the drop lasts, waiting puts you behind. If it doesn't, checking was wasted time.

In January 2025, there were thirty-six declines. Each is one product from one country. Someone tracking that list might have time to check about seven. So which seven do you check first?

---

## 5. Borrowed or real: mattresses

**RAHUL · 0:45 · clock at end 3:30**

Here's a case where the answer is fairly clear. After the 2020 mattress duties, Indonesia's share dipped. Then it climbed back above where it was. Vietnam, Thailand and Cambodia all fell sharply. Thailand and Cambodia stayed near zero. Vietnam came back only partway, and late.

A drop that comes back, we call borrowed. A drop that stays, we call real. So Indonesia's drop was borrowed, and the other three were real. Some of these duties were several hundred percent, so the answer is easy to see. Most cases are less obvious. Our job is to sort those out early, with public data.

---

## 6. The data science problem

**RAHUL · 1:12 · clock at end 4:42**

That gives us a prediction problem. At month four after a duty, we use only public data. Can we tell if a decline will still be there at month eighteen? Why eighteen? Because that's how long a new supplier can take. If it's still there then, a buyer who waited is too late.

The model gives each decline a probability. We rank each month's list by it. The measure that matters is precision. Of the declines someone checks, how many really lasted?

Accuracy would be misleading here. About sixty-two percent of the declines on these lists last anyway. So a model that always says "it lasts" would be sixty-two percent accurate. And completely useless.

Earlier studies estimate the average effect of a duty on trade. We ask a more specific question. Which declines look likely to last, while there's still time to act?

That leaves us with three questions. Does a duty cut imports? Do the declines last? And can we tell early which ones will?

---

## 7. Our methods in five steps

**RAHUL · 0:16 · clock at end 4:58**

To answer them, we set a definition, build the cases, compare them with untaxed countries, train a model, and test it on past monthly lists. I'll walk through those five steps quickly.

---

## 8. How we decide a drop lasted

**RAHUL · 0:50 · clock at end 5:48**

Before any modeling, we need a label we can defend. We track a country's share of U.S. imports, not dollars. That way, a drop in demand for the whole product doesn't fool us.

Its before level is its average share over six months, ending about a year before the duty. If the share drops below eighty percent of that level within six months, we call it a fall. And it only counts as recovered once it's back at its before level for three months in a row.

At month four, we rank the declines that have already started but haven't recovered. Then we wait until month eighteen to learn whether each one lasted.

---

## 9. The data

**RAHUL · 0:36 · clock at end 6:24**

Next, the data. We pulled duty notices from the Federal Register, the government's daily journal. Then we matched their product codes to monthly Census import records.

Each case is one country named in one investigation. Some cases cover several products. Each country and product pair can be its own decline on the list.

We started with five hundred and two cases. Three hundred and eighty-one of them have untaxed countries to compare against and enough data after the duty.

---

## 10. Rivals and the fake date

**RAHUL · 0:37 · clock at end 7:01**

A decline could come from a recession or weaker demand, not the duty. So we compare the named country with untaxed countries selling the same product in the same month. A recession hits both. We call them rivals, and they're our control group.

We also give every case a fake date, two years earlier, when there was no duty. Then we repeat the whole analysis. If we saw the same drop there, the method would be inventing drops. That's our placebo test.

---

## 11. The model

**RAHUL · 0:52 · clock at end 7:52**

The model uses twenty-three inputs, in four groups. The market before the case. The details of the duty. The fall so far, including the latest published share. And timing. Everything it uses at month four is public. The commission's vote comes later, so at month four the model doesn't use it.

We use gradient boosting. It builds many small decision trees. Each new tree fixes the mistakes of the ones before. It gives each decline a chance of staying down. And unlike a straight line, it can learn when a deeper drop stops mattering.

At later months, the model can also use new trade data and the commission's vote. Raunak will show you how we tested the rankings.

---

## 12. The test

**RAUNAK · 0:47 · clock at end 8:40**

Thanks, Rahul. I'll show you how we tested it. We replayed every month from June 2020 to June 2025 that had new declines to rank. That's forty-four monthly lists.

For each month, the model only used cases whose month-eighteen outcome was already known. That keeps the future out of the ranking.

We assume an analyst has time to check the top fifth of the list. In January 2025, that means seven of the thirty-six declines. That's our working assumption, so we also tried cutoffs from five to fifty percent.

Then we compare the model with two simple baselines, biggest drop first, and random order. Here's what happened.

---

## 13. Where the duty stayed

**RAUNAK · 0:39 · clock at end 9:18**

First, the broad pattern. When duties stayed in place, imports from those countries averaged about thirty-one percent below their untaxed rivals over the next eighteen months.

That gap doesn't show up on the fake date, two years earlier. And it doesn't show up in the forty-five cases where the commission lifted the duty. The lasting fall shows up where the duty stayed, not just where a case was opened.

This isn't a randomized experiment. But the pattern is consistent with the duty contributing to the decline.

---

## 14. More than half did not recover

**RAUNAK · 0:46 · clock at end 10:05**

Next, did those drops bounce back? Of the three hundred and eighty cases we could label, about a quarter never fell. Another seventeen percent fell and recovered. And in fifty-seven percent, the country fell and still hadn't recovered by month eighteen.

On the fake date, twenty-one percent met the same "still down" definition. That gives us a sense of how often these declines happen without any duty at all.

One quick check on the numbers. The fifty-seven percent counts cases, one per case. The sixty-two percent from earlier counts entries on the monthly lists, which only hold declines that were already down at month four.

---

## 15. Taiwan

**RAUNAK · 1:00 · clock at end 11:04**

Now back to Taiwan. In January 2025, the model ranked Taiwan's epoxy second out of thirty-six. Sorting by the biggest drop put it twentieth.

The red part of the chart is what the analyst could see then. Taiwan was at forty-two percent of its before level, using data through November. The grey part came later. By month eighteen, it was down to twenty-six percent of its before level. It was already falling before the duty, so this one case can't tell us what caused the decline.

If the analyst had acted in January, supplier qualification could have been underway about fourteen months before we knew the month-eighteen outcome. To be fair, in January the model and the biggest-drop rule did about equally well overall. Taiwan shows why their rankings differ, not that the model wins every time.

---

## 16. The result across 44 lists

**RAUNAK · 0:44 · clock at end 11:49**

Now the main result, across all forty-four lists. For every ten checks, random order finds about six declines that lasted. Biggest drop first finds seven. And the model finds about eight.

Across roughly a hundred and eighty-seven checks, that's about twenty-two more lasting declines with the model than with the biggest-drop rule. To see how much that lead might move, we resampled the sixty-six investigation groups. The ninety percent uncertainty range was three point nine to fifteen point seven points, so it stayed above zero. And the model stayed ahead whether we checked five percent of each list, or fifty.

---

## 17. The checks

**RAUNAK · 0:44 · clock at end 12:33**

Then we asked whether that lead depends on any one choice. It held when we removed the biggest case, when we made predictions later, when we tried other kinds of model, and when we changed the months used for the before level.

One result helps explain why the model's order differs from biggest drop first. The latest published share matters most. But once a share is down around forty percent, a deeper fall adds less information, so the case and the market start to shape the ranking. That's why Taiwan moved from twentieth by drop to second in the model.

---

## 18. Our recommendation

**RAUNAK · 1:01 · clock at end 13:34**

So what would we do with this? In the January example, you'd check the top seven first, and Taiwan is second on that list. The buyer would then check its own records. Do we buy this product from this country? Is our supplier covered by the duty? Have our shipments slowed? If the answers point to a risk, they can start qualifying another supplier. Then refresh the list next month. And this is for duties on one country, like ours.

I'd use the ranking, not the model's exact probabilities. Those overstate the chance a decline lasts by about six and a half percentage points on average. In the historical lists, the model cut wasted checks from about three in ten to fewer than two in ten. The next question is whether that holds up in a real company's supply chain.

---

## 19. The limits

**RAUNAK · 0:38 · clock at end 14:12**

There are a few important limits. We chose month four and the model after looking at these years, so eighty-two percent may be optimistic. The test isn't randomized, so cases where the duty stayed may differ from cases where it was lifted.

The list works at the country level. It tells a buyer where to look, not whether their own supplier is exposed. Customs data also can't show goods rerouted through another country. And we haven't tested the ranking with a real importer yet.

---

## 20. The frozen forecast

**RAUNAK · 0:46 · clock at end 14:58**

That last limit is the next thing we want to address. On November fifteenth, we froze rankings for a hundred and ninety-seven declines. A hundred and eighty-four of them still have outcomes we can score as new data comes in.

The first list has thirty-seven declines, and it depends on the October 2026 trade data, which Census has scheduled for December eighth. Once that's out, we can score that one list. It's an early checkpoint, not evidence of overall performance.

After that, the more useful test is a six-month pilot with one importer. Do the top-fifth checks actually find the company's own supply at risk?

---

## 21. Three questions, three answers

**RAUNAK · 0:57 · clock at end 15:55**

So let me bring it back to our three questions.

Did imports fall where duties stayed? Yes. Relative to rivals, by about thirty-one percent on average. And we don't see the same pattern on a fake date, or where the duty was lifted.

Did the declines last? More than half the cases we could label were still down at month eighteen, compared with twenty-one percent on the fake date.

Can we prioritize what to check? In the historical lists, the model found more lasting declines per check than biggest drop first, about eight in ten versus seven.

So our proposal is to refresh the list every month, check the top fifth, and test it with a real importer before relying on it. Thank you. We'd be happy to take questions.

---
