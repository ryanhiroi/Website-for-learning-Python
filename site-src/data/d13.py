TITLE = 'Đọc và ghi file'
EN = 'Files'
PHASE = 4
PRE = ['l05', 'l06', 'l03']

QUIZ = [
 dict(q="What does `open('mbox.txt')` return?", ref='open',
  o=["A file handle used to work with the file", "The whole content of the file as a string", "A list of lines", "The number of lines in the file"], a=0,
  x=["Đúng. `open()` chỉ trả về file handle; chưa đọc nội dung.",
     "Sai. Muốn có cả nội dung thành một chuỗi phải gọi `fhand.read()`.",
     "Sai. Handle duyệt được như dãy dòng, nhưng bản thân nó không phải list.",
     "Sai. Muốn đếm dòng phải tự duyệt và đếm."]),
 dict(q="What is printed?", code="stuff = 'X\\nY'\nprint(len(stuff))", ref='what', chk=True,
  o=["`3`", "`4`", "`2`", "`5`"], a=0,
  x=["Đúng. `\\n` là **một** ký tự: X, newline, Y.",
     "Sai. `\\n` không phải hai ký tự.",
     "Sai. Ký tự newline cũng được đếm.",
     "Sai. Chuỗi chỉ có ba ký tự."]),
 dict(q="Why does this code print blank lines between the results?", code="fhand = open('mbox-short.txt')\nfor line in fhand:\n    if line.startswith('From:'):\n        print(line)", ref='rstrip',
  o=["Each line already ends with `\\n`, and `print()` adds another one", "`startswith` adds a newline", "The file has empty lines between every `From:` line", "`open()` doubles every newline"], a=0,
  x=["Đúng. Hai lần xuống dòng tạo ra một dòng trống; sửa bằng `line = line.rstrip()`.",
     "Sai. `startswith` chỉ trả True/False, không đổi chuỗi.",
     "Sai. Các dòng `From:` không nằm sát nhau, nhưng dòng trống trong output là do `\\n` thừa.",
     "Sai. `open()` không thay đổi nội dung file."]),
 dict(q="What happens when you open a file in mode `'w'` that already contains data?", ref='write',
  o=["Its old content is erased before writing", "New text is added to the end", "Python raises an error", "The file is opened read-only"], a=0,
  x=["Đúng. Mode `'w'` xoá sạch nội dung cũ.",
     "Sai. Thêm vào cuối là mode `'a'` (append), không phải `'w'`.",
     "Sai. Mở file đã tồn tại bằng `'w'` không báo lỗi; nó ghi đè.",
     "Sai. Chỉ đọc là mode `'r'`."]),
 dict(q="What happens here (the file does not exist)?", code="fhand = open('stuff.txt')", ref='open', chk=True,
  o=["`FileNotFoundError`", "`None`", "`ValueError`", "An empty file handle"], a=0,
  x=["Đúng. Mở file không tồn tại để đọc báo FileNotFoundError.",
     "Sai. `open()` không trả None khi thất bại; nó báo lỗi.",
     "Sai. ValueError dành cho giá trị không hợp lệ như `int('abc')`.",
     "Sai. Mode đọc không tự tạo file."]),
 dict(q="What is printed?", code="fhand = open('mbox-short.txt')\ncount = 0\nfor line in fhand:\n    if line.startswith('From '):\n        count = count + 1\nprint(count)", ref='search', chk=True,
  o=["`8`", "`16`", "`0`", "`104`"], a=0,
  x=["Đúng. Mỗi email có đúng một dòng `From ` (có dấu cách); file mẫu có 8 email.",
     "Sai. 16 là khi đếm cả dòng `From:`; ở đây có dấu cách nên `From:` không khớp.",
     "Sai. Có 8 dòng bắt đầu bằng `From `.",
     "Sai. 104 là tổng số dòng của file."]),
 dict(q="What is printed?", code="fhand = open('romeo.txt')\na = fhand.read()\nb = fhand.read()\nprint(len(b))", ref='loop', chk=True,
  o=["`0`", "`167`", "`4`", "`None`"], a=0,
  x=["Đúng. Lần `read()` đầu đã đọc tới cuối file; lần hai không còn gì nên trả chuỗi rỗng.",
     "Sai. 167 là `len(a)`, độ dài khi đọc lần đầu.",
     "Sai. 4 là số dòng, không phải độ dài lần đọc thứ hai.",
     "Sai. `read()` ở cuối file trả chuỗi rỗng `''`, có độ dài 0."]),
 dict(q="Why is `quit()` used in the `except` block?", code="try:\n    fhand = open(fname)\nexcept:\n    print('File cannot be opened:', fname)\n    quit()\nfor line in fhand:\n    ...", ref='name',
  o=["To stop the program so it doesn't use an undefined `fhand`", "To close the file", "To retry opening the file", "To print the error message"], a=0,
  x=["Đúng. Nếu không dừng, vòng `for` sẽ dùng `fhand` chưa được gán và báo NameError.",
     "Sai. File chưa mở được nên không có gì để đóng.",
     "Sai. `quit()` không thử lại gì cả.",
     "Sai. Thông báo đã được in bởi dòng `print` phía trên."]),
 dict(q="Which line selects lines containing `@uct.ac.za` **anywhere**?", ref='search',
  o=["`if not '@uct.ac.za' in line: continue`", "`if not line.startswith('@uct.ac.za'): continue`", "`if line == '@uct.ac.za': continue`", "`if '@uct.ac.za' in line: continue`"], a=0,
  x=["Đúng. Bỏ qua dòng nào **không** chứa chuỗi, nên chỉ những dòng chứa nó được xử lý.",
     "Sai. `startswith` chỉ xét đầu dòng.",
     "Sai. `==` so cả dòng, gần như không bao giờ bằng nhau.",
     "Sai. Điều kiện bị ngược: dòng này bỏ qua chính những dòng cần tìm."]),
 dict(q="What does `json.loads('[1, 2, 3]')` return?", code="import json\nx = json.loads('[1, 2, 3]')\nprint(type(x).__name__, x[0] + x[2])", ref='json', chk=True,
  o=["`list 4`", "`str 4`", "`str 13`", "`list 13`"], a=0,
  x=["Đúng. `loads` biến chuỗi JSON thành object Python (ở đây là list), nên `x[0] + x[2] = 1 + 3`.",
     "Sai. Kết quả không còn là chuỗi sau khi `loads`.",
     "Sai. Nếu là chuỗi thì `x[0] + x[2]` sẽ là `'[' + '2'`, không phải `'13'`.",
     "Sai. Phần tử là số nên phép cộng ra 4, không phải nối chuỗi."]),
]

