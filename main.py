import requests
import pandas as pd
import sqlite3
import json
import pdfplumber
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.linear_model import LinearRegression
import numpy as np
import os
from datetime import datetime

# ── File Paths ──────────────────────────────────────
TEAMS_FILE = "teams.xlsx"
BENCHMARKS_FILE = "benchmarks.csv"
NOTES_FILE = "league_notes.pdf"

# ── Step 1: Load Files ───────────────────────────────

# Load Excel
teams_df = pd.read_excel(TEAMS_FILE, engine='openpyxl')
print("✅ Teams loaded:")
print(teams_df)

# Load CSV
benchmarks_df = pd.read_csv(BENCHMARKS_FILE)
print("\n✅ Benchmarks loaded:")
print(benchmarks_df)

# Load PDF
with pdfplumber.open(NOTES_FILE) as pdf:
    notes_text = ""
    for page in pdf.pages:
        notes_text += page.extract_text()
print("\n✅ League notes loaded:")
print(notes_text[:300])

# ── Step 2: Fetch Football Data from API ─────────────

API_KEY = "1668462b52984736962de180733bb1e1"

headers = {"X-Auth-Token": API_KEY}

print("\n⏳ Fetching football data from API...")

football_data = []

leagues = {
    "PL": "Premier League",
    "PD": "La Liga",
    "SA": "Serie A",
    "BL1": "Bundesliga",
    "FL1": "Ligue 1"
}

for league_code, league_name in leagues.items():
    url = f"https://api.football-data.org/v4/competitions/{league_code}/standings"
    response = requests.get(url, headers=headers)
    data = response.json()

    standings = data["standings"][0]["table"]
    for team in standings[:5]:  # Top 5 teams per league
        football_data.append({
            "team": team["team"]["name"],
            "league": league_name,
            "position": team["position"],
            "played": team["playedGames"],
            "wins": team["won"],
            "draws": team["draw"],
            "losses": team["lost"],
            "goals_scored": team["goalsFor"],
            "goals_conceded": team["goalsAgainst"],
            "goal_difference": team["goalDifference"],
            "points": team["points"],
        })
    print(f"  ✅ {league_name} done")

stats_df = pd.DataFrame(football_data)

# Calculate additional metrics
stats_df["win_rate"] = round((stats_df["wins"] / stats_df["played"]) * 100, 2)
stats_df["loss_rate"] = round((stats_df["losses"] / stats_df["played"]) * 100, 2)
stats_df["draw_rate"] = round((stats_df["draws"] / stats_df["played"]) * 100, 2)
stats_df["goals_per_game"] = round(stats_df["goals_scored"] / stats_df["played"], 2)

print("\n✅ Football API data:")
print(stats_df)

# Save to JSON
with open("api_data.json", "w") as f:
    json.dump(football_data, f, indent=4)
print("\n✅ API data saved to api_data.json")

# ── Step 3: Save Data to SQLite Database ────────────

print("\n⏳ Saving data to database...")

conn = sqlite3.connect("football.db")

# Save teams table
teams_df.to_sql("teams", conn, if_exists="replace", index=False)
print("✅ Teams table saved")

# Save benchmarks table
benchmarks_df.to_sql("benchmarks", conn, if_exists="replace", index=False)
print("✅ Benchmarks table saved")

# Save football stats table
stats_df.to_sql("stats", conn, if_exists="replace", index=False)
print("✅ Stats table saved")

# Save notes as a table
notes_df = pd.DataFrame([{"source": "league_notes.pdf", "content": notes_text}])
notes_df.to_sql("notes", conn, if_exists="replace", index=False)
print("✅ Notes table saved")

# Verify
print("\n📋 Tables in database:")
tables = pd.read_sql("SELECT name FROM sqlite_master WHERE type='table'", conn)
print(tables)

conn.close()
print("\n✅ Database saved as football.db")

# ── Step 4: Descriptive Analytics ───────────────────

print("\n📊 DESCRIPTIVE ANALYTICS")
print("Average Goals Scored:", round(stats_df["goals_scored"].mean(), 2))
print("Average Goals Conceded:", round(stats_df["goals_conceded"].mean(), 2))
print("Average Points:", round(stats_df["points"].mean(), 2))
print("Most Wins:", stats_df.loc[stats_df["wins"].idxmax(), "team"])
print("Highest Scoring Team:", stats_df.loc[stats_df["goals_scored"].idxmax(), "team"])
print("Best Defense:", stats_df.loc[stats_df["goals_conceded"].idxmin(), "team"])
print("Most Points:", stats_df.loc[stats_df["points"].idxmax(), "team"])
print("\nFull Summary:")
print(stats_df[["wins", "goals_scored", "goals_conceded", "points", "win_rate"]].describe().round(2))

