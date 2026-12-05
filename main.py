"""The One-Sentence Office Joke-Off."""

JOKE = (
    "Our office replaced the water cooler with a 'collaboration hub', "
    "so now we gather around a dry tap to discuss hydration strategy."
)


def write_entry() -> None:
    import os

    assert len(JOKE) < 200 and JOKE.count(".") == 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(JOKE)


if __name__ == "__main__":
    write_entry()
