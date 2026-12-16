TITLE = 'Giới thiệu: vì sao lập trình?'
EN = 'Introduction (Why Program?)'
PHASE = 0
PRE = []

QUIZ = [
 dict(q="Which statement best describes the **CPU**?", ref='hw',
  o=["It is very fast but not smart; it keeps asking \"what next?\"",
     "It stores files permanently even when the power is off",
     "It understands the goal of the program and fixes mistakes",
     "It is slow but can store a very large amount of data"],
  a=0,
  x=["Đúng. CPU chạy hàng tỷ lệnh đơn giản mỗi giây nhưng không tự suy nghĩ, chỉ liên tục hỏi lệnh tiếp theo là gì.",
     "Sai. Lưu file lâu dài là việc của **secondary memory** (ổ cứng, USB), không phải CPU.",
     "Sai. CPU không hiểu mục đích của chương trình và không tự sửa lỗi; mọi \"thông minh\" là do lập trình viên viết.",
     "Sai. Mô tả \"chậm nhưng chứa nhiều\" là của secondary memory. CPU thì rất nhanh."]),
 dict(q="Which memory **loses its contents** when the computer is restarted?", ref='hw',
  o=["Main memory (RAM)", "Secondary memory (hard disk)", "A USB flash drive", "An SSD"],
  a=0,
  x=["Đúng. RAM chỉ giữ dữ liệu khi có điện, tắt máy hoặc khởi động lại là mất.",
     "Sai. Ổ cứng là secondary memory, giữ dữ liệu cho đến khi bị xoá.",
     "Sai. USB cũng là secondary memory, rút ra cắm lại vẫn còn file.",
     "Sai. SSD là ổ lưu trữ (secondary memory), không mất dữ liệu khi tắt máy."]),
 dict(q="What happens when you run a Python script that contains a **syntax error** on its last line?", ref='program',
  o=["Python reports a SyntaxError and runs none of the lines",
     "Python runs every line except the last one",
     "Python guesses what you meant and fixes the line",
     "Python runs the whole program and prints a warning at the end"],
  a=0,
  x=["Đúng. Python kiểm tra cú pháp cả file trước khi chạy, nên sai cú pháp ở đâu thì không dòng nào chạy.",
     "Sai. Đó là cách chạy khi gặp lỗi *lúc đang chạy* (runtime error, ví dụ ValueError), không phải syntax error.",
     "Sai. Python không đoán ý bạn. Slide nhấn mạnh: bạn phải học đúng ngôn ngữ của nó.",
     "Sai. Syntax error làm chương trình không chạy được chút nào, không phải chỉ là cảnh báo."]),
 dict(q="What does this script print?", code="x = 2\nprint(x)\nx = x + 2\nprint(x)", ref='flow', chk=True,
  o=["`2 4`", "`2 2`", "`4 4`", "`x x + 2`"],
  a=0,
  x=["Đúng. Dòng 2 in giá trị hiện tại là 2. Dòng 3 tính 2 + 2 = 4 rồi cất lại vào `x`. Dòng 4 in 4.",
     "Sai. Dòng `x = x + 2` đã đổi giá trị của `x` thành 4 trước khi in lần hai.",
     "Sai. Python chạy tuần tự: lúc dòng 2 chạy, `x` vẫn là 2, chưa phải 4.",
     "Sai. `print(x)` in **giá trị** của biến chứ không in chữ \"x\"."]),
 dict(q="Which of these **cannot** be used as a variable name because it is a reserved word?", ref='vocab',
  o=["`class`", "`klass`", "`Class_1`", "`print_count`"],
  a=0,
  x=["Đúng. `class` là reserved word dùng để định nghĩa class (bài 11), dùng làm tên biến sẽ bị SyntaxError.",
     "Sai. `klass` không phải reserved word, chỉ là một tên bình thường.",
     "Sai. `Class_1` khác `class` (chữ C hoa và có thêm `_1`); Python phân biệt hoa thường nên đây là tên hợp lệ.",
     "Sai. `print_count` hợp lệ. Nó chứa chữ print nhưng không trùng với reserved word nào."]),
 dict(q="What is the main difference between **interactive mode** and **script mode**?", ref='program',
  o=["Interactive mode runs one line at a time at the `>>>` prompt; script mode runs a whole `.py` file",
     "Interactive mode is faster at running long programs",
     "Script mode does not need the Python interpreter",
     "Interactive mode cannot use variables"],
  a=0,
  x=["Đúng. Interactive để thử nhanh vài dòng, script để chạy chương trình hoàn chỉnh được lưu trong file.",
     "Sai. Tốc độ chạy như nhau; khác nhau ở cách nhập code. Chương trình dài nên viết thành script.",
     "Sai. Cả hai chế độ đều cần Python interpreter để chạy code.",
     "Sai. Ở interactive mode vẫn dùng biến bình thường, ví dụ `>>> x = 1` rồi `>>> print(x)`."]),
 dict(q="Which **program flow** pattern does this code use?", code="n = 3\nwhile n > 0:\n    print(n)\n    n = n - 1", ref='flow',
  o=["Repeated", "Sequential only", "Conditional only", "None of the patterns"],
  a=0,
  x=["Đúng. `while` lặp lại nhóm lệnh thụt lề cho đến khi điều kiện sai: đây là luồng repeated.",
     "Sai. Có vòng `while` nên các dòng bên trong chạy nhiều lần, không chỉ chạy một lượt từ trên xuống.",
     "Sai. `while` có kiểm tra điều kiện, nhưng điểm chính là nó *quay lại* chạy nhiều lần. Conditional (`if`) chỉ chạy tối đa một lần.",
     "Sai. Mọi chương trình đều được ghép từ ba kiểu sequential, conditional, repeated."]),
 dict(q="What does this code print?", code="x = 5\nif x < 10:\n    print('Smaller')\nif x > 20:\n    print('Bigger')\nprint('Finis')", ref='flow', chk=True,
  o=["`Smaller Finis`", "`Smaller Bigger Finis`", "`Finis`", "`Smaller`"],
  a=0,
  x=["Đúng. 5 < 10 đúng nên in Smaller; 5 > 20 sai nên bỏ qua Bigger; dòng cuối không thụt lề nên luôn chạy.",
     "Sai. `x > 20` là sai (5 không lớn hơn 20) nên dòng in Bigger bị bỏ qua.",
     "Sai. `x < 10` đúng nên Smaller được in trước.",
     "Sai. `print('Finis')` không thụt lề, không thuộc khối `if` nào, nên luôn chạy."]),
 dict(q="In this code, what is the value of `n` **after** the loop finishes?", code="n = 5\nwhile n > 0:\n    n = n - 1\nprint(n)", ref='flow', chk=True,
  o=["`0`", "`1`", "`5`", "`-1`"],
  a=0,
  x=["Đúng. Vòng lặp dừng khi `n > 0` sai lần đầu tiên, tức là khi `n` vừa giảm xuống 0.",
     "Sai. Khi `n` là 1, điều kiện vẫn đúng nên vòng chạy thêm lần nữa và giảm `n` xuống 0.",
     "Sai. `n` bị giảm mỗi vòng, không thể giữ nguyên 5.",
     "Sai. Khi `n` bằng 0 thì `0 > 0` sai, vòng dừng ngay, không giảm tiếp xuống -1."]),
 dict(q="A touch screen on a phone is best described as:", ref='hw',
  o=["Both an input device and an output device", "Only an input device", "Only an output device", "Secondary memory"],
  a=0,
  x=["Đúng. Bạn chạm vào để nhập (input) và nó hiển thị hình ảnh (output).",
     "Sai. Màn hình cảm ứng còn hiển thị nội dung, tức là cũng là output.",
     "Sai. Màn hình cảm ứng nhận được thao tác chạm, tức là cũng là input.",
     "Sai. Secondary memory là nơi lưu trữ lâu dài như ổ cứng, không phải màn hình."]),
]

