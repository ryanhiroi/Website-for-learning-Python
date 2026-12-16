TITLE = 'Chuỗi (string)'
EN = 'Strings'
PHASE = 1
PRE = ['l05']

QUIZ = [
 dict(q="What does this print?", code="s = 'Monty Python'\nprint(s[0:4])", ref='slice', chk=True,
  o=["`Mont`", "`Monty`", "`onty`", "`Mon`"], a=0,
  x=["Đúng. Lấy chỉ số 0, 1, 2, 3 và dừng **trước** 4: 'M','o','n','t'.",
     "Sai. 'Monty' cần `s[0:5]`. Số thứ hai không được bao gồm.",
     "Sai. Chỉ số bắt đầu từ 0, nên `s[0]` là 'M', không bỏ qua.",
     "Sai. `s[0:4]` lấy 4 ký tự (4 - 0), không phải 3."]),
 dict(q="What does `'banana'.find('z')` return?", code="print('banana'.find('z'))", ref='methods', chk=True,
  o=["`-1`", "`None`", "`0`", "`ValueError`"], a=0,
  x=["Đúng. `find()` trả về -1 khi không tìm thấy chuỗi con.",
     "Sai. `find()` không trả None; nó dùng -1 để báo không tìm thấy.",
     "Sai. 0 nghĩa là tìm thấy ở vị trí đầu tiên, điều không đúng với 'z'.",
     "Sai. `find()` không báo lỗi (khác với method `index()`)."]),
 dict(q="What happens here?", code="fruit = 'Banana'\nfruit[0] = 'b'\nprint(fruit)", ref='immut', chk=True,
  o=["`TypeError`", "`banana`", "`Banana`", "`IndexError`"], a=0,
  x=["Đúng. String là immutable, gán vào một chỉ số báo TypeError: 'str' object does not support item assignment.",
     "Sai. Chuỗi không sửa được tại chỗ; muốn có 'banana' phải tạo chuỗi mới như `'b' + fruit[1:]`.",
     "Sai. Chương trình dừng ở dòng 2 vì lỗi, không chạy tới `print`.",
     "Sai. Chỉ số 0 hợp lệ; lỗi là do cố sửa chuỗi immutable."]),
 dict(q="What is printed?", code="greet = 'Hello Bob'\nzap = greet.lower()\nprint(greet)", ref='methods', chk=True,
  o=["`Hello Bob`", "`hello bob`", "`HELLO BOB`", "`None`"], a=0,
  x=["Đúng. `lower()` trả về chuỗi mới (gán vào `zap`), chuỗi gốc `greet` không đổi.",
     "Sai. 'hello bob' nằm trong `zap`, không phải `greet`.",
     "Sai. Không có `upper()` nào được gọi.",
     "Sai. `greet` vẫn giữ chuỗi ban đầu."]),
 dict(q="What does this print?", code="s = 'Monty Python'\nprint(s[6:20])", ref='slice', chk=True,
  o=["`Python`", "`IndexError`", "`Pytho`", "`Monty Python`"], a=0,
  x=["Đúng. Slice vượt quá cuối chuỗi thì dừng ở cuối, không báo lỗi.",
     "Sai. Chỉ **index** đơn lẻ vượt giới hạn mới báo IndexError; slice thì không.",
     "Sai. Slice lấy tới hết chuỗi vì 20 vượt quá độ dài.",
     "Sai. Slice bắt đầu từ chỉ số 6 ('P'), không phải từ đầu."]),
 dict(q="What does this print?", code="print('Hello Bob'.replace('o', 'X'))", ref='methods', chk=True,
  o=["`HellX BXb`", "`HellX Bob`", "`Hello BXb`", "`XXXXX XXX`"], a=0,
  x=["Đúng. `replace()` thay **tất cả** chữ 'o' bằng 'X'.",
     "Sai. `replace()` không chỉ thay lần đầu tiên, nó thay hết.",
     "Sai. Chữ 'o' trong 'Hello' cũng bị thay.",
     "Sai. Chỉ chữ 'o' bị thay, các chữ khác giữ nguyên."]),
 dict(q="What is printed?", code="data = 'From stephen.marquard@uct.ac.za Sat Jan  5 09:14:16 2008'\natpos = data.find('@')\nsppos = data.find(' ', atpos)\nprint(data[atpos+1 : sppos])", ref='parse', chk=True,
  o=["`uct.ac.za`", "`@uct.ac.za`", "`stephen.marquard`", "`uct.ac.za Sat`"], a=0,
  x=["Đúng. Lấy từ sau `@` đến trước dấu cách đầu tiên phía sau `@`.",
     "Sai. `atpos + 1` bỏ qua dấu `@`.",
     "Sai. Đó là phần **trước** `@`; code cắt phần sau `@`.",
     "Sai. Slice dừng trước `sppos`, tức là trước dấu cách."]),
 dict(q="What is printed?", code="word = 'banana'\ncount = 0\nfor letter in word:\n    if letter == 'a':\n        count = count + 1\nprint(count)", ref='loop', chk=True,
  o=["`3`", "`6`", "`2`", "`1`"], a=0,
  x=["Đúng. 'banana' có ba chữ 'a' ở chỉ số 1, 3, 5.",
     "Sai. 6 là độ dài chuỗi; code chỉ đếm chữ 'a'.",
     "Sai. 'banana' có 2 chữ 'n' nhưng có 3 chữ 'a'.",
     "Sai. Vòng lặp duyệt hết chuỗi, không dừng ở chữ 'a' đầu tiên."]),
 dict(q="Which expression gives the **last** character of a non-empty string `s`?", ref='index',
  o=["`s[len(s) - 1]`", "`s[len(s)]`", "`s[0]`", "`s[1:]`"], a=0,
  x=["Đúng. Chỉ số chạy từ 0 nên ký tự cuối có chỉ số len - 1 (hoặc viết `s[-1]`).",
     "Sai. `s[len(s)]` vượt giới hạn một đơn vị, báo IndexError.",
     "Sai. `s[0]` là ký tự **đầu tiên**.",
     "Sai. `s[1:]` là cả đoạn từ ký tự thứ hai đến hết, không phải một ký tự."]),
 dict(q="What does this print?", code="line = 'Please have a nice day'\nprint(line.startswith('p'))", ref='methods', chk=True,
  o=["`False`", "`True`", "`P`", "`0`"], a=0,
  x=["Đúng. `startswith` phân biệt hoa thường; chuỗi bắt đầu bằng 'P' hoa.",
     "Sai. 'p' thường khác 'P' hoa. Muốn đúng thì `line.lower().startswith('p')`.",
     "Sai. `startswith` trả về True/False, không trả ký tự.",
     "Sai. Đó là cách `find` báo vị trí; `startswith` trả Boolean."]),
]

