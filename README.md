# Excel Sheet Combiner

A Python and Streamlit application for validating and combining multiple Excel workbooks into one consolidated workbook. It is designed for datasets that share the same column structure, while providing a simple column-mapping workflow when column names differ.

## Features

- Upload multiple `.xlsx` workbooks.
- Validate column structures against the first uploaded workbook.
- Review missing or additional columns and map differently named columns to the reference structure.
- Combine the uploaded data row-wise.
- Add a `Source_File` column to retain the source workbook for each row.
- Preview the combined data in the browser.
- Download the consolidated result as an Excel workbook.

## Project structure

```text
excel-combiner/
├── app.py
├── combiner_engine.py
├── read_and_tag.py
├── test_merge.py
├── requirements.txt
├── sample_data/
│   ├── east_region.xlsx
│   ├── north_region.xlsx
│   ├── south_region.xlsx
│   ├── west_region.xlsx
│   └── west_region_mismatched.xlsx
├── Nokia_Excel_Combiner_Development_Documentation.docx
└── Excel_Sheet_Combiner_Presentation.pptx
```

## Requirements

- Python 3.10 or newer
- pip

## Setup and run

### 1. Clone the repository

```bash
git clone https://github.com/Parthsach/excel-combiner.git
cd excel-combiner
```

### 2. Create a virtual environment

**Windows (PowerShell):**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Start the Streamlit application

```bash
streamlit run app.py
```

Streamlit will print a local URL that you can open in your browser.

## Usage

1. Start the application.
2. Upload two or more `.xlsx` files.
3. Review the column-structure validation results.
4. If column names differ, use the column mapper to align columns with the first uploaded file.
5. Review the combined data preview.
6. Select **Download Consolidated Excel File** to save the output.

## Sample data

Example workbooks are available in the `sample_data/` directory. The `west_region_mismatched.xlsx` file can be used to explore the column-mismatch workflow.

## Tests

Run the basic merge and column-validation checks with:

```bash
python test_merge.py
```

## Notes

- The first uploaded workbook is used as the reference for column validation and mapping.
- The application currently reads the first worksheet from each uploaded workbook.
- The uploader accepts `.xlsx` files.

## Author

Parth Sachdeva — [GitHub](https://github.com/Parthsach)
