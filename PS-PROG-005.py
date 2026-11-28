def can_afford(player_gold, item_price):
    if player_gold >= item_price:
        return True
    else:
        return False
    
purchase_allowed = can_afford(100, 100)
if purchase_allowed:
    print("accept")
else:
    print("refuse")