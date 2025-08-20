
import random
import time


#the goal of the game is to beat the dealer, first to zero loses

playerScore = 1000
dealerScore = 1000
playerCard = 0
dealerCard = 0

#use to initialize blackjack loop
gameOn = True

#this will be the player getting a card
def dealCards():
  player = 0
  player += random.randint(1, 10)
  return player

#this will be the dealer getting a card
def deal(dealer):
  dealer += random.randint(1, 10)
  return dealer

#test Identifiers, wont be needed in the end game  
  #player = 0
  #dealer = 0

#this was a test to check if I could get a score.
  #print("Player Score: ")
  #print(dealCards(player), "+", dealCards(player))
  #print("\n")
  #print("Dealer Score: ")
  #print(deal(dealer))

#create loop for when player is below a total of 21
def playerLoop():
  global playerCard
  while(playerCard > 0):
    if(playerCard > 21):
      instantPlayerLoss()
      break
    print("Enter: HIT or HOLD")
    answer = input("Enter:")
    print(answer)
    if(answer == "HIT"):
      newCard2 = dealCards()
      time.sleep(0.5)
      print("You were dealt a: ", newCard2)
      time.sleep(0.5)
      playerCard += newCard2
      time.sleep(0.5)
      print("Your total is: ", playerCard)
      time.sleep(0.5)
    if(answer == "HOLD"):
      print("You are holding at: ", playerCard)
      time.sleep(0.5)
      break

#create dealer loop
def dealerLoop():
  global dealerCard
  global playerCard
  while(dealerCard < 17):
    if(playerCard > 21):
      break
    if(dealerCard > 21):
      instantLossDetection()
      break
    newCard = 0
    newCard += dealCards()
    time.sleep(0.5)
    print("Dealer dealt a: ", newCard)
    time.sleep(0.5)
    dealerCard += newCard
    time.sleep(0.5)
    print("Dealer has: ", dealerCard)
#if the player goes bust this should end the loop and calculate the scores
def instantPlayerLoss():
  global playerCard
  global dealerCard
  global playerScore
  global dealerScore
  if (playerCard > 21):
    print("You went bust with: ", playerCard, "WOMP WOMP!")
    time.sleep(0.5)
    playerScore -= dealerCard
    print("Your Score: ", playerScore)
    time.sleep(0.5)
    print("Dealer Score: ", dealerScore)
    time.sleep(0.5)

#if the dealer busts this should detect it and calculate score
def instantLossDetection():
  global playerCard
  global dealerCard
  global playerScore
  global dealerScore
  if(dealerCard > 21):
    print("The dealer went bust with: ", dealerCard, "The house doesnt always win!")
    time.sleep(0.5)
    dealerScore -= playerScore
    print("Your Score: ", playerScore)
    time.sleep(0.5)
    print("Dealer Score: ", dealerScore)
    time.sleep(0.5)

#player card  get    
def dealPlayer():
  global playerCard

  newCard = 0
  newCard += dealCards()
  print("You were dealt a: ", newCard)
  time.sleep(0.5)
  playerCard += newCard
  print("Total Count is: ", playerCard)
  time.sleep(0.5)

#this is a notmal way to get score should neither bust limit
def scoreNormal():
  global dealerScore
  global playerScore
  global playerCard
  global dealerCard

  playerGood = playerCard
  dealerGood = dealerCard

  if(playerGood > 21 and dealerGood < 21):
    print("You lost points there")
    time.sleep(0.5)
    print("Dealers Score Is: ", dealerScore)
    time.sleep(0.5)
    print("Your Score Is: ", playerScore)
    time.sleep(1)
    return"Try again"

  if(playerGood <= 21 and dealerGood > 21):
    print("Dealer lost points there")
    time.sleep(0.5)
    print("Dealers Score Is: ", dealerScore)
    time.sleep(0.5)
    print("Player Score Is: ", playerScore)
    time.sleep(1)
    return "You did good"


  if(playerGood and dealerGood):
    if(playerGood > dealerGood):
      getScore = playerGood - dealerGood
      dealerScore -= getScore
      print("Dealer lost points there")
      time.sleep(0.5)
      print("Dealers Score Is: ", dealerScore)
      time.sleep(0.5)
      print("Player Score Is: ", playerScore)
      time.sleep(1)

    if(dealerGood > playerGood):
      getScore = dealerGood - playerGood
      playerScore -= getScore
      print("You lost points there")
      time.sleep(0.5)
      print("Dealers Score Is: ", dealerScore)
      time.sleep(0.5)
      print("Your Score Is: ", playerScore)
      time.sleep(1)

    if(dealerGood == playerGood):
      print("You Tied")
      time.sleep(1)


def end():
  global gameOn
  global playerScore
  global dealerScore
  if(playerScore == 0 or dealerScore == 0):
    print("The Game Has Ended")
    time.sleep(1)
  if(playerScore == 0 and dealerScore != 0):
    print("YOU LOSE, GOOD DAY SIR!!!!")
    time.sleep(1)
    gameOn = False
  if(playerScore != 0 and dealerScore == 0):
    print("Fabulous, you won....")
    time.sleep(1)
    gameOn = False

  answer = input("Would you like to continue? YES/NO")

  if(answer == "YES"):
    print("Continuing")
  if(answer == "NO"):
    print("Ok, Thank you for Playing.....")
    time.sleep(0.5)
    print(".................")
    gameOn = False


#create game loop
print("Welcome to Black Jack")
while(gameOn == True):
  dealPlayer()
  playerLoop()
  dealerLoop()
  scoreNormal()
  end()
  playerCard = 0
  dealerCard = 0
  print("..........")
  print("..........")

  
  


