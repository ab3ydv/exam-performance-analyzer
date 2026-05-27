# Exam Performance Analyzer

Exam Performance Analyzer is a beginner-friendly Python data analysis project that analyzes student exam records and gives useful academic insights. It identifies weak subjects, summarizes student performance, and generates study recommendations based on marks, attendance, assignment score, and weekly study hours.

## Features

- Loads exam data from a CSV file
- Calculates percentage and pass/fail status
- Creates subject-wise performance summary
- Creates student-wise performance summary
- Identifies weak subjects
- Gives study recommendations
- Saves output reports as CSV files
- Generates charts when Matplotlib is installed

## Tech Stack

- Python
- Pandas
- Matplotlib

## Project Structure

```text
exam-performance-analyzer/
├── data/
│   └── sample_exam_data.csv
├── outputs/
├── exam_analyzer.py
├── requirements.txt
└── README.md
```

## How to Run

1. Clone the repository:

```bash
git clone https://github.com/your-username/exam-performance-analyzer.git
```

2. Open the project folder:

```bash
cd exam-performance-analyzer
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Run the project:

```bash
python exam_analyzer.py
```

## Output

The project creates these files inside the `outputs` folder:

- `subject_summary.csv`
- `student_summary.csv`
- `study_recommendations.csv`
- `charts/subject_average_percentage.png`
- `charts/student_average_percentage.png`

## Resume Description

**Exam Performance Analyzer | Python, Pandas, Matplotlib**  
Built a Python-based data analysis project to evaluate student exam performance, identify weak subjects, generate academic summaries, and provide study recommendations using CSV data.

## Future Improvements

- Add Streamlit dashboard
- Add expected marks prediction
- Add semester-wise comparison
- Add PDF report generation
