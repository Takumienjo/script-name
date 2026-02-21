import os


folder = r"ваш путь к папке"

prefix = "new_"

for filename in os.listdir(folder):
    old_path = os.path.join(folder, filename)
    if os.path.isfile(old_path):  # проверяем, что это файл
        new_name = prefix + filename
        new_path = os.path.join(folder, new_name)
        os.rename(old_path, new_path)
        print(f"{filename} -> {new_name}")