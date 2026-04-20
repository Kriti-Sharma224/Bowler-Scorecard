from collections import defaultdict

def generate_bowler_scorecard(match_id, ball_events):

    bowler_stats = defaultdict(lambda: {
        "balls": 0,
        "runs": 0,
        "wickets": 0
    })

    for ball in ball_events:

        bowler = ball.bowler
        runs = ball.runs
        extra = ball.extra_type
        is_wicket = ball.is_wicket
        is_legal = ball.is_legal

        # -------------------------
        # RUN CALCULATION
        # -------------------------

        if extra == "wide":
            bowler_stats[bowler]["runs"] += 1 + runs

        elif extra == "noball":
            bowler_stats[bowler]["runs"] += 1 + runs

        elif extra in ["bye", "legbye"]:
            bowler_stats[bowler]["runs"] += runs

        else:
            bowler_stats[bowler]["runs"] += runs

        # -------------------------
        # BALL COUNT (ONLY LEGAL)
        # -------------------------

        if is_legal and extra not in ["wide", "noball"]:
            bowler_stats[bowler]["balls"] += 1

        # -------------------------
        # WICKET RULES
        # -------------------------

        if is_wicket:
            if extra != "noball":  # simplified real-rule handling
                bowler_stats[bowler]["wickets"] += 1

    # -------------------------
    # FINAL SCORECARD
    # -------------------------

    result = {}

    for bowler, stats in bowler_stats.items():
        balls = stats["balls"]

        overs = balls // 6 + (balls % 6) / 10 if balls > 0 else 0
        economy = stats["runs"] / overs if overs > 0 else 0

        result[bowler] = {
            "balls": balls,
            "overs": round(overs, 1),
            "runs_conceded": stats["runs"],
            "wickets": stats["wickets"],
            "economy": round(economy, 2)
        }

    return {
        "match_id": match_id,
        "bowler_scorecard": result
    }