EX = [
 dict(title='Trung bình spam confidence', kind='write', ref='search',
  p="""Hỏi tên file bằng `input('Enter file name: ')`. Nếu mở không được thì in `File cannot be opened: <tên>` và dừng bằng `quit()`.

Ngược lại, tính trung bình các số ở dòng `X-DSPAM-Confidence:` (dùng `find` và slicing, không dùng regex) và in `Average spam confidence: ...`. (Bài tập 7.2 của py4e.)""",
  start="fname = input('Enter file name: ')\n",
  sol="""fname = input('Enter file name: ')
try:
    fhand = open(fname)
except:
    print('File cannot be opened:', fname)
    quit()

count = 0
total = 0
for line in fhand:
    line = line.rstrip()
    if not line.startswith('X-DSPAM-Confidence:'):
        continue
    pos = line.find(':')
    total = total + float(line[pos + 1:].strip())
    count = count + 1
print('Average spam confidence:', total / count)""",
  hint="Mẫu: `try: open` / `except: print; quit()`. Trong vòng lặp: `rstrip`, lọc bằng `continue`, `find(':')`, `float(...)`.",
  why="Kết hợp xử lý lỗi mở file, mẫu lọc dòng và mẫu cộng/đếm.",
  tests=[dict(d='mbox-short.txt → trung bình 0.7372...', **{'in': ['mbox-short.txt']}, has=['Average spam confidence: 0.737']),
         dict(d='Tên file sai → thông báo và dừng', **{'in': ['na na boo boo']}, has=['File cannot be opened: na na boo boo'], **{'not': ['Traceback', 'Average']})]),
 dict(title='In email viết hoa', kind='write', ref='rstrip',
  p="Đọc `romeo.txt` và in **từng dòng viết hoa toàn bộ**, không có dòng trống xen kẽ. Dòng đầu phải là `BUT SOFT WHAT LIGHT THROUGH YONDER WINDOW BREAKS`. (Bài tập 7.1 của py4e.)",
  start="fhand = open('romeo.txt')\nfor line in fhand:\n    print(line.upper())\n",
  sol="""fhand = open('romeo.txt')
for line in fhand:
    line = line.rstrip()
    print(line.upper())""",
  hint="Mỗi dòng đã có `\\n` cuối, `print` thêm `\\n` nữa.",
  why="`rstrip()` bỏ `\\n` trước khi in.",
  tests=[dict(d='4 dòng viết hoa liền nhau', has=['BUT SOFT WHAT LIGHT THROUGH YONDER WINDOW BREAKS\nIT IS THE EAST AND JULIET IS THE SUN']),
         dict(d='Không có dòng trống xen kẽ', t="assert '\\n\\n' not in _OUT, 'Output còn dòng trống: nhớ rstrip()'")]),
 dict(title='Đếm dòng Subject', kind='fill', ref='name',
  p="Điền vào chỗ trống để chương trình đếm số dòng bắt đầu bằng `Subject:` trong file người dùng nhập, rồi in `There were 8 subject lines in mbox-short.txt`.",
  start="""fname = input('Enter the file name: ')
fhand = ____
count = 0
for line in ____:
    if line.____('Subject:'):
        count = count + 1
print('There were', count, 'subject lines in', fname)""",
  sol="""fname = input('Enter the file name: ')
fhand = open(fname)
count = 0
for line in fhand:
    if line.startswith('Subject:'):
        count = count + 1
print('There were', count, 'subject lines in', fname)""",
  hint="Mở file bằng `open(fname)`, duyệt handle, kiểm tra đầu dòng bằng `startswith`.",
  why="File handle là dãy các dòng; mẫu đếm áp dụng trực tiếp.",
  tests=[dict(d='mbox-short.txt → 8', **{'in': ['mbox-short.txt']}, has=['There were 8 subject lines in mbox-short.txt'])]),
 dict(title='Ghi file và đọc lại', kind='write', ref='write',
  p="Viết hàm `save_lines(fname, lines)` ghi từng chuỗi trong list `lines` vào file `fname`, **mỗi chuỗi một dòng**. Sau đó viết hàm `load_lines(fname)` trả về **list các dòng không kèm `\\n`**. Ví dụ `save_lines('a.txt', ['x', 'y'])` rồi `load_lines('a.txt')` trả về `['x', 'y']`.",
  start="def save_lines(fname, lines):\n    pass\n\ndef load_lines(fname):\n    pass\n",
  sol="""def save_lines(fname, lines):
    fout = open(fname, 'w')
    for line in lines:
        fout.write(line + '\\n')
    fout.close()

def load_lines(fname):
    result = []
    for line in open(fname):
        result.append(line.rstrip())
    return result""",
  hint="Mở bằng mode `'w'`, `write(line + '\\n')`, nhớ `close()`. Khi đọc, `rstrip()` từng dòng.",
  why="`write()` không tự thêm newline; khi đọc lại phải bỏ newline bằng `rstrip()`.",
  tests=[dict(d="Ghi rồi đọc lại ['x', 'y']", t="save_lines('a.txt', ['x', 'y'])\nr = load_lines('a.txt')\nassert r == ['x', 'y'], f'load_lines trả về {r!r}'"),
         dict(d='File có đúng nội dung x\\ny\\n', t="save_lines('b.txt', ['x', 'y'])\nc = open('b.txt').read()\nassert c == 'x\\ny\\n', f'nội dung file: {c!r}'"),
         dict(d="Ghi đè nội dung cũ (mode 'w')", t="save_lines('c.txt', ['1', '2', '3'])\nsave_lines('c.txt', ['z'])\nassert load_lines('c.txt') == ['z']")]),
 dict(title='Lưu và nạp dữ liệu bằng json', kind='fix', ref='json',
  p="Chương trình lưu một dictionary điểm số vào `scores.json` rồi đọc lại và in điểm của `lan`. Code hiện báo lỗi. Hãy sửa để in ra `9`.",
  start="""import json
from pathlib import Path

scores = {'lan': 9, 'minh': 7}
path = Path('scores.json')
path.write_text(scores)

data = path.read_text()
print(data['lan'])""",
  sol="""import json
from pathlib import Path

scores = {'lan': 9, 'minh': 7}
path = Path('scores.json')
path.write_text(json.dumps(scores))

data = json.loads(path.read_text())
print(data['lan'])""",
  hint="`write_text` chỉ nhận chuỗi. `read_text` trả chuỗi, không phải dictionary.",
  why="`json.dumps` biến dict thành chuỗi để ghi; `json.loads` biến chuỗi đọc được trở lại thành dict.",
  tests=[dict(d='In 9', has=['9']),
         dict(d='File chứa JSON hợp lệ', t="import json\nassert json.loads(open('scores.json').read()) == {'lan': 9, 'minh': 7}")]),
]

