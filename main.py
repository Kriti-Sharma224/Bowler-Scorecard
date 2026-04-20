from fastapi import FastAPI
from schemas import BowlingRequest, BowlingResponse
from services import generate_bowler_scorecard

app = FastAPI(title="Bowler Scorecard API")

@app.post("/bowler-scorecard", response_model=BowlingResponse)
def bowler_scorecard(request: BowlingRequest):
    return generate_bowler_scorecard(request.match_id, request.ball_events)