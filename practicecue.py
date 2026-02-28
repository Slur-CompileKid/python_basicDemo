from collections import deque

def is_palindrome(text):
    text = text.lower().replace(" ", "")  # Normalize input
    queue = deque()
    stack = []

    # Fill both queue and stack
    for char in text:
        queue.append(char)
        stack.append(char)

    # Compare front of queue and top of stack
    while queue:
        if queue.popleft() != stack.pop():
            return False
    return True

# 🧑‍💻 User Input Section
user_input = input("Enter a word or phrase to check if it's a palindrome: ")
result = is_palindrome(user_input)

# 🧾 Output
if result:
    print(f"✅ '{user_input}' is a palindrome!")
else:
    print(f"❌ '{user_input}' is not a palindrome.")