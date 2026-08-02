from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Library Management CRUD API")

class Book(BaseModel):
    id: int
    ten_sach: str
    tac_gia: str
    nam_xuat_ban: int
    so_luong: int
    
danh_sach_sach = [
    Book(id=1, ten_sach="Nhà Giả Kim", tac_gia="Paulo Coelho", nam_xuat_ban=1988, so_luong=5),
    Book(id=2, ten_sach="Dế Mèn Phiêu Lưu Ký", tac_gia="Tô Hoài", nam_xuat_ban=1941, so_luong=3),
    Book(id=3, ten_sach="Harry Potter", tac_gia="J.K. Rowling", nam_xuat_ban=1997, so_luong=7),
]


@app.post("/api/v1/books", response_model=Book)
def create_book(book: Book):
    danh_sach_sach.append(book)
    return book

@app.get("/api/v1/books", response_model=list[Book])
def get_books():
    return danh_sach_sach

@app.get("/api/v1/books/{book_id}", response_model=Book)
def get_book(book_id: int):
    for s in danh_sach_sach:
        if s.id == book_id:
            return s
    raise HTTPException(status_code=404, detail=f"Không tìm thấy sách với id: {book_id}")

@app.put("/api/v1/books/{book_id}", response_model=Book)
def update_book(book_id: int, book: Book):
    for idx, s in enumerate(danh_sach_sach):
        if s.id == book_id:
            danh_sach_sach[idx] = book
            return book
    raise HTTPException(status_code=404, detail=f"Không tìm thấy sách với id: {book_id}")

@app.delete("/api/v1/books/{book_id}", response_model=Book)
def delete_book(book_id: int):
    for idx, s in enumerate(danh_sach_sach):
        if s.id == book_id:
            deleted = danh_sach_sach.pop(idx)
            return deleted
    raise HTTPException(status_code=404, detail=f"Không tìm thấy sách với id: {book_id}")
