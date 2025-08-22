import random
import pyfiglet as pf
import time 

def new_deck():

    #All the terms in the deck
    suits = ['♥', '♦', '♣','♠']
    ranks = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A']

    # Create a deck of cards
    deck = []
    for suit in suits:
        for rank in ranks:
            x = f'{rank}{suit}'
            deck.append(x)
    #returns a deck of 52 cards
    return deck

def display_cards(cards):
    ascii_card = []

    #assign each card in hand with an ascii art
    for card in cards:
        num = card[:-1]  
        sym = card[-1]  
        card_ascii = f'''
            ┌─────────┐
            │ {num:<2}      │
            │         │
            │    {sym}    │
            │         │
            │      {num:>2} │
            └─────────┘
        '''
        card_ascii = card_ascii.split("\n")
        ascii_card.append(card_ascii)

    show = ""
    #add each row from all ascii cards horizontally one by one to print side by side
    for lines in range(8):  
        for ascii in ascii_card:
            show += ascii[lines]
        #move to next line
        show += "\n"

    return show

def dealer_display(card):

    #create ascii of the first card being shown
    ascii_card = []
    num = card[:-1]  
    sym = card[-1]  
    card_ascii = f'''
        ┌─────────┐
        │ {num:<2}      │
        │         │
        │    {sym}    │
        │         │
        │      {num:>2} │
        └─────────┘
    '''
    card_ascii = card_ascii.split("\n")
    ascii_card.append(card_ascii)

    #create ascii of the unknown card
    unknown = f'''
        ┌─────────┐
        │?        │
        │         │
        │ UNKNOWN │
        │         │
        │        ?│
        └─────────┘
    '''
    unknown = unknown.split("\n")
    ascii_card.append(unknown)

    show = ""
    for lines in range(8):  
        for ascii in ascii_card:
            show += ascii[lines]
        show += "\n"

    return show    
    
def deck_shuffle(deck):
    random.shuffle(deck)
    return deck

def deal_cards(d, c=2):
    deal = d[:c]
    rem = d[c:]
    return deal, rem

def menu():
    #create a title card using pyfiglet
    title = "Black Jack"
    ascii = pf.figlet_format(title)
    print(ascii)
    print(pf.figlet_format("\t -  Play  Help   Quit",  font="small"))
    print()
    print("Choose Option:")
    x = input().lower()
    while True:
        if x == "play" or x == "p" or x == "help" or x == "h" or x =="quit" or x =="q":
            break
        else:
            x = input("Choose Play, Help, or Quit: ").lower()
    return x

def bet(money):
    print("Enter Bet Amount without the dollar sign: ")
    bet = input()
    while True:
        try:
            print("Processing bet..")
            time.sleep(1)
            bet = float(bet)
            #only accept bets that are a number, and less than the amount given
            if bet > money:
                print(f"bet is too large.. you only have ${money:.2f}")
                bet = input("Enter bet: ")
                continue

            break
        except:
            bet = input("Invalid! Enter Bet Amount in the format (###.##): ")
    print()
    return bet