EX = [
 dict(title='Lấy tên miền bằng find và slice', kind='fill', ref='parse',
  p="Điền vào chỗ trống để hàm `get_host(line)` trả về tên miền sau dấu `@` trong một dòng `From ...`. Ví dụ dòng `From stephen.marquard@uct.ac.za Sat Jan  5 ...` thì trả về `uct.ac.za`.",
  start="""def get_host(line):
    atpos = line.find('@')
    sppos = line.find(' ', ____)
    return line[____ : ____]

print(get_host('From stephen.marquard@uct.ac.za Sat Jan  5 09:14:16 2008'))""",
  sol="""def get_host(line):
    atpos = line.find('@')
    sppos = line.find(' ', atpos)
    return line[atpos + 1 : sppos]

print(get_host('From stephen.marquard@uct.ac.za Sat Jan  5 09:14:16 2008'))""",
  hint="Tìm dấu cách bắt đầu **từ vị trí `@`**. Cắt từ ngay sau `@` đến trước dấu cách.",
  why="`find(' ', atpos)` bỏ qua dấu cách sau chữ From. `atpos + 1` loại dấu `@`, và slice dừng trước `sppos`.",
  tests=[dict(d="Ví dụ trong bài → 'uct.ac.za'", t="r = get_host('From stephen.marquard@uct.ac.za Sat Jan  5 09:14:16 2008')\nassert r == 'uct.ac.za', f'trả về {r!r}'"),
         dict(d="'From cwen@iupui.edu Thu' → 'iupui.edu'", t="r = get_host('From cwen@iupui.edu Thu Jan 3')\nassert r == 'iupui.edu', f'trả về {r!r}'")]),
 dict(title='Lấy số từ dòng X-DSPAM', kind='write', ref='parse',
  p="Viết hàm `get_conf(line)` nhận một dòng như `'X-DSPAM-Confidence:    0.8475'` và **trả về số thực** `0.8475`. Dùng `find()`, slicing và `float()`.",
  start="def get_conf(line):\n    pass\n",
  sol="""def get_conf(line):
    pos = line.find(':')
    piece = line[pos + 1:]
    return float(piece.strip())""",
  hint="Tìm vị trí dấu `:`, cắt phần phía sau, `strip()` rồi `float()`.",
  why="Mọi thứ sau `:` là số kèm dấu cách thừa; `strip()` bỏ dấu cách, `float()` đổi sang số.",
  tests=[dict(d="get_conf('X-DSPAM-Confidence:    0.8475') == 0.8475", t="r = get_conf('X-DSPAM-Confidence:    0.8475')\nassert r == 0.8475, f'trả về {r!r}'"),
         dict(d='Trả về kiểu float', t="assert type(get_conf('X-DSPAM-Confidence: 0.5')) == float, 'Cần trả về float, không phải chuỗi'"),
         dict(d="get_conf('X-DSPAM-Confidence: 0.6178') == 0.6178", t="assert get_conf('X-DSPAM-Confidence: 0.6178') == 0.6178")]),
 dict(title='In chuỗi ngược bằng while', kind='write', ref='loop',
  p="Viết hàm `backwards(s)` in từng ký tự của chuỗi `s` theo thứ tự **ngược**, mỗi ký tự một dòng, dùng vòng `while` và chỉ số. Ví dụ `backwards('abc')` in `c`, `b`, `a`. (Bài tập 6.1 của py4e.)",
  start="def backwards(s):\n    index = len(s) - 1\n    # viết tiếp\n\nbackwards('banana')\n",
  sol="""def backwards(s):
    index = len(s) - 1
    while index >= 0:
        print(s[index])
        index = index - 1

backwards('banana')""",
  hint="Bắt đầu từ chỉ số cuối `len(s) - 1`, giảm dần, dừng sau khi in chỉ số 0.",
  why="Điều kiện `index >= 0` đảm bảo in cả ký tự đầu tiên (chỉ số 0) rồi mới dừng.",
  tests=[dict(d="backwards('banana') in a n a n a b", has=['a\nn\na\nn\na\nb']),
         dict(d="backwards('abc') in c b a", t="import io, contextlib\nb = io.StringIO()\nwith contextlib.redirect_stdout(b):\n    backwards('abc')\nassert b.getvalue().split() == ['c', 'b', 'a'], f'in ra {b.getvalue().split()}'"),
         dict(d='Dùng while', t="assert 'while' in _SRC, 'Đề yêu cầu dùng while'")]),
 dict(title='Đếm ký tự không dùng count()', kind='write', ref='loop',
  p="Viết hàm `count_letter(word, letter)` trả về số lần `letter` xuất hiện trong `word`, **không dùng** method `count()`. Ví dụ `count_letter('banana', 'a')` trả về `3`.",
  start="def count_letter(word, letter):\n    pass\n",
  sol="""def count_letter(word, letter):
    count = 0
    for ch in word:
        if ch == letter:
            count = count + 1
    return count""",
  hint="Mẫu đếm của bài 5: khởi tạo 0, duyệt từng ký tự, gặp đúng ký tự thì tăng.",
  why="Đây là mẫu đếm kết hợp lọc, chỉ khác là duyệt qua chuỗi thay vì list.",
  tests=[dict(d="count_letter('banana', 'a') == 3", t="assert count_letter('banana', 'a') == 3, f\"trả về {count_letter('banana', 'a')!r}\""),
         dict(d="count_letter('banana', 'z') == 0", t="assert count_letter('banana', 'z') == 0"),
         dict(d="count_letter('Mississippi', 's') == 4", t="assert count_letter('Mississippi', 's') == 4"),
         dict(d='Không dùng .count()', t="assert '.count(' not in _SRC, 'Đề yêu cầu không dùng count()'")]),
 dict(title='Sửa hàm viết hoa chữ đầu', kind='fix', ref='immut',
  p="Hàm `cap_first(s)` phải trả về chuỗi với ký tự đầu viết hoa, ví dụ `cap_first('python')` trả về `'Python'`. Code hiện báo lỗi. Hãy sửa mà **không** dùng `capitalize()` hay `title()`.",
  start="""def cap_first(s):
    s[0] = s[0].upper()
    return s""",
  sol="""def cap_first(s):
    return s[0].upper() + s[1:]""",
  hint="Chuỗi immutable: không gán vào `s[0]` được. Hãy tạo chuỗi mới từ ký tự đầu viết hoa nối với phần còn lại.",
  why="`s[0].upper()` tạo ký tự hoa mới, `s[1:]` là phần còn lại; nối lại thành chuỗi mới.",
  tests=[dict(d="cap_first('python') == 'Python'", t="r = cap_first('python')\nassert r == 'Python', f'trả về {r!r}'"),
         dict(d="cap_first('hello world') == 'Hello world'", t="assert cap_first('hello world') == 'Hello world'"),
         dict(d='Không dùng capitalize()/title()', t="assert 'capitalize' not in _SRC and 'title' not in _SRC")]),
]

