def append_to_file(text: str, filename: str) -> None:
    with open(filename, "a", encoding="utf-8") as f:
        f.write(text + "\n")

    with open(filename, "r", encoding="utf-8") as f:
        lines = f.readlines()
        for index, line in enumerate(lines, start=1):
            if index % 2 == 0:
                print(line.strip())


append_to_file("Первая строка", "example.txt")
append_to_file("Вторая строка", "example.txt")
append_to_file("Третья строка", "example.txt")
append_to_file("Четвертая строка", "example.txt")
append_to_file("Пятая строка", "example.txt")
