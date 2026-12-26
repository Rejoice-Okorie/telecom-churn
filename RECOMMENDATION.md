# Recommendation: test a retention offer before rolling it out

**Decision needed:** should we spend money to keep high-risk customers?

**Recommendation:** yes, as a controlled test first. The offer only pays off if it prevents enough churn, and we do not yet know whether it will.

## Proposal
- Take the riskiest 20% of **current** customers.
- Give a random half the offer (cost up to 50 each). Give the other half nothing.
- Compare churn between the halves after an agreed period.

## When it pays off
Assumes a 60% gross margin and that a saved customer stays 12 more months.

| Offer cost | Share of would-be churners we must save |
|---|---|
| 25 | 6.3% |
| 50 | 12.7% |
| 75 | 19.0% |
| 100 | 25.4% |

![Break-even](images/breakeven.png)

**Roll out** if the test saves clearly more than the break-even share. **Stop or redesign** if it does not.

## How many to target
At a cost of 50 and a 20% save rate, the riskiest 20% gave the highest net gain (about 40,600) of the group sizes tried (5% to 50%). Targeting half the customers made almost nothing (about 2,000).

## Risks
- The margin, offer cost and save rate are assumptions. Finance and marketing should confirm them.
- Some customers would have stayed anyway, so their offer is wasted money. This is included in the cost.
- The estimates come from past sample data, including customers who already left. Actual results for current customers will differ.
- A small test group may not show a clear difference. Check the sample size before starting.
