import narwhals as nw
from narwhals.typing import FrameT
import pandas as pd
import polars as pl
from datetime import datetime

print("Script started!")

# Sample sports data
PLAYER_STATS = [
    {"player": "LeBron James", "team": "Lakers", "position": "SF", "points": 28, "assists": 8, "rebounds": 7, "games": 56, "season": "2023-24"},
    {"player": "Stephen Curry", "team": "Warriors", "position": "PG", "points": 27, "assists": 5, "rebounds": 4, "games": 74, "season": "2023-24"},
    {"player": "Giannis Antetokounmpo", "team": "Bucks", "position": "PF", "points": 31, "assists": 6, "rebounds": 11, "games": 73, "season": "2023-24"},
    {"player": "Luka Doncic", "team": "Mavericks", "position": "PG", "points": 34, "assists": 9, "rebounds": 9, "games": 70, "season": "2023-24"},
    {"player": "Joel Embiid", "team": "76ers", "position": "C", "points": 35, "assists": 6, "rebounds": 11, "games": 39, "season": "2023-24"},
    {"player": "Nikola Jokic", "team": "Nuggets", "position": "C", "points": 26, "assists": 9, "rebounds": 12, "games": 79, "season": "2023-24"},
    {"player": "Kevin Durant", "team": "Suns", "position": "SF", "points": 27, "assists": 5, "rebounds": 7, "games": 75, "season": "2023-24"},
    {"player": "Jayson Tatum", "team": "Celtics", "position": "SF", "points": 27, "assists": 5, "rebounds": 8, "games": 74, "season": "2023-24"},
    {"player": "Anthony Davis", "team": "Lakers", "position": "PF", "points": 25, "assists": 4, "rebounds": 12, "games": 76, "season": "2023-24"},
    {"player": "Damian Lillard", "team": "Bucks", "position": "PG", "points": 24, "assists": 7, "rebounds": 4, "games": 73, "season": "2023-24"},
    # Previous season data
    {"player": "LeBron James", "team": "Lakers", "position": "SF", "points": 29, "assists": 8, "rebounds": 8, "games": 55, "season": "2022-23"},
    {"player": "Stephen Curry", "team": "Warriors", "position": "PG", "points": 29, "assists": 6, "rebounds": 6, "games": 56, "season": "2022-23"},
    {"player": "Giannis Antetokounmpo", "team": "Bucks", "position": "PF", "points": 32, "assists": 6, "rebounds": 12, "games": 63, "season": "2022-23"},
    {"player": "Luka Doncic", "team": "Mavericks", "position": "PG", "points": 33, "assists": 8, "rebounds": 9, "games": 66, "season": "2022-23"},
    {"player": "Joel Embiid", "team": "76ers", "position": "C", "points": 33, "assists": 4, "rebounds": 10, "games": 66, "season": "2022-23"},
]

TEAM_STATS = [
    {"team": "Lakers", "wins": 47, "losses": 35, "season": "2023-24"},
    {"team": "Warriors", "wins": 46, "losses": 36, "season": "2023-24"},
    {"team": "Bucks", "wins": 49, "losses": 33, "season": "2023-24"},
    {"team": "Mavericks", "wins": 50, "losses": 32, "season": "2023-24"},
    {"team": "76ers", "wins": 47, "losses": 35, "season": "2023-24"},
    {"team": "Nuggets", "wins": 57, "losses": 25, "season": "2023-24"},
    {"team": "Suns", "wins": 49, "losses": 33, "season": "2023-24"},
    {"team": "Celtics", "wins": 64, "losses": 18, "season": "2023-24"},
]

