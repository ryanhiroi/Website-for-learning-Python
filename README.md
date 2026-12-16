# Website for learning Python

Một trang web tự học Python bằng tiếng Việt, giữ nguyên thuật ngữ tiếng Anh. Toàn bộ trang là một file `index.html`, mở bằng trình duyệt là dùng được ngay, không cần cài đặt gì.

## Trong web có gì

- **14 bài giảng**, từ nền tảng đến nâng cao: biến, rẽ nhánh, hàm, vòng lặp, chuỗi, regex, list, dictionary, tuple, OOP, kế thừa và đóng gói, đọc/ghi file, API và Flask. Mỗi bài có ví dụ đời thường, ví dụ làm từng bước, lỗi hay gặp, hộp "Cần nhớ", bảng so sánh và câu tự kiểm tra.
- **Chạy Python ngay trong trình duyệt** (nhờ [Pyodide](https://pyodide.org)): gần 190 đoạn code ví dụ có nút "Chạy thử" và cho sửa code.
- **65 bài luyện code** (điền code, sửa lỗi, viết code), có tự chấm bằng test, gợi ý và lời giải mẫu.
- **152 câu trắc nghiệm** có giải thích cho từng lựa chọn, cùng một đề tổng hợp 40 câu và nút làm lại các câu sai.
- **Bản đồ kiến thức** tương tác, **bảng thuật ngữ** có tìm kiếm và flashcard, và **cheat sheet**.
- Chế độ sáng/tối, dùng tốt trên điện thoại, tiến độ học lưu ngay trong trình duyệt.

## Cấu trúc

- `index.html`: trang web hoàn chỉnh.
- `site-src/`: mã nguồn để build trang (bài giảng, câu hỏi, bài tập, khung giao diện). Chạy `python3 site-src/build.py` để tạo lại `index.html`, và `python3 site-src/verify.py` để kiểm tra đáp án và lời giải.

Một phần ví dụ dựa trên *Python for Everybody* (py4e.com) và *Python Crash Course* (Eric Matthes).

---

Co-authored with [Claude](https://claude.ai) (Anthropic).
