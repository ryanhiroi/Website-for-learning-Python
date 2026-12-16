TITLE = 'Rẽ nhánh với if và try'
EN = 'Conditional Execution'
PHASE = 0
PRE = ['l02']

QUIZ = [
 dict(q="What does this code print?", code="x = 15\nif x < 10:\n    print('a')\nelif x < 20:\n    print('b')\nelif x < 30:\n    print('c')", ref='ifelse', chk=True,
  o=["`b`", "`b c`", "`a b c`", "`c`"], a=0,
  x=["Đúng. `15 < 10` sai, `15 < 20` đúng nên in `b`, rồi bỏ qua các nhánh còn lại.",
     "Sai. Dù `15 < 30` cũng đúng, chuỗi if/elif chỉ chạy **một** nhánh: nhánh đúng đầu tiên.",
     "Sai. `15 < 10` là sai nên `a` không được in, và chỉ một nhánh được chạy.",
     "Sai. Nhánh `x < 20` đứng trước và đã đúng, nên `x < 30` không bao giờ được kiểm tra."]),
 dict(q="In the code below, which line can **never** be printed?", code="if x < 2:\n    print('Below 2')\nelif x < 20:\n    print('Below 20')\nelif x < 10:\n    print('Below 10')\nelse:\n    print('Something else')", ref='ifelse',
  o=["`Below 10`", "`Below 2`", "`Below 20`", "`Something else`"], a=0,
  x=["Đúng. Mọi x < 10 cũng thoả x < 20, mà nhánh `x < 20` đứng trước, nên `Below 10` là nhánh chết.",
     "Sai. Với x = 0 thì `x < 2` đúng, in `Below 2`.",
     "Sai. Với x = 15 thì in `Below 20`.",
     "Sai. Với x = 25 thì mọi điều kiện đều sai, nhánh `else` chạy."]),
 dict(q="What is printed?", code="astr = 'Bob'\ntry:\n    print('Hello')\n    istr = int(astr)\n    print('There')\nexcept:\n    istr = -1\nprint('Done', istr)", ref='try', chk=True,
  o=["`Hello Done -1`", "`Hello There Done -1`", "`Done -1`", "`ValueError`"], a=0,
  x=["Đúng. `Hello` in xong thì `int('Bob')` lỗi, Python nhảy sang `except`, bỏ qua `print('There')`.",
     "Sai. Khi lỗi xảy ra, các dòng còn lại trong khối `try` bị bỏ qua, nên `There` không được in.",
     "Sai. `print('Hello')` đứng **trước** dòng lỗi nên vẫn chạy bình thường.",
     "Sai. Lỗi ValueError đã được `except` bắt, nên chương trình không dừng."]),
 dict(q="Which line correctly checks whether `x` is equal to 5?", ref='cmp',
  o=["`if x == 5:`", "`if x = 5:`", "`if x === 5:`", "`if x equals 5:`"], a=0,
  x=["Đúng. `==` là toán tử so sánh bằng, và dòng `if` phải kết thúc bằng `:`.",
     "Sai. `=` là phép gán, đặt trong `if` sẽ báo SyntaxError.",
     "Sai. `===` là cú pháp của JavaScript, Python không có.",
     "Sai. Python không có từ khoá `equals`."]),
 dict(q="What does Python use to define a block of code (instead of `{}` in C or Java)?", ref='indent',
  o=["Indentation", "Semicolons", "The `begin` and `end` keywords", "Parentheses"], a=0,
  x=["Đúng. Các dòng thụt lề cùng mức sau dấu `:` tạo thành một khối.",
     "Sai. Python không cần dấu chấm phẩy để kết thúc dòng, càng không dùng nó để gom khối.",
     "Sai. Đó là cú pháp của Pascal; Python không có `begin`/`end`.",
     "Sai. Ngoặc tròn dùng cho biểu thức và lời gọi hàm, không dùng để gom khối."]),
 dict(q="What is printed when `x = 0`?", code="x = 0\nif x > 1:\n    print('More than one')\n    if x < 100:\n        print('Less than 100')\nprint('All done')", ref='indent', chk=True,
  o=["`All done`", "`Less than 100 All done`", "`More than one Less than 100 All done`", "Nothing is printed"], a=0,
  x=["Đúng. `0 > 1` sai nên cả khối thụt lề (kể cả if lồng bên trong) bị bỏ qua. Chỉ dòng ngoài cùng chạy.",
     "Sai. `if x < 100` nằm *bên trong* khối của `if x > 1`, nên không được kiểm tra khi khối ngoài sai.",
     "Sai. `0 > 1` là sai nên `More than one` không được in.",
     "Sai. `print('All done')` không thụt lề, luôn chạy."]),
 dict(q="Which condition is `True` only when `score` is **outside** the range 0 to 1?", ref='logic',
  o=["`score < 0 or score > 1`", "`score < 0 and score > 1`", "`score >= 0 and score <= 1`", "`score < 0 or > 1`"], a=0,
  x=["Đúng. Chỉ cần nhỏ hơn 0 **hoặc** lớn hơn 1 là nằm ngoài khoảng.",
     "Sai. Không số nào vừa nhỏ hơn 0 vừa lớn hơn 1, nên điều kiện này luôn False.",
     "Sai. Đây là điều kiện nằm **trong** khoảng, ngược với đề.",
     "Sai cú pháp. Vế sau phải viết đầy đủ `score > 1`."]),
 dict(q="What is printed?", code="x = 6\ny = 0\nif y != 0 and x / y > 2:\n    print('big')\nelse:\n    print('safe')", ref='logic', chk=True,
  o=["`safe`", "`big`", "`ZeroDivisionError`", "`False`"], a=0,
  x=["Đúng. `y != 0` là False nên Python dừng luôn (short-circuit), không tính `x / y`, rồi chạy nhánh `else`.",
     "Sai. Điều kiện `and` chỉ đúng khi cả hai vế đúng; vế đầu đã sai.",
     "Sai. Nhờ short-circuit, phép chia `x / y` không bao giờ được thực hiện.",
     "Sai. Code in chuỗi `'safe'` trong nhánh else, không in giá trị Boolean."]),
 dict(q="Fill in the blank to make the program print `Not a number` instead of crashing when the user types `abc`:", code="rawstr = input('Enter a number: ')\n____:\n    ival = int(rawstr)\nexcept:\n    ival = -1\nif ival > 0:\n    print('Nice work')\nelse:\n    print('Not a number')", ref='try',
  o=["`try`", "`if`", "`else`", "`catch`"], a=0,
  x=["Đúng. `try:` bọc dòng `int()` có thể lỗi; khi lỗi, `except` gán -1 và chương trình chạy tiếp.",
     "Sai. `if` cần một điều kiện và không bắt được exception.",
     "Sai. `else` không thể đứng trước `except` và không bắt lỗi.",
     "Sai. `catch` là từ khoá của Java/JavaScript. Python dùng `try`/`except`."]),
 dict(q="Is the `else` part of an `if / elif` chain required?", ref='ifelse',
  o=["No, it is optional; without it, possibly no branch runs", "Yes, every `if` must have an `else`", "Yes, but only when there is an `elif`", "No, and in fact `else` is not allowed after `elif`"], a=0,
  x=["Đúng. `else` là tuỳ chọn. Nếu thiếu `else` và mọi điều kiện đều sai thì không nhánh nào chạy.",
     "Sai. One-way decision chỉ có `if`, không cần `else`.",
     "Sai. Chuỗi `if/elif` không có `else` vẫn hoàn toàn hợp lệ.",
     "Sai. `else` được phép đặt sau `elif`, như ví dụ small/Medium/LARGE trong slide."]),
]

