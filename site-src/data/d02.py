TITLE = 'Biến, biểu thức và câu lệnh'
EN = 'Variables, Expressions and Statements'
PHASE = 0
PRE = ['l01']

QUIZ = [
 dict(q="What is the value of this expression?", code="print(1 + 2 ** 3 / 4 * 5)", ref='prec', chk=True,
  o=["`11.0`", "`11`", "`33.75`", "`8.5`"], a=0,
  x=["Đúng. `2 ** 3` = 8 trước, rồi `8 / 4` = 2.0, `2.0 * 5` = 10.0, cuối cùng `1 + 10.0` = 11.0.",
     "Sai. Kết quả đúng là 11 nhưng là **float** `11.0`, vì phép `/` luôn trả về float trong Python 3.",
     "Sai. Đây là kết quả nếu tính từ trái sang phải mà bỏ qua thứ tự ưu tiên: (1 + 2) ** 3 / 4 * 5.",
     "Sai. Có thể bạn đã tính `*` trước `/`. Hai phép này ngang hàng nên phải tính từ trái sang phải."]),
 dict(q="What does `type(input('Age: '))` return if the user types `20`?", ref='input',
  o=["`<class 'str'>`", "`<class 'int'>`", "`<class 'float'>`", "It raises a TypeError"], a=0,
  x=["Đúng. `input()` luôn trả về string, dù người dùng gõ chữ số.",
     "Sai. Python không tự đoán đó là số. Muốn có int phải viết `int(input(...))`.",
     "Sai. Không có chuyển đổi nào xảy ra, kết quả vẫn là chuỗi `'20'`.",
     "Sai. Gọi `type()` trên một chuỗi hoàn toàn hợp lệ, không có lỗi gì."]),
 dict(q="Which of the following is a **valid** variable name?", ref='var',
  o=["`_speed`", "`2spam`", "`var.12`", "`my-name`"], a=0,
  x=["Đúng. Bắt đầu bằng dấu gạch dưới và chỉ chứa chữ là hợp lệ.",
     "Sai. Tên biến không được bắt đầu bằng chữ số.",
     "Sai. Dấu chấm không được phép trong tên biến (dấu chấm dùng để gọi method).",
     "Sai. Dấu gạch ngang `-` bị hiểu là phép trừ `my - name`."]),
 dict(q="What does this code print?", code="print(23 % 5, 23 // 5)", ref='ops', chk=True,
  o=["`3 4`", "`4 3`", "`4.6 4`", "`0.23 4`"], a=0,
  x=["Đúng. 23 = 5 × 4 + 3, nên phần dư `%` là 3 và phần nguyên `//` là 4.",
     "Sai. Bạn đảo ngược hai toán tử: `%` là số dư (3), `//` là thương nguyên (4).",
     "Sai. 4.6 là kết quả của `23 / 5`, không phải `23 % 5`.",
     "Sai. `%` không phải phần trăm, nó là phép chia lấy dư."]),
 dict(q="What happens when this code runs?", code="sval = '123'\nprint(sval + 1)", ref='type', chk=True,
  o=["`TypeError`", "`124`", "`1231`", "`ValueError`"], a=0,
  x=["Đúng. `sval` là chuỗi, `1` là số; dùng `+` trộn hai kiểu này sẽ báo TypeError.",
     "Sai. Muốn ra 124 phải chuyển trước: `int(sval) + 1`.",
     "Sai. Muốn nối thành '1231' phải viết `sval + '1'` hoặc `sval + str(1)`.",
     "Sai. ValueError xảy ra khi ép một chuỗi không phải số, ví dụ `int('abc')`. Ở đây lỗi là do trộn kiểu."]),
 dict(q="What is printed?", code="x = 5\nx = x * 2\nx = x + 1\nprint(x)", ref='assign', chk=True,
  o=["`11`", "`5`", "`10`", "`16`"], a=0,
  x=["Đúng. x = 5, rồi 5 × 2 = 10, rồi 10 + 1 = 11. Mỗi dòng dùng giá trị hiện tại của x.",
     "Sai. Các dòng gán sau đã thay đổi giá trị ban đầu 5.",
     "Sai. Bạn quên dòng `x = x + 1` chạy sau dòng nhân.",
     "Sai. Có thể bạn đã tính (5 + 1) × ... Python chạy tuần tự: nhân trước rồi mới cộng."]),
 dict(q="What does `int(3.99)` return?", code="print(int(3.99))", ref='type', chk=True,
  o=["`3`", "`4`", "`3.99`", "`ValueError`"], a=0,
  x=["Đúng. `int()` cắt bỏ phần thập phân (truncate), không làm tròn.",
     "Sai. `int()` không làm tròn lên. Muốn làm tròn dùng `round(3.99)`.",
     "Sai. `int()` luôn trả về số nguyên, không giữ phần thập phân.",
     "Sai. Ép float sang int là hợp lệ. ValueError chỉ xảy ra với chuỗi không phải số như `int('3.99')`."]),
 dict(q="What is the output of `print(2 ** 3 ** 2)`?", code="print(2 ** 3 ** 2)", ref='prec', chk=True,
  o=["`512`", "`64`", "`12`", "`36`"], a=0,
  x=["Đúng. `**` tính từ phải sang trái: `3 ** 2` = 9 trước, rồi `2 ** 9` = 512.",
     "Sai. 64 là kết quả nếu tính từ trái sang phải `(2 ** 3) ** 2`. Riêng `**` thì ngược lại.",
     "Sai. `**` là luỹ thừa, không phải nhân.",
     "Sai. Không có cách đọc hợp lệ nào cho ra 36."]),
 dict(q="Fill in the blank so the program prints `Pay: 375.0` when the user enters `37.5` and `10`:", code="hours = ____(input('Enter Hours: '))\nrate = float(input('Enter Rate: '))\nprint('Pay:', hours * rate)", ref='input',
  o=["`float`", "`str`", "`int`", "`print`"], a=0,
  x=["Đúng. `float` chuyển chuỗi `'37.5'` thành số `37.5`, nhân với 10.0 ra 375.0.",
     "Sai. `str` giữ nguyên là chuỗi; nhân chuỗi với float sẽ báo TypeError.",
     "Sai. `int('37.5')` báo ValueError vì chuỗi có dấu chấm thập phân không phải số nguyên. Số giờ có thể lẻ nên phải dùng `float`.",
     "Sai. `print` in ra màn hình và trả về `None`, không chuyển đổi kiểu."]),
 dict(q="Which line prints exactly `Total: 15`?", code="total = 15", ref='print',
  o=["`print(f'Total: {total}')`", "`print('Total: ' + total)`", "`print('Total: {total}')`", "`print('Total:' + str(total))`"], a=0,
  x=["Đúng. f-string thay `{total}` bằng giá trị 15.",
     "Sai. Nối chuỗi với int bằng `+` sẽ báo TypeError.",
     "Sai. Thiếu chữ `f` nên Python in nguyên văn `Total: {total}`.",
     "Sai. Chạy được nhưng in `Total:15`, thiếu dấu cách sau dấu hai chấm. `+` không tự chèn dấu cách như dấu phẩy trong print."]),
]

