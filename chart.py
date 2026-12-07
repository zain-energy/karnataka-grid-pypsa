import matplotlib.pyplot as plt

COAL = 4500
BACKUP = 8000

labels = ["Interconnector 1,200 MW", "Interconnector 3,000 MW"]
coal_mw = [1545, 2845]
backup_mw = [1300, 0]

coal_cost = [mw * COAL / 1e5 for mw in coal_mw]
backup_cost = [mw * BACKUP / 1e5 for mw in backup_mw]

fig, ax = plt.subplots(figsize=(6.4, 4))
light = "#e1e9ddff"
fig.patch.set_facecolor(light)
ax.set_facecolor(light)
ax.bar(labels, coal_cost, color="#1f77b4", label="Coal at Rs 4,500/MWh")
ax.bar(labels, backup_cost, bottom=coal_cost, color="#d62728", label="Backup at Rs 8,000/MWh")

for i in range(2):
    total = coal_cost[i] + backup_cost[i]
    ax.text(i, total + 4, f"Rs {total:.1f} lakh", ha="center", fontsize=10)

ax.set_ylabel("System cost, Rs lakh per hour")
ax.set_title("Congestion costs Rs 45.5 lakh every hour")
ax.set_ylim(0, 210)
ax.legend(loc="upper right", fontsize=8)
plt.tight_layout()
plt.savefig("cost_comparison.png", dpi=150)