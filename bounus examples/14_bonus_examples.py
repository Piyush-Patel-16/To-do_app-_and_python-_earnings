questions = [
    ["Who is a F1 driver?", "David Beckham,Cristiano Ronaldo,Lewis Hamilton,Sachin Tendulkar", 3],
    ["What is CR7 full name?", "Cristiano Kylian Ronaldo,Cristiano Ronaldo de Lima,Cristiano Ronaldo dos Santos Aveiro,Cristiano Andres Ronaldo,Cristiano Ronaldo", 3],
    ["Who is the fastest man alive?", "Stephen Curry,Usain Bolt,Michael Phelps,LeBron James", 2],
    ["Who is the GOAT of football?", "Lionel Messi,Cristiano Ronaldo,Neymar Jr,Kylian Mbappe", 2],
    ["Who is the GOAT of basketball?", "Stephen Curry,Kobe Bryant,LeBron James,Michael Jordan", 4],
    ["Who is the GOAT of tennis?", "Roger Federer,Novak Djokovic,Rafael Nadal,Serena Williams", 3],
    ["Who is the GOAT of cricket?", "Virat Kohli,Jacques Kallis,Sachin Tendulkar,Ricky Ponting", 3],
    ["What is the capital of France?", "London,Paris,Berlin,Madrid", 2],
    ["What is the largest planet in our solar system?", "Saturn,Mars,Jupiter,Earth", 3],
    ["What is the chemical symbol for gold?", "Fe,Ag,Au,Hg", 3],
    ["What is the tallest mountain in the world?", "Kangchenjunga,K2,Lhotse,Mount Everest", 4],
    ["What is the currency of Japan?", "Euro,Dollar,Yen,Pound", 3],
    ["What is the largest ocean on Earth?", "Indian Ocean,Atlantic Ocean,Pacific Ocean,Arctic Ocean", 3],
    ["What is the smallest country in the world?", "Monaco,San Marino,Nauru,Vatican City", 4],
    ["What is the longest river in the world?", "Amazon River,Nile River,Yangtze River,Mississippi River", 2],
    ["What is the most spoken language in the world?", "Spanish,English,Hindi,Mandarin Chinese", 4],
    ["What is the largest desert in the world?", "Gobi Desert,Sahara Desert,Arabian Desert,Kalahari Desert", 2],
    ["What is the fastest land animal?", "Lion,Tiger,Cheetah,Leopard", 3],
    ["What is the largest mammal in the world?", "Giraffe,Elephant,Humpback Whale,Blue Whale", 4],
]

print("Welcome to the quiz! Please answer the following questions:")

a = int(input("ENter the asnwer (1:a, 2:b, 3:b, 4:d): "))

score = 0
for question in questions:
    print(question[0])
    print(f"a.{question[1]}")
    print(f"b.{question[2]}")
    print(f"c.{question[3]}")
    print(f"d.{question[4]}")
    
    if questions[5] == a:
        score = score+1
        print("Correct Answer")
        
    else:
        print(f"Incorrect, the correct answer was {question[5]}")
        print("Better luck next time")
        break
    
print(f"{score}/{len(questions)}")

