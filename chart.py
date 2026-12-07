import matplotlib.pyplot as plt

COAL = 4500
BACKUP = 8000

labels = ["Line 1,200 MW", "Line 3,000 MW"]
coal_cost = [1545 * COAL, 2845 * COAL]
backup_cost = [1300 * BACKUP, 0]

fig, ax = plt.subplots(figsize=(6, 4))
ax.bar(labels, coal_cost, color="#1f77b4", label="Coal at 4,500")
ax.bar(labels, backup_cost, bottom=coal_cost, color="#d62728", label="Backup at 8,000")
ax.set_ylabel("Rs per hour")
ax.set_title("Cost of a congested interconnector")
ax.legend()
plt.tight_layout()
plt.savefig("cost_comparison.png", dpi=150)