EX = [
 dict(title='Đổi điểm sang grade', kind='write', ref='ifelse',
  p="""Nhập điểm từ 0.0 đến 1.0 (`Enter score: `) và in ra grade: ≥ 0.9 là `A`, ≥ 0.8 là `B`, ≥ 0.7 là `C`, ≥ 0.6 là `D`, còn lại là `F`.

Nếu điểm nằm ngoài khoảng 0.0 đến 1.0, **hoặc** người dùng gõ chữ, thì in `Bad score`. (Đây là bài tập 3.3 của py4e, rất hay ra thi.)""",
  start="inp = input('Enter score: ')\n",
  sol="""inp = input('Enter score: ')
try:
    score = float(inp)
except:
    score = -1

if score < 0 or score > 1:
    print('Bad score')
elif score >= 0.9:
    print('A')
elif score >= 0.8:
    print('B')
elif score >= 0.7:
    print('C')
elif score >= 0.6:
    print('D')
else:
    print('F')""",
  hint="Bọc `float(inp)` trong `try/except`. Khi lỗi, gán một giá trị nằm ngoài khoảng (ví dụ -1) để rơi vào `Bad score`. Xếp các mốc từ cao xuống thấp.",
  why="Gán `score = -1` khi lỗi giúp dùng chung nhánh `Bad score`. Các mốc xếp từ cao xuống thấp để điều kiện đúng đầu tiên chính là grade đúng.",
  tests=[dict(d='0.95 → A', **{'in': ['0.95']}, has=['A'], **{'not': ['Bad']}),
         dict(d='0.85 → B', **{'in': ['0.85']}, has=['B']),
         dict(d='0.6 → D (đúng mốc)', **{'in': ['0.6']}, has=['D']),
         dict(d='0.5 → F', **{'in': ['0.5']}, has=['F']),
         dict(d='10.0 → Bad score', **{'in': ['10.0']}, has=['Bad score']),
         dict(d='perfect (chữ) → Bad score, không crash', **{'in': ['perfect']}, has=['Bad score'])]),
 dict(title='Lương có overtime', kind='write', ref='ifelse',
  p="Nhập số giờ (`Enter Hours: `) và lương mỗi giờ (`Enter Rate: `). Giờ làm vượt quá 40 được trả **gấp 1.5 lần**. In ra `Pay: ...`. Ví dụ 45 giờ, 10/giờ → `Pay: 475.0` (vì 40 × 10 + 5 × 15).",
  start="",
  sol="""hours = float(input('Enter Hours: '))
rate = float(input('Enter Rate: '))
if hours > 40:
    pay = 40 * rate + (hours - 40) * rate * 1.5
else:
    pay = hours * rate
print('Pay:', pay)""",
  hint="Dùng `if hours > 40:` để tách hai trường hợp. Phần vượt là `hours - 40`.",
  why="Khi vượt 40 giờ: 40 giờ đầu tính giá thường, phần `hours - 40` tính giá `rate * 1.5`.",
  tests=[dict(d='45 giờ, 10 → 475.0', **{'in': ['45', '10']}, has=['Pay: 475.0']),
         dict(d='40 giờ, 10 → 400.0 (không có overtime)', **{'in': ['40', '10']}, has=['Pay: 400.0']),
         dict(d='35 giờ, 2.75 → 96.25', **{'in': ['35', '2.75']}, has=['Pay: 96.25'])]),
 dict(title='Lương có overtime + chống nhập bậy', kind='fill', ref='try',
  p="Điền vào chỗ trống để chương trình in `Error, please enter numeric input` rồi dừng khi người dùng gõ chữ, thay vì bị crash.",
  start="""try:
    hours = float(input('Enter Hours: '))
    rate = float(input('Enter Rate: '))
____:
    print('Error, please enter numeric input')
    quit()
if hours ____ 40:
    pay = 40 * rate + (hours - 40) * rate * 1.5
____:
    pay = hours * rate
print('Pay:', pay)""",
  sol="""try:
    hours = float(input('Enter Hours: '))
    rate = float(input('Enter Rate: '))
except:
    print('Error, please enter numeric input')
    quit()
if hours > 40:
    pay = 40 * rate + (hours - 40) * rate * 1.5
else:
    pay = hours * rate
print('Pay:', pay)""",
  hint="Ba chỗ trống lần lượt là: từ khoá bắt lỗi, toán tử so sánh, và nhánh còn lại của if.",
  why="`except:` bắt ValueError từ `float()`. `quit()` dừng chương trình để không chạy tiếp với biến chưa có giá trị.",
  tests=[dict(d='45, 10 → Pay: 475.0', **{'in': ['45', '10']}, has=['Pay: 475.0']),
         dict(d='nine → in thông báo lỗi', **{'in': ['nine']}, has=['Error, please enter numeric input'], **{'not': ['Pay']}),
         dict(d='20, 10 → Pay: 200.0', **{'in': ['20', '10']}, has=['Pay: 200.0'])]),
 dict(title='Chẵn hay lẻ, âm hay dương', kind='write', ref='logic',
  p="Nhập một số nguyên (`Number: `). In `even` nếu số chẵn, `odd` nếu số lẻ. Sau đó, trên dòng tiếp theo, in `positive` nếu số lớn hơn 0, `negative` nếu nhỏ hơn 0, và `zero` nếu bằng 0.",
  start="",
  sol="""n = int(input('Number: '))
if n % 2 == 0:
    print('even')
else:
    print('odd')
if n > 0:
    print('positive')
elif n < 0:
    print('negative')
else:
    print('zero')""",
  hint="Chẵn lẻ dùng `%` (bài 2). Phần âm/dương là một chuỗi if/elif/else riêng.",
  why="Hai câu hỏi độc lập nên dùng hai khối `if` riêng: một khối hai chiều cho chẵn/lẻ, một khối ba chiều cho dấu.",
  tests=[dict(d='4 → even, positive', **{'in': ['4']}, has=['even', 'positive']),
         dict(d='-3 → odd, negative', **{'in': ['-3']}, has=['odd', 'negative']),
         dict(d='0 → even, zero', **{'in': ['0']}, has=['even', 'zero'])]),
]

