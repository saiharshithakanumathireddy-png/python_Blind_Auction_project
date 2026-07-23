import art
print(art.logo)
highest_bidding_price=0
winner=""
def calculate_highest_bidder(bidding_dictionary):
    for bidder in bidding_dictionary:
        price=bidding_dictionary[bidder]
        if price>highest_bidding_price:
            highest_bidding_price=price
            winner=bidder
Auction={}
continue_bidding = True
while continue_bidding:
    print("welcome to Blind Auction")
    name=input("Enter your name: ")
    bid=int(input("Enter your bid: $"))
    Auction[name]=bid
    continue_bidding=input("Do you want to continue biddng (Yes or No): ").lower()
    if continue_bidding=="no":
        continue_bidding=False
        calculate_highest_bidder(Auction)
    else:
        print("\n"*20)

print(f"The winner is {winner} with a highest bidding price of ${highest_bidding_price}")