import random

def swing():
    outcomes = [
        ("Single!", 1),
        ("Double!", 2),
        ("Triple!", 3),
        ("Home Run!", 4),
        ("Out!", 0)
    ]
    result = random.choices(outcomes, weights=[30, 15, 5, 5, 45])[0]
    print(result[0])
    return result[1]

def play_game():
    outs = 0
    runs = 0
    bases = [0, 0, 0]  # first, second, third

    print("Welcome to the Baseball Game!")
    print("Type 'swing' to swing the bat, or 'quit' to exit.")
    while outs < 3:
        move = input("Your move: ").strip().lower()
        if move == "quit":
            print("Game ended.")
            break
        elif move == "swing":
            result = swing()
            if result == 0:
                outs += 1
                print(f"That's an out! Outs: {outs}")
            else:
                # Advance runners
                runs_scored = bases[2]
                bases = [1 if result >= 1 else 0,
                         1 if result >= 2 else bases[0],
                         1 if result == 3 else bases[1]]
                runs += runs_scored
                if result == 4:
                    runs += sum(bases) + 1
                    bases = [0, 0, 0]
                    print(f"Grand slam! Total runs: {runs}")
                else:
                    print(f"Nice hit! Bases: {bases}, Runs: {runs}")
        else:
            print("Invalid command.")
    print(f"Game over! Total runs: {runs}")

if __name__ == "__main__":
    play_game()
