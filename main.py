from utils import preprocess_territory


def main():
    territory = "Санкт-Петербург"
    result = preprocess_territory(territory)
    print(f"Result: {result}")


if __name__ == "__main__":
    main()
