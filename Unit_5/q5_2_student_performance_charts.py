# ==============================================================================
# Name            : Manjeet Kumar
# ERP / Roll No   : RU-25-11746
# Unit            : Unit 5 - Data Manipulation & Visualization (Pandas & Matplotlib)
# Question Number : 5.2 - Multi-Chart Student Performance Report
# ==============================================================================

"""Analyze 22 students across 5 subjects and save 3 high-DPI Matplotlib charts."""

from pathlib import Path
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent


def assign_grade(pct: float) -> str:
    """Assign letter grade from overall percentage."""
    if pct >= 85:
        return "A"
    if pct >= 70:
        return "B"
    if pct >= 55:
        return "C"
    if pct >= 40:
        return "D"
    return "F"


def build_student_df() -> pd.DataFrame:
    """Create a 22-student DataFrame across 5 subjects."""
    rng = np.random.default_rng(seed=42)
    names = [
        "Manjeet Kumar", "Aarav Sharma", "Priya Nair", "Rohan Verma", "Sneha Iyer",
        "Karan Patel", "Ananya Gupta", "Vikram Singh", "Neha Joshi", "Aditya Rao",
        "Pooja Das", "Rahul Mehta", "Simran Kaur", "Devansh Jain", "Meera Pillai",
        "Tushar Roy", "Ishita Bose", "Harsh Tiwari", "Kavya Menon", "Nikhil Garg",
        "Riya Sen", "Siddharth Pal",
    ]
    subjects = ["Python", "Maths", "DBMS", "OS", "Networks"]
    marks = rng.integers(38, 98, size=(len(names), len(subjects)))
    df = pd.DataFrame(marks, columns=subjects)
    df.insert(0, "Student_Name", names)
    df["Total_Score"] = df[subjects].sum(axis=1)
    df["Percentage"] = (df["Total_Score"] / (len(subjects) * 100)) * 100
    df["Grade"] = df["Percentage"].apply(assign_grade)
    return df


def save_subject_bar_chart(df: pd.DataFrame, subjects: list) -> Path:
    """Save styled bar chart comparing average marks per subject."""
    avgs = df[subjects].mean()
    colors = ["#2563eb", "#0891b2", "#059669", "#d97706", "#7c3aed"]

    fig, ax = plt.subplots(figsize=(8, 5))
    bars = ax.bar(subjects, avgs.values, color=colors, edgecolor="#0f172a", linewidth=0.8, label="Subject Average")
    for bar, val in zip(bars, avgs.values):
        ax.text(bar.get_x() + bar.get_width() / 2, val + 1.0, f"{val:.1f}", ha="center", va="bottom", fontweight="bold")

    ax.set_title("Average Marks per Subject (22 Students) - Manjeet Kumar (RU-25-11746)", fontsize=11, fontweight="bold")
    ax.set_xlabel("Subject")
    ax.set_ylabel("Average Marks (out of 100)")
    ax.set_ylim(0, 105)
    ax.grid(axis="y", linestyle="--", alpha=0.5)
    ax.legend()
    plt.tight_layout()

    out_path = BASE_DIR / "chart1_subject_averages.png"
    fig.savefig(out_path, dpi=300)
    plt.close(fig)
    return out_path


def save_grade_pie_chart(df: pd.DataFrame) -> Path:
    """Save pie chart displaying grade distribution with exploded top slice."""
    grade_counts = df["Grade"].value_counts()
    explode = [0.1 if i == 0 else 0.0 for i in range(len(grade_counts))]
    palette = ["#10b981", "#3b82f6", "#f59e0b", "#ef4444", "#6b7280"]

    fig, ax = plt.subplots(figsize=(7, 5))
    ax.pie(
        grade_counts.values,
        labels=[f"Grade {g}" for g in grade_counts.index],
        autopct="%1.1f%%",
        startangle=140,
        explode=explode,
        colors=palette[: len(grade_counts)],
        shadow=True,
    )
    ax.set_title("Percentage Grade Distribution - Manjeet Kumar (RU-25-11746)", fontsize=11, fontweight="bold")
    ax.legend(title="Grades", loc="upper right")
    plt.tight_layout()

    out_path = BASE_DIR / "chart2_grade_distribution.png"
    fig.savefig(out_path, dpi=300)
    plt.close(fig)
    return out_path


def save_percentage_histogram(df: pd.DataFrame) -> Path:
    """Save histogram showing distribution of overall student percentages."""
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.hist(df["Percentage"], bins=7, color="#6366f1", edgecolor="#1e1b4b", alpha=0.85, label="Student Count")
    mean_pct = df["Percentage"].mean()
    ax.axvline(mean_pct, color="#dc2626", linestyle="--", linewidth=1.8, label=f"Mean: {mean_pct:.1f}%")

    ax.set_title("Distribution of Overall Percentages - Manjeet Kumar (RU-25-11746)", fontsize=11, fontweight="bold")
    ax.set_xlabel("Overall Percentage (%)")
    ax.set_ylabel("Number of Students")
    ax.grid(axis="y", linestyle="--", alpha=0.5)
    ax.legend()
    plt.tight_layout()

    out_path = BASE_DIR / "chart3_percentage_histogram.png"
    fig.savefig(out_path, dpi=300)
    plt.close(fig)
    return out_path


def main() -> None:
    print("=======================================================")
    print("  Unit 5 | Q5.2 Multi-Chart Student Performance Report ")
    print("  Manjeet Kumar | ERP: RU-25-11746                     ")
    print("=======================================================")

    subjects = ["Python", "Maths", "DBMS", "OS", "Networks"]
    df = build_student_df()

    print("\nSubject Averages:")
    print(df[subjects].mean().round(2))
    print("\nGrade Counts:")
    print(df["Grade"].value_counts())

    c1 = save_subject_bar_chart(df, subjects)
    c2 = save_grade_pie_chart(df)
    c3 = save_percentage_histogram(df)
    print(f"\nSaved high-DPI charts:\n  - {c1.name}\n  - {c2.name}\n  - {c3.name}")


if __name__ == "__main__":
    main()
