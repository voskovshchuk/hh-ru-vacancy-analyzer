from vacancy_collector import VacancyCollector
from vacancy_processor import VacancyProcessor
from vacancy_analyzer import VacancyAnalyzer
import time
import pandas as pd
import random


class VacancyComparison:
    def __init__(self):
        self.collector = VacancyCollector()
        self.processor = VacancyProcessor()
        self.analyzer = VacancyAnalyzer()

    def define_queries(self) -> dict:
        """Возвращает словарь запросов"""

        queries = {
            "Junior_Moscow": {
                "text": "Data Analyst",
                "area": "1",  # Москва
                "experience": "noExperience",
            },
            "Middle_Moscow": {
                "text": "Data Analyst",
                "area": "1",  # Москва
                "experience": "between1And3",
            },
            "Junior_Russia": {
                "text": "Data Analyst",
                "area": "113",
                "experience": "noExperience",
            },
        }
        return queries

    def collect_data(self, queries: dict, max_pages=5) -> dict:
        """Собирает сырые данные по всем запросам"""
        if not queries:
            return {}
        raw_data = {}

        for key, params in queries.items():
            print(f"Сбор данных по запросу: {key}")

            raw_data[key] = self.collector.fetch_vacancies(params, max_pages)

            print(f"Успешно собрано {len(raw_data[key])} вакансий \n ")

            time.sleep(2.5 + random.uniform(0.5, 1.5))
        return raw_data

    def process_data(self, raw_data: dict) -> dict:
        """Обрабатывает сырые данные по всем запросам"""
        if not raw_data:
            return {}

        processed_data = {}

        for key, vacancies in raw_data.items():
            print(f"Обработка данных по запросу: {key}")

            processed_data[key] = self.processor.process_vacancies(vacancies)

            print(f"Успешно обработано {len(processed_data[key])} вакансий \n ")

            time.sleep(0.5)
        return processed_data

    def create_comparison_table(self, processed_data: dict) -> pd.DataFrame:
        """Создаёт одну главную сравнительную таблицу"""

        if not processed_data:
            return pd.DataFrame()

        metrics = {}

        for query_name, df in processed_data.items():
            num_vacancies = len(df)

            # Средняя зарплата
            salary_series = df["salary"].apply(
                lambda x: x.get("salary_avg") if isinstance(x, dict) else None
            )
            avg_salary = salary_series.mean()

            # Доля вакансий с указанной зарплатой
            has_salary_percent = salary_series.notna().mean() * 100

            # Топ-1 требование
            top_skills = self.analyzer.get_top_skills(df, top_n=1)
            top1_skill = top_skills[0][0] if top_skills else "—"

            metrics[query_name] = {
                "Количество вакансий": num_vacancies,
                "Средняя зарплата (руб)": round(avg_salary)
                if pd.notna(avg_salary)
                else None,
                "Доля с зарплатой (%)": round(has_salary_percent, 1),
                "Топ-1 требование": top1_skill,
            }

        comparison_df = pd.DataFrame(metrics).T

        numeric_cols = [
            "Количество вакансий",
            "Средняя зарплата (руб)",
            "Доля с зарплатой (%)",
        ]
        comparison_df[numeric_cols] = comparison_df[numeric_cols].round(1)

        comparison_df = comparison_df.sort_values(
            by="Количество вакансий", ascending=False
        )

        if "Средняя зарплата (руб)" in comparison_df.columns:
            comparison_df["Средняя зарплата (руб)"] = comparison_df[
                "Средняя зарплата (руб)"
            ].apply(lambda x: f"{x:,.0f}" if pd.notna(x) else "—")

        comparison_df = comparison_df.sort_values(
            by="Количество вакансий", ascending=False
        )

        return comparison_df

    def run(self):
        """Запускает всё сравнение"""
        print("Сбор данных...")
        queries = self.define_queries()
        raw_data = self.collect_data(queries, max_pages=5)
        processed_data = self.process_data(raw_data)
        comparison_df = self.create_comparison_table(processed_data)
        print(f"Сравнительная таблица:\n{comparison_df}")

        return
