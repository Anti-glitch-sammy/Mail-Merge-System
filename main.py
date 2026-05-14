PLACEHOLDER = "[name]"


with open("Input/Letters/starting_letter.txt") as note:
    letter = note.read()

with open("Input/Names/Invited_names.txt") as names:
    all_names = names.readlines()

for name in all_names:
    stripped_name = name.strip()
    letters = letter.replace(PLACEHOLDER, stripped_name)
    with open(f"./Output/ReadyToSend/Letter_to_{stripped_name}.txt", mode="w") as new_letter:
        new_letter.write(letters)




