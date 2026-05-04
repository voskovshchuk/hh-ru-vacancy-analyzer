import requests
import time
import random


class VacancyCollector:
    BASE_URL = "https://api.hh.ru/vacancies"

    def __init__(self):

        self.headers = {
            "User-Agent": "Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/134.0.0.0 Mobile Safari/537.36",
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8",
            "Accept-Language": "ru-RU,ru;q=0.9,en-US;q=0.8,en;q=0.7",
            "Accept-Encoding": "gzip, deflate, br",
            "Referer": "https://hh.ru/",
            "DNT": "1",
            "Connection": "keep-alive",
        }
        self.session = requests.Session()
        self.session.headers.update(self.headers)

    def fetch_vacancies(self, query_params: dict, max_pages=1000) -> list[dict]:
        all_vacancies = []
        page = 0
        total_pages = None

        while True:
            current_params = query_params.copy()
            current_params["page"] = page
            current_params["per_page"] = 100

            try:
                response = self.session.get(
                    self.BASE_URL, params=current_params, timeout=15
                )
                response.raise_for_status()

                data = response.json()
                vacancies = data.get("items", [])

                all_vacancies.extend(vacancies)

                if total_pages is None:
                    total_pages = data.get("pages", 0)

                if (page >= total_pages - 1) or (not vacancies) or page >= max_pages:
                    break

                page += 1

                time.sleep(1.8 + random.uniform(0.3, 1.2))

            except requests.exceptions.HTTPError as e:
                if e.response.status_code == 403:
                    print("Получен 403 Forbidden. Пробуем подождать...")
                    time.sleep(8)
                    continue
                print(f"Ошибка запроса: {e}")
                break

            except (
                requests.exceptions.ConnectionError,
                requests.exceptions.Timeout,
            ) as e:
                print(f"Сетевая ошибка: {e}. Повтор через 5 сек...")
                time.sleep(5)
                continue

            except Exception as e:
                print(f"Неожиданная ошибка: {e}")
                break

        print(
            f"Успешно собрано {len(all_vacancies)} вакансий по запросу '{query_params.get('text', 'неизвестно')}'"
        )
        return all_vacancies
