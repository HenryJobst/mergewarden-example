def total(prices):
    return sum(prices)


def discounted_total(prices):
    amount = total(prices)
    if amount >= 100:
        return amount * 0.9
    return amount
