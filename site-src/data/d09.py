TITLE = 'Từ điển (dictionary)'
EN = 'Dictionaries'
PHASE = 2
PRE = ['l08']

QUIZ = [
 dict(q="What is printed?", code="d = {}\nd['a'] = d.get('a', 0) + 1\nd['a'] = d.get('a', 0) + 1\nprint(d)", ref='get', chk=True,
  o=["`{'a': 2}`", "`{'a': 1}`", "`KeyError`", "`{'a': 0}`"], a=0,
  x=["Đúng. Lần đầu `get` trả 0 nên gán 1; lần sau `get` trả 1 nên gán 2.",
     "Sai. Dòng thứ ba đọc lại giá trị 1 và cộng thêm 1.",
     "Sai. `get` có giá trị mặc định nên không bao giờ báo KeyError.",
     "Sai. `get` trả 0 nhưng còn `+ 1` rồi mới gán."]),
 dict(q="What does `'x' in d` check for a dictionary `d`?", code="d = {'a': 'x'}\nprint('x' in d)", ref='keyerror', chk=True,
  o=["`False`", "`True`", "`KeyError`", "`'a'`"], a=0,
  x=["Đúng. `in` kiểm tra **key**; 'x' là value, không phải key, nên kết quả False.",
     "Sai. 'x' chỉ là value. Muốn kiểm tra value phải viết `'x' in d.values()`.",
     "Sai. `in` không bao giờ báo KeyError, nó trả True/False.",
     "Sai. `in` trả về Boolean."]),
 dict(q="What happens here?", code="ccc = dict()\nprint(ccc['csev'])", ref='keyerror', chk=True,
  o=["`KeyError`", "`None`", "`0`", "`IndexError`"], a=0,
  x=["Đúng. Truy cập key chưa tồn tại bằng `[]` báo KeyError.",
     "Sai. Trả None là cách của `ccc.get('csev')`, không phải `ccc['csev']`.",
     "Sai. Dictionary không tự trả 0; muốn vậy phải dùng `get('csev', 0)`.",
     "Sai. IndexError dành cho list/chuỗi; dictionary báo KeyError."]),
 dict(q="What is printed?", code="jjj = {'chuck': 1, 'fred': 42, 'jan': 100}\nprint(list(jjj))", ref='loop', chk=True,
  o=["`['chuck', 'fred', 'jan']`", "`[1, 42, 100]`", "`[('chuck', 1), ('fred', 42), ('jan', 100)]`", "`['chuck', 1, 'fred', 42, 'jan', 100]`"], a=0,
  x=["Đúng. Chuyển dictionary thành list (hay duyệt nó) chỉ lấy các **key**.",
     "Sai. Đó là `list(jjj.values())`.",
     "Sai. Đó là `list(jjj.items())`.",
     "Sai. Key và value không bị trộn vào một list phẳng."]),
 dict(q="Which line correctly counts `word` in the dictionary `counts`?", ref='get',
  o=["`counts[word] = counts.get(word, 0) + 1`", "`counts[word] = counts[word] + 1`", "`counts.get(word, 0) + 1`", "`counts[word] = counts.get(word) + 1`"], a=0,
  x=["Đúng. `get(word, 0)` trả 0 khi từ chưa có, nên không lỗi và ghi kết quả vào dict.",
     "Sai. Lần đầu gặp `word` sẽ báo KeyError vì key chưa có.",
     "Sai. Dòng này tính ra một số nhưng không gán lại, nên dict không thay đổi.",
     "Sai. Không có default, `get` trả None cho từ mới, và `None + 1` báo TypeError."]),
 dict(q="Since which Python version do dictionaries keep **insertion order**?", ref='literal',
  o=["Python 3.7", "Python 2.7", "Python 3.0", "They are always sorted by key"], a=0,
  x=["Đúng. Từ Python 3.7, dictionary nhớ thứ tự các key được thêm vào.",
     "Sai. Python 2.7 không đảm bảo thứ tự.",
     "Sai. Python 3.0 chưa đảm bảo thứ tự chèn.",
     "Sai. Insertion order **không** phải sorted order; dictionary không tự sắp xếp."]),
 dict(q="What is printed?", code="counts = dict()\nnames = ['csev', 'cwen', 'csev', 'zqian', 'cwen']\nfor name in names:\n    counts[name] = counts.get(name, 0) + 1\nprint(counts)", ref='count', chk=True,
  o=["`{'csev': 2, 'cwen': 2, 'zqian': 1}`", "`{'csev': 1, 'cwen': 1, 'zqian': 1}`", "`{'cwen': 2, 'csev': 2, 'zqian': 1}`", "`['csev', 'cwen', 'zqian']`"], a=0,
  x=["Đúng. 'csev' và 'cwen' xuất hiện 2 lần, 'zqian' 1 lần; thứ tự là thứ tự chèn.",
     "Sai. Lần gặp thứ hai cộng thêm 1, không ghi đè thành 1.",
     "Sai. 'csev' được thêm trước nên đứng trước (insertion order).",
     "Sai. Kết quả là dictionary, không phải list."]),
 dict(q="What is printed?", code="d = {'a': 10, 'b': 1}\nfor k, v in d.items():\n    print(k, v)", ref='loop', chk=True,
  o=["`a 10 b 1`", "`a b`", "`10 1`", "`('a', 10) ('b', 1)`"], a=0,
  x=["Đúng. `items()` cho từng cặp; `k` nhận key, `v` nhận value.",
     "Sai. In cả `k` và `v`, không chỉ key.",
     "Sai. In cả key và value.",
     "Sai. Tuple đã được tách thành hai biến nên in ra không có ngoặc."]),
 dict(q="Which of these **cannot** be used as a dictionary key?", ref='literal',
  o=["`['a', 'b']` (a list)", "`'abc'` (a string)", "`42` (an int)", "`('a', 'b')` (a tuple)"], a=0,
  x=["Đúng. List mutable nên không dùng làm key được (TypeError: unhashable type).",
     "Sai. Chuỗi immutable, là loại key phổ biến nhất.",
     "Sai. Số nguyên dùng làm key được.",
     "Sai. Tuple immutable nên dùng làm key được."]),
 dict(q="In the 'most common word' program, why update both variables together?", code="for word, count in counts.items():\n    if bigcount is None or count > bigcount:\n        bigword = word\n        bigcount = count", ref='bigword',
  o=["So the stored word always matches the stored (largest) count", "Because `items()` requires two assignments", "To avoid a KeyError", "Because `None` cannot be compared"], a=0,
  x=["Đúng. `bigword` phải luôn đi cùng `bigcount`; chỉ cập nhật một biến sẽ cho kết quả lệch nhau.",
     "Sai. `items()` không bắt buộc gì về phép gán bên trong.",
     "Sai. Code chỉ duyệt key có sẵn nên không có KeyError.",
     "Sai. Việc so sánh với None được xử lý bằng `bigcount is None or ...` (short-circuit)."]),
]

