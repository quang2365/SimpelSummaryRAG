# Chat Bot PDF Search

Ứng dụng Streamlit để tải PDF lên, tạo embedding, lưu vào FAISS và hỏi đáp dựa trên nội dung PDF.

## Yêu cầu

- Python 3.11 hoặc 3.13
- Virtual environment (khuyến khích)
- Thư viện đã cài thông qua `requirements.txt`

## Cài đặt

Mở terminal ở thư mục dự án và chạy:

```powershell
python -m venv .venv
& ".\ .venv\Scripts\Activate.ps1"
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## Cấu hình key

Hiện tại file `ragchatbot.py` đang sử dụng biến `GEMINI_API_KEY` và `OPENAI_API_KEY` cứng trong code. Nếu bạn muốn sử dụng key riêng, hãy đổi giá trị trong file hoặc sửa code để đọc từ biến môi trường.

## Chạy app

Trong terminal đã activate virtual environment:

```powershell
streamlit run .\ragchatbot.py
```

Sau đó mở trình duyệt theo URL hiển thị (thường là `http://localhost:8501`).

## Ghi chú

- Nếu có lỗi khi tạo embedding, kiểm tra model embedding đang dùng trong `ragchatbot.py`.
- Nếu VS Code không nhận diện module, reload lại cửa sổ VS Code hoặc đảm bảo bạn đang dùng đúng Python interpreter `.venv`.
