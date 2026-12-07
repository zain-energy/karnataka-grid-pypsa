import pypsa

n = pypsa.Network()
n.name = "Raichur Grid"

n.add("Bus", "Raichur", v_nom=400)
n.add("Load", "District", bus="Raichur", p_set=600)
n.add("Generator", "Coal", bus="Raichur", p_nom=3320, marginal_cost=4500)
n.add("Generator", "Solar", bus="Raichur", p_nom=255, marginal_cost=0)
n.add("Generator", "Solar New", bus="Raichur", p_nom=0, p_nom_extendable=True, capital_cost=3700000, marginal_cost=0)

n.add("Bus", "Karnataka Grid", v_nom=400)
n.add("Line", "Interconnector", bus0="Raichur", bus1="Karnataka Grid", x=0.1, r=0.01, s_nom=3000)
n.add("Load", "Rest of Karnataka", bus="Karnataka Grid", p_set=2500)
n.add("Generator", "Karnataka Backup", bus="Karnataka Grid", p_nom=5000, marginal_cost=8000)

n.optimize()

print(n.generators_t.p)
print(n.lines_t.p0)
print(n.generators[["p_nom", "p_nom_opt"]])
print((n.generators_t.p * n.generators.marginal_cost).sum(axis=1))