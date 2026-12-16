TITLE = 'Hàm (function)'
EN = 'Functions'
PHASE = 0
PRE = ['l03']

QUIZ = [
 dict(q="In the code below, what is `lang`?", code="def greet(lang):\n    print('Hi', lang)\n\ngreet('es')", ref='param',
  o=["A parameter", "An argument", "A return value", "A reserved word"], a=0,
  x=["Đúng. `lang` là biến đặt trong dòng `def` để nhận giá trị truyền vào, tức là parameter.",
     "Sai. Argument là giá trị thật lúc gọi, ở đây là `'es'`.",
     "Sai. Hàm này không có `return`; `lang` chỉ là biến nhận dữ liệu vào.",
     "Sai. `lang` là tên do lập trình viên tự đặt, không phải từ khoá của Python."]),
 dict(q="What does this code print?", code="def f(x):\n    x + 1\n\nprint(f(3))", ref='return', chk=True,
  o=["`None`", "`4`", "`3`", "`TypeError`"], a=0,
  x=["Đúng. Hàm tính `x + 1` nhưng không `return`, nên trả về `None` mặc định.",
     "Sai. Muốn ra 4 phải viết `return x + 1`.",
     "Sai. Hàm không trả lại `x`; mọi hàm không có `return` đều trả `None`.",
     "Sai. Code hoàn toàn hợp lệ, chỉ là kết quả bị bỏ đi vì thiếu `return`."]),
 dict(q="What is the output of this program?", code="x = 5\nprint('Hello')\n\ndef lyrics():\n    print('Lumberjack')\n\nprint('Yo')\nx = x + 2\nprint(x)", ref='def', chk=True,
  o=["`Hello Yo 7`", "`Hello Lumberjack Yo 7`", "`Hello Yo Lumberjack 7`", "`Hello Yo 5`"], a=0,
  x=["Đúng. `def` chỉ định nghĩa hàm và hàm `lyrics()` không hề được gọi, nên `Lumberjack` không được in.",
     "Sai. `def` không chạy thân hàm. Thân hàm chỉ chạy khi gọi `lyrics()`.",
     "Sai. Không có dòng nào gọi `lyrics()`, nên `Lumberjack` không xuất hiện.",
     "Sai. `x = x + 2` chạy trước `print(x)` nên in 7."]),
 dict(q="A function that returns a value with `return` is called a:", ref='return',
  o=["Fruitful function", "Void function", "Built-in function", "Recursive function"], a=0,
  x=["Đúng. Slide gọi hàm có trả về giá trị là fruitful function (hàm \"có quả\").",
     "Sai. Void function là hàm **không** trả về giá trị (trả `None`).",
     "Sai. Built-in là hàm có sẵn của Python, có thể fruitful hoặc void; khái niệm này không liên quan tới `return`.",
     "Sai. Recursive function là hàm tự gọi chính nó, không phải chủ đề của câu hỏi."]),
 dict(q="What is printed?", code="def addtwo(a, b):\n    added = a + b\n    return added\n    print('done')\n\nx = addtwo(3, 5)\nprint(x)", ref='return', chk=True,
  o=["`8`", "`done 8`", "`8 done`", "`None`"], a=0,
  x=["Đúng. `return` kết thúc hàm ngay, nên `print('done')` nằm sau nó không bao giờ chạy.",
     "Sai. Dòng `print('done')` nằm sau `return` trong cùng khối nên không chạy.",
     "Sai. Code sau `return` không bao giờ được thực thi.",
     "Sai. Hàm có `return added` nên trả về 8, không phải None."]),
 dict(q="What happens when you run this?", code="def addtwo(a, b):\n    return a + b\n\nprint(addtwo(3))", ref='multi', chk=True,
  o=["`TypeError`", "`3`", "`None`", "`NameError`"], a=0,
  x=["Đúng. Hàm cần 2 argument mà chỉ truyền 1, Python báo TypeError: missing 1 required positional argument.",
     "Sai. Python không tự gán 0 cho `b`; thiếu argument là lỗi.",
     "Sai. Hàm không được chạy chút nào vì lời gọi đã sai số lượng argument.",
     "Sai. Tên `addtwo` đã được định nghĩa; lỗi ở đây là sai số lượng argument."]),
 dict(q="What does this code print?", code="def greet(lang):\n    if lang == 'es':\n        return 'Hola'\n    elif lang == 'fr':\n        return 'Bonjour'\n    else:\n        return 'Hello'\n\nprint(greet('fr'), 'Michael')", ref='return', chk=True,
  o=["`Bonjour Michael`", "`Hello Michael`", "`Hola Michael`", "`fr Michael`"], a=0,
  x=["Đúng. `lang` nhận `'fr'`, nhánh thứ hai đúng nên hàm trả về `'Bonjour'`.",
     "Sai. `'Hello'` chỉ được trả về khi `lang` không phải `'es'` hay `'fr'`.",
     "Sai. `'Hola'` dành cho `'es'`.",
     "Sai. Lời gọi `greet('fr')` được thay bằng giá trị trả về, không phải argument."]),
 dict(q="What happens when this file is run?", code="print_lyrics()\n\ndef print_lyrics():\n    print('I sleep all night')", ref='def', chk=True,
  o=["`NameError`", "`I sleep all night`", "Nothing is printed", "`SyntaxError`"], a=0,
  x=["Đúng. Python chạy từ trên xuống; ở dòng 1 hàm chưa được định nghĩa nên báo NameError.",
     "Sai. Hàm phải được `def` **trước** khi gọi.",
     "Sai. Python không bỏ qua lời gọi; nó báo lỗi vì không biết tên `print_lyrics`.",
     "Sai. Cú pháp hoàn toàn đúng; lỗi chỉ xuất hiện khi chạy, do thứ tự."]),
 dict(q="What does this code print?", code="def describe_pet(pet_name, animal_type='dog'):\n    print(animal_type, pet_name)\n\ndescribe_pet(animal_type='cat', pet_name='tom')", ref='multi', chk=True,
  o=["`cat tom`", "`tom cat`", "`dog tom`", "`TypeError`"], a=0,
  x=["Đúng. Keyword argument ghép theo tên, nên `animal_type='cat'`, `pet_name='tom'`, và hàm in `animal_type` trước.",
     "Sai. Thứ tự in do hàm quyết định (`animal_type` trước), không phải thứ tự truyền.",
     "Sai. Giá trị mặc định `'dog'` chỉ dùng khi không truyền `animal_type`; ở đây đã truyền `'cat'`.",
     "Sai. Keyword argument được phép truyền theo bất kỳ thứ tự nào."]),
 dict(q="Which line makes `total` equal to `8`?", code="def add_print(a, b):\n    print(a + b)\n\ndef add_return(a, b):\n    return a + b", ref='return',
  o=["`total = add_return(3, 5)`", "`total = add_print(3, 5)`", "`total = print(add_print(3, 5))`", "`total = add_return`"], a=0,
  x=["Đúng. `add_return` trả về giá trị 8 và giá trị đó được gán cho `total`.",
     "Sai. `add_print` in 8 ra màn hình nhưng trả về `None`, nên `total` là None.",
     "Sai. `print()` luôn trả về `None`, nên `total` là None.",
     "Sai. Thiếu dấu ngoặc nên hàm không được gọi; `total` trở thành chính cái hàm."]),
]

