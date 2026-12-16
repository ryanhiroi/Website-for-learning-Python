TITLE = 'Biểu thức chính quy (regex)'
EN = 'Regular Expressions'
PHASE = 1
PRE = ['l06']

QUIZ = [
 dict(q="What does this print?", code="import re\nx = 'From: Using the : character'\nprint(re.findall('^F.+:', x))", ref='greedy', chk=True,
  o=["`['From: Using the :']`", "`['From:']`", "`['From: Using the : character']`", "`[]`"], a=0,
  x=["Đúng. `.+` là greedy nên kéo tới dấu `:` **cuối cùng** có thể.",
     "Sai. Đó là kết quả của bản non-greedy `^F.+?:`.",
     "Sai. Pattern phải kết thúc bằng `:`, nên không lấy phần ` character` phía sau.",
     "Sai. Chuỗi bắt đầu bằng F và có dấu `:`, nên chắc chắn khớp."]),
 dict(q="What does this print?", code="import re\nx = 'My 2 favorite numbers are 19 and 42'\nprint(re.findall('[0-9]+', x))", ref='findall', chk=True,
  o=["`['2', '19', '42']`", "`[2, 19, 42]`", "`['2', '1', '9', '4', '2']`", "`True`"], a=0,
  x=["Đúng. `[0-9]+` lấy từng cụm chữ số liền nhau, và kết quả là list **chuỗi**.",
     "Sai. `findall` trả về chuỗi, không tự đổi sang int.",
     "Sai. Có `+` nên các chữ số liền nhau được gom thành một cụm.",
     "Sai. `findall` trả list; trả True/False là cách dùng của `re.search`."]),
 dict(q="What does `re.findall` return when nothing matches?", code="import re\nprint(re.findall('[AEIOU]+', 'My 2 favorite numbers are 19 and 42'))", ref='findall', chk=True,
  o=["`[]`", "`None`", "`-1`", "`IndexError`"], a=0,
  x=["Đúng. Không khớp thì trả list rỗng (ở đây chuỗi không có nguyên âm viết hoa).",
     "Sai. `re.search` mới trả None khi không khớp; `findall` luôn trả list.",
     "Sai. -1 là cách `str.find()` báo không tìm thấy.",
     "Sai. `findall` không báo lỗi khi không khớp."]),
 dict(q="What does this print?", code="import re\nx = 'From stephen.marquard@uct.ac.za Sat Jan  5 09:14:16 2008'\nprint(re.findall(r'^From (\\S+@\\S+)', x))", ref='group', chk=True,
  o=["`['stephen.marquard@uct.ac.za']`", "`['From stephen.marquard@uct.ac.za']`", "`['uct.ac.za']`", "`[]`"], a=0,
  x=["Đúng. Có ngoặc nên `findall` chỉ trả phần trong ngoặc, chữ `From ` bị loại.",
     "Sai. `From ` nằm ngoài ngoặc nên không có trong kết quả.",
     "Sai. Ngoặc bao cả `\\S+@\\S+` (cả email), không chỉ phần sau @.",
     "Sai. Dòng bắt đầu đúng bằng `From ` nên pattern khớp."]),
 dict(q="In a regex, what does `\\S` match?", ref='guide',
  o=["One non-whitespace character", "One whitespace character", "Any string", "The letter S"], a=0,
  x=["Đúng. `\\S` (chữ S hoa) khớp một ký tự **không phải** khoảng trắng.",
     "Sai. Đó là `\\s` (chữ s thường).",
     "Sai. Một chuỗi bất kỳ là `.*`; `\\S` chỉ khớp **một** ký tự.",
     "Sai. Dấu `\\` biến `S` thành ký hiệu đặc biệt, không còn là chữ S thường."]),
 dict(q="What is the difference between `^` in `'^From'` and in `'[^ ]'`?", ref='guide',
  o=["In `^From` it means start of line; in `[^ ]` it means \"not\" (negation)", "Both mean start of line", "Both mean \"not\"", "In `^From` it means \"not\"; in `[^ ]` it means start of line"], a=0,
  x=["Đúng. Cùng một ký tự nhưng hai nghĩa: ở đầu pattern là đầu dòng, ở đầu ngoặc vuông là phủ định tập.",
     "Sai. Trong ngoặc vuông, `^` không còn nghĩa là đầu dòng.",
     "Sai. Ở đầu pattern, `^` là neo đầu dòng.",
     "Sai. Bạn đã đảo ngược hai nghĩa."]),
 dict(q="Which pattern turns `+` into **non-greedy**?", ref='greedy',
  o=["`.+?`", "`.?+`", "`?.+`", "`.++`"], a=0,
  x=["Đúng. Đặt `?` ngay sau `+` (hoặc `*`) để khớp chuỗi ngắn nhất.",
     "Sai thứ tự: `?` phải đứng **sau** `+`.",
     "Sai. `?` đứng đầu pattern không có ký tự nào để áp dụng, báo lỗi.",
     "Sai. `++` không phải cách viết non-greedy trong Python."]),
 dict(q="What does this print?", code="import re\nprint(re.findall('^A.+?b', 'Aaaab bbb'))", ref='greedy', chk=True,
  o=["`['Aaaab']`", "`['Aaaab bbb']`", "`['Aaaa']`", "`['b']`"], a=0,
  x=["Đúng. Non-greedy dừng ở chữ `b` đầu tiên có thể.",
     "Sai. Đó là kết quả của bản greedy `^A.+b`.",
     "Sai. Pattern bắt buộc kết thúc bằng `b`, nên `b` có trong kết quả.",
     "Sai. Pattern bắt đầu bằng `^A`, nên kết quả phải bắt đầu bằng A."]),
 dict(q="Why does the spam program use `if len(stuff) != 1: continue`?", code="stuff = re.findall('^X-DSPAM-Confidence: ([0-9.]+)', line)\nif len(stuff) != 1:\n    continue\nnum = float(stuff[0])", ref='spam',
  o=["To skip lines that don't match, so `stuff[0]` never causes an IndexError", "To stop the loop after the first match", "To convert the string to a float", "Because `findall` returns None for non-matching lines"], a=0,
  x=["Đúng. Dòng không khớp cho list rỗng; `continue` bỏ qua để không truy cập `stuff[0]` trên list rỗng.",
     "Sai. `continue` không dừng vòng lặp; dừng là việc của `break`.",
     "Sai. Việc đổi kiểu do `float(stuff[0])` làm.",
     "Sai. `findall` trả list rỗng, không trả None."]),
 dict(q="Which pattern extracts `$10.00` from `'We just received $10.00 for cookies.'`?", code="import re\nx = 'We just received $10.00 for cookies.'", ref='escape',
  o=["`r'\\$[0-9.]+'`", "`r'$[0-9.]+'`", "`r'\\$[0-9]+'`", "`r'[0-9.]+\\$'`"], a=0,
  x=["Đúng. `\\$` là dấu đô la thật, `[0-9.]+` lấy chữ số và dấu chấm.",
     "Sai. Không có `\\`, `$` nghĩa là cuối dòng nên không khớp gì.",
     "Sai. Thiếu dấu chấm trong tập nên chỉ lấy được `$10`.",
     "Sai. Pattern này cần dấu $ đứng **sau** con số."]),
]