EX = [
 dict(title='Tính lương (Pay)', kind='write', ref='input',
  p="Viết chương trình nhập số giờ làm (`Enter Hours: `) và lương mỗi giờ (`Enter Rate: `), rồi in ra `Pay:` kèm tổng lương. Ví dụ nhập `35` và `2.75` thì in `Pay: 96.25`.",
  start="# Nhập hours và rate, in ra Pay\n",
  sol="""hours = float(input('Enter Hours: '))
rate = float(input('Enter Rate: '))
pay = hours * rate
print('Pay:', pay)""",
  hint="Nhớ: `input()` trả về chuỗi, cần bọc `float(...)` để nhân được.",
  why="Hai lần `float(input(...))` cho hai số thực, nhân lại rồi in bằng `print('Pay:', pay)`. Dấu phẩy trong print tự chèn dấu cách.",
  tests=[dict(d='35 giờ, 2.75/giờ → Pay: 96.25', **{'in': ['35', '2.75']}, has=['Pay: 96.25']),
         dict(d='10 giờ, 15/giờ → Pay: 150.0', **{'in': ['10', '15']}, has=['Pay: 150.0']),
         dict(d='Chấp nhận số giờ lẻ 37.5 và 10', **{'in': ['37.5', '10']}, has=['Pay: 375.0'])]),
 dict(title='Đổi phút ra giờ và phút', kind='fill', ref='ops',
  p="Điền vào chỗ trống để chương trình đổi số phút nhập vào ra giờ và phút. Ví dụ nhập `135` thì in `2 gio 15 phut`.",
  start="""minutes = int(input('Minutes: '))
hours = minutes ____ 60
left = minutes ____ 60
print(hours, 'gio', left, 'phut')""",
  sol="""minutes = int(input('Minutes: '))
hours = minutes // 60
left = minutes % 60
print(hours, 'gio', left, 'phut')""",
  hint="Số giờ là phần nguyên của phép chia cho 60; số phút còn lại là phần dư.",
  why="`//` lấy phần nguyên (135 // 60 = 2), `%` lấy phần dư (135 % 60 = 15).",
  tests=[dict(d='135 phút → 2 gio 15 phut', **{'in': ['135']}, has=['2 gio 15 phut']),
         dict(d='59 phút → 0 gio 59 phut', **{'in': ['59']}, has=['0 gio 59 phut']),
         dict(d='240 phút → 4 gio 0 phut', **{'in': ['240']}, has=['4 gio 0 phut'])]),
 dict(title='Sửa lỗi tầng châu Âu', kind='fix', ref='input',
  p="Chương trình đổi tầng châu Âu sang tầng Mỹ (cộng thêm 1) đang bị lỗi khi chạy. Hãy sửa để nhập `0` thì in `US floor 1`.",
  start="""inp = input('Europe floor? ')
usf = inp + 1
print('US floor', usf)""",
  sol="""inp = input('Europe floor? ')
usf = int(inp) + 1
print('US floor', usf)""",
  hint="Bấm Chạy thử để xem lỗi. `inp` có kiểu gì?",
  why="`input()` trả về chuỗi `'0'`; cộng chuỗi với số báo TypeError. Phải `int(inp)` trước.",
  tests=[dict(d='Nhập 0 → US floor 1', **{'in': ['0']}, has=['US floor 1']),
         dict(d='Nhập 5 → US floor 6', **{'in': ['5']}, has=['US floor 6'])]),
 dict(title='Đổi độ C sang độ F', kind='write', ref='type',
  p="Viết chương trình nhập nhiệt độ độ C (`Celsius: `), đổi sang độ F theo công thức F = C × 9 / 5 + 32, rồi in ra dạng `Fahrenheit: 212.0`.",
  start="",
  sol="""c = float(input('Celsius: '))
f = c * 9 / 5 + 32
print('Fahrenheit:', f)""",
  hint="Dùng `float()` cho nhiệt độ. Thứ tự ưu tiên: nhân chia trước, cộng sau, nên không cần ngoặc.",
  why="`c * 9 / 5` được tính trước (trái sang phải), rồi mới `+ 32`. Kết quả là float vì có phép `/`.",
  tests=[dict(d='100 → 212.0', **{'in': ['100']}, has=['Fahrenheit: 212.0']),
         dict(d='0 → 32.0', **{'in': ['0']}, has=['Fahrenheit: 32.0']),
         dict(d='-40 → -40.0', **{'in': ['-40']}, has=['Fahrenheit: -40.0'])]),
 dict(title='Lời chào bằng f-string', kind='fill', ref='print',
  p="Điền vào chỗ trống để chương trình nhập tên và tuổi, rồi in đúng dạng `Xin chao Ryan, nam sau ban 21 tuoi` (khi nhập `Ryan` và `20`).",
  start="""name = input('Ten: ')
age = ____(input('Tuoi: '))
print(____"Xin chao {name}, nam sau ban {____} tuoi")""",
  sol="""name = input('Ten: ')
age = int(input('Tuoi: '))
print(f"Xin chao {name}, nam sau ban {age + 1} tuoi")""",
  hint="Tuổi cần là số để cộng 1. f-string cần chữ `f` trước dấu nháy, và trong `{}` có thể viết biểu thức.",
  why="`int()` chuyển tuổi thành số; trong f-string, `{age + 1}` được tính rồi chèn vào câu.",
  tests=[dict(d='Ryan, 20 → ... nam sau ban 21 tuoi', **{'in': ['Ryan', '20']}, has=['Xin chao Ryan, nam sau ban 21 tuoi']),
         dict(d='An, 17 → ... 18 tuoi', **{'in': ['An', '17']}, has=['Xin chao An, nam sau ban 18 tuoi'])]),
]

