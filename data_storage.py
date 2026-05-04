import json
import time
import os


class VacancyStorage:
    def __init__(self):
        try:
            self.data_dir = "data"
            os.makedirs(self.data_dir, exist_ok=True)
        except OSError as e:
            print(f"Ошибка создания директории: {e}")

    def save_vacancies(self, vacancies: list[dict], file_name: str):

        try:
            current_time = time.time()
            local_time = time.localtime(current_time)
            formatted_time = time.strftime("%Y-%m-%d-%H-%M", local_time)

            filename_only = file_name + "_" + formatted_time + ".json"

            full_file_name = os.path.join(self.data_dir, filename_only)

            with open(full_file_name, "w", encoding="UTF-8") as f:
                json.dump(vacancies, f, indent=4, ensure_ascii=False)

            print(f"файл сохранен имя файла: {full_file_name}")
            return filename_only
        except OSError as e:
            print(f"Ошибка сохранения файла: {e}")
            return None

    def load_vacancies(self, file_name: str) -> list[dict]:

        try:
            if not file_name.endswith(".json"):
                file_name += ".json"
            with open(
                os.path.join(self.data_dir, file_name), "r", encoding="UTF-8"
            ) as fcc_file:
                dt = json.load(fcc_file)

            print(f"файл загружен имя файла: {file_name}")

            return dt
        except OSError as e:
            print(f"Ошибка загрузки файла: {e}")
            return []
        except json.JSONDecodeError as e:
            print(f"Ошибка декодирования JSON: {e}")
            return []
