slovar = {}
with open("en-ru.txt", encoding="utf-8") as file:
    for stroka in file:
        stroka = stroka.strip()
        if stroka == "":
            continue
        eng, rus = stroka.split(" - ")
        for word in rus.split(", "):
            if word not in slovar:
                slovar[word] = []
            slovar[word].append(eng)
with open("ru-en.txt", "w", encoding="utf-8") as file:
    for word in sorted(slovar):
        file.write(word + " - " + ", ".join(slovar[word]) + "\n")