GLOSS = [
 ('Boolean expression', 'biểu thức Boolean', 'Biểu thức cho kết quả `True` hoặc `False`.', 'cmp'),
 ('Comparison operator', 'toán tử so sánh', '`< <= == >= > !=`, đọc giá trị mà không đổi biến.', 'cmp'),
 ('Logical operator', 'toán tử logic', '`and`, `or`, `not` để kết hợp điều kiện.', 'logic'),
 ('Short-circuit evaluation', 'đánh giá rút gọn', 'Python dừng tính khi đã biết kết quả của `and`/`or`.', 'logic'),
 ('Indentation', 'thụt lề', 'Khoảng trắng đầu dòng; trong Python nó xác định khối lệnh.', 'indent'),
 ('IndentationError', 'lỗi thụt lề', 'Thụt lề sai hoặc thiếu sau dấu `:`.', 'indent'),
 ('One-way decision', 'rẽ nhánh một chiều', 'Chỉ có `if`: đúng thì làm, sai thì bỏ qua.', 'indent'),
 ('Nested decision', 'rẽ nhánh lồng nhau', 'Một `if` nằm bên trong khối của `if` khác.', 'indent'),
 ('Two-way decision', 'rẽ nhánh hai chiều', '`if/else`: luôn đúng một nhánh chạy.', 'ifelse'),
 ('Multi-way decision', 'rẽ nhánh nhiều chiều', '`if/elif/else`: chạy nhánh đúng đầu tiên.', 'ifelse'),
 ('Dead branch', 'nhánh chết', 'Nhánh không bao giờ chạy vì điều kiện đã bị nhánh trước "bắt" mất.', 'ifelse'),
 ('Exception', 'ngoại lệ', 'Lỗi xảy ra khi chương trình đang chạy, như ValueError.', 'try'),
 ('try / except', 'khối bắt lỗi', 'Chạy code trong `try`; nếu lỗi thì nhảy sang `except`.', 'try'),
 ('ZeroDivisionError', 'lỗi chia cho 0', 'Xảy ra khi chia một số cho 0.', 'try'),
 ('pass', 'lệnh rỗng', 'Câu lệnh không làm gì, dùng khi cú pháp cần một lệnh.', 'try'),
]

CHEAT = """
- `=` gán, `==` so sánh. `and` cả hai đúng, `or` một trong hai đúng.
- Sau `:` thụt lề 4 dấu cách. Quên `:` → SyntaxError; thụt sai → IndentationError.
- `if/elif/else`: chỉ **nhánh đúng đầu tiên** chạy. Coi chừng nhánh chết.
- Lỗi giữa khối `try` → bỏ phần còn lại, nhảy sang `except`.

```py
try:
    ival = int(rawstr)
except:
    ival = -1
```
"""
