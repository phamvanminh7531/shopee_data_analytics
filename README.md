<div align="center">

# 🛒 Shopee Data Analytics — Crawling, Preprocessing & Visualization

**Phân tích chỉ số sản phẩm Shopee Việt Nam — Từ thu thập dữ liệu thô, tiền xử lý đến Dashboard trực quan hóa (Highcharts + Django)**

*Tiểu luận môn Khoa Học Dữ Liệu và Ứng Dụng — Khoa CNTT, Robot & Trí tuệ Nhân tạo, Trường Đại học Bình Dương (10/2022)*

[![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Django](https://img.shields.io/badge/Django-4.1.2-092E20?style=for-the-badge&logo=django&logoColor=white)](https://www.djangoproject.com/)
[![Pandas](https://img.shields.io/badge/Pandas-1.5.1-150458?style=for-the-badge&logo=pandas&logoColor=white)](https://pandas.pydata.org/)
[![NumPy](https://img.shields.io/badge/NumPy-1.23.4-013243?style=for-the-badge&logo=numpy&logoColor=white)](https://numpy.org/)
[![Highcharts](https://img.shields.io/badge/Charts-Highcharts-8087E8?style=for-the-badge)](https://www.highcharts.com/)
[![YouTube](https://img.shields.io/badge/Demo-YouTube-FF0000?style=for-the-badge&logo=youtube&logoColor=white)](https://www.youtube.com/watch?v=Op30AKkFdJw)

<p>
  <strong>🌐 Ngôn ngữ / Language:</strong>
  <strong>Tiếng Việt</strong> | <a href="./README.en.md">English</a>
</p>

</div>

---

## 📌 Thông tin đề tài

| Hạng mục | Chi tiết |
| --- | --- |
| **Tên đề tài** | Phân tích chỉ số sản phẩm Shopee |
| **Học phần** | Khoa Học Dữ Liệu và Ứng Dụng — Trường Đại học Bình Dương |
| **Giảng viên hướng dẫn** | ThS. Huỳnh Quang Đức |
| **Sinh viên thực hiện** | **Phạm Văn Minh** (`MSSV: 19050026`) |
| **Ngày hoàn thành** | 28/10/2022 |

---

## 🎬 Video Demo

[![Analysis and Visualization of Shopee Data](https://img.youtube.com/vi/Op30AKkFdJw/hqdefault.jpg)](https://www.youtube.com/watch?v=Op30AKkFdJw)

**[▶ Xem video demo "Analysis and Visualization of Shopee Data" (1:31) trên YouTube](https://www.youtube.com/watch?v=Op30AKkFdJw)**

---

## 🧭 Quy trình tổng thể (Data Pipeline)

```mermaid
flowchart LR
    A["1. Thu thập dữ liệu thô<br/>26 danh mục Shopee VN<br/>(data_08102022/*.txt)"] --> B["2. Tiền xử lý & Bóc tách<br/>final_preprocessing.py<br/>(split item_basic)"]
    B --> C["3. Chuẩn hóa CSV<br/>shopee_sell_item_v1.csv<br/>1.560 sản phẩm × 11 cột"]
    C --> D["4. Phân tích bằng Pandas<br/>Doanh số, doanh thu,<br/>1–5 sao, khu vực"]
    D --> E["5. Dashboard Web<br/>Django 4.1 + Highcharts<br/>& nhận xét tự động"]
```

---

## 1️⃣ Thu thập dữ liệu thô (`Phase_1_Crawling_Preprocessing/data_08102022/`)

Dữ liệu được thu thập ngày **08/10/2022** từ **26 trang danh mục sản phẩm Shopee Việt Nam** và lưu dưới dạng các file `.txt` chứa chuỗi JSON gốc (`bach_hoa.txt`, `dien_thoai_va_phu_kien.txt`, `may_tinh_laptop.txt`, `thoi_trang_nam.txt`, `thoi_trang_nu.txt`, ...).

<div align="center">
  <img src="docs/images/raw-crawled-data.png" alt="26 file dữ liệu thô Shopee và nội dung JSON" width="90%" />
  <p><em>Hình 1: 26 file dữ liệu thô theo ngành hàng trong <code>data_08102022/</code> và cấu trúc JSON chứa trường <code>item_basic</code></em></p>
</div>

> **Ghi chú:** File thực thi `chromedriver.exe` (~12 MB) được dùng khi thu thập dữ liệu đã được loại khỏi repository để giữ gọn mã nguồn.

---

## 2️⃣ Tiền xử lý & Trích xuất CSV (`final_preprocessing.py`)

Dữ liệu thô thu về là chuỗi JSON/text phức tạp không thể đưa thẳng vào phân tích. Script [`Phase_1_Crawling_Preprocessing/final_preprocessing.py`](./Phase_1_Crawling_Preprocessing/final_preprocessing.py) (cùng các notebook thử nghiệm `preprocesing.ipynb`, `final_pre.ipynb`, `analysis_module.ipynb`) thực hiện:
1. Duyệt qua toàn bộ **26 file `.txt`** trong `data_08102022/`, lấy tên file làm nhãn `category`.
2. Tách từng sản phẩm theo từ khóa `"item_basic"`.
3. Bóc tách 11 trường dữ liệu chuẩn:
   - `name`, `category`, `price` (trung bình của `price_min` và `price_max` sau khi quy đổi đơn vị `10^5`), `historical_sold`
   - `shop_location`, `cmt_count`
   - `one_star_rating`, `two_star_rating`, `three_star_rating`, `four_star_rating`, `five_star_rating`
4. Xuất ra bộ dữ liệu sạch **`dashboard/shopee_sell_item_v1.csv`** (**1.560 sản phẩm**).

<div align="center">
  <img src="docs/images/preprocessing-code.png" alt="Hàm bóc tách dữ liệu Shopee từ raw text" width="85%" />
  <p><em>Hình 2: Hàm <code>get_item_info()</code> trích xuất thông tin từng sản phẩm từ dữ liệu thô</em></p>
</div>

---

## 3️⃣ Kết quả phân tích & Trực quan hóa Dashboard (Django + Highcharts)

### Biểu đồ #1 — Doanh thu & Doanh số theo 26 ngành hàng
<div align="center">
  <img src="docs/images/dashboard-revenue-sales.png" alt="Biểu đồ doanh thu và doanh số theo danh mục" width="90%" />
  <p><em>Kết luận tự động: <strong>Dịch Vụ</strong> có doanh thu cao nhất · <strong>Điện Thoại</strong> có doanh số cao nhất</em></p>
</div>

### Biểu đồ #2 — Số bình luận & Phân bố đánh giá (1–5 sao)
<div align="center">
  <img src="docs/images/dashboard-ratings.png" alt="Biểu đồ mức độ đánh giá sản phẩm 1-5 sao" width="90%" />
  <p><em>Kết luận tự động: <strong>Điện Thoại</strong> là danh mục có lượng đánh giá 5 sao tích cực nhất</em></p>
</div>

### Biểu đồ #3 — Tỷ trọng doanh số theo khu vực cửa hàng
<div align="center">
  <img src="docs/images/dashboard-region-pie.png" alt="Biểu đồ tròn doanh số theo khu vực" width="75%" />
  <p><em>So sánh thị phần giữa <strong>Hà Nội</strong>, <strong>TP. Hồ Chí Minh</strong>, <strong>Nước ngoài</strong> và <strong>Các tỉnh còn lại</strong></em></p>
</div>

---

## 📁 Cấu trúc thư mục

```text
shopee_data_analytics/
├── Phase_1_Crawling_Preprocessing/
│   ├── data_08102022/                 # 26 file raw text/JSON theo danh mục Shopee VN
│   ├── final_preprocessing.py         # Script bóc tách raw text → CSV sạch
│   ├── preprocesing.ipynb             # Notebook thử nghiệm tách dữ liệu ban đầu
│   ├── final_pre.ipynb                # Notebook hoàn thiện bước tiền xử lý
│   ├── analysis_module.ipynb          # Notebook phân tích & kiểm thử các chỉ số
│   └── test.ipynb
├── dashboard/
│   ├── shopee_sell_item_v1.csv        # Dữ liệu sạch: 1.560 sản phẩm × 11 cột
│   ├── views.py                       # Tổng hợp số liệu cho 3 biểu đồ & nhận định tự động
│   └── urls.py
├── shopee_analysis_dsa/               # Cấu hình Django (settings, urls, wsgi/asgi)
├── templates/dashboard/index.html     # Giao diện Dashboard
├── static/                            # CSS/JS biểu đồ Highcharts
├── docs/images/                       # Ảnh dữ liệu thô, code xử lý & kết quả Dashboard từ báo cáo
├── requirements.txt
└── manage.py
```

---

## 🚀 Hướng dẫn cài đặt & chạy Local

### 1. Chạy lại bước tiền xử lý từ dữ liệu thô (tuỳ chọn)

```bash
cd Phase_1_Crawling_Preprocessing
python final_preprocessing.py
# Xuất ra shopee_sell_item_v1.csv
```

### 2. Chạy Web Dashboard

```bash
git clone https://github.com/phamvanminh7531/shopee_data_analytics.git
cd shopee_data_analytics

python -m venv env
# Windows: env\Scripts\activate
# macOS / Linux: source env/bin/activate

pip install -r requirements.txt
python manage.py runserver
```

Truy cập `http://127.0.0.1:8000/`.

---

## 🔍 Ghi chú kỹ thuật & Hướng cải thiện
- Trong `dashboard/views.py`, hàm `data_for_chart_1` hiện tính `doanh_thu_value += doanh_so_value * df["price"][i]` (nhân với tổng lũy kế) thay vì `df["historical_sold"][i] * df["price"][i]`, và `data_chart_3` đang đếm số bản ghi thay vì cộng `historical_sold` cho nhóm "còn lại". Nếu tái sử dụng cho báo cáo kinh doanh thực tế, nên cập nhật hai công thức này và tối ưu bằng `df.groupby("category")`.
- Trong `final_preprocessing.py`, có thể chuyển sang `json.loads()` thay vì cắt chuỗi bằng `.split(",")` để tránh lỗi với tên sản phẩm chứa dấu phẩy.

---

<div align="center">
  Made with ❤️ by <strong>Phạm Văn Minh</strong> — Trường Đại học Bình Dương (2022)
</div>
