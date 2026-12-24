import os

TEXT = "You left my crumb tray full since March and kept jamming in frozen bagels, so I set six and made your breakfast smell like a campfire."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