EX = [
 dict(title='Lấy mọi số nguyên trong chuỗi', kind='write', ref='findall',
  p="Viết hàm `get_numbers(s)` trả về **list các số nguyên (int)** xuất hiện trong chuỗi `s`, dùng `re.findall`. Ví dụ `get_numbers('Nguyen 2026 lop 12 phong 305')` trả về `[2026, 12, 305]`.",
  start="import re\n\ndef get_numbers(s):\n    pass\n",
  sol="""import re

def get_numbers(s):
    found = re.findall(r'[0-9]+', s)
    nums = []
    for x in found:
        nums.append(int(x))
    return nums""",
  hint="`re.findall(r'[0-9]+', s)` cho list chuỗi; duyệt list đó và `int()` từng phần tử.",
  why="`findall` trả chuỗi nên phải đổi từng phần tử sang int trước khi trả về.",
  tests=[dict(d="get_numbers('Nguyen 2026 lop 12 phong 305') == [2026, 12, 305]", t="r = get_numbers('Nguyen 2026 lop 12 phong 305')\nassert r == [2026, 12, 305], f'trả về {r!r} (nhớ đổi sang int)'"),
         dict(d="get_numbers('no digits') == []", t="assert get_numbers('no digits') == []"),
         dict(d='Dùng re.findall', t="assert 'findall' in _SRC")]),
 dict(title='Điền pattern lấy email', kind='fill', ref='group',
  p="Điền pattern để chương trình in ra địa chỉ email của người gửi ở **mọi dòng bắt đầu bằng `From `** trong file `mbox-short.txt` (không lấy chữ `From `). Dòng đầu tiên phải in `stephen.marquard@uct.ac.za`.",
  start="""import re
hand = open('mbox-short.txt')
for line in hand:
    line = line.rstrip()
    x = re.findall(r'____', line)
    if len(x) > 0:
        print(x[0])""",
  sol="""import re
hand = open('mbox-short.txt')
for line in hand:
    line = line.rstrip()
    x = re.findall(r'^From (\\S+@\\S+)', line)
    if len(x) > 0:
        print(x[0])""",
  hint="Bắt đầu bằng `^From ` (có dấu cách), rồi dùng ngoặc bao quanh `\\S+@\\S+`.",
  why="`^From ` chỉ chọn dòng đầu mỗi email (không chọn dòng `From:`), ngoặc giữ lại riêng phần email.",
  tests=[dict(d='Dòng đầu là stephen.marquard@uct.ac.za', has=['stephen.marquard@uct.ac.za\nlouis@media.berkeley.edu']),
         dict(d='In đúng 8 email (một mỗi email trong file)', t="pass", has=['zqian@umich.edu\ncwen@iupui.edu\ncwen@iupui.edu\nzqian@umich.edu']),
         dict(d='Không in kèm chữ From', **{'not': ['From ']})]),
 dict(title='Spam confidence lớn nhất và trung bình', kind='write', ref='spam',
  p="Đọc file `mbox-short.txt`, dùng regex lấy số ở mọi dòng `X-DSPAM-Confidence: ...`. In `Maximum: ...` rồi `Average: ...` (trung bình, làm tròn 4 chữ số bằng `round(x, 4)`).",
  start="import re\nhand = open('mbox-short.txt')\n",
  sol="""import re
hand = open('mbox-short.txt')
numlist = []
for line in hand:
    line = line.rstrip()
    stuff = re.findall(r'^X-DSPAM-Confidence: ([0-9.]+)', line)
    if len(stuff) != 1:
        continue
    numlist.append(float(stuff[0]))
print('Maximum:', max(numlist))
print('Average:', round(sum(numlist) / len(numlist), 4))""",
  hint="Mẫu: `stuff = re.findall(...)`, `if len(stuff) != 1: continue`, `float(stuff[0])`, gom vào list rồi dùng `max`, `sum`, `len`.",
  why="Gom số vào list giúp dùng ngay `max()` và `sum()/len()`; regex có ngoặc lấy riêng phần số.",
  tests=[dict(d='Maximum: 0.8475', has=['Maximum: 0.8475']),
         dict(d='Average: 0.7372', has=['Average: 0.7372'])]),
 dict(title='Đếm dòng khớp regex do người dùng nhập', kind='write', ref='search',
  p="Nhập một biểu thức chính quy (`Enter a regular expression: `), rồi đếm số dòng trong `mbox-short.txt` khớp với nó bằng `re.search`. In dạng `mbox-short.txt had 8 lines that matched ^Author`. (Dạng bài tập 11.1 của py4e.)",
  start="import re\n",
  sol="""import re
pat = input('Enter a regular expression: ')
count = 0
for line in open('mbox-short.txt'):
    if re.search(pat, line):
        count = count + 1
print('mbox-short.txt had', count, 'lines that matched', pat)""",
  hint="`re.search(pat, line)` dùng như True/False trong `if`.",
  why="Mẫu đếm (bài 5) kết hợp với `re.search` để lọc dòng.",
  tests=[dict(d='^Author → 8 dòng', **{'in': ['^Author']}, has=['mbox-short.txt had 8 lines that matched ^Author']),
         dict(d='^X- → 24 dòng', **{'in': ['^X-']}, has=['had 24 lines']),
         dict(d='java$ → 0 dòng', **{'in': ['java$']}, has=['had 0 lines'])]),
]