def evalhand(cards,deck,dealer,bet,m, dd):
    total = 0
    aces = 0
    #print the ascii of dealer cards and your cards intitially
    print(f'Showing Hands...')
    time.sleep(1)
    print(f'Dealer cards: ')
    print(dealer_display((dealer[0])))

    #print player cards
    time.sleep(1)
    print(f'Your cards: ')
    print(display_cards(cards))


    #grab the rank of the cards and add to the total value of all the cards in the hand
    for card in cards:
        value = card[:-1]

        if value in ['J','K','Q']:
            total += 10
        #aces have 2 values, 11 or 1
        elif value == 'A':
            total += 11
            aces += 1
        else:
            total += int(value)


    #if total is greater than 21, convert any aces to ones
    while total > 21 and aces > 0:
        total -= 10
        aces -= 1


    if total > 21: #bust
        return total, cards, deck, bet, m, dd
    elif total == 21: #blackjack
        return total, cards, deck, bet, m, dd
    else:
        while total < 21:
            print(f'Your total: {total}')


            choice = input(f"Hit double down or stand?: ").lower()
            if choice == "stand": #end turn
                return total, cards, deck, bet, m, dd
            
            elif choice == "hit":
                #draw a card and add the value with the same process as above
                print("Drawing card...")
                time.sleep(2)
                draw = deck.pop(0)
                print(f'You got {draw}')
                cards.append(draw)

                #evaluate total again
                total = 0
                aces = 0
                for card in cards:
                    value = card[:-1]

                    if value in ['J','K','Q']:
                        total += 10
                    elif value == 'A':
                        total += 11
                        aces += 1
                    else:
                        total += int(value)
                while total > 21 and aces > 0:
                    total -= 10
                    aces -= 1

                #show dealer cards again
                print("showing hands...")
                time.sleep(2)
                print(f'Dealer cards: ')
                print(dealer_display((dealer[0])))
                print(f"Your hand: ")
                print(display_cards(cards))
                print(f"Total = {total}")

                #only allow to hit/stand again if not blackjack or bust
                if total > 21:
                    return total, cards, deck, bet, m, dd
                elif total == 21:
                    return total, cards, deck, bet, m, dd
                else:
                    continue


            elif choice == "double down": 
                #do not allow double down if not enough money
                if (m - bet) < 0:
                    print("Not enough money to double down")

                else:

                    #draw a card and add the value with the same process as above
                    #only run this code once

                    print("Drawing card...")
                    time.sleep(2)
                    draw = deck.pop(0)
                    print(f'You got {draw}')
                    cards.append(draw)
                    total = 0
                    aces = 0
                    for card in cards:
                        value = card[:-1]

                        if value in ['J','K','Q']:
                            total += 10
                        elif value == 'A':
                            total += 11
                            aces += 1
                        else:
                            total += int(value)
                    while total > 21 and aces > 0:
                        total -= 10
                        aces -= 1

                    #show dealer cards again
                    print("showing hands...")
                    time.sleep(2)
                    print(f'Dealer cards: ')
                    print(dealer_display((dealer[0])))
                    print(f"Your hand: ")
                    print(display_cards(cards))
                    print(f"Total = {total}")

                    m = m - bet

                    #only add to double down win amount if total is not bust 
                    if total <= 21:
                        dd += bet

                    #only allow to hit/stand again if not blackjack or bust
                    if total > 21:
                        return total, cards, deck, bet, m, dd
                    elif total == 21:
                        return total, cards, deck, bet, m, dd
                    else:
                        return total, cards, deck, bet, m, dd

            else:
                print("Invalid Input")

def evaldealer(cards,deck,player,p_tot,p_tot2):    
    #same process as evalhand

    #evaluate initial total
    total = 0
    aces = 0
    for card in cards:
        value = card[:-1]

        if value in ['J','K','Q']:
            total += 10
        elif value == 'A':
            total += 11
            aces += 1
        else:
            total += int(value)
    while total > 21 and aces > 0:
        total -= 10
        aces -= 1


    if total > 21: #bust
        print("Dealer Cards: ")
        print(display_cards(cards))
        return total, cards, deck
    
    elif total == 21: #blackjack
        print("Dealer Cards: ")
        print(display_cards(cards))
        return total, cards, deck
    
    else:
        #regular blackjack rules, where dealer can only hit if less than 17
        while total < 21:
            if total < 17:

                print("Dealer is drawing card... ")
                time.sleep(3)
                draw = deck.pop(0)

                print(f'Dealer got {draw}')
                cards.append(draw)
                time.sleep(1)

                print("Dealer Cards: ")
                print(display_cards(cards))
                print("Your Cards: ")
                print(display_cards(player))
                
                #evaluate the total value for each card
                total = 0
                aces = 0
                for card in cards:
                    value = card[:-1]

                    if value in ['J','K','Q']:
                        total += 10
                    elif value == 'A':
                        total += 11
                        aces += 1
                    else:
                        total += int(value)
                while total > 21 and aces > 0:
                    total -= 10
                    aces -= 1
                print(f"Dealer hand: {cards} -> Total: {total}")

                if total > 21:
                    return total, cards, deck
                elif total == 21:
                    return total, cards, deck
                else:
                    continue


            elif total >= 17: #dealer cannot draw card if value over 17
                print(display_cards(cards))
                print("Your Cards: ")
                print(display_cards(player))
                print(f"Dealer hand: {cards} -> Total: {total}")
                return total, cards, deck

