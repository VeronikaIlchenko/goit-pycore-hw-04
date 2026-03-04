def get_cats_info(path):
    cats_list = []
    try:
        # Открываем файл по пути, который передали в функцию
        with open(path, "r", encoding="utf-8") as file:
            for line in file:
                # Убираем лишние пробелы и перенос строки, затем делим по запятой
                line = line.strip()
                if line: # Проверяем, что строка не пустая
                    cat_id, name, age = line.split(',')
                    # Создаем словарь и добавляем его в наш список
                    cats_list.append({
                        "id": cat_id, 
                        "name": name, 
                        "age": age
                    })
        return cats_list
    except FileNotFoundError:
        print("Ошибка: Файл не найден.")
        return []
    except Exception as e:
        print(f"Произошла ошибка: {e}")
        return []


cats_info = get_cats_info("cats_file.txt")

print(cats_info)