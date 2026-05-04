import pandas as pd
from collections import Counter


class VacancyAnalyzer:
    def __init__(self):
        pass

    def analyze(self, df: pd.DataFrame):
        """Основной метод анализа — возвращает словарь с результатами"""
        exp_distribution = self.get_experience_distribution(df)

        print(
            "Распределение по опыту работы и средняя зарплата:\n"
            f"{exp_distribution.to_string(index=False)} руб."
        )

        top_skills = self.get_top_skills(df, top_n=15)

        print("\nТоп-15 требований из snippet.requirement:")
        for skill, count in top_skills:
            print(f"  • {skill:<25} {count:>4} раз")

        return exp_distribution, top_skills

    def get_top_skills(self, df: pd.DataFrame, top_n: int = 10) -> list:
        """Топ требований из snippet.requirement"""

        df = df.copy()
        df["requirement"] = df["snippet"].apply(
            lambda x: x.get("requirement") if isinstance(x, dict) else None
        )

        df = df.dropna(subset=["requirement"]).reset_index(drop=True)

        df["words"] = (
            df["requirement"].str.lower().str.replace(r"[^\w\s]", " ", regex=True)
        )

        df["words"] = (
            df["words"]
            .str.split()
            .apply(lambda x: [word for word in x if len(word) >= 3])
        )
        stop_words = {
            "highlighttext",
            "span",
            "strong",
            "br",
            "li",
            "ul",
            "опыт",
            "работы",
            "знание",
            "знания",
            "умение",
            "будет",
            "для",
            "или",
            "по",
            "с",
            "на",
            "от",
            "до",
            "года",
            "лет",
            "работа",
            "данных",
            "data",
            "анализ",
            "аналитик",
            "аналитика",
            "требования",
            "требование",
            "обязательно",
            "понимание",
            "образование",
            "навыки",
            "области",
            "курсов",
            "уверенное",
            "работать",
            "имеется",
            "желательно",
            "задач",
            "задачи",
            "tom",
            "том",
            "базовые",
            "базовый",
            "профильной",
            "профильная",
            "смежной",
            "смежная",
            "особенности",
            "особенность",
            "задачами",
            "анализа",
            "анализе",
            "информацию",
            "информация",
            "числе",
            "число",
            "требований",
            "наличие",
            "владение",
            "знакомство",
            "уровень",
            "высшее",
            "высшего",
            "студенты",
            "студент",
            "бакалавриата",
            "специалитета",
            "магистратуры",
            "преимуществом",
            "преимущество",
            "если",
            "круто",
            "инструментов",
            "языками",
            "программирования",
            "powerpoint",
            "презентаций",
            "презентация",
            "отчетов",
            "отчет",
            "отчётов",
            "отчёт",
            "таблиц",
            "таблицы",
            "баз",
            "базы",
            "моделей",
            "модель",
            "дашбордов",
            "дашборд",
            "визуализации",
            "визуализация",
        }

        all_words = []
        for word_list in df["words"]:
            if word_list:
                word_list = [word for word in word_list if word not in stop_words]
            all_words.extend(word_list)

        word_counts = Counter(all_words)

        return word_counts.most_common(top_n)

    def get_experience_distribution(self, df: pd.DataFrame) -> pd.DataFrame:
        """Распределение по опыту работы"""
        if df.empty or "experience" not in df.columns:
            return pd.DataFrame()

        df = df.copy()
        df["salary_avg"] = df["salary"].apply(
            lambda x: x.get("salary_avg") if isinstance(x, dict) else None
        )

        # Основное распределение
        count = df["experience"].value_counts()
        percent = (df["experience"].value_counts(normalize=True) * 100).round(1)

        # Создаём итоговый датафрейм правильно
        dt = pd.DataFrame(
            {
                "experience": count.index,
                "count": count.values,
                "percent": percent.values,
            }
        )

        # Добавляем среднюю зарплату
        mean_salary = df.groupby("experience")["salary_avg"].mean().round(0)

        dt["avg_salary"] = dt["experience"].map(mean_salary).astype(int)

        # Сортируем по количеству вакансий
        dt = dt.sort_values(by="count", ascending=False).reset_index(drop=True)

        return dt
