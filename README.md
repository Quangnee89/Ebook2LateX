# Ebook2LateX

Dự án web app chuyển công thức toán từ PDF sang LaTeX, cho phép chỉnh sửa 2 chiều bằng MathLive và lưu kết quả xuống PostgreSQL.

## Yêu cầu chức năng

- **FR1**: Đọc PDF, trích nội dung công thức và trả về LaTeX.
- **FR2**: Đồng bộ hai chiều giữa ô LaTeX raw và MathLive.
- **FR3**: Submit dữ liệu LaTeX và lưu vào Database.

## Cấu trúc thư mục

```text
Ebook2LateX/
├── .gitignore
├── docker-compose.yml
├── backend/
│   ├── Dockerfile
│   ├── requirements.txt
│   ├── alembic.ini
│   ├── seed.py
│   ├── .env.example
│   ├── migrations/
│   └── app/
│       ├── main.py
│       ├── api/
│       ├── core/
│       ├── models/
│       ├── schemas/
│       └── services/
└── frontend/
    ├── Dockerfile
    ├── package.json
    ├── .env.example
    ├── index.html
    ├── vite.config.js
    ├── postcss.config.js
    ├── tailwind.config.js
    └── src/
```

## 1) Khởi tạo backend

```powershell
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
Copy-Item .env.example .env
```

Sửa `backend\.env` theo mật khẩu PostgreSQL của bạn.

## 2) Tạo database và migration

Tạo DB tên `ebook2latex_db` bằng pgAdmin4 hoặc SQL.

Sau đó chạy:

```powershell
cd backend
alembic upgrade head
python seed.py
```

## 3) Khởi tạo frontend

```powershell
cd frontend
npm install
Copy-Item .env.example .env
```

## 4) Chạy local (không docker)

Mở terminal 1:

```powershell
cd backend
venv\Scripts\activate
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Mở terminal 2:

```powershell
cd frontend
npm run dev -- --host 0.0.0.0 --port 5173
```

## 5) Chạy bằng Docker Compose

```powershell
docker compose up --build
```

- Frontend: http://localhost:5173
- Backend docs: http://localhost:8000/docs
- PostgreSQL: localhost:5432

## API chính

- `POST /api/v1/parse/pdf`: Upload PDF, parse công thức.
- `POST /api/v1/documents/submit`: Lưu tài liệu + công thức vào DB.
- `GET /api/v1/documents`: Xem danh sách tài liệu đã lưu.

## Ghi chú OCR

Service OCR hiện có cơ chế fallback an toàn:
- Nếu chưa cài `pix2tex`, hệ thống vẫn parse theo heuristic text trong PDF.
- Nếu bạn muốn dùng pix2tex thật, cài thêm thư viện và model vào backend.

