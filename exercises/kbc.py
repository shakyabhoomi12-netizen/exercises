questions=["1.What Is The National Animal Of India?\nYour Options Are:\n1.Tiger,2.Lion,3.Elephant,4.Giraffe.\n","2.Which Planet In Our Solar System Has The Most Moons?\nYour Options Are:\n1.Earth,2.Jupiter,3.Mars,4.Saturn.\n","3.What Is The Capital Of France?\nYour Options Are:\n1.London,2.Paris,3.Berlin,4.Madrid.\n","4.Which Of The Following Is A Programming Language?\nYour Options Are:\n1.HTML,2.CSS,3.Javascript,4.Python.\n","5.What Is The Largest Mammal In The World?\nYour Options Are:\n1.Elephant,2.Giraffe,3.Blue Whale,4.Polar Bear.\n","6.Who Is The Current President Of The United States?\nYour Options Are:\n1.Joe Biden,2.Donald Trump,3.Barack Obama,4.George W. Bush.\n","7.What Is The Largest Ocean On Earth?\nYour Options Are:\n1.Atlantic Ocean,2.Indian Ocean,3.Arctic Ocean,4.Pacific Ocean.\n","8.What Is The Capital Of Japan?\nYour Options Are:\n1.Beijing,2.Tokyo,3.Seoul,4.Bangkok.\n","9.Who Is The Missile Man Of India?\nYour Options Are:\n1.APJ Abdul Kalam,2.Dr. B.R. Ambedkar,3.Dr. Rajendra Prasad,4.Dr. Sarvepalli Radhak.\n","10.What Is The Largest Planet In Our Solar System?\nYour Options Are:\n1.Jupiter,2.Saturn,3.Uranus,4.Neptune.\n"]

answers=["Tiger","Saturn","Paris","Python","Blue Whale","Donald Trump","Pacific Ocean","Tokyo","APJ Abdul Kalam","Jupiter"]

your_prize=0
name=input("Enter Your Name: ")
print(f"Hello {name}!")
print('"Welcome To Kon Banega Crorepati"\n')
print("You Have To Answer 10 Questions To Win The Prize\n")

print("Let's Start The Game.\n")
for i in range(len(questions)):
  print(questions[i])
  choice=input("Enter your choice: ")
  if(choice==answers[i]):
    your_prize=your_prize+10000
    print("Congratulations! You Won",your_prize,"rupees")
  else:
    print("Wrong Answer! Correct Answer Is: ",answers[i])
print("Congratulations! You Have Completed Kon Banega Crorepati\n You Won: ",your_prize,"rupees")