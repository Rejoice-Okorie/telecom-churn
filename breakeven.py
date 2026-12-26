"""When does the retention offer stop paying off? Run after analysis.py."""
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

df = pd.read_csv("outputs/customers_scored.csv").sort_values("risk", ascending=False)
MONTHS = 12
target = df.head(int(len(df) * 0.2))
# Revenue from one year of all churners in the target group
pool = target.loc[target.churned == 1, "MonthlyCharges"].sum() * MONTHS
n = len(target)

print("Save rate needed to break even (riskiest 20%)")
for margin in (1.0, 0.6):
    for cost in (25, 50, 75, 100):
        print(f"margin {margin:.0%}, offer cost {cost}: {cost * n / (pool * margin):.1%}")

print("\nNet gain by group size (cost 50, save 20%, margin 60%)")
for share in (0.05, 0.1, 0.2, 0.3, 0.4, 0.5):
    t = df.head(int(len(df) * share))
    net = t.loc[t.churned == 1, "MonthlyCharges"].sum() * MONTHS * 0.2 * 0.6 - 50 * len(t)
    print(f"top {share:.0%}: {net:,.0f}")

rates = [r / 100 for r in range(0, 41)]
plt.figure(figsize=(8, 4.5))
for cost in (25, 50, 100):
    plt.plot([r * 100 for r in rates], [(pool * r * 0.6 - cost * n) / 1000 for r in rates],
             label=f"Offer cost {cost}")
plt.axhline(0, color="black", linewidth=1)
plt.xlabel("Churners saved (%)")
plt.ylabel("Net gain (thousands)")
plt.title("Riskiest 20%, 60% margin, 12 months")
plt.legend()
plt.tight_layout()
plt.savefig("images/breakeven.png", dpi=150)
