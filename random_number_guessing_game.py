import random

LOW = 1
HIGH = 50000000

def main():
    print("=" * 60)
    print("🎯 RANDOM NUMBER GUESSING GAME")
    print(f"Guess the secret number between {LOW:,} and {HIGH:,}")
    print("Hints: higher/lower, warm/cold, and range guidance.")
    print("=" * 60)

    secret = random.randint(LOW, HIGH)
    attempts = 0

    while True:
        try:
            guess = int(input("\nEnter your guess: "))
            attempts += 1
        except ValueError:
            print("❌ Please enter a valid integer.")
            continue

        if guess == secret:
            print("\n🏆 CONGRATULATIONS!")
            print(f"You guessed the number {secret:,} in {attempts} attempts.")
            break

        difference = abs(secret - guess)

        if guess < secret:
            print("⬆️ Hint: The secret number is HIGHER.")
        else:
            print("⬇️ Hint: The secret number is LOWER.")

        if difference <= 10:
            print("🔥 Extremely hot!")
        elif difference <= 100:
            print("🔥 Very hot!")
        elif difference <= 1000:
            print("🌡️ Hot!")
        elif difference <= 10000:
            print("🙂 Warm.")
        elif difference <= 100000:
            print("😐 Cool.")
        else:
            print("❄️ Cold.")

        low_hint = max(LOW, secret - max(1000, difference // 2))
        high_hint = min(HIGH, secret + max(1000, difference // 2))
        print(f"🔍 Range Hint: The number is somewhere between {low_hint:,} and {high_hint:,}")

if __name__ == "__main__":
    main()