GLOSS = [
 ('Secondary memory', 'bộ nhớ phụ', 'Ổ cứng/SSD: chậm nhưng giữ dữ liệu khi tắt máy.', 'what'),
 ('Text file', 'tệp văn bản', 'File gồm một dãy các dòng chữ.', 'what'),
 ('Newline (\\n)', 'ký tự xuống dòng', 'Ký tự kết thúc mỗi dòng; là một ký tự.', 'what'),
 ('open()', 'mở tệp', 'Mở file và trả về file handle.', 'open'),
 ('File handle', 'biến điều khiển tệp', 'Biến dùng để đọc/ghi file.', 'open'),
 ('Mode', 'chế độ mở', "`'r'` đọc (mặc định), `'w'` ghi (xoá nội dung cũ).", 'open'),
 ('FileNotFoundError', 'lỗi không tìm thấy tệp', 'Mở để đọc một file không tồn tại.', 'open'),
 ('read()', 'đọc hết', 'Đọc cả file thành một chuỗi.', 'loop'),
 ('rstrip()', 'bỏ khoảng trắng phải', 'Bỏ khoảng trắng và `\\n` ở cuối dòng.', 'rstrip'),
 ('quit()', 'thoát chương trình', 'Dừng chương trình ngay lập tức.', 'name'),
 ('pass', 'không làm gì', 'Lệnh giữ chỗ, không làm gì cả.', 'name'),
 ('write()', 'ghi', 'Ghi chuỗi vào file; không tự thêm `\\n`.', 'write'),
 ('pathlib / Path', 'thư viện đường dẫn', '`Path(f).read_text()`, `.write_text(s)`.', 'write'),
 ('Relative / absolute path', 'đường dẫn tương đối / tuyệt đối', 'Tính từ thư mục hiện tại / từ gốc ổ đĩa.', 'write'),
 ('JSON', 'định dạng JSON', 'Định dạng văn bản lưu list, dict, số, chuỗi.', 'json'),
 ('json.dumps() / json.loads()', 'ghi / đọc chuỗi JSON', 'Object → chuỗi JSON / chuỗi JSON → object.', 'json'),
]

CHEAT = """
- `fhand = open(f)` → handle (chưa đọc). `'r'` đọc, `'w'` ghi **xoá cũ**. Không có file → FileNotFoundError.
- `for line in fhand:` từng dòng · `fhand.read()` cả file. `len('X\\nY') == 3`.
- Dòng trống thừa → `line = line.rstrip()`. `From ` (email) ≠ `From:` (header).
- `fout.write(s + '\\n')`, `close()`; `Path(f).read_text()/write_text()`; `json.dumps/loads`.

```py
try:
    fhand = open(fname)
except:
    print('File cannot be opened:', fname); quit()
for line in fhand:
    line = line.rstrip()
    if not line.startswith('From:'): continue
```
"""
