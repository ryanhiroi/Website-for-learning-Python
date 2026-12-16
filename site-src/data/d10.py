TITLE = 'Tuple và sắp xếp dictionary'
EN = 'Tuples'
PHASE = 2
PRE = ['l09', 'l08']

QUIZ = [
 dict(q="What happens here?", code="z = (5, 4, 3)\nz[2] = 0", ref='immut', chk=True,
  o=["`TypeError`", "`AttributeError`", "`(5, 4, 0)`", "`IndexError`"], a=0,
  x=["Đúng. Tuple immutable; gán vào chỉ số báo TypeError: 'tuple' object does not support item assignment.",
     "Sai. AttributeError xảy ra khi gọi method không tồn tại như `z.sort()`.",
     "Sai. Tuple không sửa được tại chỗ.",
     "Sai. Chỉ số 2 hợp lệ; vấn đề là tuple không cho gán."]),
 dict(q="What happens here?", code="x = (3, 2, 1)\nx.sort()", ref='immut', chk=True,
  o=["`AttributeError`", "`TypeError`", "`(1, 2, 3)`", "`None`"], a=0,
  x=["Đúng. Tuple không có method `sort`: AttributeError: 'tuple' object has no attribute 'sort'.",
     "Sai. TypeError là khi gán vào chỉ số; ở đây là gọi method không tồn tại.",
     "Sai. Tuple không sắp xếp tại chỗ được; dùng `sorted(x)` để có list mới.",
     "Sai. Chương trình báo lỗi trước khi trả về gì."]),
 dict(q="Which methods does a tuple have (besides special `__` methods)?", ref='immut',
  o=["`count` and `index`", "`append` and `sort`", "`count`, `index` and `sort`", "No methods at all"], a=0,
  x=["Đúng. `dir(tuple())` chỉ có hai method thường: count và index.",
     "Sai. Đó là method sửa đổi của list; tuple immutable nên không có.",
     "Sai. Tuple không có `sort`.",
     "Sai. Tuple vẫn có count và index để đọc dữ liệu."]),
 dict(q="What is the result?", code="print((0, 1, 2000000) < (0, 3, 4))", ref='cmp', chk=True,
  o=["`True`", "`False`", "`TypeError`", "`(0, 1, 4)`"], a=0,
  x=["Đúng. Phần tử đầu bằng nhau (0 = 0), phần tử thứ hai 1 < 3 nên kết luận True; phần tử thứ ba không được xét.",
     "Sai. 2000000 > 4 không quan trọng, vì phép so sánh đã dừng ở phần tử thứ hai.",
     "Sai. So sánh tuple các số hoàn toàn hợp lệ.",
     "Sai. Phép so sánh trả Boolean."]),
 dict(q="What is printed?", code="d = {'a': 10, 'c': 22, 'b': 1}\nprint(sorted(d.items()))", ref='sortkey', chk=True,
  o=["`[('a', 10), ('b', 1), ('c', 22)]`", "`[('b', 1), ('a', 10), ('c', 22)]`", "`[('a', 10), ('c', 22), ('b', 1)]`", "`['a', 'b', 'c']`"], a=0,
  x=["Đúng. Tuple so phần tử đầu (key) trước, nên sắp theo key.",
     "Sai. Đó là sắp theo value; muốn vậy phải đảo thành (v, k).",
     "Sai. Đó là thứ tự chèn ban đầu, chưa sắp xếp.",
     "Sai. `sorted(d.items())` giữ nguyên các cặp tuple, không chỉ key."]),
 dict(q="What is printed?", code="c = {'a': 10, 'b': 1, 'c': 22}\nprint(sorted([(v, k) for k, v in c.items()], reverse=True))", ref='sortval', chk=True,
  o=["`[(22, 'c'), (10, 'a'), (1, 'b')]`", "`[(1, 'b'), (10, 'a'), (22, 'c')]`", "`[('c', 22), ('b', 1), ('a', 10)]`", "`[('c', 22), ('a', 10), ('b', 1)]`"], a=0,
  x=["Đúng. Đảo thành (value, key) rồi sắp giảm dần theo value.",
     "Sai. Đó là thứ tự tăng dần, khi không có `reverse=True`.",
     "Sai. Tuple đã đảo thành (v, k), và đây là sắp giảm dần theo key.",
     "Sai. Thứ tự đúng nhưng tuple trong kết quả là (v, k), không phải (k, v)."]),
 dict(q="What is printed?", code="a, b = 1, 2\na, b = b, a\nprint(a, b)", ref='assign', chk=True,
  o=["`2 1`", "`1 2`", "`2 2`", "`1 1`"], a=0,
  x=["Đúng. Vế phải được tính trước thành (2, 1), rồi mới gán cho a, b.",
     "Sai. Dòng hai đã đổi chỗ hai giá trị.",
     "Sai. Python không gán `a = b` rồi mới `b = a`; nó tính cả vế phải trước.",
     "Sai. Cùng lý do: vế phải được tính trọn vẹn trước khi gán."]),
 dict(q="What is `type((3))`?", code="print(type((3)), type((3,)))", ref='like', chk=True,
  o=["`<class 'int'> <class 'tuple'>`", "`<class 'tuple'> <class 'tuple'>`", "`<class 'int'> <class 'int'>`", "`<class 'tuple'> <class 'int'>`"], a=0,
  x=["Đúng. `(3)` chỉ là số 3 trong ngoặc; dấu phẩy mới tạo tuple, nên `(3,)` là tuple.",
     "Sai. Không có dấu phẩy thì không phải tuple.",
     "Sai. `(3,)` có dấu phẩy nên là tuple một phần tử.",
     "Sai. Bạn đảo ngược hai trường hợp."]),
 dict(q="What does `d.items()` contain?", code="d = {'csev': 2, 'cwen': 4}\nprint(list(d.items()))", ref='dict', chk=True,
  o=["`[('csev', 2), ('cwen', 4)]`", "`['csev', 'cwen']`", "`[2, 4]`", "`[['csev', 2], ['cwen', 4]]`"], a=0,
  x=["Đúng. `items()` cho các tuple (key, value).",
     "Sai. Đó là `list(d.keys())`.",
     "Sai. Đó là `list(d.values())`.",
     "Sai. Mỗi cặp là **tuple** (ngoặc tròn), không phải list."]),
 dict(q="Why are tuples often preferred over lists for temporary values?", ref='immut',
  o=["They are simpler, use less memory and are faster because they cannot change", "They can store more elements than lists", "They are automatically sorted", "They can be modified more easily"], a=0,
  x=["Đúng. Không phải hỗ trợ sửa đổi nên tuple đơn giản, nhẹ và nhanh hơn.",
     "Sai. Tuple không chứa được nhiều hơn list.",
     "Sai. Tuple giữ nguyên thứ tự bạn viết, không tự sắp xếp.",
     "Sai. Ngược lại: tuple không sửa được."]),
]