EX = [
 dict(title='Hàm computepay có overtime', kind='write', ref='return',
  p="Viết hàm `computepay(hours, rate)` **trả về** (`return`) tổng lương. Giờ vượt quá 40 được trả gấp 1.5 lần. Ví dụ `computepay(45, 10)` trả về `475.0`. (Bài tập 4.6 của py4e.)",
  start="def computepay(hours, rate):\n    # viết thân hàm ở đây\n    pass\n",
  sol="""def computepay(hours, rate):
    if hours > 40:
        return 40 * rate + (hours - 40) * rate * 1.5
    return hours * rate""",
  hint="Dùng `if hours > 40:` rồi `return` công thức có overtime; ngoài `if` thì `return hours * rate`.",
  why="Khi `hours > 40`, `return` đầu tiên chạy và kết thúc hàm. Nếu không, Python đi xuống `return hours * rate`.",
  tests=[dict(d='computepay(45, 10) == 475.0', t="r = computepay(45, 10)\nassert r == 475.0, f'computepay(45, 10) trả về {r!r}, cần 475.0'"),
         dict(d='computepay(40, 10) == 400', t="r = computepay(40, 10)\nassert r == 400, f'computepay(40, 10) trả về {r!r}, cần 400'"),
         dict(d='computepay(35, 2.75) == 96.25', t="r = computepay(35, 2.75)\nassert r == 96.25, f'trả về {r!r}, cần 96.25 (nhớ dùng return, không phải print)'")]),
 dict(title='Hàm greet nhiều ngôn ngữ', kind='fill', ref='return',
  p="Điền vào chỗ trống để hàm `greet(lang)` **trả về** `'Hola'` với `'es'`, `'Bonjour'` với `'fr'`, và `'Hello'` với mọi ngôn ngữ khác.",
  start="""____ greet(lang):
    if lang == 'es':
        ____ 'Hola'
    elif lang == 'fr':
        return 'Bonjour'
    ____:
        return 'Hello'

print(greet('fr'), 'Michael')""",
  sol="""def greet(lang):
    if lang == 'es':
        return 'Hola'
    elif lang == 'fr':
        return 'Bonjour'
    else:
        return 'Hello'

print(greet('fr'), 'Michael')""",
  hint="Từ khoá định nghĩa hàm, từ khoá trả giá trị, và nhánh còn lại của if.",
  why="`def` định nghĩa hàm, `return` trả giá trị về chỗ gọi, `else` bắt mọi trường hợp còn lại.",
  tests=[dict(d="greet('es') == 'Hola'", t="assert greet('es') == 'Hola', f\"greet('es') trả về {greet('es')!r}\""),
         dict(d="greet('fr') == 'Bonjour'", t="assert greet('fr') == 'Bonjour'"),
         dict(d="greet('vi') == 'Hello'", t="assert greet('vi') == 'Hello'"),
         dict(d='In Bonjour Michael', has=['Bonjour Michael'])]),
 dict(title='Sửa hàm chỉ biết print', kind='fix', ref='return',
  p="Hàm `area(w, h)` cần **trả về** diện tích hình chữ nhật để dùng tiếp, nhưng hiện chương trình báo lỗi ở dòng cuối. Hãy sửa hàm (không sửa 2 dòng cuối) để chương trình in `Tong dien tich: 26`.",
  start="""def area(w, h):
    print(w * h)

total = area(3, 4) + area(2, 7)
print('Tong dien tich:', total)""",
  sol="""def area(w, h):
    return w * h

total = area(3, 4) + area(2, 7)
print('Tong dien tich:', total)""",
  hint="Bấm Chạy thử: lỗi nói gì về `NoneType`? Hàm chỉ `print` thì trả về gì?",
  why="Hàm chỉ `print` sẽ trả về `None`, và `None + None` báo TypeError. Đổi thành `return w * h` thì `area(3, 4)` trả về 12.",
  tests=[dict(d='In Tong dien tich: 26', has=['Tong dien tich: 26']),
         dict(d='area(5, 6) trả về 30', t="assert area(5, 6) == 30, f'area(5, 6) trả về {area(5, 6)!r}'")]),
 dict(title='Hàm max_of_three', kind='write', ref='multi',
  p="Viết hàm `max_of_three(a, b, c)` trả về số lớn nhất trong ba số, **không dùng** hàm `max()` có sẵn (dùng `if`). Ví dụ `max_of_three(3, 9, 4)` trả về `9`.",
  start="def max_of_three(a, b, c):\n    pass\n",
  sol="""def max_of_three(a, b, c):
    biggest = a
    if b > biggest:
        biggest = b
    if c > biggest:
        biggest = c
    return biggest""",
  hint="Giả sử `a` lớn nhất, rồi so lần lượt với `b` và `c`, gặp số lớn hơn thì cập nhật.",
  why="Đây là mầm của mẫu \"tìm giá trị lớn nhất\" ở bài 5: giữ một biến `biggest`, so từng giá trị, lớn hơn thì cập nhật.",
  tests=[dict(d='max_of_three(3, 9, 4) == 9', t="assert max_of_three(3, 9, 4) == 9, f'trả về {max_of_three(3, 9, 4)!r}'"),
         dict(d='max_of_three(10, 2, 7) == 10', t="assert max_of_three(10, 2, 7) == 10"),
         dict(d='max_of_three(-5, -2, -9) == -2', t="assert max_of_three(-5, -2, -9) == -2"),
         dict(d='max_of_three(1, 2, 8) == 8', t="assert max_of_three(1, 2, 8) == 8"),
         dict(d='Không dùng hàm max()', t="assert 'max(' not in _SRC.replace('max_of_three(', ''), 'Đề yêu cầu không dùng hàm max()'")]),
 dict(title='Default value và keyword argument', kind='write', ref='multi',
  p="Viết hàm `describe_pet(pet_name, animal_type='dog')` **trả về** chuỗi dạng `I have a dog named Willie.` (tên viết hoa chữ cái đầu bằng `.title()`). Ví dụ `describe_pet('harry', 'hamster')` trả về `I have a hamster named Harry.`",
  start="",
  sol="""def describe_pet(pet_name, animal_type='dog'):
    return f"I have a {animal_type} named {pet_name.title()}."
""",
  hint="Đặt `animal_type='dog'` trong dòng `def`. Dùng f-string để ghép câu.",
  why="Giá trị mặc định được dùng khi lời gọi không truyền `animal_type`.",
  tests=[dict(d="describe_pet('willie') dùng mặc định dog", t="r = describe_pet('willie')\nassert r == 'I have a dog named Willie.', f'trả về {r!r}'"),
         dict(d="describe_pet('harry', 'hamster')", t="r = describe_pet('harry', 'hamster')\nassert r == 'I have a hamster named Harry.', f'trả về {r!r}'"),
         dict(d="keyword: describe_pet(animal_type='cat', pet_name='tom')", t="r = describe_pet(animal_type='cat', pet_name='tom')\nassert r == 'I have a cat named Tom.', f'trả về {r!r}'")]),
]

