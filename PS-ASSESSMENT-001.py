def purchase_item(player_gold, a):

    # tool = print("wopaen")
    amount = 10
    price = 5
    if a <= amount:
        x = a * price
        return x
    else:
        print("there is only 10 tools on the inventory!! ")
    amount = x - amount
    if x <= player_gold:
        g = player_gold - x
        return g
    else:
        print("we need more gold to buy tools!! ")
    f = player_gold - g
purchase_item(150, 10)