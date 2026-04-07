# Simple prediction demo (improved)
# - Uses floats for money values and rounds payouts to 2 decimals
# - Picks correct odds for chosen team
# - Better formatting and graceful exit

def fmt(x):
    return f"{x:.2f}"

def demo():
    print("FUN PREDICTION DEMO")
    print("-------------------\n")

    balance = 1000.0
    team1 = "Mumbai Tigers"
    team2 = "Delhi Royals"
    odds1 = 1.8
    odds2 = 2.1

    print("Match:", team1, "vs", team2)
    print(f"{team1} odds = {odds1}")
    print(f"{team2} odds = {odds2}")
    print("Starting balance =", fmt(balance))

    # fake bet
    picked_team = team1
    stake = 200.0

    if stake <= 0:
        print("Invalid stake. Exiting demo.")
        return
    if stake > balance:
        print("Not enough balance. Exiting demo.")
        return

    balance -= stake

    print("\nYou placed a bet on:", picked_team)
    print("Stake:", fmt(stake))
    print("Balance after bet:", fmt(balance))

    # fake result
    winner = team1
    print("\nMatch winner is:", winner)

    # choose the proper odds based on picked team
    chosen_odds = odds1 if picked_team == team1 else odds2

    if picked_team == winner:
        payout = round(stake * chosen_odds, 2)
        balance += payout
        print("You won!")
        print("Payout:", fmt(payout))
    else:
        print("You lost!")

    print("Final balance:", fmt(balance))

if __name__ == "__main__":
    try:
        demo()
    except (KeyboardInterrupt, EOFError):
        print("\nDemo interrupted. Goodbye.")
