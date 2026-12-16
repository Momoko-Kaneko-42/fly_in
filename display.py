COLOR_CODES: dict[str, str] = {
    "red": "\033[31m",
    "green": "\033[32m",
    "yellow": "\033[33m",
    "blue": "\033[34m",
    "magenta": "\033[35m",
    "cyan": "\033[36m",
    "white": "\033[37m",
}

RESET = "\033[0m"

def colorize(text: str, color: str | None) -> str:
    if color is None:
        return text

    code = COLOR_CODES.get(color)
    if code is None:
        return text

    return f"{code}{text}{RESET}"


def display_turn(
    turn_output: list[str],
    zones: dict[str, Zone]
) -> None:
    output: list[str] = []

    for item in turn_output:
        drone, zone_name = item.split("-")
        zone = zones[zone_name]
        colored_zone = colorize(zone_name, zone.color)
        output.append(f"{drone}-{colored_zone}")

    print(" ".join(output))


# if __name__ == "__main__":
#     print(colorize("Zone A", "red"))
#     print(colorize("Zone B", "green"))
#     print(colorize("Zone C", "blue"))
#     print(colorize("Zone D", None))
#     print(colorize("Zone E", "unknown"))