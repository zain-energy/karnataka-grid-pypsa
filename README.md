INPUTS
 district peak demand       600 MW
 coal capacity            3,320 MW @ Rs 4,500/MWh
 solar capacity             255 MW @ Rs 0
 Karnataka demand         2,500 MW
 backup cost                  Rs 8,000/MWh
        |
        v
BUILD NETWORK  ->  buses, loads, generators, line
        |
        v
RULE  ->  merit order: cheapest unit runs first
        |
        v
SOLVE  ->  HiGHS minimises total system cost
        |
        v
OUTPUT  ->  output per plant, line flow, backup, cost/hour
        |
        v
COMPARE  ->  line at 1,200 MW vs 3,000 MW
        |
        v
RESULT  ->  congestion costs Rs 45.5 lakh per hour

## Results

![Cost of a congested interconnector](cost_comparison.png)

Widening the interconnector from 1,200 MW to 3,000 MW raises coal output from 1,545 MW to 2,845 MW and removes the 1,300 MW of 8,000-rupee backup entirely, cutting hourly system cost from Rs 1.73 crore to Rs 1.28 crore, a saving of about Rs 45.5 lakh per hour.