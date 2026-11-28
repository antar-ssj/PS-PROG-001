def can_afford(player_gold):
    item_price = 100
    if player_gold > item_price:
        return True
    else:
        return False
    
purchase_allowed = can_afford(150)
if purchase_allowed == True:
    print("accept")
else:
    print("refuse")