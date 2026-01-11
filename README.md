```
# Customer Sales Analysis Project 📊

## 📌 Project Overview
This project provides a comprehensive analysis of customer purchasing patterns and sales performance. It integrates transaction data with customer profile data to identify top-performing regions, high-value customers, and churn risks.

The analysis is built using **Python** and **Pandas**, featuring automated data cleaning, multi-dataset merging, and professional visualizations.

## 🛠️ Tech Stack
- **Language:** Python 3.10+
- **Libraries:** Pandas, Matplotlib, Seaborn, NumPy
- **Environment:** Virtual Environment (venv)

## 📁 Project Structure
```text
Customer Sales Analysis/
├── data/               # Raw CSV datasets
├── src/                # Python source code (analysis.py)
├── reports/            # Generated insights and dashboard images
│   └── figures/        # Automated visualization exports
├── requirements.txt    # Project dependencies
└── README.md           # Project documentation
```

## 🚀 Getting Started

### 1. Clone & Setup Environment

Open your terminal in the project root folder and run:

**Bash**

```
# Create virtual environment
python -m venv .venv

# Activate environment
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Run the Analysis

Execute the script from the root directory:

**Bash**

```
python src/analysis.py
```

## 🔍 Key Features & Logic

* **Robust Path Handling:** Uses `os.path` to ensure the script runs correctly regardless of the operating system or current working directory.
* **Automated Directory Creation:** Automatically generates `reports/figures/` folders if they are missing to prevent write errors.
* **Data Validation:** Implements a consistency check to verify that `Total_Sales` matches `Quantity * Price`.
* **ID Normalization:** Handles mismatched ID formats (e.g., `CUST001` vs `C0001`) using RegEx to ensure successful data merging.

## 📈 Sample Results

After running the script, check the `reports/figures/` folder for:

* **Sales Trends:** Monthly revenue performance.
* **Regional Analysis:** Comparison of sales across East, West, North, and South.
* **Churn Scatter Plot:** Identification of high-value customers at risk of leaving.

## 📋 Analysis Questions Answered

1. Who are our most valuable customers?
2. Which regions contribute the highest revenue?
3. What are the seasonal sales trends for 2024?
4. How does customer tenure correlate with churn?

```

---

### 💡 Pro-Tip for your Submission:
When you upload this to GitHub, the content inside the `README.md` will automatically appear as a styled webpage on your repository's main page.

**Would you like me to help you draft the `analysis_report.pdf` content (Executive Summary) next?**
```