def play():
    print()
    print("Welcome to BlackJack!")
    deck = new_deck()           
    s_deck = deck_shuffle(deck)


    print("Enter Amount of Money in currency format without the dollar sign: ")
    money = input()
    while True:
        try: 
            print("Processing money...")
            time.sleep(1)
            money = float(money)
            break
        except: #if money returned is not in currency format
            money = input("Invalid! Enter Amount of Money in the format (1234.56): ")
    
    i = 0
    while money > 0: # forcefully end game once player has got to 0 

        print(f'Money remaining ${money:.2f}')
        print()

        if i == 1: #can only quit after one full round
            choice = input("Would you like to quit? If so, type quit: ")   
            if choice == 'quit':
                return money
        
        #Initialize bet
        bet_amt = bet(money)
        money -= bet_amt
        print(f"You have ${money:.2f} remaining.")

        #get cards, and remaining deck pile
        p_card, s_deck = deal_cards(s_deck)
        d_card, s_deck = deal_cards(s_deck)

        #initial variables
        total = 0
        total2 = 0
        
        double1 = 0
        double2 = 0
        
        #If given 2 cards of the same rank, give option to split
        if (p_card[0][:-1] == p_card[1][:-1]):
            print("Your cards: ")
            print(display_cards(p_card))
            while True:
                choice = input("Do you want to split (yes or no)?: ").lower()
                if choice == 'y' or choice =='yes' or choice =='no' or choice =='n':
                    break
                else: 
                    print("Invalid input!")

            if choice == 'y' or choice == "yes": 
                #only allow split if you can match the bet on your second split
                if (money - bet_amt) < 0:
                    print("You cannot split, not enough money")
                    print("Continuing with current deck..")
                    time.sleep(1)
                    total, p_card, s_deck, bet_amt,money,double1 = evalhand(p_card,s_deck,d_card,bet_amt,money,double1)
                
                else:
                    print("Your bet has now doubled..")
                    money = money - bet_amt
                    print(f'${money:.2f} remaining...')
                    time.sleep(1)

                    #seperate cards into individual hands and draw a card for both hands
                    hand1 = [p_card[0]]
                    hand2 = [p_card[1]]
                    draw1 = s_deck.pop(0)
                    draw2 = s_deck.pop(0)
                    hand1.append(draw1)
                    hand2.append(draw2)

                    #evaluate and play each split
                    print(pf.figlet_format("Split 1: ",  font="mini"))
                    total, p_card, s_deck, bet_amt,money,double1 = evalhand(hand1,s_deck,d_card,bet_amt,money,double1)
                    print(pf.figlet_format("Split 2: ",  font="mini"))
                    total2, p_card, s_deck, bet_amt,money,double2 = evalhand(hand2,s_deck,d_card,bet_amt,money,double2)


            elif choice =='n' or choice =='no':
                total, p_card, s_deck, bet_amt,money,double1 = evalhand(p_card,s_deck,d_card,bet_amt,money,double1)
        else:
            total, p_card, s_deck, bet_amt,money,double1 = evalhand(p_card,s_deck,d_card,bet_amt,money,double1)

        
        if total > 21 and total2 == 0: #When deck is not split and over 21
            print("Bust")
            i = 1
            continue
        elif total2 > 21 and total < 21: #When 2nd split is over 21
            print("2nd Split Bust")
            i = 1
        elif total > 21 and 0 < total2 < 21:
            print("1st Split Bust")
            i = 1
        elif total > 21 and total2 > 21:
            print("All Split Bust")
            i = 1
            continue
        elif total == 21 and total2 == 0:
            print("Blackjack!")
            i = 1

        elif total == 21 and total2 == 21:
            print("Both Hands Blackjack!")
            i = 1

        elif total2 == 21 and total != 21:
            print("Only Split 2 Blackjack!")
            i = 1

        elif total == 21 and total2 != 21:
            print("Only Split 1 Blackjack!")
            i = 1

        #note: the i = 1 represent that atleast one round has been played
        print()
        
        #let dealer evaluate
        dtotal, d_card, s_deck = evaldealer(d_card,s_deck,p_card,total,total2)

        
        #print the winning results
        if dtotal > 21 and total > 21 and total2 == 0:
            print("Dealer Busted, You Win!")
            money += (bet_amt * 2)
            money += (double1 * 2)
            i = 1
        
        elif dtotal > 21 and total > 21 and total2 <= 21:
            print("Dealer Busted, you win with hand 2!")
            money += (bet_amt * 2)
            money += (double2 * 2)
            i = 1

        elif dtotal > 21 and total2 > 21 and total <= 21:
            print("Dealer Busted, you win with hand 1!")
            money += (bet_amt * 2)
            money += (double1 * 2)
            i = 1
        
        elif dtotal > 21 and total2 <= 21 and total <= 21:
            print("Dealer Busted, you win with both hands!")
            money += (bet_amt * 4)
            money += (double1 * 2)
            money += (double2 * 2)
            i = 1
        
        
        elif dtotal == 21:
            print("Dealer BlackJack, Dealer Wins!")
            i = 1
        
        elif dtotal == total and total2 == 0:
            print("Dealer got the same hand, nobody wins")
            money += bet_amt
            money += (double1)

            i = 1
        elif dtotal == total and total2 == dtotal:
            print("Dealer got the same amount on both hands, nobody wins")
            money += (bet_amt * 2)
            money += (double1)
            money += (double2)
            i = 1
        elif dtotal == total and dtotal > total2:
            print("Dealer got the same on hand 1, but dealer also won on hand 2")
            money += (bet_amt)
            money += (double1)
            i = 1
        elif dtotal > total and dtotal == total2:
            print("Dealer got the same on hand 2, but dealer also won on hand 1")
            money += (bet_amt)
            money += (double2)
            i = 1
        elif (21 >= total > dtotal) and total2 == dtotal:
            print("You won with hand 1, but hand 2 is the same as dealer")
            money += (bet_amt * 2)
            money += (double1 * 2)

            i = 1
        elif (21 >= total2 > dtotal) and total == dtotal:
            print("You won with hand 2, but hand 1 is the same as dealer")
            money += (bet_amt * 2)
            money += (double2 * 2)
            i = 1
        


        elif (21 >= total > dtotal) and total2 == 0:
            print("You win!")
            money += (bet_amt * 2)
            money += (double1 * 2)
            i = 1

        elif (21 >= total > dtotal) and (21 >= total2 > dtotal):
            print("You win with both hands!")
            i = 1
            money += (bet_amt * 4)
            money += (double1 * 2)
            money += (double2 * 2)
        
        elif (21 >= total > dtotal) or (21 >= total2 > dtotal):
            if (21 >= total >= dtotal):
                print("You win with Hand 1!")
                money += (double1 * 2)
            elif (21 >= total2 >= dtotal):
                print("You win with Hand 2!")
                money += (double2 * 2)
            i = 1
            money += (bet_amt * 2)
            

        elif (dtotal > total) and total2 == 0:
            print("Dealer wins!")
            i = 1

        elif (21> dtotal > total) and ((21 > dtotal > total2) and total2 != 0):
            print("Dealer wins all!")
            i = 1

