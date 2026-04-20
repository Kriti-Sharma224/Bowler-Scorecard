from pydantic import BaseModel
from typing import List

class BallEvent(BaseModel):
    bowler: str
    batter: str
    runs: int = 0
    is_wicket: bool = False
    is_legal: bool = True
    extra_type: str = "none"  
    # values: "none", "wide", "noball", "bye", "legbye"

class BowlingRequest(BaseModel):
    match_id: str
    ball_events: List[BallEvent]

class BowlingResponse(BaseModel):
    match_id: str
    bowler_scorecard: dict