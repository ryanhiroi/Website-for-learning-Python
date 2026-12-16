TITLE = 'Danh sách (list)'
EN = 'Lists'
PHASE = 2
PRE = ['l05', 'l06']

QUIZ = [
 dict(q="What is printed?", code="friends = ['Joseph', 'Glenn', 'Sally']\nx = friends.sort()\nprint(x)", ref='sort', chk=True,
  o=["`None`", "`['Glenn', 'Joseph', 'Sally']`", "`['Joseph', 'Glenn', 'Sally']`", "`TypeError`"], a=0,
  x=["Đúng. `sort()` sắp xếp chính list và trả về None, nên `x` là None.",
     "Sai. Đó là nội dung của `friends` sau khi sắp xếp, không phải giá trị trả về của `sort()`.",
     "Sai. `x` không nhận list nào cả; `sort()` trả None.",
     "Sai. Gọi `sort()` trên list chuỗi hoàn toàn hợp lệ."]),
 dict(q="What does `len(t)` print?", code="t = [9, 41, 12]\nt.append([1, 2])\nprint(len(t))", ref='methods', chk=True,
  o=["`4`", "`5`", "`3`", "`2`"], a=0,
  x=["Đúng. `append` thêm **một** phần tử (cả list `[1, 2]`), nên có 4 phần tử.",
     "Sai. 5 là kết quả nếu dùng `extend([1, 2])`.",
     "Sai. `append` có thêm một phần tử vào list.",
     "Sai. `len(t)` đếm phần tử của `t`, không phải của `[1, 2]`."]),
 dict(q="What is printed?", code="line = 'first;second;third'\nprint(len(line.split()))", ref='split', chk=True,
  o=["`1`", "`3`", "`0`", "`18`"], a=0,
  x=["Đúng. `split()` không tham số tách theo khoảng trắng; chuỗi không có khoảng trắng nên được một phần tử.",
     "Sai. 3 là kết quả của `split(';')`, có truyền delimiter.",
     "Sai. Chuỗi không rỗng nên `split()` cho ít nhất một phần tử.",
     "Sai. 18 là độ dài chuỗi `len(line)`, không phải số phần tử sau khi tách."]),
 dict(q="What is printed?", code="lotto = [2, 14, 26, 41, 63]\nlotto[2] = 28\nprint(lotto)", ref='mut', chk=True,
  o=["`[2, 14, 28, 41, 63]`", "`[2, 28, 26, 41, 63]`", "`TypeError`", "`[2, 14, 26, 41, 63]`"], a=0,
  x=["Đúng. List mutable; chỉ số 2 (phần tử thứ ba, 26) được thay bằng 28.",
     "Sai. Chỉ số bắt đầu từ 0, nên `lotto[2]` là phần tử thứ ba, không phải thứ hai.",
     "Sai. TypeError xảy ra với chuỗi (immutable); list cho phép gán theo chỉ số.",
     "Sai. Phép gán đã sửa list tại chỗ."]),
 dict(q="What is printed?", code="a = [1, 2, 3]\nb = a\nb.append(4)\nprint(a)", ref='copy', chk=True,
  o=["`[1, 2, 3, 4]`", "`[1, 2, 3]`", "`[4]`", "`None`"], a=0,
  x=["Đúng. `b = a` là alias: hai tên cùng một list, nên sửa qua `b` thì `a` cũng thấy.",
     "Sai. Muốn `a` không đổi thì phải sao chép bằng `b = a[:]`.",
     "Sai. `append` thêm vào cuối list có sẵn, không tạo list mới.",
     "Sai. Ta in `a`, không in giá trị trả về của `append`."]),
 dict(q="Which statement removes the last item and gives it back to you?", code="motorcycles = ['honda', 'yamaha', 'suzuki']", ref='methods',
  o=["`last = motorcycles.pop()`", "`del motorcycles[-1]`", "`motorcycles.remove(-1)`", "`last = motorcycles.reverse()`"], a=0,
  x=["Đúng. `pop()` xoá phần tử cuối và trả về nó.",
     "Sai. `del` xoá được nhưng không trả lại phần tử.",
     "Sai. `remove()` xoá theo **giá trị**; list không có giá trị -1 nên báo ValueError.",
     "Sai. `reverse()` chỉ đảo thứ tự và trả None."]),
 dict(q="What is printed?", code="cars = ['bmw', 'audi', 'toyota']\nnew = sorted(cars)\nprint(cars[0], new[0])", ref='sort', chk=True,
  o=["`bmw audi`", "`audi audi`", "`bmw bmw`", "`audi bmw`"], a=0,
  x=["Đúng. `sorted()` trả list mới đã sắp xếp; list gốc `cars` giữ nguyên thứ tự.",
     "Sai. `sorted()` không sửa list gốc (khác với `cars.sort()`).",
     "Sai. `new` đã được sắp xếp nên phần tử đầu là 'audi'.",
     "Sai. Bạn đảo ngược: list gốc không đổi, list mới mới được sắp xếp."]),
 dict(q="What is printed?", code="line = 'From stephen.marquard@uct.ac.za Sat Jan  5 09:14:16 2008'\nwords = line.split()\nprint(words[2])", ref='double', chk=True,
  o=["`Sat`", "`stephen.marquard@uct.ac.za`", "`From`", "`Jan`"], a=0,
  x=["Đúng. Chỉ số 0 là 'From', 1 là email, 2 là thứ trong tuần 'Sat'.",
     "Sai. Email là `words[1]`.",
     "Sai. 'From' là `words[0]`.",
     "Sai. 'Jan' là `words[3]`."]),
 dict(q="What is printed?", code="nums = [3, 41, 12, 9, 74, 15]\nprint(max(nums), len(nums), sum(nums))", ref='builtin', chk=True,
  o=["`74 6 154`", "`74 5 154`", "`3 6 154`", "`154 6 74`"], a=0,
  x=["Đúng. Lớn nhất 74, có 6 phần tử, tổng 154.",
     "Sai. List có 6 phần tử; `len` không đếm từ 0.",
     "Sai. 3 là `min(nums)`, không phải max.",
     "Sai. Thứ tự in là max, len, sum."]),
 dict(q="What does this list comprehension produce?", code="print([n * 2 for n in range(4) if n % 2 == 1])", ref='comp', chk=True,
  o=["`[2, 6]`", "`[0, 2, 4, 6]`", "`[1, 3]`", "`[2, 4, 6, 8]`"], a=0,
  x=["Đúng. `range(4)` cho 0, 1, 2, 3; chỉ giữ số lẻ 1 và 3, rồi nhân 2 được 2 và 6.",
     "Sai. Đó là kết quả khi không có điều kiện `if`.",
     "Sai. Đó là các số được giữ lại trước khi nhân 2.",
     "Sai. `range(4)` dừng trước 4 và có lọc số lẻ."]),
]