GLOSS = [
 ('Function', 'hàm', 'Đoạn code có tên, được lưu lại để gọi và dùng lại nhiều lần.', 'def'),
 ('Built-in function', 'hàm có sẵn', 'Hàm Python làm sẵn: `print`, `len`, `max`, `int`...', 'builtin'),
 ('Function call', 'lời gọi hàm', 'Viết tên hàm kèm `()` để chạy nó.', 'builtin'),
 ('def', 'từ khoá định nghĩa hàm', 'Bắt đầu định nghĩa một hàm; không chạy thân hàm.', 'def'),
 ('Docstring', 'chuỗi mô tả', 'Chuỗi trong ba dấu nháy ngay dưới `def`, mô tả hàm làm gì.', 'def'),
 ('Parameter', 'tham số', 'Biến trong dòng `def`, nhận giá trị truyền vào.', 'param'),
 ('Argument', 'đối số', 'Giá trị thật truyền vào khi gọi hàm.', 'param'),
 ('Return value', 'giá trị trả về', 'Giá trị `return` gửi về chỗ gọi hàm.', 'return'),
 ('Fruitful function', 'hàm có trả giá trị', 'Hàm dùng `return` để trả về một giá trị.', 'return'),
 ('Void function', 'hàm không trả giá trị', 'Hàm không `return` gì, nên trả về `None`.', 'return'),
 ('None', 'giá trị rỗng', 'Giá trị đặc biệt nghĩa là "không có gì".', 'return'),
 ('Positional argument', 'đối số theo vị trí', 'Argument ghép với parameter theo thứ tự.', 'multi'),
 ('Keyword argument', 'đối số theo tên', 'Argument ghi rõ `ten=gia_tri`, không cần đúng thứ tự.', 'multi'),
 ('Default value', 'giá trị mặc định', 'Giá trị gán sẵn cho parameter, dùng khi không truyền.', 'multi'),
 ('*args', 'số đối số tuỳ ý', 'Gom các argument dư thành một tuple.', 'lists'),
 ('**kwargs', 'đối số theo tên tuỳ ý', 'Gom các keyword argument dư thành một dict.', 'lists'),
 ('Module', 'mô-đun', 'File `.py` chứa hàm/class để `import` và dùng lại.', 'module'),
 ('import', 'nhập module', 'Đưa một module vào chương trình để dùng.', 'module'),
 ('Standard library', 'thư viện chuẩn', 'Các module có sẵn của Python như `math`, `random`, `re`, `json`.', 'module'),
 ('assert', 'khẳng định', 'Báo `AssertionError` nếu điều kiện sai; dùng để kiểm thử.', 'test'),
 ('Unit test', 'kiểm thử đơn vị', 'Hàm kiểm tra một phần nhỏ của code có chạy đúng không.', 'test'),
]

CHEAT = """
- `def` chỉ định nghĩa, **gọi** `f()` mới chạy. Gọi trước `def` → NameError.
- **Parameter** ở dòng `def`, **argument** ở lời gọi.
- `return` kết thúc hàm + trả giá trị; không return → `None`. Code sau return không chạy.
- Thiếu/thừa argument → TypeError. Keyword `f(x=1)`, default `def f(x, y=0)`.

```py
def computepay(hours, rate):
    if hours > 40:
        return 40 * rate + (hours - 40) * rate * 1.5
    return hours * rate
```
"""
