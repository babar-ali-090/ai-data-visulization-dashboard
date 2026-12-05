# AI Development Internship – Task 4
## Data Visualization Dashboard using Python

This project is an interactive dashboard built with **Python, Streamlit, Pandas, Matplotlib, and Seaborn**. It loads a CSV dataset, summarizes it, and displays four visualizations.

### Features
- Upload any CSV file from the sidebar.
- Includes a sample sales dataset so the app works immediately.
- Preview the dataset and view descriptive statistics.
- Filter rows by a selected categorical column.
- Select a numeric column for the charts.
- Bar chart, line chart, pie chart, and histogram.
- Download the filtered data as a CSV file.

### Project structure
```text
ai_data_visualization_dashboard/
├── app.py
├── requirements.txt
├── README.md
└── data/
    └── sample_sales.csv
```

### 1. Install Python
Install Python 3.10 or newer. During installation on Windows, enable **Add Python to PATH**.

### 2. Open the project in VS Code
Extract the ZIP file, open VS Code, and choose **File → Open Folder**. Select the extracted `ai_data_visualization_dashboard` folder.

### 3. Open the VS Code terminal
Choose **Terminal → New Terminal** and run:

```bash
python -m venv .venv
```

Activate the environment:

**Windows Command Prompt**
```bat
.venv\Scripts\activate
```

**Windows PowerShell**
```powershell
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, use Command Prompt or continue with the full `.venv\Scripts\python.exe` path.

### 4. Install the required libraries
```bash
python -m pip install -r requirements.txt
```

### 5. Run the dashboard
```bash
streamlit run app.py
```

Streamlit will open the dashboard in your browser. If it does not open automatically, use the local URL printed in the terminal (usually `http://localhost:8501`).

### 6. Use your own dataset
Click **Browse files** in the sidebar and upload a `.csv` file. The dashboard detects numeric and categorical columns automatically. For the four charts to be most useful, your dataset should contain at least one numeric column and preferably one categorical column.

### Troubleshooting
- **`streamlit` is not recognized:** activate `.venv`, then run `python -m pip install -r requirements.txt` again. You can also run `python -m streamlit run app.py`.
- **CSV error:** confirm that the file is a valid CSV and uses a consistent delimiter.
- **No charts:** select a dataset with at least one numeric column.
- **No category filter or pie/bar chart:** add a categorical/text column to your CSV.

### Submission checklist
- [ ] Run the project successfully.
- [ ] Upload a CSV and test the category filter.
- [ ] Check all four charts.
- [ ] Take screenshots of the running dashboard.
- [ ] Include the source code and `requirements.txt` in your submission.