GLOSS = [
 ('Constant (literal)', 'hằng', 'Giá trị cố định viết thẳng trong code, như `123` hay `\'Hello\'`.', 'var'),
 ('Variable', 'biến', 'Tên dán lên một giá trị trong bộ nhớ, có thể gán đè.', 'var'),
 ('Mnemonic name', 'tên gợi nhớ', 'Tên biến nói lên ý nghĩa của nó, như `hours`, `rate`.', 'var'),
 ('NameError', 'lỗi tên chưa định nghĩa', 'Dùng biến/hàm chưa được tạo, hoặc gõ sai tên.', 'var'),
 ('Traceback', 'thông báo lỗi', 'Thông báo Python in ra khi có lỗi: dòng cuối là loại lỗi, phía trên là vị trí.', 'var'),
 ('Assignment statement', 'câu lệnh gán', 'Dùng `=`: tính vế phải rồi cất kết quả vào biến vế trái.', 'assign'),
 ('Expression', 'biểu thức', 'Thứ tính ra được một giá trị, như `hours * rate`.', 'assign'),
 ('Operator', 'toán tử', 'Ký hiệu cho phép tính: `+ - * / // % **`.', 'ops'),
 ('Modulo / remainder (%)', 'chia lấy dư', '`a % b` cho số dư khi chia a cho b.', 'ops'),
 ('Floor division (//)', 'chia lấy phần nguyên', '`9 // 2` = 4.', 'ops'),
 ('Operator precedence', 'thứ tự ưu tiên toán tử', 'Ngoặc → `**` → `* / // %` → `+ -`, cùng mức trái sang phải.', 'prec'),
 ('Type', 'kiểu dữ liệu', 'Loại của một giá trị: `int`, `float`, `str`...', 'type'),
 ('Integer (int)', 'số nguyên', 'Số không có phần thập phân.', 'type'),
 ('Float', 'số thực', 'Số có phần thập phân, như `98.6` hay `14.0`.', 'type'),
 ('String (str)', 'chuỗi', 'Dãy ký tự trong dấu nháy.', 'type'),
 ('Concatenate', 'nối chuỗi', 'Ghép hai chuỗi bằng `+`.', 'type'),
 ('Type conversion', 'chuyển đổi kiểu', 'Đổi kiểu bằng `int()`, `float()`, `str()`.', 'type'),
 ('TypeError', 'lỗi sai kiểu', 'Dùng toán tử với kiểu không phù hợp, như `\'5\' + 1`.', 'type'),
 ('ValueError', 'lỗi giá trị', 'Giá trị không chuyển đổi được, như `int(\'hello\')`.', 'type'),
 ('Prompt', 'lời nhắc', 'Chuỗi hiện ra khi `input()` chờ người dùng gõ.', 'input'),
 ('f-string', 'chuỗi định dạng', 'Chuỗi có chữ `f` phía trước, thay `{biến}` bằng giá trị.', 'print'),
 ('Comment', 'chú thích', 'Phần sau `#`, Python bỏ qua.', 'print'),
]

CHEAT = """
- Tên biến: chữ/`_` đầu, chữ-số-`_`, phân biệt hoa thường. `x = x + 1` là tăng 1.
- `/` luôn ra float · `//` phần nguyên · `%` số dư · `**` luỹ thừa (phải sang trái).
- Ưu tiên: `()` → `**` → `* / // %` → `+ -`. `1 + 2 ** 3 / 4 * 5` = `11.0`.
- `'5' + 1` → TypeError · `int('abc')` → ValueError · `int(3.99)` = 3.
- `input()` **luôn trả về str**:

```py
hours = float(input('Enter Hours: '))
print(f'Pay: {hours * rate}')
```
"""