EX = [
 dict(title='Đếm email theo người gửi', kind='write', ref='bigword',
  p="Đọc `mbox-short.txt`. Với mỗi dòng bắt đầu bằng `From ` (có dấu cách), lấy địa chỉ email (từ thứ hai) và đếm vào dictionary `counts`. Sau đó tìm người gửi nhiều nhất và in `zqian@umich.edu 3`. (Bài tập 9.4 của py4e.)",
  start="counts = dict()\nfhand = open('mbox-short.txt')\n",
  sol="""counts = dict()
fhand = open('mbox-short.txt')
for line in fhand:
    if not line.startswith('From '):
        continue
    words = line.split()
    sender = words[1]
    counts[sender] = counts.get(sender, 0) + 1

bigname = None
bigcount = None
for name, count in counts.items():
    if bigcount is None or count > bigcount:
        bigname = name
        bigcount = count
print(bigname, bigcount)""",
  hint="Đếm bằng `counts[sender] = counts.get(sender, 0) + 1`, rồi duyệt `counts.items()` với mẫu `None`.",
  why="Kết hợp lọc dòng `From `, double loop, `get()` và mẫu tìm lớn nhất.",
  tests=[dict(d="counts đúng: zqian 3, cwen 2, ...", t="assert counts == {'stephen.marquard@uct.ac.za': 1, 'louis@media.berkeley.edu': 1, 'zqian@umich.edu': 3, 'rjlowe@iupui.edu': 1, 'cwen@iupui.edu': 2}, f'counts = {counts}'"),
         dict(d='In zqian@umich.edu 3', has=['zqian@umich.edu 3'])]),
 dict(title='Đếm theo thứ trong tuần', kind='write', ref='count',
  p="Đọc `mbox-short.txt`, với các dòng bắt đầu bằng `From ` lấy **thứ trong tuần** (từ thứ ba, ví dụ `Sat`) và đếm vào dictionary `days`. In `days`. Kết quả phải là `{'Sat': 1, 'Fri': 4, 'Thu': 3}`. (Bài tập 9.2 của py4e.)",
  start="days = dict()\n",
  sol="""days = dict()
for line in open('mbox-short.txt'):
    if not line.startswith('From '):
        continue
    words = line.split()
    day = words[2]
    days[day] = days.get(day, 0) + 1
print(days)""",
  hint="`words[2]` là thứ trong tuần. Dùng `get(day, 0) + 1`.",
  why="Giống đếm người gửi, chỉ đổi chỉ số từ `[1]` sang `[2]`.",
  tests=[dict(d="days == {'Sat': 1, 'Fri': 4, 'Thu': 3}", t="assert days == {'Sat': 1, 'Fri': 4, 'Thu': 3}, f'days = {days}'")]),
 dict(title='Đếm chữ cái bằng get()', kind='fill', ref='get',
  p="Điền chỗ trống để hàm `letter_counts(word)` trả về dictionary đếm số lần mỗi ký tự xuất hiện. Ví dụ `letter_counts('banana')` trả về `{'b': 1, 'a': 3, 'n': 2}`.",
  start="""def letter_counts(word):
    d = ____
    for ch in word:
        d[ch] = ____
    return d""",
  sol="""def letter_counts(word):
    d = dict()
    for ch in word:
        d[ch] = d.get(ch, 0) + 1
    return d""",
  hint="Bắt đầu với dictionary rỗng; mỗi ký tự dùng mẫu `get(..., 0) + 1`.",
  why="Mẫu đếm áp dụng cho bất kỳ thứ gì duyệt được, kể cả từng ký tự của chuỗi.",
  tests=[dict(d="letter_counts('banana') == {'b': 1, 'a': 3, 'n': 2}", t="r = letter_counts('banana')\nassert r == {'b': 1, 'a': 3, 'n': 2}, f'trả về {r!r}'"),
         dict(d="letter_counts('') == {}", t="assert letter_counts('') == {}")]),
 dict(title='Sửa lỗi KeyError khi đếm', kind='fix', ref='keyerror',
  p="Hàm `count_words(text)` đếm số lần mỗi từ xuất hiện, nhưng báo **KeyError**. Hãy sửa để `count_words('a b a')` trả về `{'a': 2, 'b': 1}`.",
  start="""def count_words(text):
    counts = {}
    for w in text.split():
        counts[w] = counts[w] + 1
    return counts""",
  sol="""def count_words(text):
    counts = {}
    for w in text.split():
        counts[w] = counts.get(w, 0) + 1
    return counts""",
  hint="Lần đầu gặp một từ, `counts[w]` chưa tồn tại. Dùng method nào để có giá trị mặc định?",
  why="`counts.get(w, 0)` trả 0 cho từ mới nên không còn KeyError.",
  tests=[dict(d="count_words('a b a') == {'a': 2, 'b': 1}", t="r = count_words('a b a')\nassert r == {'a': 2, 'b': 1}, f'trả về {r!r}'"),
         dict(d='Đếm đúng câu dài', t="r = count_words('the car and the car and the tent')\nassert r == {'the': 3, 'car': 2, 'and': 2, 'tent': 1}, f'trả về {r!r}'")]),
 dict(title='Tra cứu dictionary lồng nhau', kind='write', ref='nest',
  p="Cho dictionary `users` bên dưới. Viết hàm `where(username)` trả về chuỗi dạng `'Marie lives in Paris'` (dùng `.title()`), hoặc `'unknown'` nếu username không có trong `users`.",
  start="""users = {
    'aeinstein': {'first': 'albert', 'location': 'princeton'},
    'mcurie': {'first': 'marie', 'location': 'paris'},
}

def where(username):
    pass
""",
  sol="""users = {
    'aeinstein': {'first': 'albert', 'location': 'princeton'},
    'mcurie': {'first': 'marie', 'location': 'paris'},
}

def where(username):
    if username not in users:
        return 'unknown'
    info = users[username]
    return info['first'].title() + ' lives in ' + info['location'].title()""",
  hint="Kiểm tra `username not in users` trước. `users[username]` là một dictionary con có key `'first'` và `'location'`.",
  why="Truy cập lồng nhau đọc từ trái sang phải; kiểm tra `in` trước giúp tránh KeyError.",
  tests=[dict(d="where('mcurie') == 'Marie lives in Paris'", t="r = where('mcurie')\nassert r == 'Marie lives in Paris', f'trả về {r!r}'"),
         dict(d="where('aeinstein') == 'Albert lives in Princeton'", t="assert where('aeinstein') == 'Albert lives in Princeton'"),
         dict(d="where('nobody') == 'unknown'", t="assert where('nobody') == 'unknown'")]),
]

