"""
main.py — Module 2 Project entry point
Run this file to execute your pipeline.

Once you've implemented DataPipeline in pipeline.py, running:
    python main.py
should load, clean, analyze, visualize, and export the data — all without errors.
"""
import os

from pipeline import DataPipeline

DATA_PATH = os.path.join(os.path.dirname(__file__), "data", "messy_employee_survey.csv")


def main():
    print("=" * 60)
    print("Employee Survey Data Pipeline")
    print("=" * 60)

#     # TODO: uncomment these lines once pipeline.py is implemented
   
    pipeline = DataPipeline(DATA_PATH)
    results = pipeline.run()

  
#     # TODO: print a short summary using the results dict, e.g.:
    print("\n=== Analysis Results ===")
    for key, value in results.items():
        print(f"{key}:\n{value}\n")

    # print("**************SUMMARY************************")
    # print(f" Highest Avg Salary Department: {results['avg_salary_by_dept'].idxmax()} (${results['avg_salary_by_dept'].max():,.2f})")
    # print(f" Highest Satisfaction Department: {results['avg_satisfaction_by_dept'].idxmax()} ({results['avg_satisfaction_by_dept'].max():.2f}/10)")
    # print(f" Top Location by Headcount: {results['headcount_by_location'].idxmax()} ({results['headcount_by_location'].max()} employees)")
    # print(f" Pearson Correlation (Exp vs Salary): {results['experience_salary_correlation']:.4f}")
    # print(f" Top Location by Satisfaction: {results['avg_satisfaction_by_location'].idxmax()} ({results['avg_satisfaction_by_location'].max():.2f}/10)")



  
    return results

if __name__ == "__main__":
    main()

