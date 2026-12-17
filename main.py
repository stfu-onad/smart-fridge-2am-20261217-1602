"""Write the smart fridge 2 AM group-chat line entry."""

import os

TEXT = (
    "2 AM, fourth opening: logged as 'just checking,' but the rice isn't "
    "becoming cake, the pickles saw nothing, and I'm a $900 night-light "
    "with shelves."
)


def main():
    assert 1 <= len(TEXT) <= 180
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
