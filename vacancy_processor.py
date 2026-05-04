class VacancyProcessor:
    def __init__(self):
        pass

    def process_vacancies(self, raw_vacancies: list[dict]) -> list[dict]:
        """Основной метод: принимает сырые данные возвращает очищенные"""

        try:
            if raw_vacancies:
                processed_vacancies = []
                for vacancy in raw_vacancies:
                    clear_vacancy = {
                        "id": vacancy.get("id"),
                        "name": vacancy.get("name"),
                        "experience": vacancy.get("experience", {}).get("name"),
                        "schedule": vacancy.get("schedule", {}).get("name"),
                        "employment": vacancy.get("employment", {}).get("name"),
                        "employer": vacancy.get("employer", {}).get("name"),
                        "city": vacancy.get("area", {}).get("name"),
                        "published_at": vacancy.get("published_at"),
                        "salary": self.extract_salary(vacancy.get("salary_range")),
                        "snippet": self.extract_snippet(vacancy.get("snippet")),
                        "url": vacancy.get("alternate_url"),
                    }

                    processed_vacancies.append(clear_vacancy)
            else:
                print("Пустой список")
                return []
        except Exception as e:
            print(f"Ошибка обработки вакансий {e}")
            return []

        return processed_vacancies

    def extract_salary(self, salary_dict: dict) -> dict:
        """Извлекает и нормализует информацию о зарплате"""

        if salary_dict is None:
            return {
                "salary_from": None,
                "salary_to": None,
                "currency": None,
                "gross": None,
                "salary_avg": None,
            }

        try:
            salary_clear_dict = {
                "salary_from": salary_dict["from"],
                "salary_to": salary_dict["to"],
                "currency": salary_dict["currency"],
                "gross": salary_dict["gross"],
            }
            if salary_clear_dict["salary_from"] and salary_clear_dict["salary_to"]:
                salary_clear_dict["salary_avg"] = (
                    salary_clear_dict["salary_from"] + salary_clear_dict["salary_to"]
                ) / 2
            elif (
                salary_clear_dict["salary_from"]
                and salary_clear_dict["salary_to"] is None
            ):
                salary_clear_dict["salary_avg"] = salary_clear_dict["salary_from"]
                salary_clear_dict["salary_to"] = salary_clear_dict["salary_from"]
            elif (
                salary_clear_dict["salary_from"] is None
                and salary_clear_dict["salary_to"]
            ):
                salary_clear_dict["salary_avg"] = salary_clear_dict["salary_to"]
                salary_clear_dict["salary_from"] = salary_clear_dict["salary_to"]
            else:
                salary_clear_dict["salary_avg"] = None

            return salary_clear_dict

        except KeyError as e:
            print(f"Ошибка извлечения зарплаты: {e}")
            return {
                "salary_from": None,
                "salary_to": None,
                "currency": None,
                "gross": None,
                "salary_avg": None,
            }

    def extract_snippet(self, snippet: dict) -> dict:
        """Извлекает ключевые навыки и требования"""

        if snippet is None:
            return {"requirement": None, "responsibility": None}

        try:
            return {
                "requirement": snippet.get("requirement"),
                "responsibility": snippet.get("responsibility"),
            }

        except KeyError as e:
            print(f"Ошибка извлечения навыков: {e}")
            return {"requirement": None, "responsibility": None}
