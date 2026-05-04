import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path


class VacancyVisualizer:
    def __init__(self, style: str = "seaborn-v0_8"):
        plt.style.use(style)
        sns.set_palette("husl")

        self.plots_dir = Path("plots")
        self.plots_dir.mkdir(exist_ok=True)

    def plot_salary_distribution(
        self, df: pd.DataFrame, title: str = "Распределение зарплат"
    ):
        """Гистограмма и boxplot зарплат"""
        df = df.copy()
        df["salary_avg"] = df["salary"].apply(
            lambda x: x.get("salary_avg") if isinstance(x, dict) else None
        )

        salary_data = df["salary_avg"].dropna()

        if salary_data.empty:
            print("Нет данных о зарплате для построения графика.")
            return

        fig, axes = plt.subplots(1, 2, figsize=(14, 6))

        # Гистограмма
        sns.histplot(data=salary_data, bins=20, ax=axes[0])
        axes[0].set_title("Гистограмма распределения зарплат")
        axes[0].set_xlabel("Зарплата (руб.)")
        axes[0].set_ylabel("Количество вакансий")

        # Boxplot
        sns.boxplot(y=salary_data, ax=axes[1])
        axes[1].set_title("Boxplot зарплат")
        axes[1].set_ylabel("Зарплата (руб.)")

        fig.suptitle(title, fontsize=16)
        plt.tight_layout()
        plt.savefig(
            self.plots_dir / "salary_distribution.png", dpi=200, bbox_inches="tight"
        )
        plt.show()

    def plot_top_skills(
        self, top_skills: list, title: str = "Топ требований в вакансиях"
    ):
        """Горизонтальный барчарт топ-навыков"""
        if not top_skills:
            print("Нет данных для графика топ-требований.")
            return

        df_skills = pd.DataFrame(top_skills, columns=["skill", "count"])
        df_skills = df_skills.sort_values(by="count", ascending=False)

        plt.figure(figsize=(12, 8))
        sns.barplot(y="skill", x="count", data=df_skills, orient="h", palette="viridis")

        plt.title(title, fontsize=16, pad=20)
        plt.xlabel("Количество упоминаний")
        plt.ylabel("Требование / Навык")

        plt.xticks(fontsize=10)
        plt.yticks(fontsize=11)

        plt.tight_layout()
        plt.savefig(self.plots_dir / "top_skills.png", dpi=200, bbox_inches="tight")
        plt.show()

    def plot_experience_distribution(self, exp_dist: pd.DataFrame):
        """Распределение вакансий по опыту работы"""
        if exp_dist.empty:
            print("Нет данных для графика распределения по опыту.")
            return

        plt.figure(figsize=(10, 6))
        sns.barplot(
            y="experience", x="count", data=exp_dist, palette="viridis", orient="h"
        )

        plt.title("Распределение вакансий по опыту работы", fontsize=15)
        plt.xlabel("Количество вакансий")
        plt.ylabel("Опыт работы")
        plt.xticks(rotation=45, ha="right")

        plt.tight_layout()
        plt.savefig(
            self.plots_dir / "experience_distribution.png", dpi=200, bbox_inches="tight"
        )
        plt.show()

    def plot_avg_salary_by_experience(self, exp_dist: pd.DataFrame):
        """Средняя зарплата по опыту работы (адаптировано для малого количества категорий)"""
        if exp_dist.empty or "avg_salary" not in exp_dist.columns:
            print("Нет данных о зарплате для построения графика.")
            return

        plot_data = exp_dist[["experience", "avg_salary"]].copy()
        plot_data = plot_data.dropna(subset=["avg_salary"])

        if plot_data.empty:
            print("Нет данных о зарплате для построения графика.")
            return

        plot_data = plot_data.sort_values(by="avg_salary", ascending=False)

        plt.figure(figsize=(10, 6))

        ax = sns.barplot(
            x="avg_salary",
            y="experience",
            data=plot_data,
            orient="h",
            palette="Blues_d",
        )

        plt.title("Средняя зарплата по опыту работы", fontsize=16, pad=20)
        plt.xlabel("Средняя зарплата (рублей)", fontsize=12)
        plt.ylabel("Опыт работы", fontsize=12)

        for i, v in enumerate(plot_data["avg_salary"]):
            if pd.notna(v):
                ax.text(
                    v + 1500,
                    i,
                    f"{int(v):,} ₽",
                    va="center",
                    fontsize=12,
                    fontweight="bold",
                    color="black",
                )

        # Если категория только одна — добавляем аннотацию для лучшей читаемости
        if len(plot_data) == 1:
            plt.text(
                0.02,
                0.85,
                f"Средняя зарплата: {int(plot_data['avg_salary'].iloc[0]):,} ₽",
                transform=plt.gca().transAxes,
                fontsize=13,
                bbox=dict(boxstyle="round,pad=0.5", facecolor="lightblue", alpha=0.8),
            )

        plt.tight_layout()
        plt.show()

    def show_all(
        self, df: pd.DataFrame, top_skills: list = None, exp_dist: pd.DataFrame = None
    ):
        """Показать все основные графики сразу"""
        print("\nПостроение графиков...")

        self.plot_salary_distribution(df)
        if top_skills:
            self.plot_top_skills(top_skills)

        if exp_dist is not None and not exp_dist.empty:
            self.plot_experience_distribution(exp_dist)
            self.plot_avg_salary_by_experience(exp_dist)

        print(f"Графики сохранены в папку '{self.plots_dir}/'")
