from pathlib import Path

import pandas as pd


DATA_FILE = Path("data/sample_exam_data.csv")
OUTPUT_DIR = Path("outputs")
PASS_PERCENTAGE = 40
WEAK_SUBJECT_PERCENTAGE = 60


def load_data(path: Path) -> pd.DataFrame:
    """Load exam data and calculate useful score columns."""
    if not path.exists():
        raise FileNotFoundError(f"Data file not found: {path}")

    data = pd.read_csv(path)
    required_columns = {
        "student_id",
        "student_name",
        "semester",
        "subject",
        "marks_obtained",
        "max_marks",
        "attendance_percent",
        "study_hours_per_week",
        "assignment_score",
    }
    missing = required_columns.difference(data.columns)
    if missing:
        raise ValueError(f"Missing columns: {', '.join(sorted(missing))}")

    data["percentage"] = (data["marks_obtained"] / data["max_marks"] * 100).round(2)
    data["result"] = data["percentage"].apply(lambda score: "Pass" if score >= PASS_PERCENTAGE else "Fail")
    return data


def subject_summary(data: pd.DataFrame) -> pd.DataFrame:
    summary = (
        data.groupby("subject")
        .agg(
            average_percentage=("percentage", "mean"),
            highest_percentage=("percentage", "max"),
            lowest_percentage=("percentage", "min"),
            average_attendance=("attendance_percent", "mean"),
            average_study_hours=("study_hours_per_week", "mean"),
        )
        .round(2)
        .sort_values("average_percentage")
        .reset_index()
    )
    summary["subject_status"] = summary["average_percentage"].apply(
        lambda score: "Needs Attention" if score < WEAK_SUBJECT_PERCENTAGE else "Good"
    )
    return summary


def student_summary(data: pd.DataFrame) -> pd.DataFrame:
    summary = (
        data.groupby(["student_id", "student_name"])
        .agg(
            average_percentage=("percentage", "mean"),
            total_marks=("marks_obtained", "sum"),
            average_attendance=("attendance_percent", "mean"),
            average_study_hours=("study_hours_per_week", "mean"),
            failed_subjects=("result", lambda values: (values == "Fail").sum()),
        )
        .round(2)
        .reset_index()
    )
    summary["performance_level"] = summary["average_percentage"].apply(get_performance_level)
    return summary.sort_values("average_percentage", ascending=False)


def get_performance_level(score: float) -> str:
    if score >= 80:
        return "Excellent"
    if score >= 65:
        return "Good"
    if score >= 50:
        return "Average"
    return "Needs Improvement"


def study_recommendations(data: pd.DataFrame) -> pd.DataFrame:
    weak_rows = data[data["percentage"] < WEAK_SUBJECT_PERCENTAGE].copy()
    if weak_rows.empty:
        return pd.DataFrame(columns=["student_name", "subject", "percentage", "suggestion"])

    weak_rows["suggestion"] = weak_rows.apply(make_suggestion, axis=1)
    return weak_rows[["student_name", "subject", "percentage", "attendance_percent", "study_hours_per_week", "suggestion"]]


def make_suggestion(row: pd.Series) -> str:
    suggestions = []
    if row["attendance_percent"] < 75:
        suggestions.append("improve attendance")
    if row["study_hours_per_week"] < 5:
        suggestions.append("increase weekly study hours")
    if row["assignment_score"] < 7:
        suggestions.append("practice assignments")
    if not suggestions:
        suggestions.append("revise weak topics regularly")
    return ", ".join(suggestions).capitalize()


def create_charts(subjects: pd.DataFrame, students: pd.DataFrame) -> None:
    try:
        import matplotlib.pyplot as plt
    except ImportError:
        print("Matplotlib not installed. Skipping charts. Run: pip install -r requirements.txt")
        return

    charts_dir = OUTPUT_DIR / "charts"
    charts_dir.mkdir(parents=True, exist_ok=True)

    plt.figure(figsize=(9, 5))
    plt.bar(subjects["subject"], subjects["average_percentage"], color="#2E86AB")
    plt.title("Average Percentage by Subject")
    plt.ylabel("Average Percentage")
    plt.xticks(rotation=30, ha="right")
    plt.tight_layout()
    plt.savefig(charts_dir / "subject_average_percentage.png")
    plt.close()

    plt.figure(figsize=(9, 5))
    plt.bar(students["student_name"], students["average_percentage"], color="#6A994E")
    plt.title("Average Percentage by Student")
    plt.ylabel("Average Percentage")
    plt.xticks(rotation=30, ha="right")
    plt.tight_layout()
    plt.savefig(charts_dir / "student_average_percentage.png")
    plt.close()


def save_outputs(subjects: pd.DataFrame, students: pd.DataFrame, recommendations: pd.DataFrame) -> None:
    OUTPUT_DIR.mkdir(exist_ok=True)
    subjects.to_csv(OUTPUT_DIR / "subject_summary.csv", index=False)
    students.to_csv(OUTPUT_DIR / "student_summary.csv", index=False)
    recommendations.to_csv(OUTPUT_DIR / "study_recommendations.csv", index=False)


def print_report(subjects: pd.DataFrame, students: pd.DataFrame, recommendations: pd.DataFrame) -> None:
    print("\nEXAM PERFORMANCE ANALYZER")
    print("=" * 32)

    print("\nTop Students")
    print(students[["student_name", "average_percentage", "performance_level"]].head().to_string(index=False))

    print("\nSubjects Needing Attention")
    weak_subjects = subjects[subjects["subject_status"] == "Needs Attention"]
    if weak_subjects.empty:
        print("No weak subjects found.")
    else:
        print(weak_subjects[["subject", "average_percentage", "subject_status"]].to_string(index=False))

    print("\nStudy Recommendations")
    if recommendations.empty:
        print("No individual recommendations needed.")
    else:
        print(recommendations[["student_name", "subject", "percentage", "suggestion"]].to_string(index=False))

    print(f"\nOutput files saved in: {OUTPUT_DIR.resolve()}")


def main() -> None:
    data = load_data(DATA_FILE)
    subjects = subject_summary(data)
    students = student_summary(data)
    recommendations = study_recommendations(data)

    save_outputs(subjects, students, recommendations)
    create_charts(subjects, students)
    print_report(subjects, students, recommendations)


if __name__ == "__main__":
    main()