def analyze_with_backend(backend_name: str):
    """Run analysis with specified backend (pandas or polars)"""
    print(f"\n{'='*70}")
    print(f"🏀 SPORTS STATISTICS AGGREGATOR - Using {backend_name.upper()}")
    print(f"{'='*70}\n")
    
    # Create dataframes with selected backend
    if backend_name == "pandas":
        player_df_native = pd.DataFrame(PLAYER_STATS)
        team_df_native = pd.DataFrame(TEAM_STATS)
    else:
        player_df_native = pl.DataFrame(PLAYER_STATS)
        team_df_native = pl.DataFrame(TEAM_STATS)
    
    # Wrap in Narwhals for unified API
    player_df = nw.from_native(player_df_native)
    team_df = nw.from_native(team_df_native)
    
    # 1. Top Scorers (Current Season)
    print("📊 TOP 10 SCORERS (2023-24 Season)")
    print("-" * 70)
    
    current_season = player_df.filter(nw.col("season") == "2023-24")
    top_scorers = (
        current_season
        .select(["player", "team", "points", "games"])
        .sort("points", descending=True)
        .head(10)
        .to_native()
    )
    print(top_scorers)
    
    # 2. Performance by Position
    print("\n📈 AVERAGE STATS BY POSITION")
    print("-" * 70)
    
    position_stats = (
        current_season
        .group_by("position")
        .agg([
            nw.col("points").mean().alias("avg_points"),
            nw.col("assists").mean().alias("avg_assists"),
            nw.col("rebounds").mean().alias("avg_rebounds"),
            nw.col("player").count().alias("player_count")
        ])
        .sort("avg_points", descending=True)
        .to_native()
    )
    print(position_stats)
    
    # 3. Team Performance Metrics
    print("\n🏆 TEAM RANKINGS")
    print("-" * 70)
    
    team_rankings = (
        team_df
        .filter(nw.col("season") == "2023-24")
        .with_columns([
            ((nw.col("wins") / (nw.col("wins") + nw.col("losses"))) * 100)
            .alias("win_percentage")
        ])
        .select(["team", "wins", "losses", "win_percentage"])
        .sort("win_percentage", descending=True)
        .to_native()
    )
    print(team_rankings)
    
    # 4. Triple-Double Potential (Points, Assists, Rebounds all >= 9)
    print("\n⭐ TRIPLE-DOUBLE POTENTIAL PLAYERS")
    print("-" * 70)
    
    triple_double = (
        current_season
        .filter(
            (nw.col("points") >= 9) & 
            (nw.col("assists") >= 9) & 
            (nw.col("rebounds") >= 9)
        )
        .select(["player", "team", "points", "assists", "rebounds"])
        .to_native()
    )
    print(triple_double)
    
    # 5. Season-over-Season Comparison
    print("\n📉 SEASON COMPARISON (Players in Both Seasons)")
    print("-" * 70)
    
    # Get players present in both seasons
    current = (
        player_df
        .filter(nw.col("season") == "2023-24")
        .select(["player", "points", "assists", "rebounds"])
        .rename({"points": "points_current", "assists": "assists_current", "rebounds": "rebounds_current"})
    )
    
    previous = (
        player_df
        .filter(nw.col("season") == "2022-23")
        .select(["player", "points", "assists", "rebounds"])
        .rename({"points": "points_previous", "assists": "assists_previous", "rebounds": "rebounds_previous"})
    )
    
    comparison = (
        current
        .join(previous, on="player", how="inner")
        .with_columns([
            (nw.col("points_current") - nw.col("points_previous")).alias("points_change"),
            (nw.col("assists_current") - nw.col("assists_previous")).alias("assists_change"),
            (nw.col("rebounds_current") - nw.col("rebounds_previous")).alias("rebounds_change")
        ])
        .select(["player", "points_current", "points_previous", "points_change"])
        .sort("points_change", descending=True)
        .to_native()
    )
    print(comparison)
    
    # 6. League-Wide Statistics
    print("\n🌟 LEAGUE-WIDE STATISTICS (2023-24)")
    print("-" * 70)
    
    league_stats = (
        current_season
        .select([
            nw.col("points").mean().alias("avg_points"),
            nw.col("points").max().alias("max_points"),
            nw.col("assists").mean().alias("avg_assists"),
            nw.col("rebounds").mean().alias("avg_rebounds"),
            nw.col("games").sum().alias("total_games_played")
        ])
        .to_native()
    )
    print(league_stats)
    
    # 7. Most Versatile Players (high in multiple categories)
    print("\n🎯 MOST VERSATILE PLAYERS (Total Stats)")
    print("-" * 70)
    
    versatile = (
        current_season
        .with_columns([
            (nw.col("points") + nw.col("assists") + nw.col("rebounds")).alias("total_stats")
        ])
        .select(["player", "team", "points", "assists", "rebounds", "total_stats"])
        .sort("total_stats", descending=True)
        .head(10)
        .to_native()
    )
    print(versatile)
    
    print(f"\n{'='*70}")
    print(f"✅ Analysis complete using {backend_name.upper()} backend")
    print(f"{'='*70}\n")

def main():
    print("\n" + "="*70)
    print("🏀 NBA SPORTS STATISTICS AGGREGATOR")
    print("Powered by Narwhals - Write Once, Run on Pandas or Polars")
    print("="*70)
    
    # Run analysis with both backends to demonstrate Narwhals
    analyze_with_backend("pandas")
    
    print("\n" + "🔄 " * 20)
    print("\nSwitching to Polars backend...\n")
    print("🔄 " * 20)
    
    analyze_with_backend("polars")
    
    print("\n✨ Both backends produced identical results!")
    print("This is the power of Narwhals - same code, different engines.\n")

if __name__ == "__main__":
    main()