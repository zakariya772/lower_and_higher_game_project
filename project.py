import random
instagram_followers = [{"cristiano ronaldo":{"followers":68000,"profession":"Professional footballer","country":"Portugal 🇵🇹"}},{"lionel messi":{"followers":51600,"profession":"Professional footballer","country":"Argentina 🇦🇷"}},{"kylian Mbappe":{"followers":23700,"profession":"Professional footballer","country":"France 🇫🇷"}},{"Dwayne Johnson":{"followers":37800,"profession":"Actor and former professional wrestler","country":"United States 🇺🇸"}},{"Mohammad Salah":{"followers":32000,"profession":"Professional footballer","country":"Egypt 🇪🇬"}},{"virat kohli":{"followers":27000,"profession":"Professional cricketer","country":"India 🇮🇳"}},{"LeBron James":{"followers":23700,"profession":"Professional basketball player","country":"United States 🇺🇸"}},{"Bill Gates":{"followers":43000,"profession":"Businessman, software developer and philanthropist","country":"United States 🇺🇸"}},{"Elon Musk":{"followers":10000,"profession":"Entrepreneur and business executive","country":"South Africa 🇿🇦"}},{"Will Smith":{"followers":20000,"profession":"Actor, rapper and film producer","country":"United States 🇺🇸"}}]

def failed_game(scores):
    return f"Sorry, that's wrong. Final score: {scores}"

def display_person(person,sentence):
    for key,val in person.items():
        return f"{sentence}: {key}, a {val['profession']}, from {val['country']}"

def display_personA(person):
    return display_person(person,"Compare A")
    
def display_personB(person):
    return display_person(person,"Against B")

def person_followers(person):
    for val in person.values():
        return val["followers"]

def display_equal_message():
    print("tie both celebraties have equal followers.")

def followers():
    return random.sample(instagram_followers,2)

def play_game():
    scores = 0
    retained_person = None
    def increment_scores():
        nonlocal scores
        scores+=1
    while True:
        personA,personB = followers()
        if retained_person:
            personA = retained_person

        if personA == personB:
            continue

        followersA = person_followers(personA)
        followersB = person_followers(personB)

        print(display_personA(personA))
        print(display_personB(personB))

        def equal_followers():
            return followersA == followersB

        if equal_followers() and not retained_person:
            retained_person = personA 

        while True:
            question = input("Who has more followers? Type 'A' or 'B':").strip().lower()

            if question in ("a","b"):
                if equal_followers():
                    display_equal_message()
                    break

            if question == "a":
                if followersA > followersB:
                    increment_scores()
                    retained_person = personA
                else:
                    print(failed_game(scores))
                    return

            elif question == "b":
                if followersB > followersA:
                    increment_scores()
                    retained_person = personB
                else:
                    print(failed_game(scores))
                    return

            else:
                print("invalid input. enter either 'A' or 'B'")
                continue

            print(f"You're right! Current score:{scores}")
            break

def restart_game():
    while True:
        play_game()
        while True:
            question = input("will you like to play again. (y/n)").strip().lower()
            if question == "y":
                break
            elif question == "n":
                return
            else:
                print("Invalid input! your answer should be either 'y' or 'n'")

restart_game()
