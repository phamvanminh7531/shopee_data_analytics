<div align="center">

# 🛒 Shopee Data Analytics — Crawling, Preprocessing & Visualization

**Shopee Vietnam Product Analytics — From Raw Crawled Data & Preprocessing to an Interactive Django + Highcharts Dashboard**

*Data Science & Applications Course Project — Faculty of IT, Robotics & Artificial Intelligence, Binh Duong University (10/2022)*

[![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Django](https://img.shields.io/badge/Django-4.1.2-092E20?style=for-the-badge&logo=django&logoColor=white)](https://www.djangoproject.com/)
[![Pandas](https://img.shields.io/badge/Pandas-1.5.1-150458?style=for-the-badge&logo=pandas&logoColor=white)](https://pandas.pydata.org/)
[![NumPy](https://img.shields.io/badge/NumPy-1.23.4-013243?style=for-the-badge&logo=numpy&logoColor=white)](https://numpy.org/)
[![Highcharts](https://img.shields.io/badge/Charts-Highcharts-8087E8?style=for-the-badge)](https://www.highcharts.com/)
[![YouTube](https://img.shields.io/badge/Demo-YouTube-FF0000?style=for-the-badge&logo=youtube&logoColor=white)](https://www.youtube.com/watch?v=Op30AKkFdJw)

<p>
  <strong>🌐 Language / Ngôn ngữ:</strong>
  <a href="./README.md">Tiếng Việt</a> | <strong>English</strong>
</p>

</div>

---

## 📌 Project Information

| Field | Details |
| --- | --- |
| **Title** | Shopee Product Metrics Analysis |
| **Course** | Data Science & Applications — Binh Duong University (BDU) |
| **Supervisor** | MSc. Huynh Quang Duc |
| **Author** | **Pham Van Minh** (`Student ID: 19050026`) |
| **Date** | October 28, 2022 |

---

## 🎬 Video Demo

[![Analysis and Visualization of Shopee Data](https://img.youtube.com/vi/Op30AKkFdJw/hqdefault.jpg)](https://www.youtube.com/watch?v=Op30AKkFdJw)

**[▶ Watch "Analysis and Visualization of Shopee Data" (1:31) on YouTube](https://www.youtube.com/watch?v=Op30AKkFdJw)**

---

## 🧭 End-to-End Data Pipeline

```mermaid
flowchart LR
    A["1. Raw Crawled Data<br/>26 Shopee VN categories<br/>(data_08102022/*.txt)"] --> B["2. Preprocessing & Parsing<br/>final_preprocessing.py<br/>(split item_basic)"]
    B --> C["3. Clean CSV Output<br/>shopee_sell_item_v1.csv<br/>1,560 items × 11 columns"]
    C --> D["4. Pandas Aggregation<br/>Sales, revenue,<br/>1–5 star ratings, regions"]
    D --> E["5. Web Dashboard<br/>Django 4.1 + Highcharts<br/>& auto insights"]
```

---

## 1️⃣ Raw Crawled Data (`Phase_1_Crawling_Preprocessing/data_08102022/`)

Data was collected on **October 8, 2022** across **26 Shopee Vietnam product categories**, saved as raw JSON-like `.txt` files (`bach_hoa.txt`, `dien_thoai_va_phu_kien.txt`, `may_tinh_laptop.txt`, `thoi_trang_nam.txt`, `thoi_trang_nu.txt`, etc.).

<div align="center">
  <img src="docs/images/raw-crawled-data.png" alt="26 raw crawled Shopee category files" width="90%" />
  <p><em>Figure 1: 26 raw category files inside <code>data_08102022/</code> and sample JSON payload containing <code>item_basic</code></em></p>
</div>

> **Note:** The `chromedriver.exe` binary (~12 MB) used during collection is omitted from the Git repository.

---

## 2️⃣ Data Preprocessing & CSV Extraction (`final_preprocessing.py`)

[`Phase_1_Crawling_Preprocessing/final_preprocessing.py`](./Phase_1_Crawling_Preprocessing/final_preprocessing.py) (along with exploratory notebooks `preprocesing.ipynb`, `final_pre.ipynb`, and `analysis_module.ipynb`) transforms the raw dumps into a clean tabular dataset:
1. Iterates through all **26 `.txt` files** in `data_08102022/`, using each filename as the `category` label.
2. Splits raw payloads into individual product entries by `"item_basic"`.
3. Extracts 11 normalized fields:
   - `name`, `category`, `price` (average of `price_min` and `price_max` after removing Shopee's `10^5` scaling suffix), `historical_sold`
   - `shop_location`, `cmt_count`
   - `one_star_rating`, `two_star_rating`, `three_star_rating`, `four_star_rating`, `five_star_rating`
4. Outputs **`dashboard/shopee_sell_item_v1.csv`** (**1,560 products**).

<div align="center">
  <img src="docs/images/preprocessing-code.png" alt="get_item_info preprocessing parser" width="85%" />
  <p><em>Figure 2: <code>get_item_info()</code> parser extracting structured product records from raw text</em></p>
</div>

---

## 3️⃣ Analytics & Visualization Dashboard (Django + Highcharts)

### Chart #1 — Revenue & Sales Volume Across 26 Categories
<div align="center">
  <img src="docs/images/dashboard-revenue-sales.png" alt="Revenue and sales by category" width="90%" />
  <p><em>Auto-generated insights: <strong>Services (Dịch Vụ)</strong> led revenue · <strong>Phones & Accessories (Điện Thoại)</strong> led unit sales</em></p>
</div>

### Chart #2 — Comment Count & Star Rating Distribution (1–5 Stars)
<div align="center">
  <img src="docs/images/dashboard-ratings.png" alt="1-5 star ratings distribution" width="90%" />
  <p><em>Auto-generated insight: <strong>Phones & Accessories (Điện Thoại)</strong> received the most positive 5-star reviews</em></p>
</div>

### Chart #3 — Sales Share by Seller Region
<div align="center">
  <img src="docs/images/dashboard-region-pie.png" alt="Regional sales pie chart" width="75%" />
  <p><em>Regional breakdown across <strong>Hanoi</strong>, <strong>Ho Chi Minh City</strong>, <strong>Overseas</strong>, and <strong>Other provinces</strong></em></p>
</div>

---

## 📁 Project Structure

```text
shopee_data_analytics/
├── Phase_1_Crawling_Preprocessing/
│   ├── data_08102022/                 # 26 raw JSON/text dumps by Shopee VN category
│   ├── final_preprocessing.py         # Raw text → clean CSV extraction script
│   ├── preprocesing.ipynb             # Initial parsing experiments
│   ├── final_pre.ipynb                # Final preprocessing notebook
│   ├── analysis_module.ipynb          # Exploratory analytics notebook
│   └── test.ipynb
├── dashboard/
│   ├── shopee_sell_item_v1.csv        # Clean dataset: 1,560 items × 11 columns
│   ├── views.py                       # Chart aggregations & auto insights
│   └── urls.py
├── shopee_analysis_dsa/               # Django config (settings, urls, wsgi/asgi)
├── templates/dashboard/index.html     # Dashboard UI template
├── static/                            # Highcharts CSS/JS assets
├── docs/images/                       # Raw data, parser & dashboard screenshots from report
├── requirements.txt
└── manage.py
```

---

## 🚀 Local Setup

### 1. Re-run Preprocessing from Raw Files (Optional)

```bash
cd Phase_1_Crawling_Preprocessing
python final_preprocessing.py
# Generates shopee_sell_item_v1.csv
```

### 2. Launch the Web Dashboard

```bash
git clone https://github.com/phamvanminh7531/shopee_data_analytics.git
cd shopee_data_analytics

python -m venv env
# Windows: env\Scripts\activate
# macOS / Linux: source env/bin/activate

pip install -r requirements.txt
python manage.py runserver
```

Open `http://127.0.0.1:8000/` in your browser.

---

## 🔍 Technical Notes & Future Improvements
- In `dashboard/views.py`, `data_for_chart_1` currently computes `doanh_thu_value += doanh_so_value * df["price"][i]` (multiplying by the running sum) instead of `df["historical_sold"][i] * df["price"][i]`, and `data_chart_3` counts rows instead of summing `historical_sold` for the "other" bucket. Consider fixing both formulas and vectorizing with `df.groupby("category")`.
- In `final_preprocessing.py`, switching from `.split(",")` to `json.loads()` will make parsing resilient to commas inside product names.

---

<div align="center">
  Made with ❤️ by <strong>Pham Van Minh</strong> — Binh Duong University (2022)
</div>