# ── Step 5: Predictive Analytics ────────────────────

print("\n📈 PREDICTIVE ANALYTICS")
X = stats_df[["goals_scored"]]
y = stats_df["points"]

model = LinearRegression()
model.fit(X, y)

future_goals = np.array([[40], [50], [60], [70], [80], [90], [100]])
predictions = model.predict(future_goals)

print("Predicted points based on goals scored:")
for goals, pred in zip(future_goals.flatten(), predictions):
    print(f"  If goals scored = {goals} → Predicted points = {round(pred, 1)}")

# ── Step 6: Prescriptive Analytics ──────────────────

print("\n💡 PRESCRIPTIVE ANALYTICS - Best Performing Team")

points_min = benchmarks_df.loc[benchmarks_df["metric"] == "points", "ideal_min"].values[0]
win_rate_min = benchmarks_df.loc[benchmarks_df["metric"] == "win_rate", "ideal_min"].values[0]
goals_min = benchmarks_df.loc[benchmarks_df["metric"] == "goals_scored", "ideal_min"].values[0]
conceded_max = benchmarks_df.loc[benchmarks_df["metric"] == "goals_conceded", "ideal_max"].values[0]

stats_df["score"] = 0
stats_df.loc[stats_df["points"] >= points_min, "score"] += 3
stats_df.loc[stats_df["win_rate"] >= win_rate_min, "score"] += 3
stats_df.loc[stats_df["goals_scored"] >= goals_min, "score"] += 2
stats_df.loc[stats_df["goals_conceded"] <= conceded_max, "score"] += 2

best_team = stats_df.loc[stats_df["score"].idxmax(), "team"]
print(f"✅ Best performing team right now: {best_team}")
print("\nTeam scores:")
print(stats_df[["team", "league", "points", "win_rate", "score"]].sort_values("score", ascending=False).to_string(index=False))

# ── Step 7: KPIs ─────────────────────────────────────

print("\n📌 KEY PERFORMANCE INDICATORS (KPIs)")
kpis = {
    "Average Goals Scored": round(stats_df["goals_scored"].mean(), 2),
    "Average Goals Conceded": round(stats_df["goals_conceded"].mean(), 2),
    "Average Points": round(stats_df["points"].mean(), 2),
    "Average Win Rate (%)": round(stats_df["win_rate"].mean(), 2),
    "Highest Scoring Team": stats_df.loc[stats_df["goals_scored"].idxmax(), "team"],
    "Best Defense Team": stats_df.loc[stats_df["goals_conceded"].idxmin(), "team"],
    "Most Points Team": stats_df.loc[stats_df["points"].idxmax(), "team"],
    "Most Wins Team": stats_df.loc[stats_df["wins"].idxmax(), "team"],
    "Average Goals Per Game": round(stats_df["goals_per_game"].mean(), 2),
    "Best Performing Team": best_team,
}

for k, v in kpis.items():
    print(f"  {k}: {v}")

kpis_df = pd.DataFrame(list(kpis.items()), columns=["KPI", "Value"])
kpis_df.to_excel("kpis.xlsx", index=False)
print("\n✅ KPIs saved to kpis.xlsx")

# ── Step 8: Visualizations ───────────────────────────

print("\n🎨 Creating visualizations...")

# Chart 1: Points by Team
plt.figure(figsize=(14, 6))
sns.barplot(data=stats_df, x="team", y="points", hue="league", dodge=False)
plt.title("Points by Team")
plt.xlabel("Team")
plt.ylabel("Points")
plt.xticks(rotation=90)
plt.tight_layout()
plt.savefig("chart1_points.png")
plt.close()
print("✅ chart1_points.png saved")

# Chart 2: Goals Scored by Team
plt.figure(figsize=(14, 6))
sns.barplot(data=stats_df, x="team", y="goals_scored", hue="league", dodge=False)
plt.title("Goals Scored by Team")
plt.xlabel("Team")
plt.ylabel("Goals Scored")
plt.xticks(rotation=90)
plt.tight_layout()
plt.savefig("chart2_goals_scored.png")
plt.close()
print("✅ chart2_goals_scored.png saved")