EX = [
 dict(title='Đếm ngược Blastoff', kind='fill', ref='flow',
  p="Điền vào chỗ `____` để chương trình in ra `5`, `4`, `3`, `2`, `1` (mỗi số một dòng) rồi in `Blastoff!`.",
  start="""n = 5
while n ____ 0:
    print(n)
    n = ____
print('Blastoff!')""",
  sol="""n = 5
while n > 0:
    print(n)
    n = n - 1
print('Blastoff!')""",
  hint="Vòng lặp chạy khi `n` còn lớn hơn 0. Mỗi vòng phải làm `n` nhỏ đi 1, nếu không sẽ lặp vô tận.",
  why="Điều kiện `n > 0` giữ vòng lặp chạy cho đến khi `n` về 0. Dòng `n = n - 1` cập nhật biến điều kiện; thiếu dòng này sẽ thành infinite loop.",
  tests=[dict(d='In đúng 5 4 3 2 1 Blastoff!', t="pass", has=['5\n4\n3\n2\n1\nBlastoff!'])]),
 dict(title='Sửa lỗi cú pháp', kind='fix', ref='vocab',
  p="Đoạn code dưới đây có **3 lỗi** khiến Python không chạy được. Hãy sửa để chương trình in ra `Diem: 8` rồi `Dat`.",
  start="""for = 8
print('Diem:', for)
if for >= 5
    print('Dat')""",
  sol="""diem = 8
print('Diem:', diem)
if diem >= 5:
    print('Dat')""",
  hint="`for` là reserved word, không được làm tên biến. Dòng `if` thiếu một ký tự ở cuối.",
  why="Ba lỗi: dùng reserved word `for` làm tên biến (hai chỗ dùng tên đó cũng phải đổi theo), và dòng `if` thiếu dấu `:` ở cuối.",
  tests=[dict(d='Chạy không lỗi và in Diem: 8', has=['Diem: 8']), dict(d='In Dat', has=['Dat'])]),
 dict(title='Ba kiểu luồng trong một chương trình', kind='write', ref='flow',
  p="""Viết chương trình có đủ ba kiểu luồng:

1. Gán `x = 3` rồi in `x` (tuần tự).
2. Nếu `x < 10` thì in `Smaller` (có điều kiện).
3. Dùng vòng `while` in các số từ `1` đến `x`, mỗi số một dòng (lặp lại).

Output mong muốn: `3`, `Smaller`, `1`, `2`, `3` (mỗi giá trị một dòng).""",
  start="""x = 3
# viết tiếp ở đây
""",
  sol="""x = 3
print(x)
if x < 10:
    print('Smaller')
i = 1
while i <= x:
    print(i)
    i = i + 1""",
  hint="Cần thêm một biến đếm, ví dụ `i = 1`, rồi `while i <= x:` và nhớ tăng `i` trong vòng lặp.",
  why="Biến `i` bắt đầu từ 1 và tăng 1 sau mỗi lần in. Khi `i` thành 4 thì `4 <= 3` sai nên vòng dừng.",
  tests=[dict(d='Output đúng: 3, Smaller, 1, 2, 3', has=['3\nSmaller\n1\n2\n3'])]),
]

