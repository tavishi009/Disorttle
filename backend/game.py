import random

COLORS = ["red", "green", "blue", "yellow", "orange", "purple", "pink"]


def generate_level(level_num):
    tier = (level_num - 1) // 5
    bottle = min(tier + 3, len(COLORS))
    secret = random.sample(COLORS, bottle)
    player = secret.copy()
    random.shuffle(player)
    while player == secret:
        random.shuffle(player)
    return secret, player


def swap(player, i, j):
    player[i], player[j] = player[j], player[i]
    return player


def check(secret, player):
    count = 0
    for i in range(len(secret)):
        if secret[i] == player[i]:
            count += 1
    return count


def play_level(level_num):
    secret, player = generate_level(level_num)
    total = len(player)

    while True:
        print("Your bottles:", player)
        action = input("Type 'swap' to swap two, 'check' to check and 'exit' to exit: ")

        if action == "swap":
            i = int(input("First position: ")) - 1
            j = int(input("Second position: ")) - 1
            if i < 0 or i >= total or j < 0 or j >= total:
                print("Invalid position, there are only", total, "bottles.")
                continue
            swap(player, i, j)

        elif action == "check":
            count = check(player, secret)
            print(count, " out of", total, "correct.")
            if count == total:
                print("Player:", player)
                print("Secret:", secret)
                print("Level complete!")
                return True

        elif action == "exit":
            return False


def play():
    level_num = 1
    while True:
        won = play_level(level_num)
        if won:
            level_num += 1
        else:
            break
    print("Game over!")


if __name__ == "__main__":
    play()