# Chart 3: Win Rate by Team
plt.figure(figsize=(14, 6))
sns.barplot(data=stats_df, x="team", y="win_rate", hue="league", dodge=False)
plt.title("Win Rate by Team (%)")
plt.xlabel("Team")
plt.ylabel("Win Rate (%)")
plt.xticks(rotation=90)
plt.tight_layout()
plt.savefig("chart3_win_rate.png")
plt.close()
print("✅ chart3_win_rate.png saved")

# Chart 4: Team Scores (Prescriptive)
plt.figure(figsize=(14, 6))
score_df = stats_df.sort_values("score", ascending=False)
sns.barplot(data=score_df, x="team", y="score", hue="league", dodge=False)
plt.title("Team Performance Score")
plt.xlabel("Team")
plt.ylabel("Score")
plt.xticks(rotation=90)
plt.tight_layout()
plt.savefig("chart4_team_scores.png")
plt.close()
print("✅ chart4_team_scores.png saved")

# ── Step 9: Trends ───────────────────────────────────

print("\n📈 TRENDS")

trend_df = stats_df.sort_values("points", ascending=True).reset_index(drop=True)

plt.figure(figsize=(14, 6))
sns.lineplot(data=trend_df, x="team", y="points", marker="o", color="blue")
plt.title("Points Trend Across Teams (Low to High)")
plt.xlabel("Team")
plt.ylabel("Points")
plt.xticks(rotation=90)
plt.tight_layout()
plt.savefig("chart5_trend.png")
plt.close()
print("✅ chart5_trend.png saved")

# ── Step 10: Correlation ─────────────────────────────

print("\n🔗 CORRELATION")

plt.figure(figsize=(10, 8))
corr = stats_df[["wins", "goals_scored", "goals_conceded",
                  "points", "win_rate", "goals_per_game",
                  "goal_difference"]].corr()
sns.heatmap(corr, annot=True, cmap="coolwarm", fmt=".2f")
plt.title("Correlation Between Football Statistics")
plt.tight_layout()
plt.savefig("chart6_correlation.png")
plt.close()
print("✅ chart6_correlation.png saved")

# ── Step 11: Benchmarking ────────────────────────────

print("\n📏 BENCHMARKING")

points_ideal_min = benchmarks_df.loc[benchmarks_df["metric"] == "points", "ideal_min"].values[0]
points_ideal_max = benchmarks_df.loc[benchmarks_df["metric"] == "points", "ideal_max"].values[0]

plt.figure(figsize=(14, 6))
sns.barplot(data=stats_df, x="team", y="points", hue="league", dodge=False)
plt.axhline(y=points_ideal_min, color="green", linestyle="--", label=f"Ideal Min ({int(points_ideal_min)} pts)")
plt.axhline(y=points_ideal_max, color="red", linestyle="--", label=f"Ideal Max ({int(points_ideal_max)} pts)")
plt.title("Team Points vs Ideal Benchmark")
plt.xlabel("Team")
plt.ylabel("Points")
plt.xticks(rotation=90)
plt.legend()
plt.tight_layout()
plt.savefig("chart7_benchmark.png")
plt.close()
print("✅ chart7_benchmark.png saved")

# ── Step 12: Export SQL ──────────────────────────────

print("\n💾 Exporting SQL file...")
conn = sqlite3.connect("football.db")
with open("football_database.sql", "w") as f:
    for line in conn.iterdump():
        f.write(line + "\n")
conn.close()
print("✅ football_database.sql saved!")

# ── Step 13: Today's Summary ─────────────────────────

print("\n" + "="*50)
print(f"📅 DATE: {datetime.now().strftime('%A, %d %B %Y')}")
print("="*50)
print("\n⚽ TOP TEAMS SUMMARY:")
print("-"*50)
for _, row in stats_df.sort_values("points", ascending=False).iterrows():
    print(f"🏆 {row['team']} ({row['league']})")
    print(f"   📊 Points      : {row['points']}")
    print(f"   ✅ Wins        : {row['wins']}")
    print(f"   ⚽ Goals       : {row['goals_scored']}")
    print(f"   🛡️  Conceded   : {row['goals_conceded']}")
    print(f"   📈 Win Rate    : {row['win_rate']}%")
    print("-"*50)

print(f"\n🏅 BEST PERFORMING TEAM: {best_team}")
print("="*50)