GLOSS = [
 ('User', 'người dùng', 'Người dùng phần mềm có sẵn, không tự viết chương trình.', 'why'),
 ('Programmer', 'lập trình viên', 'Người viết chương trình, tạo ra công cụ mới cho máy tính.', 'why'),
 ('Hardware', 'phần cứng', 'Các bộ phận vật lý của máy tính: CPU, bộ nhớ, thiết bị nhập/xuất.', 'hw'),
 ('CPU (Central Processing Unit)', 'bộ xử lý trung tâm', 'Chạy từng lệnh của chương trình; rất nhanh nhưng không thông minh.', 'hw'),
 ('Main Memory (RAM)', 'bộ nhớ chính', 'Bộ nhớ nhanh, nhỏ, chứa chương trình đang chạy; mất dữ liệu khi tắt máy.', 'hw'),
 ('Secondary Memory', 'bộ nhớ phụ', 'Ổ cứng, SSD, USB: chậm hơn, lớn, lưu dữ liệu lâu dài.', 'hw'),
 ('Input / Output Device', 'thiết bị nhập / xuất', 'Đưa dữ liệu vào máy (bàn phím, chuột) / đưa kết quả ra (màn hình, loa).', 'hw'),
 ('Program', 'chương trình', 'Một chuỗi lệnh được lưu lại để máy thực hiện.', 'program'),
 ('Interpreter', 'trình thông dịch', 'Chương trình đọc code Python và chạy từng lệnh.', 'program'),
 ('Syntax error', 'lỗi cú pháp', 'Code viết sai ngữ pháp của Python; chương trình không chạy được.', 'program'),
 ('Interactive mode', 'chế độ tương tác', 'Gõ từng dòng sau dấu nhắc `>>>`, Python trả lời ngay.', 'program'),
 ('Script', 'tệp chương trình', 'File `.py` chứa nhiều dòng code, chạy cả file một lần.', 'program'),
 ('Reserved word (keyword)', 'từ khoá dành riêng', 'Từ Python giữ riêng cho cú pháp (`if`, `for`, `class`...), không được làm tên biến.', 'vocab'),
 ('Sequential', 'tuần tự', 'Luồng chạy từ trên xuống, từng dòng một.', 'flow'),
 ('Conditional', 'có điều kiện', 'Luồng có bước bị bỏ qua tuỳ điều kiện (`if`).', 'flow'),
 ('Repeated', 'lặp lại', 'Luồng chạy một nhóm lệnh nhiều lần (`while`, `for`).', 'flow'),
 ('PEP 8', 'hướng dẫn phong cách Python', 'Bộ quy tắc trình bày code chuẩn: thụt lề 4 dấu cách, dòng ngắn, đặt tên rõ ràng.', 'style'),
]

CHEAT = """
- **CPU**: nhanh, không thông minh, hỏi "what next?". **RAM**: nhanh, nhỏ, mất khi tắt máy. **Secondary memory**: chậm, lớn, lưu lâu dài.
- Sai cú pháp → `SyntaxError`, **không dòng nào chạy**.
- Interactive `>>>` (thử nhanh) và script `.py` (chương trình thật).
- Reserved words (`if for while def class True None`...) không làm tên biến.
- Ba luồng: sequential, conditional (`if`), repeated (`while`/`for`).
"""
