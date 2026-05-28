# 🏏 IPL Crunch '26 — Sports Analytics Report

The sports analytics report has been generated successfully using the uploaded ball-by-ball dataset (`att_0_1778303821_c3a907.csv` containing **289,673 rows** of delivery data across **1,218 matches**). 

The Jupyter Notebook `IPL_Crunch_26 (2).ipynb` has been fully configured and updated so that all cells execute properly with the correct column mappings and dataset paths.

---

## 📈 Key Findings Summary

### 1. Does Winning the Toss Give an Advantage?
* **Win Rate**: Toss winners won **615** out of **1,218** matches (**50.5%**).
* **Statistical Significance (Chi-Square Test)**:
  * **Chi² Statistic**: `0.1987`
  * **p-value**: `0.6558` (p > 0.05)
  * **Conclusion**: **Not statistically significant.** The toss advantage is practically indistinguishable from a coin flip. The toss gives a choice of strategy, not a win guarantee.
* **Saved Chart**: `charts/chart1_toss_impact.png`

> [!NOTE]
> Plain English: A toss winner's edge is only 0.5% above pure 50/50 chance.

---

### 2. Which Game Phase Matters Most?
We compared the average runs scored by winning teams versus losing teams across three distinct phases:
* **Powerplay (Overs 1–6)**: Winners averaged **+5.1** runs more than losers.
* **Middle Overs (Overs 7–15)**: Winners averaged **+7.0** runs more than losers.
* **Death Overs (Overs 16–20)**: Winners averaged **+3.1** runs more than losers.
* **Conclusion**: Contrary to common belief that matches are solely won at the death, the **Middle Overs (Overs 7–15)** show the largest gap (+7.0 runs) separating winners from losers in this dataset.
* **Saved Chart**: `charts/chart2_phase_analysis.png`

---

### 3. Top 5 Batters & Bowlers (All Seasons)

#### 🏏 Top Batters (by Total Runs)
| # | Batter | Total Runs | Balls Faced | Strike Rate |
|---|--------|------------|-------------|-------------|
| 1 | **V Kohli** | 9,050 | 6,942 | 130.4 |
| 2 | **RG Sharma** | 7,269 | 5,605 | 129.7 |
| 3 | **S Dhawan** | 6,769 | 5,483 | 123.5 |
| 4 | **DA Warner** | 6,567 | 4,849 | 135.4 |
| 5 | **KL Rahul** | 5,680 | 4,205 | 135.1 |

#### 🎳 Top Bowlers (by Wickets, min. 60 balls faced)
| # | Bowler | Wickets | Economy Rate |
|---|--------|---------|--------------|
| 1 | **YS Chahal** | 238 | 7.91 |
| 2 | **B Kumar** | 231 | 7.58 |
| 3 | **SP Narine** | 223 | 6.83 |
| 4 | **DJ Bravo** | 207 | 8.08 |
| 5 | **JJ Bumrah** | 207 | 7.26 |

* **Saved Chart**: `charts/chart3_top_players.png`

---

### 4. Dynasty vs. Toss Luck (Surprise Finding)
* **The Finding**: The team with the highest match win rate (**Royal Challengers Bengaluru**, with **61.5%** wins in matches where they played) only won the toss **48.7%** of the time.
* **Correlation**: The Pearson correlation coefficient between toss win % and match win % is **r = 0.208**.
* **Interpretation**: There is a **weak correlation** between toss luck and franchise success, proving that long-term dynasty success is determined by team composition and execution rather than coin flips.
* **Saved Chart**: `charts/chart4_dynasty_vs_toss.png`

---

## 📁 Generated Deliverables

The execution completed successfully, creating the following outputs in your workspace directory:
1. **`IPL_Crunch_26 (2).ipynb`**: The updated Jupyter Notebook with column-override configuration.
2. **`charts/`**: Folder containing high-resolution PNG plots:
   * [chart1_toss_impact.png](file:///D:/IPL/charts/chart1_toss_impact.png)
   * [chart2_phase_analysis.png](file:///D:/IPL/charts/chart2_phase_analysis.png)
   * [chart3_top_players.png](file:///D:/IPL/charts/chart3_top_players.png)
   * [chart4_dynasty_vs_toss.png](file:///D:/IPL/charts/chart4_dynasty_vs_toss.png)
3. **`IPL_Crunch_26_Charts.zip`**: ZIP archive of all the generated charts.
4. **`run_analysis.py`**: A convenient runner script you can use to re-execute the notebook analysis from the CLI at any time.
