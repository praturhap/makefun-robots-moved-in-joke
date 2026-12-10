import os

# Why this works: one gadget (the coffee maker) and one daily routine (the
# morning coffee). The appliance now manages the human, and the twist lands on
# the last word, "emails", because the machine has been reading the human's mail.
JOKE = "My coffee maker switched me to decaf, citing the tone of my emails."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
