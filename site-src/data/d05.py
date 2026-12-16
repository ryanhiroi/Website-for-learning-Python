TITLE = 'Vòng lặp while và for'
EN = 'Loops and Iteration'
PHASE = 0
PRE = ['l03', 'l04']

QUIZ = [
 dict(q="What does this code print?", code="for i in [1, 2, 3, 4, 5]:\n    if i == 3:\n        continue\n    if i == 5:\n        break\n    print(i)", ref='break', chk=True,
  o=["`1 2 4`", "`1 2`", "`1 2 4 5`", "`1 2 3 4`"], a=0,
  x=["Đúng. 3 bị `continue` bỏ qua; đến 5 thì `break` thoát trước khi kịp in.",
     "Sai. `continue` không thoát vòng lặp, nó chỉ bỏ qua vòng của số 3; vòng lặp vẫn tiếp tục với 4.",
     "Sai. Khi `i == 5`, `break` chạy trước dòng `print(i)`, nên 5 không được in.",
     "Sai. 3 bị `continue` bỏ qua nên không được in."]),
 dict(q="Which kind of loop is called a **definite loop**?", ref='for',
  o=["A `for` loop over a list", "A `while True:` loop", "A `while` loop that waits for `'done'`", "Any loop containing `break`"], a=0,
  x=["Đúng. `for` lặp đúng một lần cho mỗi phần tử, nên số lần lặp biết trước.",
     "Sai. `while True` lặp đến khi gặp `break`, không biết trước số lần: indefinite loop.",
     "Sai. Không biết người dùng sẽ gõ bao nhiêu dòng trước khi gõ `done`, nên đây là indefinite loop.",
     "Sai. `break` không quyết định loại vòng lặp; khái niệm definite dựa vào việc lặp qua một tập hữu hạn."]),
 dict(q="What does this code print?", code="smallest_so_far = -1\nfor the_num in [9, 41, 12, 3, 74, 15]:\n    if the_num < smallest_so_far:\n        smallest_so_far = the_num\nprint(smallest_so_far)", ref='smallest', chk=True,
  o=["`-1`", "`3`", "`9`", "`74`"], a=0,
  x=["Đúng. Không số nào nhỏ hơn -1, nên điều kiện `<` không bao giờ đúng và giá trị khởi đầu -1 được giữ nguyên. Đây chính là cái bẫy bài giảng đã cảnh báo.",
     "Sai. 3 là số nhỏ nhất trong dãy, nhưng code khởi đầu bằng -1 nên không bao giờ cập nhật.",
     "Sai. 9 > -1 nên không thay thế được -1.",
     "Sai. 74 là số lớn nhất, và code đang tìm số nhỏ hơn."]),
 dict(q="What is printed?", code="zork = 0\nfor thing in [9, 41, 12, 3, 74, 15]:\n    zork = zork + thing\nprint(zork)", ref='idioms', chk=True,
  o=["`154`", "`6`", "`74`", "`15`"], a=0,
  x=["Đúng. Đây là mẫu cộng dồn: 9 + 41 + 12 + 3 + 74 + 15 = 154.",
     "Sai. 6 là kết quả của mẫu **đếm** (`zork = zork + 1`), còn đây là `+ thing`.",
     "Sai. 74 là số lớn nhất, không phải tổng.",
     "Sai. 15 chỉ là phần tử cuối cùng."]),
 dict(q="What is the difference between `break` and `continue`?", ref='break',
  o=["`break` exits the loop; `continue` skips to the next iteration", "`break` skips to the next iteration; `continue` exits the loop", "Both exit the loop, but `continue` prints a message", "`break` only works in `for` loops; `continue` only in `while` loops"], a=0,
  x=["Đúng. `break` kết thúc hẳn vòng lặp; `continue` bỏ phần còn lại của vòng hiện tại và sang vòng tiếp theo.",
     "Sai. Bạn đã đảo ngược hai từ khoá.",
     "Sai. `continue` không thoát vòng lặp và không in gì.",
     "Sai. Cả hai đều dùng được trong cả `for` lẫn `while`."]),
 dict(q="How many times is `'Lather'` printed?", code="n = 0\nwhile n > 0:\n    print('Lather')\n    n = n - 1\nprint('Dry off!')", ref='while',
  o=["0 times", "1 time", "Infinitely many times", "5 times"], a=0,
  x=["Đúng. `0 > 0` sai ngay lần kiểm tra đầu tiên, nên thân vòng lặp không chạy lần nào.",
     "Sai. `while` kiểm tra điều kiện **trước** khi chạy thân, nên có thể chạy 0 lần.",
     "Sai. Điều kiện sai ngay từ đầu nên không thể lặp vô tận.",
     "Sai. `n` bắt đầu bằng 0, không phải 5."]),
 dict(q="What does `list(range(1, 5))` produce?", code="print(list(range(1, 5)))", ref='for', chk=True,
  o=["`[1, 2, 3, 4]`", "`[1, 2, 3, 4, 5]`", "`[0, 1, 2, 3, 4]`", "`[2, 3, 4, 5]`"], a=0,
  x=["Đúng. `range(1, 5)` bắt đầu từ 1 và dừng **trước** 5.",
     "Sai. Số thứ hai của range không được bao gồm (off-by-one).",
     "Sai. Có số bắt đầu là 1 nên không bắt đầu từ 0.",
     "Sai. Dãy bắt đầu đúng từ 1."]),
 dict(q="Fill in the blank to correctly find the smallest value:", code="smallest = None\nfor value in [9, 41, 12, 3, 74, 15]:\n    if ____:\n        smallest = value\n    elif value < smallest:\n        smallest = value", ref='smallest',
  o=["`smallest is None`", "`smallest == -1`", "`value is None`", "`smallest > value`"], a=0,
  x=["Đúng. Vòng đầu, `smallest` còn là None nên được gán bằng phần tử đầu tiên.",
     "Sai. `smallest` khởi đầu là None, không bao giờ bằng -1; vòng đầu sẽ rơi xuống `elif` và so số với None → TypeError.",
     "Sai. Các phần tử trong dãy là số, không bao giờ là None.",
     "Sai. So sánh số với None ở vòng đầu báo TypeError."]),
 dict(q="What is printed?", code="count = 0\ntotal = 0\nfor value in [3, 41, 12, 9, 74, 15]:\n    count = count + 1\n    total = total + value\nprint(count, total)", ref='idioms', chk=True,
  o=["`6 154`", "`154 6`", "`6 6`", "`5 154`"], a=0,
  x=["Đúng. Có 6 phần tử, tổng là 154; đây là hai nửa của mẫu tính trung bình.",
     "Sai. Thứ tự in là `count` rồi mới `total`.",
     "Sai. `total` cộng giá trị từng phần tử, không phải cộng 1.",
     "Sai. Danh sách có 6 phần tử, và mỗi phần tử làm `count` tăng 1."]),
 dict(q="Why is `while True:` usually combined with `break`?", ref='break',
  o=["Because the condition is always true, `break` is the way to leave the loop", "Because `while True` only runs once without `break`", "Because Python requires `break` in every `while` loop", "Because `break` makes the loop run faster"], a=0,
  x=["Đúng. Điều kiện `True` không bao giờ sai, nên phải có `break` (ví dụ khi gõ `done`), nếu không sẽ lặp vô tận.",
     "Sai. Không có `break`, `while True` lặp mãi mãi chứ không chạy một lần.",
     "Sai. Phần lớn vòng `while` dừng nhờ điều kiện, không cần `break`.",
     "Sai. `break` không liên quan tới tốc độ, chỉ kết thúc vòng lặp."]),
]

