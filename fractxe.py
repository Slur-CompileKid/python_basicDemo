import random

karaoke=[]

while True:
    name=input("Enter singerist name[or'x' to finish]: ")
    if name.lower()=="x":
        break

    song=input("Enter song title: ")
    karaoke.append((name,song))

print("The Contestants!!!")
print(karaoke)

while karaoke:
    names, songs=karaoke.pop()
    score=random.randint(90,100)
    print(f"{names} sings {songs} and scores {score} !!!")