
"""
Program: Blackjack 21
Description: A single player Blackjack game against a computer dealer.
Author: Daniel Melloul
Date Created: December 4, 2026
"""

import random


def create_deck():
   #Creates a deck of cards using the following values and suits
    suits = ["Hearts", "Diamonds", "Clubs", "Spades"]
    values = ["2", "3", "4", "5", "6", "7", "8", "9", "10",
              "Jack", "Queen", "King", "Ace"]

    deck = []

    for suit in suits:
        for value in values:
            deck.append((value, suit))

    random.shuffle(deck)
    return deck


def calculate_hand(hand):
    #calculates hand value and accounts for aces 
    total = 0
    aces = 0

    for card in hand:
        value = card[0]

        if value in ["Jack", "Queen", "King"]:
            total += 10
        elif value == "Ace":
            total += 11
            aces += 1
        else:
            total += int(value)

    while total > 21 and aces > 0:
        total -= 10
        aces -= 1

    return total


def display_hand(hand):
    #shows the cards in players hand
    for card in hand:
        print(f"{card[0]} of {card[1]}")


def play_game():
    #plays a game of blackjack against dealer
    deck = create_deck()

    player_hand = [deck.pop(), deck.pop()]
    dealer_hand = [deck.pop(), deck.pop()]

    print("\nYour cards:")
    display_hand(player_hand)
    print("Your total:", calculate_hand(player_hand))

    print("\nDealer's visible card:")
    display_hand(dealer_hand[:1])

    choice = ""

    while choice != "S" and calculate_hand(player_hand) < 21:
        choice = input("\nWould you like to Hit or Stand? (H/S): ").upper()

        if choice == "H":
            player_hand.append(deck.pop())
            print("\nYou drew:")
            display_hand(player_hand)
            print("Your total:", calculate_hand(player_hand))

        elif choice == "S":
            print("\nYou chose to stand.")

        else:
            print("Invalid choice. Please enter H or S.")

    player_total = calculate_hand(player_hand)

    if player_total > 21:
        print("\nYou busted! Dealer wins.")
        return False

    print("\nDealer's cards:")
    display_hand(dealer_hand)

    while calculate_hand(dealer_hand) < 17:
        dealer_hand.append(deck.pop())

    dealer_total = calculate_hand(dealer_hand)

    print("\nDealer's final hand:")
    display_hand(dealer_hand)
    print("Dealer's total:", dealer_total)

    print("\nYour total:", player_total)

    if dealer_total > 21:
        print("\nDealer busted! You win!")
        return True
    elif player_total > dealer_total:
        print("\nYou win!")
        return True
    elif player_total < dealer_total:
        print("\nDealer wins!")
        return False
    else:
        print("\nIt's a tie!")
        return None


def main():
    #starts game and keeps track of wins ties and losses
    wins = 0
    losses = 0
    ties = 0

    print("================================")
    print("       WELCOME TO BLACKJACK")
    print("================================")
    print("Get as close to 21 as possible!")
    print("Going over 21 means you lose.")
    print("Enter H to Hit or S to Stand.")

    play_again = "Y"

    while play_again == "Y":
        result = play_game()

        if result is True:
            wins += 1
        elif result is False:
            losses += 1
        else:
            ties += 1

        print("\n========== SCOREBOARD ==========")
        print("Wins:", wins)
        print("Losses:", losses)
        print("Ties:", ties)

        while True:
            play_again = input("\nWould you like to play again? (Y/N): ").upper()

            if play_again == "Y" or play_again == "N":
                break

            print("Invalid choice. Please enter Y or N.")

    print("\nThanks for playing Blackjack!")
    print("Final record:", wins, "wins,", losses, "losses,", ties, "ties.")


if __name__ == "__main__":
    main()
