

# 📚 Book Management API
### Một hệ thống quản lý sách hiện đại xây dựng trên nền tảng FastAPI

![Python](https://img.shields.io/badge/python-3.10+-blue.svg?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.100.0+-05998b.svg?style=for-the-badge&logo=fastapi&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white)
![Pydantic](https://img.shields.io/badge/Pydantic-E92063?style=for-the-badge&logo=pydantic&logoColor=white)


---

## 📖 Giới thiệu
Dự án này cung cấp một API mạnh mẽ để quản lý thư viện sách cá nhân hoặc hệ thống lưu trữ nhỏ. [cite_start]Được thiết kế theo mô hình phân lớp (Layered Architecture), mã nguồn đảm bảo tính dễ đọc, bảo trì và mở rộng cao[cite: 63, 66].

## ✨ Tính năng chính
* 🚀 **Hiệu năng cao**: Tận dụng sức mạnh xử lý không đồng bộ (Asynchronous) của FastAPI.
* 🛠 **CRUD hoàn chỉnh**: Quản lý toàn diện vòng đời của một cuốn sách (Thêm, Xóa, Sửa, Truy vấn).
* 🛡 **Xác thực dữ liệu**: Sử dụng Pydantic Schemas để đảm bảo mọi dữ liệu đầu vào đều hợp lệ.
* 📂 **Cơ sở dữ liệu ổn định**: Sử dụng SQLite làm giải pháp lưu trữ nhanh chóng và tiện lợi.
* ⚠️ **Xử lý lỗi thông minh**: Hệ thống Exception tùy chỉnh giúp phản hồi mã lỗi HTTP chính xác.

## 🛠 Công nghệ sử dụng
* **Framework**: [FastAPI](https://fastapi.tiangolo.com/) 
* **ORM**: [SQLAlchemy](https://www.sqlalchemy.org/) 
* **Validation**: [Pydantic](https://docs.pydantic.dev/) 
* **Database**: [SQLite](https://sqlite.org/) 

## 📂 Cấu trúc dự án
Mã nguồn được tổ chức theo module chuyên biệt:
```bash
book_management_api/
├── 📂 app/
│   ├── 📄 main.py         # Điểm khởi chạy ứng dụng 
│   ├── 📄 db.py           # Kết nối Database [cite: 61]
│   ├── 📄 models.py       # Định nghĩa bảng SQLite [cite: 65]
│   ├── 📄 schemas.py      # Pydantic Models (Validation) [cite: 67]
│   ├── 📄 crud.py         # Logic nghiệp vụ DB [cite: 59]
│   ├── 📄 routers.py      # Định nghĩa các Route API [cite: 66]
│   └── 📄 exceptions.py   # Quản lý lỗi tùy chỉnh [cite: 62]
└── 📄 books.db            # Cơ sở dữ liệu [cite: 85]
```
## 🚀 Cài đặt dự án
1. Clone dự án:
```bash
git clone [https://github.com/username/book-management-api.git](https://github.com/username/book-management-api.git)
```
2. Cài đặt thư viện:
```bash
pip install -r requirements.txt
```
3. Chạy Server:
```bash
uvicorn app.main:app --reload
```


## 📡 Danh sách API Endpoints

Dưới đây là các đường dẫn API được cung cấp để tương tác với hệ thống quản lý sách:

| Phương thức | Endpoint | Chức năng | Trạng thái |
| :---: | :--- | :--- | :---: |
| 🟢 **GET** | `/books/` | Lấy toàn bộ danh sách sách | `200` |
| 🔵 **POST** | `/books/` | Tạo một cuốn sách mới | `201` |
| 🟡 **GET** | `/books/{id}` | Lấy thông tin chi tiết một cuốn sách | `200/404` |
| 🟠 **PUT** | `/books/{id}` | Cập nhật thông tin cuốn sách | `200` |
| 🔴 **DELETE** | `/books/{id}` | Xóa cuốn sách khỏi hệ thống | `204` |

> **Lưu ý:** Tất cả các yêu cầu và phản hồi đều sử dụng định dạng dữ liệu **JSON**.
