i = input("what iteam you want to buy <wopean>: ")
player_gold = int(input("enter your how much gold you want to spante: "))
a = int(input("enter how many iteams u want to buy: "))
tool = "wopean"
def purchase_item(player_gold, a):
    amount = 10
    price = 5
    if a <= amount:
        x = a * price
        amount = x - amount
        if x <= player_gold:
            g = player_gold - x
            player_gold = player_gold - g
        else:
            return("you need more gold to buy tools!! ")
    else:
        return("there is only 10 tools on the inventory!! ")
while i == tool:
    result = purchase_item(player_gold, a)
    print(result)

    break       