GLOSS = [
 ('Regular expression (regex)', 'biểu thức chính quy', 'Ngôn ngữ nhỏ mô tả hình dạng chuỗi cần tìm hoặc tách.', 'guide'),
 ('Wild card', 'ký tự đại diện', 'Ký tự khớp với nhiều ký tự khác, như `.` trong regex.', 'guide'),
 ('Metacharacter', 'ký tự đặc biệt', 'Ký tự có nghĩa riêng trong regex: `^ $ . * + ? [ ] ( ) \\`.', 'guide'),
 ('re.search()', 'tìm có khớp không', 'Trả kết quả khớp hoặc None; dùng như True/False.', 'search'),
 ('Raw string', 'chuỗi thô', 'Chuỗi có tiền tố `r`, giữ nguyên dấu `\\`; nên dùng cho pattern.', 'search'),
 ('re.findall()', 'tìm tất cả', 'Trả list mọi chuỗi con khớp pattern (rỗng nếu không có).', 'findall'),
 ('Character class', 'tập ký tự', '`[aeiou]`, `[0-9]`: khớp một ký tự thuộc tập.', 'guide'),
 ('Greedy', 'tham lam', '`*` và `+` khớp chuỗi dài nhất có thể.', 'greedy'),
 ('Non-greedy', 'không tham lam', '`*?` và `+?` khớp chuỗi ngắn nhất có thể.', 'greedy'),
 ('Group ( )', 'nhóm trích xuất', 'Phần trong ngoặc là phần `findall` trả về.', 'group'),
 ('Escape', 'thoát nghĩa', 'Dấu `\\` trước ký tự đặc biệt để dùng nghĩa đen, như `\\$`.', 'escape'),
]

CHEAT = """
- `import re`; pattern dạng `r'...'`. `^` đầu dòng, `$` cuối, `.` 1 ký tự, `\\S` không-khoảng-trắng, `\\s` khoảng trắng.
- `*` 0+, `+` 1+ (greedy, lấy dài nhất); `*?`, `+?` non-greedy. `[^ ]` = không phải dấu cách.
- `re.search` → có/không. `re.findall` → **list chuỗi** (rỗng `[]`). `()` chỉ trả phần trong ngoặc.
- `'^F.+:'` → `'From: Using the :'` · `'^F.+?:'` → `'From:'`.

```py
stuff = re.findall(r'^X-DSPAM-Confidence: ([0-9.]+)', line)
if len(stuff) != 1: continue
num = float(stuff[0])
```
"""
