import random
subject = [
    "patidar ",
    "mohit ",
    "meena ",
    "bunty ",
    "lala ",
    "balli "
]
action = [
    "eats ",
    "slaps ",
    "celebrate ",
    "shakes ",
    "m@st*rb@te "
]
place = [
    "at red fort ",
    "at taj mahal ",
    "his hands ",
    "do notihig ",
    "do something "
]

while True:
    subject=random.choice(subject)
    action=random.choice(action)
    place=random.choice(place)

    headline=f"BREAKING NEWS: {subject} {action} {place}"
    print("\n"+ headline)

    user_input = input("\nDo you want another headline? (yes/no): ").strip().lower()
    if user_input == "no":
        break

print("\n thanks for using our service")


    
