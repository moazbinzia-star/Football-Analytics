# ⚽ European Football Analytics

Live football statistics analytics for top 5 European leagues using Python, SQL, Machine Learning and Power BI.

## 📋 Project Overview

This project collects, analyzes and visualizes real-time football statistics from the top 5 European leagues using the football-data.org API. It covers the full data analytics pipeline — from data collection to descriptive, predictive and prescriptive analytics.

## 🏆 Leagues Analyzed
| League | Country | Teams Analyzed |
|--------|---------|----------------|
| Premier League | England | Top 5 |
| La Liga | Spain | Top 5 |
| Serie A | Italy | Top 5 |
| Bundesliga | Germany | Top 5 |
| Ligue 1 | France | Top 5 |

**Total: 25 teams across 5 leagues**

## 📁 Data Sources
| Source | File | Type |
|--------|------|------|
| Team information | `teams.xlsx` | Excel |
| Performance benchmarks | `benchmarks.csv` | CSV |
| League notes | `league_notes.pdf` | PDF |
| Live standings data | `api_data.json` | REST API |

## 🛠️ Technologies Used
- **Python** — Data collection, processing and visualization
- **SQLite** — Database storage
- **Pandas** — Data manipulation
- **Seaborn / Matplotlib** — Data visualization
- **Scikit-learn** — Predictive analytics (Linear Regression)
- **Power BI** — Business intelligence dashboard
- **football-data.org API** — Live football statistics

## 📊 Analytics Performed

### Descriptive Analytics
- Average goals scored and conceded across leagues
- Most wins, highest scoring and best defense teams
- Full statistical summary of all performance metrics

### Predictive Analytics
- Linear regression model to predict points from goals scored
- Example: If a team scores 80 goals → predicted points = 71

### Prescriptive Analytics
- Team scoring system based on ideal performance benchmarks
- Recommends the best performing team across all leagues

## 📈 Visualizations
| Chart | Description |
|-------|-------------|
| `chart1_points.png` | Points by team |
| `chart2_goals_scored.png` | Goals scored by team |
| `chart3_win_rate.png` | Win rate by team |
| `chart4_team_scores.png` | Team performance scores |
| `chart5_trend.png` | Points trend across teams |
| `chart6_correlation.png` | Correlation heatmap |
| `chart7_benchmark.png` | Team points vs ideal benchmarks |
| `powerbi_screenshot.png` | Power BI dashboard |

## 🗄️ Database Structure
```
football.db
├── teams        — Team info (name, league, country, stadium, manager)
├── stats        — Live statistics from API
├── benchmarks   — Ideal performance thresholds
└── notes        — League notes from PDF
```

## 🚀 How to Run

1. Install required libraries:
```bash
pip install requests pandas openpyxl pdfplumber matplotlib seaborn scikit-learn numpy
```

2. Add your API key in `main.py`:
```python
API_KEY = "your_api_key_here"
```
Get free API key from: https://www.football-data.org/client/register

3. Run the main script:
```bash
python main.py
```

4. The script will:
   - Load all data files
   - Fetch live standings from API
   - Save to SQLite database
   - Perform all analytics
   - Generate all visualizations
   - Show today's football summary

## 📌 Key Performance Indicators (KPIs)
- Average Goals Scored
- Average Goals Conceded
- Average Points
- Average Win Rate (%)
- Highest Scoring Team
- Best Defense Team
- Most Points Team
- Most Wins Team
- Average Goals Per Game
- Best Performing Team

## 🏅 Sample Results
- 🥇 Most Points: **FC Barcelona**
- ⚽ Highest Scoring: **FC Bayern München**
- 🛡️ Best Defense: **Paris Saint-Germain FC**
- 🏆 Best Performing Team: **Arsenal FC**

## 👤 Author
**Moaz Bin Zia**
MS Artificial Intelligence & Data Engineering | BSc Software Engineering
