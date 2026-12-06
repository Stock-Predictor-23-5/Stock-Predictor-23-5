import os
import json
from datetime import datetime, timezone

def get_session_status():
    now_utc = datetime.now(timezone.utc)
    weekday = now_utc.weekday()  # 0=Mon, 6=Sun
    hour = now_utc.hour
    # 23/5 session: Sunday 23:00 UTC through Friday 22:00 UTC
    if weekday == 5:
        return "WEEKEND_CLOSED"
    if weekday == 6 and hour < 23:
        return "PRE_SUNDAY_OPEN"
    if weekday == 4 and hour >= 22:
        return "WEEKEND_CLOSED"
    return "23_5_ACTIVE"

def fetch_market_snapshot(tickers):
    api_key = os.environ.get("MARKET_API_KEY", "")
    session = get_session_status()
    snapshot = {
        "updated_utc": datetime.now(timezone.utc).isoformat(),
        "session": session,
        "api_connected": bool(api_key),
        "quotes": {}
    }
    for t in tickers:
        snapshot["quotes"][t] = {
            "ticker": t,
            "price": None,
            "source": "live_api" if api_key else "local_placeholder"
        }
    return snapshot

if __name__ == "__main__":
    watchlist = ["NVDA", "NXPI", "FTEC"]
    data = fetch_market_snapshot(watchlist)
    with open("market_data.json", "w") as f:
        json.dump(data, f, indent=2)
    print("Saved market_data.json:", data["session"])
