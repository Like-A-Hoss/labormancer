from sheets import process_labor_file
from ui_main import launch_ui

def main():
    file_path = "path/to/quickbooks_export.csv"
    labor_data = process_labor_file(file_path)
    launch_ui(labor_data)

if __name__ == "__main__":
    main()
