import pandas as pd
import tempfile
import csv

def preprocess_and_save(file):
    try:
        # ==========================
        # 1. Load file (CSV or XLSX)
        # ==========================
        if file.filename.endswith('.csv'):
            df = pd.read_csv(file, encoding='utf-8', na_values=['NA', 'N/A', 'missing'])
        elif file.filename.endswith('.xlsx'):
            df = pd.read_excel(file, na_values=['NA', 'N/A', 'missing'])
        else:
            return None, None, None, None, "Unsupported file format."

        # ==========================
        # 2. Clean string columns
        # ==========================
        for col in df.select_dtypes(include=['object']):
            df[col] = df[col].astype(str).replace({r'"': r'\"'}, regex=True)

        # ==========================
        # 3. Convert dates + numeric
        # ==========================
        for col in df.columns:
            if "date" in col.lower():
                df[col] = pd.to_datetime(df[col], errors='coerce')
            # Try numeric conversion but do NOT overwrite valid text
            elif df[col].dtype == "object":
                df[col] = pd.to_numeric(df[col], errors='ignore')

        # ==========================
        # 4. Prepare HTML for frontend
        # ==========================
        df_html = df.to_html(classes="table-auto w-full", index=False)

        # ==========================
        # 5. Create dataset sample for Groq prompt
        # ==========================
        df_sample = df.head(5).to_string()

        # ==========================
        # 6. Save cleaned file temporarily
        # ==========================
        with tempfile.NamedTemporaryFile(delete=False, suffix=".csv", mode="w", newline="", encoding="utf-8") as temp_file:
            df.to_csv(temp_file.name, index=False, quoting=csv.QUOTE_ALL)

        return df, df.columns.tolist(), df_html, df_sample, None

    except Exception as e:
        return None, None, None, None, str(e)