GLOSS = [
 ('String', 'chuỗi', 'Dãy ký tự trong dấu nháy.', 'str'),
 ('Character', 'ký tự', 'Một chữ, số, dấu hoặc khoảng trắng trong chuỗi.', 'str'),
 ('Unicode', 'bảng mã Unicode', 'Chuẩn mã hoá mọi chữ viết; mọi chuỗi Python 3 đều là Unicode.', 'str'),
 ('Index', 'chỉ số', 'Vị trí của phần tử, bắt đầu từ 0.', 'index'),
 ('len()', 'độ dài', 'Trả về số ký tự (hoặc số phần tử).', 'index'),
 ('IndexError', 'lỗi chỉ số', 'Dùng chỉ số vượt quá giới hạn.', 'index'),
 ('Slicing', 'cắt chuỗi', '`s[a:b]` lấy từ a đến b - 1; không báo lỗi khi vượt giới hạn.', 'slice'),
 ('Immutable', 'bất biến', 'Không sửa được tại chỗ sau khi tạo (string, tuple).', 'immut'),
 ('Method', 'phương thức', 'Hàm gắn vào một đối tượng, gọi bằng dấu chấm: `s.upper()`.', 'methods'),
 ('Whitespace', 'khoảng trắng', 'Dấu cách, tab `\\t`, xuống dòng `\\n`.', 'methods'),
 ('find()', 'tìm vị trí', 'Trả vị trí đầu tiên của chuỗi con, không thấy trả -1.', 'methods'),
 ('strip() / rstrip()', 'bỏ khoảng trắng', 'Bỏ khoảng trắng hai đầu / bên phải, gồm cả `\\n`.', 'methods'),
 ('Method chaining', 'nối method', 'Gọi liên tiếp nhiều method: `s.strip().title()`.', 'methods'),
 ('Parsing', 'tách dữ liệu', 'Lấy ra phần thông tin cần từ một chuỗi lớn.', 'parse'),
]

CHEAT = """
- Chỉ số 0..`len-1`, `s[-1]` cuối. Vượt giới hạn → IndexError; **slice không lỗi**.
- `s[a:b]` lấy a..b-1 (b - a ký tự). `s[:2]`, `s[8:]`, `s[:]`.
- Immutable: `s[0]='x'` → TypeError. Method trả **chuỗi mới**: `s = s.upper()`.
- `find` không thấy → **-1**; `find(sub, start)`. `replace` thay hết. `strip` bỏ cả `\\n`.

```py
atpos = data.find('@')
sppos = data.find(' ', atpos)
host = data[atpos + 1 : sppos]
```
"""
