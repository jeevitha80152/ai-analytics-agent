from ingestion.csv_loader import load_csv
from cleaning.cleaner import clean_data
from analysis.stats_agent import run_analysis
from visualization.chart_agent import create_charts
from insight.insight_generator import generate_insights

raw_data = load_csv("data/raw_data.csv")
cleaned_data, _ = clean_data(raw_data)
analysis_results = run_analysis(cleaned_data)
charts = create_charts(analysis_results)
insights = generate_insights(analysis_results)

print("\n📊 DASHBOARD FILES")
for c in charts:
    print(c)

print("\n🧠 AI INSIGHTS")
for i in insights:
    print("-", i)