EX = [
 dict(title='Đếm, cộng, trung bình đến khi gõ done', kind='write', ref='idioms',
  p="""Đọc số liên tục bằng `input('Enter a number: ')` cho đến khi người dùng gõ `done`. Sau đó in ra **tổng, số lượng và trung bình** trên một dòng, ví dụ `154.0 6 25.666666666666668`.

Nếu người dùng gõ thứ không phải số, in `Invalid input` rồi bỏ qua giá trị đó. (Bài tập 5.1 của py4e.)""",
  start="total = 0\ncount = 0\n# viết vòng lặp ở đây\n",
  sol="""total = 0
count = 0
while True:
    inp = input('Enter a number: ')
    if inp == 'done':
        break
    try:
        value = float(inp)
    except:
        print('Invalid input')
        continue
    count = count + 1
    total = total + value
print(total, count, total / count)""",
  hint="Dùng `while True:` + `break` khi gặp `done`. Bọc `float(inp)` bằng `try/except`, trong `except` thì `print` rồi `continue`.",
  why="`continue` trong `except` bỏ qua giá trị sai mà không làm hỏng `count`/`total`. Phép chia đặt sau vòng lặp.",
  tests=[dict(d='4, 5, 6, done → 15.0 3 5.0', **{'in': ['4', '5', '6', 'done']}, has=['15.0 3 5.0']),
         dict(d='Có chữ bad → in Invalid input và bỏ qua', **{'in': ['10', 'bad', '20', 'done']}, has=['Invalid input', '30.0 2 15.0']),
         dict(d='Sáu số của ví dụ trong bài', **{'in': ['9', '41', '12', '3', '74', '15', 'done']}, has=['154.0 6 25.666666666666668'])]),
 dict(title='Lớn nhất và nhỏ nhất', kind='write', ref='smallest',
  p="""Đọc các số nguyên đến khi gặp `done`, rồi in hai dòng `Maximum is ...` và `Minimum is ...`. Bỏ qua giá trị không phải số và in `Invalid input`. **Dùng `None`** làm giá trị khởi đầu, không dùng `max()`/`min()`. (Bài tập 5.2 của py4e.)""",
  start="largest = None\nsmallest = None\n",
  sol="""largest = None
smallest = None
while True:
    num = input('Enter a number: ')
    if num == 'done':
        break
    try:
        n = int(num)
    except:
        print('Invalid input')
        continue
    if largest is None or n > largest:
        largest = n
    if smallest is None or n < smallest:
        smallest = n
print('Maximum is', largest)
print('Minimum is', smallest)""",
  hint="Mỗi số hợp lệ: `if largest is None or n > largest: largest = n`, tương tự cho smallest.",
  why="Điều kiện `is None or ...` xử lý cả vòng đầu (gán luôn) lẫn các vòng sau (so sánh) trong một dòng nhờ short-circuit.",
  tests=[dict(d='7, 2, bob, 10, 4 → Max 10, Min 2', **{'in': ['7', '2', 'bob', '10', '4', 'done']}, has=['Invalid input', 'Maximum is 10', 'Minimum is 2']),
         dict(d='Toàn số âm: -5, -20, -3 → Max -3, Min -20', **{'in': ['-5', '-20', '-3', 'done']}, has=['Maximum is -3', 'Minimum is -20']),
         dict(d='Không dùng max()/min()', **{'in': ['1', 'done']}, t="assert 'max(' not in _SRC and 'min(' not in _SRC, 'Đề yêu cầu không dùng max()/min()'")]),
 dict(title='Điền mẫu đếm và lọc', kind='fill', ref='idioms',
  p="Điền vào chỗ trống để chương trình đếm có bao nhiêu số **lớn hơn 20** trong danh sách, rồi in `Large count: 2`.",
  start="""count = ____
for value in [9, 41, 12, 3, 74, 15]:
    if value ____ 20:
        count = ____
print('Large count:', count)""",
  sol="""count = 0
for value in [9, 41, 12, 3, 74, 15]:
    if value > 20:
        count = count + 1
print('Large count:', count)""",
  hint="Bộ đếm bắt đầu từ 0. Chỉ tăng bộ đếm khi số thoả điều kiện lọc.",
  why="Kết hợp mẫu lọc (if trong vòng lặp) với mẫu đếm (`count = count + 1`).",
  tests=[dict(d='In Large count: 2', has=['Large count: 2'])]),
 dict(title='Sửa lỗi tìm số nhỏ nhất', kind='fix', ref='smallest',
  p="Hàm `find_min(nums)` phải trả về số nhỏ nhất trong list, nhưng nó luôn trả về `-1`. Hãy sửa để `find_min([9, 41, 12, 3, 74, 15])` trả về `3` và `find_min([-5, -20])` trả về `-20`.",
  start="""def find_min(nums):
    smallest = -1
    for value in nums:
        if value < smallest:
            smallest = value
    return smallest""",
  sol="""def find_min(nums):
    smallest = None
    for value in nums:
        if smallest is None or value < smallest:
            smallest = value
    return smallest""",
  hint="Giá trị khởi đầu `-1` là vấn đề. Dùng `None` và xử lý riêng vòng đầu.",
  why="Khởi đầu bằng `None` đảm bảo phần tử đầu tiên trở thành giá trị so sánh, nên đúng với mọi dãy, kể cả số âm.",
  tests=[dict(d='find_min([9, 41, 12, 3, 74, 15]) == 3', t="r = find_min([9, 41, 12, 3, 74, 15])\nassert r == 3, f'trả về {r!r}'"),
         dict(d='find_min([-5, -20]) == -20', t="r = find_min([-5, -20])\nassert r == -20, f'trả về {r!r}'"),
         dict(d='find_min([7]) == 7', t="assert find_min([7]) == 7")]),
 dict(title='Đếm ngược bằng for và range', kind='write', ref='for',
  p="Dùng vòng `for` với `range()` (không dùng `while`) để in các số chẵn từ `10` xuống `2`, mỗi số một dòng, rồi in `Blastoff!`.",
  start="",
  sol="""for n in range(10, 0, -2):
    print(n)
print('Blastoff!')""",
  hint="`range(start, stop, step)` chấp nhận bước âm. Dừng **trước** `stop`.",
  why="`range(10, 0, -2)` cho 10, 8, 6, 4, 2 và dừng trước 0.",
  tests=[dict(d='In 10 8 6 4 2 Blastoff!', has=['10\n8\n6\n4\n2\nBlastoff!']),
         dict(d='Dùng for, không dùng while', t="assert 'for ' in _SRC and 'while' not in _SRC, 'Hãy dùng for và range()'")]),
]

