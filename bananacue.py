# import random
#
# # Declare a queue as a list
# singer_q = []
#
# # Input loop until user types 'x'
# while True:
#     singer_name = input("Enter singer name (or 'x' to stop): ")
#     if singer_name.lower() == 'x':
#         break
#     singer_q.append(singer_name)
#
# # Display queue
# print("\n🎶 Singers in queue:")
# print(singer_q)
#
# # Perform karaoke and assign random score
# while singer_q:
#     score = random.randint(85, 100)  # Random score from 60 to 100
#     next_singer = singer_q.pop(0)    # Dequeue singer
#     print(f"{next_singer} performed and scored {score}/100!")

# QUEUE AS A LIST-------------------
# import random
#
# # declare a queue as a list
# karaoke_q = []
#
# # input loop until user types 'x'
# while True:
#     singer_name = input("Enter singer name (or 'x' to stop): ")
#     if singer_name.lower() == 'x':
#         break
#
#     song_title = input("Enter song title: ")
#     karaoke_q.append((singer_name, song_title))
#
# # display queue
# print("\nSingers in queue:")
# print(karaoke_q)
#
# # perform karaoke and assign random score
# while karaoke_q:
#     singer, song = karaoke_q.pop(0)
#     score = random.randint(60, 100)
#     print(f"{singer} performed '{song}' and scored {score}/100!")



import random

karaoke_q= []

while True:
    sName=input("Enter singer name[or 'x' to finish.]: ")
    if sName.lower()=='x':
        break

    mName=input("Enter song name: ")
    karaoke_q.append((sName,mName))

print("Singerists: ")
print(karaoke_q)

while karaoke_q:
    singer,song=karaoke_q.pop()
    score=random.randint(95,100)
    print(f"{singer} sangs {song} scores {score}")
    print("Condragulations!!!")


