import json

def evaluate_wheel_position(ticker, shares, price=None, avg_cost=None):
    contracts = shares // 100
    shortfall = max(0, 100 - shares)
    
    if contracts >= 1:
        action = f"WHEEL_READY ({contracts} contract{'s' if contracts > 1 else ''})"
        note = "Eligible for covered calls above cost basis."
    elif shares > 0:
        action = f"BUILD_LOT ({shortfall} shares needed)"
        note = "Accumulate toward 100-share lot or sell cash-secured put if capital permits."
    else:
        action = "WATCHLIST_ONLY"
        note = "Monitor for entry or cash-secured put setup."

    return {
        "ticker": ticker,
        "shares": shares,
        "wheel_contracts": contracts,
        "action": action,
        "note": note
    }

def run_rules(portfolio):
    results = []
    for item in portfolio:
        results.append(
            evaluate_wheel_position(
                item["ticker"],
                item.get("shares", 0),
                item.get("price"),
                item.get("avg_cost")
            )
        )
    return results

if __name__ == "__main__":
    sample_portfolio = [
        {"ticker": "NVDA", "shares": 50},
        {"ticker": "NXPI", "shares": 100},
        {"ticker": "FTEC", "shares": 400}
    ]
    signals = run_rules(sample_portfolio)
    with open("signals.json", "w") as f:
        json.dump(signals, f, indent=2)
    print("Generated signals.json for", len(signals), "tickers.")
