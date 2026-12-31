COLOR_CODES: dict[str, str] = {
    "red": "\033[31m",
    "green": "\033[32m",
    "yellow": "\033[33m",
    "blue": "\033[34m",
    "magenta": "\033[35m",
    "cyan": "\033[36m",
    "white": "\033[37m",
    "purple": "\033[38;5;129m",
    "orange": "\033[38;5;208m",
    "maroon": "\033[38;5;1m",
    "darkred": "\033[38;5;88m",
    "crimson": "\033[38;5;160m",
    "violet": "\033[38;5;93m",
    "lime": "\033[38;5;118m",
}

RAINBOW_CODES = [
    "\033[31m",  # red
    "\033[33m",  # yellow
    "\033[32m",  # green
    "\033[36m",  # cyan
    "\033[34m",  # blue
    "\033[35m",  # magenta
]

RESET = "\033[0m"

def colorize(text: str, color: str | None) -> str:
    if color is None:
        return text

    if color == "rainbow":
        result = ""
        for i, char in enumerate(text):
            code = RAINBOW_CODES[i % len(RAINBOW_CODES)]   
            result += f"{code}{char}"
        return f"{result}{RESET}"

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
        # drone, zone_name = item.split("-")
        parts = item.split("-")
        drone = parts[0]
        zone_name = parts[-1]
        zone = zones[zone_name]
        colored_zone = colorize(zone_name, zone.color)
        
        if len(parts) == 3:
            zone_name1 = parts[1]
            zone1 = zones[zone_name1]
            colored_zone1 = colorize(zone_name1, zone1.color)
            output.append(f"{drone}-{colored_zone1}-{colored_zone}")
        else:
            output.append(f"{drone}-{colored_zone}")

    print(" ".join(output))


# if __name__ == "__main__":
#     print(colorize("Zone A", "red"))
#     print(colorize("Zone B", "green"))
#     print(colorize("Zone C", "blue"))
#     print(colorize("Zone D", None))
#     print(colorize("Zone E", "unknown"))