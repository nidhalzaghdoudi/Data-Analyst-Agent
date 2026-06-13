# 📊 AI Data Analyst

> An intelligent web application that lets you upload any dataset and ask questions in plain language — powered by **Groq LLM** and **Python code execution**.

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python)
![Flask](https://img.shields.io/badge/Flask-3.x-black?logo=flask)
![Groq](https://img.shields.io/badge/Groq-LLaMA_3.3_70B-orange)
![License](https://img.shields.io/badge/License-MIT-green)

---

## ✨ Features

- 📁 **Upload CSV or XLSX** datasets directly from your browser
- 🤖 **Ask questions in natural language** (e.g. *"Show a histogram of Age"*, *"What is the average glucose level by outcome?"*)
- 🧠 **AI-generated Python code** using Groq's `llama-3.3-70b-versatile` model
- 📈 **Automatic chart rendering** (matplotlib plots displayed inline)
- 📋 **Table results** for non-visual queries
- 🔍 **Dataset preview** showing the first 5 rows after upload

---

## 🗂️ Project Structure

```
projet.ia/
├── app.py                  # Flask web server (main entry point)
├── utils.py                # Data loading & preprocessing helpers
├── data_vis_mastere.py     # Standalone Plotly Dash sales dashboard
├── test.py                 # CLI test script (Groq + pandas)
├── diabetes.csv            # Sample dataset for testing
├── templates/
│   └── index.html          # Jinja2 HTML template
└── uploads/                # Uploaded file storage
```

---

## 🚀 Getting Started

### Prerequisites

- Python 3.10+
- A [Groq API key](https://console.groq.com/) (free tier available)

### Installation

```bash
# Clone the repository
git clone https://github.com/YOUR_USERNAME/projet.ia.git
cd projet.ia

# Install dependencies
pip install flask groq pandas matplotlib openpyxl
```

### Run the App

```bash
python app.py
```

Then open your browser at **http://127.0.0.1:5000**

---

## 🧪 How It Works

```
User uploads CSV/XLSX
        ↓
Data is preprocessed (types, dates, NaN handling)
        ↓
User asks a question in natural language
        ↓
Groq LLM generates Python (pandas + matplotlib) code
        ↓
Code is executed in a sandboxed local context
        ↓
Result (table or chart) is displayed in the browser
```

---

## 📦 Dependencies

| Package | Purpose |
|---|---|
| `flask` | Web framework |
| `groq` | LLM API client (LLaMA 3.3 70B) |
| `pandas` | Data manipulation |
| `matplotlib` | Chart generation |
| `openpyxl` | Excel file support |

---

## 📊 Bonus: Sales Dashboard (Dash)

The file [`data_vis_mastere.py`](./data_vis_mastere.py) contains a standalone **Plotly Dash** dashboard for sales data analysis (2019 dataset).

```bash
pip install dash plotly
python data_vis_mastere.py
```

Features:
- Filter by month, city, and product
- KPI cards (total revenue, orders, units sold)
- Interactive bar charts (sales by city, top 10 products)
- Paginated data table

---

## ⚠️ Security Notice

- **Never commit API keys** — use environment variables or a `.env` file instead
- The app uses `exec()` to run LLM-generated code. **Do not expose this app to the public internet** without proper sandboxing.

---

## 🙏 Acknowledgements

- [Groq](https://groq.com/) for the ultra-fast LLM inference API
- [Flask](https://flask.palletsprojects.com/) for the lightweight web framework
- [Plotly Dash](https://dash.plotly.com/) for the interactive dashboard

---

## 📄 License

MIT © Nidhal Zaghdoudi
