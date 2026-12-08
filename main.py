"""One sentence that makes a stranger smile."""

SENTENCE = (
    "A stranger just smiled at you in a parallel universe, "
    "and this one is only running a few seconds behind."
)


def smile() -> str:
    return SENTENCE


def main() -> None:
    print(smile())


if __name__ == "__main__":
    main()
