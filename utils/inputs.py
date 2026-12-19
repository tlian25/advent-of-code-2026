def read_input_lines(day: int) -> list[str]:
    with open(f"data/day_{str(day).zfill(2)}.txt") as f:
        return [l.replace("\n", "") for l in f.readlines()]
