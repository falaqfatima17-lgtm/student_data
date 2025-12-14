import pandas as pd
import sqlite3
file_path = "project_ex.xlsx"
data = pd.read_excel(file_path)
data = data.dropna()
data["result"] = data["marks"].apply(lambda x: "pass" if x >= 50 else "fail")
def grade(marks):  
    if marks >= 85:
        return "a"
    elif marks >= 70:
        return "b"
    elif marks >= 50:
        return "c"
    else:
        return "d"
data["grade"] = data["marks"].apply(grade)
conn = sqlite3.connect("my_database.db")
data.to_sql("mine", conn, if_exists="replace", index=False)
print("Data successfully transferred to SQL database")
conn.close()
