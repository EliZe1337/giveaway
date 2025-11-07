winners = []
    while len(winners) < winners_count and lottery_pool:
        winner = random.choice(lottery_pool)
        if winner not in winners:
            winners.append(winner)