GLOSS = [
 ('Loop', 'vòng lặp', 'Cấu trúc chạy một khối lệnh nhiều lần.', 'while'),
 ('while loop', 'vòng lặp while', 'Lặp khi điều kiện còn đúng.', 'while'),
 ('Iteration variable', 'biến lặp', 'Biến thay đổi mỗi vòng lặp, quyết định khi nào dừng.', 'while'),
 ('Indefinite loop', 'vòng lặp không xác định', 'Lặp đến khi điều kiện sai, không biết trước số lần (while).', 'while'),
 ('Infinite loop', 'vòng lặp vô tận', 'Vòng lặp không bao giờ dừng, thường do quên cập nhật biến điều kiện.', 'while'),
 ('break', 'thoát vòng lặp', 'Kết thúc vòng lặp ngay, nhảy tới dòng sau vòng lặp.', 'break'),
 ('continue', 'sang vòng kế', 'Bỏ phần còn lại của vòng hiện tại, quay lên đầu vòng lặp.', 'break'),
 ('Flag', 'biến cờ', 'Biến True/False quyết định vòng lặp còn chạy hay không.', 'break'),
 ('for loop', 'vòng lặp for', 'Lặp qua từng phần tử của một tập hợp.', 'for'),
 ('Definite loop', 'vòng lặp xác định', 'Lặp đúng số phần tử của tập hợp (for).', 'for'),
 ('range()', 'dãy số', '`range(a, b, step)` tạo dãy từ a đến b - 1.', 'for'),
 ('Off-by-one error', 'lỗi lệch một', 'Lặp thừa hoặc thiếu một lần, thường do nhầm giới hạn range.', 'for'),
 ('Loop idiom', 'khuôn vòng lặp', 'Mẫu vòng lặp có sẵn: đếm, cộng, trung bình, lọc, tìm kiếm, max/min.', 'idioms'),
 ('Counting', 'đếm', '`count = count + 1` trong vòng lặp.', 'idioms'),
 ('Summing', 'cộng dồn', '`total = total + value` trong vòng lặp.', 'idioms'),
 ('Filtering', 'lọc', 'Dùng `if` trong vòng lặp để chỉ xử lý phần tử thoả điều kiện.', 'idioms'),
 ('is / is not', 'toán tử đồng nhất', 'Kiểm tra có phải cùng một đối tượng; dùng với None, True, False.', 'smallest'),
]

CHEAT = """
- `while` lặp khi điều kiện đúng; nhớ cập nhật biến → nếu không là infinite loop.
- `break` thoát hẳn · `continue` sang vòng kế. `for` lặp qua từng phần tử. `range(a, b)` = a..b-1.
- Idioms: khởi tạo **trước**, cập nhật **trong**, đọc **sau**. Đếm `+1`, cộng `+x`, TB `total/count`.
- Min/max: khởi đầu `None`, dùng `is None`. Khởi đầu `-1` cho min → luôn ra -1.

```py
smallest = None
for v in nums:
    if smallest is None or v < smallest:
        smallest = v
```
"""
