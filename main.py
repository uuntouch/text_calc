while True:
    print("\nВыберите действие:")
    print("1 - Посчитать длину текста")
    print("2 - Проверить, есть ли слово в тексте")
    print("3 - Подсчитать количество гласных")
    print("0 - Выход")

    value = input()

    if value == "1":
        print("Введите текст: ")
        text = input()
        print(f"Длина текста: {len(text)}")
    elif value == "2":
        print("Введите текст: ")
        text = input()
        print("Введите слово для поиска: ")
        search = input()
        if search in text:
            print("Слово найдено!")
        else:
            print("Слово не найдено!")
    elif value == "3":
        print("Введите текст: ")
        text = input()
        cnt = 0
        for i in range(len(text)):
            if text[i] == "а" or text[i] == "е" or text[i] == "ё" or text[i] == "и" or text[i] == "о" or text[i] == "у" or text[i] == "ы" or text[i] == "э" or text[i] == "ю" or text[i] == "я":
                cnt += 1
        print(cnt)
    elif value == "0":
        print("Выход из программы...")
        break
    else:
        print("Неизвестное значение, повторите заново")
    print("Хотите продолжить? y/n")
    answer = input()
    if answer == "y":
        continue
    else:
        break