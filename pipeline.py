"""
pipeline.py — Module 2 Project Starter
Your job: implement each method in the DataPipeline class below.
The docstrings describe exactly what each method should do.
"""

import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import re
import os
pd.set_option("display.max_columns", None)
pd.set_option("display.max_row", None)
pd.set_option("display.width", 1000)


class DataPipeline:
    """
    A data processing pipeline for employee survey data.

    Usage (once implemented):
        pipeline = DataPipeline("data/messy_employee_survey.csv")
        results = pipeline.run()
    """

    # Canonical spellings for normalization — use these dicts in your clean() method.
    DEPT_MAP = {
        "engineering": "Engineering",
        "eng":         "Engineering",
        "marketing":   "Marketing",
        "mktg":        "Marketing",
        "sales":       "Sales",
        "hr":          "HR",
        "human resources": "HR",
        "h.r.":        "HR",
        "finance":     "Finance",
        "fin":         "Finance",
    }

    LOC_MAP = {
        "new york":        "New York",
        "nyc":             "New York",
        "chicago":         "Chicago",
        "chi":             "Chicago",
        "austin":          "Austin",
        "austin, tx":      "Austin",
        "atx":             "Austin",
        "seattle":         "Seattle",
        "sea":             "Seattle",
        "remote":          "Remote",
        "work from home":  "Remote",
    }

    def __init__(self, filepath):


        """Load the CSV at `filepath` into self.df (a pandas DataFrame).
        Print how many rows and columns were loaded.

        Hint: use pd.read_csv()
        Wrap the load in try/except to catch FileNotFoundError.

        Args:
            filepath: path to the messy CSV file
        """
        # TODO: implement __init__

        try:
            self.df = pd.read_csv(filepath)
            print (self.df.shape)
        except:
            print ("FileNotFoundError")
 
            
    def clean(self):
        """Clean the DataFrame stored in self.df and print a summary.

        Steps to implement (in order):
        1. Remove rows with duplicate employee_id (keep first occurrence).
           Hint: df.drop_duplicates(subset=["employee_id"], keep="first")  

        2. Standardize 'name' — strip whitespace, title case.
           Hint: df["name"].str.strip().str.title()

        3. Normalize 'department' — map messy variants to canonical names.
           Hint: df["department"].str.strip().str.lower().map(self.DEPT_MAP)

        4. Normalize 'office_location' — same pattern as department.
           Hint: use self.LOC_MAP

        5. Convert 'salary' to float — strip "$" and "," first, set negatives to None.
           Hint: write a helper function and use df["salary"].apply(helper)
                 import re; re.sub(r"[$,]", "", str(val)) strips the symbols

        6. Convert 'years_experience' to numeric; set values > 50 to None (outliers).
           Hint: pd.to_numeric(..., errors="coerce")

        7. Convert 'satisfaction_score' to numeric; set values outside 1–10 to None.

        8. Parse 'survey_date' — multiple formats exist (MM/DD/YYYY, YYYY-MM-DD, DD-MM-YYYY).
           Hint: write a helper that tries pd.to_datetime(val, format=fmt) for each format.
                 Formats to try: "%m/%d/%Y", "%Y-%m-%d", "%d-%m-%Y"

        After all steps, reassign self.df = df and print a missing-values summary.

        Returns self so calls can be chained: pipeline.clean().analyze()
        """
        # TODO: implement clean()
        initial_rows = len(self.df)
        initial_nulls = self.df.isnull().sum().sum()


        # Remove rows with duplicate employee_id (keep first occurrence).
        self.df= self.df.drop_duplicates(subset=["employee_id"], keep="first")
        duplicates_removed = initial_rows - len(self.df)
    
        # Standardize 'name' — strip whitespace, title case.
        self.df["name"]= self.df["name"].astype(str).str.strip().str.title()
        
        # Normalize 'department' — map messy variants to canonical names.
        self.df["department"]= self.df["department"].str.strip(). str.lower().map(self.DEPT_MAP)

        # Normalize 'office_location' — same pattern as department.
        self.df["office_location"] = self.df["office_location"].str.strip().str.lower().map(self.LOC_MAP)

        # Convert 'salary' to float — strip "$" and "," first, set negatives to None.
        def clean_salary(val):
            if pd.isna(val): #if there is missing values do not strip.
                return None
            clean_str = re.sub(r"[$,]", "", str(val)) #strip '$' and ', symbols 
            try:
                salary_val= float(clean_str)
                return salary_val if salary_val >=0 else None
            except ValueError:
                return None

        self.df["salary"] = self.df["salary"].apply(clean_salary)

        # 6. Convert 'years_experience' to numeric; set values > 50 to None (outliers).
        self.df["years_experience"] = pd.to_numeric(self.df["years_experience"], errors= "coerce")

            #Fix invalid values 
        self.df.loc[self.df["years_experience"] > 50, "years_experience"]= None

       #7 Convert 'satisfaction_score' to numeric; set values outside 1–10 to None.
        self.df["satisfaction_score"] = pd.to_numeric(self.df["satisfaction_score"], errors= "coerce")

        #Fix invalid values 
        self.df.loc[(self.df["satisfaction_score"] <1) | (self.df["satisfaction_score"]>10 ),"satisfaction_score",]= None
      
        #replace comments with "Unknown" as makes more sense than NaN
        self.df["comments"] = self.df["comments"].fillna("No comment")

        #8 . Parse 'survey_date' — multiple formats exist (MM/DD/YYYY, YYYY-MM-DD, DD-MM-YYYY).
        def parse_survey_date (val):
            if pd.isna(val):
                return None
            format_to_try = ["%m/%d/%Y", "%Y-%m-%d", "%d-%m-%Y"]
            for fmt in format_to_try:
                try:
                    return pd.to_datetime(val, format=fmt)
                except (ValueError, TypeError):
                    continue
            return None
        
        self.df["survey_date"] = self.df["survey_date"].apply(parse_survey_date)

        final_nulls = self.df.isnull().sum().sum()
       
    
        print("\n" + "=" * 40)
        print("          CLEANING SUMMARY              ")
        print("=" * 40)
        print(f"• Removed {duplicates_removed} duplicate row(s)")
        print(f"• Initial raw missing values: {initial_nulls}")
        print(f"• Final missing values count: {final_nulls}")
        print(f"• Clean dataset shape: {self.df.shape[0]} rows × {self.df.shape[1]} columns")
        print("=" * 40 + "\n")
        
        ##RECHECKING VALUES"
        # print(self.df) CLEAN DATA
        # print(self.df.dtypes) DATA_TYPES

        print("\n===Missing Values -Post Clean Data===")
        print(self.df.isnull().sum())
    
        return self
    
    def analyze(self):
        """Compute summary statistics from the cleaned self.df.

        Compute and print:
        1. Average salary by department
           Hint: df.groupby("department")["salary"].mean().round(0)

        2. Average satisfaction score by department

        3. Headcount by office location
           Hint: df["office_location"].value_counts()

        4. Pearson correlation between years_experience and salary
           Hint: drop rows where either is NaN, then Series.corr()

        5. One additional insight of your choice (e.g., satisfaction by location)

        Return a dict with all results so main.py can use them.
        Keys to use: "avg_salary_by_dept", "avg_satisfaction_by_dept",
                     "headcount_by_location", "experience_salary_correlation",
                     "avg_satisfaction_by_location"
        """
        # TODO: implement analyze()
        
        # Average salary by department
        avg_salary_by_dept = self.df.groupby("department")["salary"].mean().round(0)

        # Average satisfaction score by department
        avg_satisfaction_by_dept =self.df.groupby("department")["satisfaction_score"].mean().round()

        # Headcount by office location
        location_headcount = self.df["office_location"].value_counts()
   
        #Pearson correlation between years_experience and salary
        valid_pairs =self.df.dropna(subset=["years_experience", "salary"])
        experience_salary_corr = valid_pairs["years_experience"].corr(valid_pairs["salary"])

        #One additional insight of your choice 
        avg_satisfaction_by_location = self.df.groupby("office_location")["satisfaction_score"].mean().round(2)
    
        return {
           "avg_salary_by_dept": avg_salary_by_dept,
           "avg_satisfaction_by_dept": avg_satisfaction_by_dept,
           "headcount_by_location": location_headcount,
           "experience_salary_correlation": experience_salary_corr,
           "avg_satisfaction_by_location": avg_satisfaction_by_location,

       }

    def visualize(self, output_path="output/charts.png"):
        """Create and save visualizations to `output_path`.

        Required charts:
        - Bar chart: average salary by department
        - Histogram: satisfaction score distribution (bins 1–10)
        Bonus:
        - Horizontal bar: headcount by office location

        Use matplotlib with plt.subplots() for a multi-chart layout.
        Save with plt.savefig(output_path, dpi=120, bbox_inches="tight").
        Call plt.close() after saving.

        Hint: import matplotlib; matplotlib.use("Agg") at top of file
              prevents errors when no display is available.

        Args:
            output_path: where to save the PNG file
        """
        # TODO: implement visualize()

        folder = os.path.dirname(output_path)
        if folder:
            os.makedirs(folder, exist_ok=True)        
        results=self.analyze()
        fig, axes = plt.subplots(1,3, figsize=(16,5)) #1,3 number of rows and columns

        # Chart 1: Average Salary by Department
        avg_salary =results["avg_salary_by_dept"]
        axes[0].bar(avg_salary.index, avg_salary.values, color= "steelblue")
        axes[0].set_title("Average Salary by Department")
        axes[0].set_xlabel("Department")
        axes[0].set_ylabel("Salary ($)")
        
        #Chart2 -  - Histogram: satisfaction score distribution (bins 1–10)
        valid_scores=self.df["satisfaction_score"].dropna()
        axes[1].hist(
            valid_scores,  
            bins=10, 
            range=(1,10),
            color="coral", 
            edgecolor= "black")
        axes[1].set_title("Satisfaction Score Distribution", fontsize= 12, pad =5)
        axes[1].set_xlabel("Satisfaction Rating (1-10)")
        axes[1].set_ylabel("Number of Employees")

    #   - Horizontal bar: headcount by office location  
  
        headcount_by_location = results["headcount_by_location"]
        axes[2].barh(headcount_by_location.index, headcount_by_location.values, color= "green")
        axes[2].set_title("Headcount by location")
        axes[2].set_xlabel("Number of Employees")
        axes[2].set_ylabel("Office Location")
        plt.tight_layout()
        plt.savefig(output_path, dpi=120, bbox_inches="tight")
        plt.close(fig)
       
        return self.df
    

    def export(self, output_path="output/clean_employees.csv"):
        """Save the cleaned self.df to a CSV at `output_path`.

        Create the output directory if it doesn't exist.
        Wrap in try/except.

        Hint: df.to_csv(output_path, index=False)

        Args:
            output_path: path for the exported CSV
        """
        # TODO: implement export()
        try:
            #get folder path
            folder= os.path.dirname(output_path)

            #if folder doesn't exist create directory 
            if folder:
                os.makedirs(folder, exist_ok=True)
            
            #export dataframe to csv
            self.df.to_csv(output_path, index=False)
            print (f"\nData successfully exported to {output_path}")
        except Exception as e:
            print(f"Failed to export CSV: {e}")
            

    def run(self):
        """Execute the full pipeline: clean → analyze → visualize → export.

        Build output paths using os.path.join(os.path.dirname(__file__), "output", ...).
        Return the results dict from analyze().
        """
        # TODO: call each method in order and return results
        #build dynamic, absolute paths to the output folder
        base_dir = os.path.dirname(os.path.abspath(__file__))
        output_dir = os.path.join(base_dir, "output")

        charts_path = os.path.join(output_dir, "all_charts.png")
        csv_path = os.path.join(output_dir, "clean_employees.csv")

        #execute pipeline steps in order
        self.clean()
        results = self.analyze()
        self.visualize(output_path=charts_path)
        self.export(output_path=csv_path)

        #return analysis dicitionary 
        return results
    