GLOSS = [
 ('Dictionary', 'từ điển', 'Collection gồm các cặp key: value, tra cứu bằng key.', 'vs'),
 ('Key', 'khoá', 'Nhãn dùng để tra cứu value; phải là kiểu immutable.', 'vs'),
 ('Value', 'giá trị', 'Dữ liệu gắn với một key.', 'vs'),
 ('Key-value pair', 'cặp khoá – giá trị', 'Một mục trong dictionary: `key: value`.', 'vs'),
 ('Associative array', 'mảng kết hợp', 'Tên gọi dictionary trong Perl/PHP.', 'vs'),
 ('Literal', 'giá trị viết trực tiếp', 'Giá trị viết thẳng trong code, như `{"a": 1}`.', 'literal'),
 ('Insertion order', 'thứ tự chèn', 'Từ Python 3.7, dict giữ thứ tự các key được thêm vào.', 'literal'),
 ('KeyError', 'lỗi không có khoá', 'Truy cập key không tồn tại bằng `d[key]`.', 'keyerror'),
 ('get()', 'lấy có mặc định', '`d.get(k, default)` trả value hoặc default, không lỗi.', 'get'),
 ('Counting pattern', 'mẫu đếm', '`counts[w] = counts.get(w, 0) + 1`.', 'count'),
 ('items()', 'các cặp', 'Trả về các tuple `(key, value)`.', 'loop'),
 ('keys() / values()', 'các khoá / các giá trị', 'Trả về các key / các value của dict.', 'loop'),
 ('Set', 'tập hợp', 'Collection không có phần tử trùng lặp: `set(lst)`.', 'loop'),
 ('Nesting', 'lồng nhau', 'Cất list/dict bên trong list/dict khác.', 'nest'),
]

CHEAT = """
- `d = {'a': 1}`; `{}` rỗng. Thêm/sửa `d[k] = v`, xoá `del d[k]`. Tra bằng **key**.
- Key chưa có: `d[k]` → **KeyError**; `d.get(k, 0)` → 0. `k in d` kiểm tra **key**.
- Giữ thứ tự chèn (3.7+), không tự sắp xếp. Key phải immutable (không dùng list).
- `for k in d` (key) · `d.values()` · `for k, v in d.items():`.

```py
counts[w] = counts.get(w, 0) + 1
for w, c in counts.items():
    if big is None or c > big: bw, big = w, c
```
"""
