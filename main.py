from vacancy_collector import VacancyCollector
from vacancy_processor import VacancyProcessor
from vacancy_analyzer import VacancyAnalyzer
from vacancy_visualizer import VacancyVisualizer
from vacancy_comparison import VacancyComparison
from data_storage import VacancyStorage
import pandas as pd

if __name__ == "__main__":
    # === 1. Сбор данных ===
    print("\n=== 1. СБОР ДАННЫХ ===")
    collector = VacancyCollector()

    params = {
        "text": "Data Analyst",
        "area": "1",  # Москва
        "experience": "noExperience",
    }

    raw_vacancies = collector.fetch_vacancies(params, max_pages=5)
    print(f"Собрано сырых вакансий: {len(raw_vacancies)}\n")

    # === 2. Обработка данных ===
    print("=== 2. ОБРАБОТКА ДАННЫХ ===")
    processor = VacancyProcessor()
    processed_vacancies = processor.process_vacancies(raw_vacancies)
    print(f"Успешно обработано: {len(processed_vacancies)} вакансий\n")

    # === 3. Создание DataFrame ===
    df = pd.DataFrame(processed_vacancies)
    print(f"DataFrame создан. Размер: {df.shape}")
    print(f"Колонки: {list(df.columns)}\n")

    # === 4. Анализ данных ===
    print("=== 4. АНАЛИЗ ДАННЫХ ===")
    analyzer = VacancyAnalyzer()

    exp_distribution, top_skills = analyzer.analyze(df)

    # === 5. Визуализация ===
    print("\n=== 5. ВИЗУАЛИЗАЦИЯ ===")
    visualizer = VacancyVisualizer()
    visualizer.show_all(df=df, top_skills=top_skills, exp_dist=exp_distribution)

    # === 6. Сравнение запросов (Junior vs Middle vs Россия) ===
    print("\n=== 6. СРАВНЕНИЕ ЗАПРОСОВ ===")
    comparison = VacancyComparison()
    comparison.run()

    # === 7. Сохранение обработанных данных ===
    print("\n=== 7. СОХРАНЕНИЕ ДАННЫХ ===")
    storage = VacancyStorage()
    storage.save_vacancies(processed_vacancies, "processed_data_analyst_moscow")

    print("\n" + "=" * 80)
    print("ПРОЕКТ УСПЕШНО ЗАВЕРШЁН!")
    print("=" * 80)