EX = [
 dict(title='Điểm theo thứ tự giảm dần', kind='write', ref='sortval',
  p="Cho `d = {'toan': 8, 'ly': 9, 'hoa': 7}`. In các môn theo điểm **giảm dần**, mỗi dòng `môn điểm`, tức là `ly 9`, `toan 8`, `hoa 7`. Dùng mẹo tuple `(value, key)`.",
  start="d = {'toan': 8, 'ly': 9, 'hoa': 7}\n",
  sol="""d = {'toan': 8, 'ly': 9, 'hoa': 7}
tmp = [(v, k) for k, v in d.items()]
for v, k in sorted(tmp, reverse=True):
    print(k, v)""",
  hint="Tạo list `(v, k)`, `sorted(..., reverse=True)`, rồi in `k, v`.",
  why="Tuple so phần tử đầu trước; đặt value ở đầu thì sắp theo value.",
  tests=[dict(d='In ly 9 / toan 8 / hoa 7', has=['ly 9\ntoan 8\nhoa 7'])]),
 dict(title='Phân bố giờ gửi email', kind='write', ref='sortkey',
  p="Đọc `mbox-short.txt`. Với mỗi dòng bắt đầu bằng `From `, lấy **giờ** từ phần thời gian (ví dụ `09:14:16` → `09`) và đếm. Sau đó in số đếm **sắp theo giờ**, mỗi dòng `giờ số_lần`. (Bài tập 10.2 của py4e.)",
  start="counts = dict()\n",
  sol="""counts = dict()
for line in open('mbox-short.txt'):
    if not line.startswith('From '):
        continue
    words = line.split()
    time = words[5]
    hour = time.split(':')[0]
    counts[hour] = counts.get(hour, 0) + 1
for k, v in sorted(counts.items()):
    print(k, v)""",
  hint="`words[5]` là thời gian; `time.split(':')[0]` lấy giờ. In bằng `for k, v in sorted(counts.items()):`.",
  why="Double split (dòng, rồi thời gian) + mẫu đếm + `sorted(d.items())` để sắp theo key.",
  tests=[dict(d='In đúng 7 dòng theo giờ tăng dần', has=['09 1\n14 1\n15 2\n16 1\n18 1\n19 1\n21 1'])]),
 dict(title='Top 3 từ trong romeo.txt', kind='fill', ref='sortval',
  p="Điền vào chỗ trống để in 3 từ xuất hiện nhiều nhất trong `romeo.txt` dưới dạng `từ số_lần`. Kết quả mong đợi: `the 3`, `is 3`, `and 3`.",
  start="""counts = {}
for line in open('romeo.txt'):
    for word in line.split():
        counts[word] = counts.get(word, 0) + 1

lst = []
for key, val in counts.items():
    lst.append(____)

lst = sorted(lst, ____)
for val, key in lst[____]:
    print(key, val)""",
  sol="""counts = {}
for line in open('romeo.txt'):
    for word in line.split():
        counts[word] = counts.get(word, 0) + 1

lst = []
for key, val in counts.items():
    lst.append((val, key))

lst = sorted(lst, reverse=True)
for val, key in lst[:3]:
    print(key, val)""",
  hint="Đảo thành `(val, key)`, sắp giảm dần bằng `reverse=True`, rồi cắt 3 phần tử đầu.",
  why="Khi cùng số lần, `reverse=True` xếp theo key giảm dần: 'the' > 'is' > 'and'.",
  tests=[dict(d='In the 3 / is 3 / and 3', has=['the 3\nis 3\nand 3'])]),
 dict(title='Sửa lỗi sắp xếp tuple', kind='fix', ref='immut',
  p="Hàm `sorted_scores(scores)` nhận một **tuple** điểm và phải trả về **list** điểm tăng dần. Code hiện báo lỗi. Hãy sửa để `sorted_scores((7, 3, 9))` trả về `[3, 7, 9]`.",
  start="""def sorted_scores(scores):
    scores.sort()
    return scores""",
  sol="""def sorted_scores(scores):
    return sorted(scores)""",
  hint="Tuple không có method `sort`. Hàm built-in nào nhận mọi dãy và trả list mới?",
  why="`sorted()` nhận tuple và trả về list mới đã sắp xếp.",
  tests=[dict(d='sorted_scores((7, 3, 9)) == [3, 7, 9]', t="r = sorted_scores((7, 3, 9))\nassert r == [3, 7, 9], f'trả về {r!r}'")]),
 dict(title='Hàm trả về nhiều giá trị', kind='write', ref='assign',
  p="Viết hàm `min_max(nums)` trả về **tuple** `(nhỏ nhất, lớn nhất)` của list `nums`. Sau đó dùng tuple assignment `lo, hi = min_max([9, 41, 12, 3, 74, 15])` và in `3 74`.",
  start="def min_max(nums):\n    pass\n",
  sol="""def min_max(nums):
    return (min(nums), max(nums))

lo, hi = min_max([9, 41, 12, 3, 74, 15])
print(lo, hi)""",
  hint="`return min(nums), max(nums)` đã là tuple (dấu phẩy tạo tuple).",
  why="Trả tuple rồi tách ra bằng tuple assignment là cách Python trả về nhiều giá trị.",
  tests=[dict(d='min_max([9, 41, 12, 3, 74, 15]) == (3, 74)', t="r = min_max([9, 41, 12, 3, 74, 15])\nassert r == (3, 74), f'trả về {r!r}'"),
         dict(d='Trả về tuple', t="assert type(min_max([1, 2])) == tuple"),
         dict(d='In 3 74', has=['3 74'])]),
]

