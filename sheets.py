import pandas as pd
import re
from datetime import datetime

NB_CATEGORIES = ["ADMIN", "CONSULTATION", "WARRANTY / REDO", "JOB RELATED", "MILES", "OOP EXPENSE"]

def parse_duration(duration_str):
    try:
        h, m = map(int, duration_str.split(":"))
        return h + m / 60
    except:
        return 0

def detect_nb_labor(description):
    if "NB LABOR" in description.upper():
        for category in NB_CATEGORIES:
            if category in description.upper():
                return category
        return "Uncategorized NB"
    return "Billable"

def process_labor_file(file_path):
    df = pd.read_excel(file_path)
    df['Hours'] = df['Duration'].apply(parse_duration)
    df['NB Category'] = df['Description'].apply(detect_nb_labor)
    df['Date'] = pd.to_datetime(df['Activity date'])
    df['Quarter'] = df['Date'].dt.to_period("Q")
    df['Year'] = df['Date'].dt.year
    return df