EX = [
 dict(title='Double split: đếm email theo tên miền', kind='write', ref='double',
  p="Đọc `mbox-short.txt`. Với mỗi dòng bắt đầu bằng `From ` (có dấu cách), dùng **double split** để lấy tên miền sau `@` và gom vào list `hosts`. Cuối cùng in `hosts` và `There were 8 lines`.",
  start="hosts = []\nfhand = open('mbox-short.txt')\n",
  sol="""hosts = []
fhand = open('mbox-short.txt')
count = 0
for line in fhand:
    line = line.rstrip()
    if not line.startswith('From '):
        continue
    words = line.split()
    email = words[1]
    pieces = email.split('@')
    hosts.append(pieces[1])
    count = count + 1
print(hosts)
print('There were', count, 'lines')""",
  hint="`words = line.split()` → `email = words[1]` → `email.split('@')[1]`. Nhớ lọc bằng `if not line.startswith('From '): continue`.",
  why="`'From '` có dấu cách để bỏ qua dòng header `From:`. Double split tách dòng trước, tách email sau.",
  tests=[dict(d='hosts có đủ 8 tên miền đúng thứ tự', t="assert hosts == ['uct.ac.za', 'media.berkeley.edu', 'umich.edu', 'iupui.edu', 'umich.edu', 'iupui.edu', 'iupui.edu', 'umich.edu'], f'hosts = {hosts}'"),
         dict(d='In There were 8 lines', has=['There were 8 lines'])]),
 dict(title='Trung bình bằng list', kind='write', ref='builtin',
  p="Nhập số bằng `input('Enter a number: ')` đến khi gõ `done`, cất vào list `numlist`. In `Average: ...` dùng `sum()` và `len()`, rồi in `Max: ...` dùng `max()`.",
  start="numlist = list()\n",
  sol="""numlist = list()
while True:
    inp = input('Enter a number: ')
    if inp == 'done':
        break
    numlist.append(float(inp))
print('Average:', sum(numlist) / len(numlist))
print('Max:', max(numlist))""",
  hint="Trong vòng lặp chỉ cần `numlist.append(float(inp))`. Tính toán sau vòng lặp.",
  why="Cất hết vào list rồi dùng hàm built-in, ngắn gọn hơn tự cộng dồn.",
  tests=[dict(d='3, 9, 5 → Average: 5.666666666666667, Max: 9.0', **{'in': ['3', '9', '5', 'done']}, has=['Average: 5.666666666666667', 'Max: 9.0']),
         dict(d='Có dùng list và sum()', **{'in': ['1', 'done']}, t="assert numlist == [1.0], f'numlist = {numlist}'\nassert 'sum(' in _SRC")]),
 dict(title='Từ duy nhất trong romeo.txt', kind='write', ref='in',
  p="Đọc `romeo.txt`. Tách mỗi dòng thành các từ. Thêm từ vào list `lst` **chỉ khi** nó chưa có trong list. Cuối cùng sắp xếp `lst` theo thứ tự chữ cái và in ra. (Bài tập 8.4 của py4e.)",
  start="fh = open('romeo.txt')\nlst = list()\n",
  sol="""fh = open('romeo.txt')
lst = list()
for line in fh:
    words = line.split()
    for word in words:
        if word not in lst:
            lst.append(word)
lst.sort()
print(lst)""",
  hint="Hai vòng `for` lồng nhau: dòng rồi từ. Dùng `if word not in lst:` rồi `append`. Sắp xếp bằng `lst.sort()` (không gán lại).",
  why="`not in` loại từ trùng; `lst.sort()` sửa tại chỗ, gán `lst = lst.sort()` sẽ làm `lst` thành None.",
  tests=[dict(d='Đủ 26 từ, đúng thứ tự', t="exp = sorted(set(open('romeo.txt').read().split()))\nassert lst == exp, f'lst có {len(lst)} từ: {lst[:5]}...'"),
         dict(d='Phần tử đầu là Arise và cuối là yonder', t="assert lst[0] == 'Arise' and lst[-1] == 'yonder'")]),
 dict(title='Sửa lỗi sort trả None', kind='fix', ref='sort',
  p="Hàm `top3(nums)` phải trả về **list 3 số lớn nhất**, theo thứ tự giảm dần. Ví dụ `top3([5, 1, 9, 7, 3])` trả về `[9, 7, 5]`. Code hiện báo lỗi. Hãy sửa, và **không được làm thay đổi** list gốc `nums`.",
  start="""def top3(nums):
    result = nums.sort(reverse=True)
    return result[:3]""",
  sol="""def top3(nums):
    result = sorted(nums, reverse=True)
    return result[:3]""",
  hint="`nums.sort()` trả None và sửa list gốc. Hàm nào trả về list mới?",
  why="`sorted(nums, reverse=True)` trả list mới giảm dần mà không đụng tới `nums`.",
  tests=[dict(d='top3([5, 1, 9, 7, 3]) == [9, 7, 5]', t="r = top3([5, 1, 9, 7, 3])\nassert r == [9, 7, 5], f'trả về {r!r}'"),
         dict(d='Không làm đổi list gốc', t="a = [5, 1, 9, 7, 3]\ntop3(a)\nassert a == [5, 1, 9, 7, 3], f'list gốc bị đổi thành {a}'")]),
 dict(title='Điền list comprehension', kind='fill', ref='comp',
  p="Điền vào chỗ trống để `upper_long` chứa các từ **dài hơn 3 ký tự**, viết hoa toàn bộ. Kết quả phải là `['PYTHON', 'LISTS', 'EASY']`.",
  start="""words = ['python', 'is', 'fun', 'lists', 'are', 'easy']
upper_long = [____ for w in words if ____]
print(upper_long)""",
  sol="""words = ['python', 'is', 'fun', 'lists', 'are', 'easy']
upper_long = [w.upper() for w in words if len(w) > 3]
print(upper_long)""",
  hint="Biểu thức đứng đầu là thứ được đưa vào list mới; điều kiện lọc đứng cuối.",
  why="`w.upper()` là giá trị cần lưu, `len(w) > 3` là điều kiện lọc.",
  tests=[dict(d="upper_long == ['PYTHON', 'LISTS', 'EASY']", t="assert upper_long == ['PYTHON', 'LISTS', 'EASY'], f'upper_long = {upper_long}'")]),
]

