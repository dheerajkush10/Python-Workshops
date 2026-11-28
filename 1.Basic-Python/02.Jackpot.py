#____mini game 1..____
'''import random
jackpot=random.randint(1,100)
#print(jackpot) >>ye to cheeting hui...
guess=int(input("enter the guess"))
counter=1
while(guess!=jackpot):
   if guess>jackpot:
       print("guess so higher")
   else:
       print("guess so lower")

   guess=int(input("enter the guess"))
   counter+=1
if guess==jackpot:
    print("correct guess",guess)
    print("attemp->",counter)'''


'''#---mini python game 2...---
import random
number=random.randint(1,50)
print("Guess the number (1-50) ")
print("You have three chnace:")
for i in range(3):
   guess=int(input("Enter your guess (1-50)"))
   if guess==number:
      print("You Win !")
      break
   elif guess>number:
      print("Too high")
   else:
      print("Too low") 
else:
   print("You lost")
   print("Number was->",number)'''