GLOSS = [
 ('Tuple', 'bộ giá trị bất biến', 'Dãy có thứ tự trong `( )`, không sửa được.', 'like'),
 ('Sequence', 'dãy có thứ tự', 'Kiểu có chỉ số và duyệt được: string, list, tuple.', 'like'),
 ('AttributeError', 'lỗi thuộc tính', 'Gọi method/attribute không tồn tại, như `tuple.sort()`.', 'immut'),
 ('Tuple assignment', 'gán bằng tuple', '`x, y = 4, "fred"`: gán nhiều biến theo thứ tự.', 'assign'),
 ('Multiple assignment', 'gán nhiều biến', 'Tên sách dùng cho tuple assignment: `x, y, z = 0, 0, 0`.', 'assign'),
 ('Swap', 'đổi chỗ', '`a, b = b, a`.', 'assign'),
 ('Comparable', 'so sánh được', 'Tuple so sánh từng phần tử từ trái sang phải.', 'cmp'),
 ('sorted(d.items())', 'sắp theo key', 'List các tuple (key, value) sắp theo key.', 'sortkey'),
 ('(value, key) trick', 'mẹo đảo cặp', 'Đảo thành (v, k) để sắp dictionary theo value.', 'sortval'),
]

CHEAT = """
- Tuple `( )` immutable, chỉ có `count`, `index`. `(3,)` một phần tử. Nhanh và nhẹ hơn list.
- `t[0] = 5` → TypeError · `t.sort()` → AttributeError · gán lại cả biến thì được.
- `x, y = 4, 'fred'`; swap `a, b = b, a`. So sánh tuple: từ trái sang, dừng ở chỗ khác nhau.
- Theo key: `sorted(d.items())`. Theo value: đảo `(v, k)`.

```py
lst = sorted([(v, k) for k, v in counts.items()], reverse=True)
for v, k in lst[:10]: print(k, v)
```
"""
