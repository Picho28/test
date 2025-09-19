def meow(times):
    for _ in range(times):
        print("meow🐈")

if __name__ == "__main__":
    try:
        count = int(input("How many times would you like to pet the cat?🐈✋"))
        meow(count)
    except ValueError:
        print("Please enter a valid number.")