def instructions():
    print("Instructions: ")
    print("Blackjack is a game of strategy and luck")
    print("Your goal is to get a hand with a value closest or equal to 21")
    print("You start by placing a bet into the pot, which the dealer will match")
    time.sleep(2)
    print()
    print("When it is your turn, may keep drawing a card until you choose to stop or if you go over 21")
    print("You can also at any point double down on your bet and draw one only one more card")
    print("If you get exactly 21, you get a blackjack")
    print("If you get over 21, you automatically loose")
    time.sleep(4)
    print()
    print("After your turn ends, when you stand or get a blackjack, the dealer goes")
    print("The dealer will keep going until he has a hand value of over 17. If he has a hand value less than 17, he is required to draw")
    time.sleep(4)
    print()
    print("If the dealer ends up with a higher hand value than you, without going over 21 then they win")
    print("If you obtained a blackjack, but so did the dealer, the dealer still wins")
    time.sleep(4)
    print()
    print("If you end up with the 2 same face cards, you may split into 2 hands (suit does not matter)")
    time.sleep(1)
    
    

    x = input("Would you like to play (yes or no)? ").lower()
    while True:
        if x == 'y' or x == 'yes':
            return True
        elif x == 'n' or x =='no':
            return False
        else:
            x = input("Invalid Input.. would you like to play? (yes or no)? ").lower()


def main():
    choice = menu()
    if choice == "play" or choice == "Play" or choice == 'p':
        money = play()

        try:
            if money != 0:
                total = f'Grand Total: \n $ {money:.2f}'
                ascii = pf.figlet_format(total)
                print(ascii)
        except:
            total = f'Grand Total: \n $ 0.00'
            ascii = pf.figlet_format(total)
            print(ascii)

    elif choice == "help" or choice == "h":
        cont = instructions()
        if cont:
            money = play()

            try:
                if money != 0:
                    total = f'Grand Total: \n $ {money:.2f}'
                    ascii = pf.figlet_format(total)
                    print(ascii)
            except:
                total = f'Grand Total: \n $ 0.00'
                ascii = pf.figlet_format(total)
                print(ascii)

        elif cont:
            return
    
    elif choice == "quit" or choice == "q":
        return
main()