GLOSS = [
 ('Algorithm', 'thuật toán', 'Tập các bước để giải một bài toán.', 'coll'),
 ('Data structure', 'cấu trúc dữ liệu', 'Cách tổ chức dữ liệu trong máy tính.', 'coll'),
 ('Collection', 'tập hợp', 'Biến chứa nhiều giá trị: list, dict, tuple.', 'coll'),
 ('List', 'danh sách', 'Collection có thứ tự, viết trong `[ ]`, mutable.', 'coll'),
 ('Element', 'phần tử', 'Một giá trị nằm trong list.', 'coll'),
 ('Mutable', 'khả biến', 'Sửa được tại chỗ sau khi tạo (list, dict).', 'mut'),
 ('Alias', 'bí danh', 'Hai tên cùng trỏ vào một đối tượng: `b = a`.', 'copy'),
 ('append()', 'thêm vào cuối', 'Thêm một phần tử vào cuối list.', 'methods'),
 ('insert()', 'chèn', '`insert(i, x)` chèn x vào vị trí i.', 'methods'),
 ('extend()', 'nối thêm', 'Thêm từng phần tử của list khác vào cuối.', 'methods'),
 ('pop()', 'lấy ra và xoá', 'Xoá phần tử (mặc định cuối cùng) và trả về nó.', 'methods'),
 ('remove()', 'xoá theo giá trị', 'Xoá lần xuất hiện đầu tiên của một giá trị.', 'methods'),
 ('sort()', 'sắp xếp tại chỗ', 'Sắp xếp chính list, trả về None.', 'sort'),
 ('sorted()', 'hàm sắp xếp', 'Trả về list mới đã sắp xếp, list gốc giữ nguyên.', 'sort'),
 ('List comprehension', 'tạo list rút gọn', '`[expr for x in seq if cond]`.', 'comp'),
 ('split()', 'tách chuỗi', 'Tách chuỗi thành list; mặc định theo khoảng trắng.', 'split'),
 ('Delimiter', 'ký tự phân cách', 'Ký tự dùng để tách, như `;` trong `split(";")`.', 'split'),
 ('join()', 'ghép chuỗi', '`" ".join(lst)` ghép list chuỗi thành một chuỗi.', 'split'),
 ('Double split pattern', 'mẫu tách hai lần', 'Tách dòng, lấy một phần, rồi tách phần đó lần nữa.', 'double'),
]

CHEAT = """
- List `[ ]` mutable: `lst[i] = x` được. `b = a` alias; `b = a[:]` bản sao.
- `append(x)` 1 phần tử · `extend(lst)` nhiều · `insert(i, x)` · `pop()` trả về · `remove(x)` theo giá trị · `del lst[i]`.
- `lst.sort()` → **None**, sửa gốc · `sorted(lst)` → list mới. `reverse=True` giảm dần.
- `len max min sum`; `[x*2 for x in lst if x > 0]`.
- `s.split()` gộp khoảng trắng; `s.split(';')`; `' '.join(lst)`.

```py
words = line.split()      # double split
host = words[1].split('@')[1]
```
"""
