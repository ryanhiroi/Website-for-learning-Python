TITLE = 'API và Backend Service'
EN = 'API & Backend Service'
PHASE = 4
PRE = ['l09', 'l13', 'l04']

QUIZ = [
 dict(q="Which HTTP method **creates** a new data object?", ref='http',
  o=["POST", "PUT", "PATCH", "GET"], a=0,
  x=["Đúng. POST tạo mới một data object.",
     "Sai. PUT **thay thế** một object đã có.",
     "Sai. PATCH **sửa** (một phần) một object đã có.",
     "Sai. GET chỉ đọc dữ liệu."]),
 dict(q="Which HTTP method **replaces** an existing data object?", ref='http',
  o=["PUT", "POST", "DELETE", "PATCH"], a=0,
  x=["Đúng. PUT thay thế toàn bộ object đã có.",
     "Sai. POST tạo object mới.",
     "Sai. DELETE xoá object.",
     "Sai. PATCH chỉ sửa một phần."]),
 dict(q="Which attribute tells you the HTTP status code of a `requests` response?", code="response = requests.get(url)", ref='err',
  o=["`response.status_code`", "`response.code()`", "`response.json()`", "`response.status`"], a=0,
  x=["Đúng. `status_code` là thuộc tính chứa mã trạng thái, ví dụ 200.",
     "Sai. Không có method `code()`; đây là thuộc tính, không phải hàm.",
     "Sai. `.json()` đổi phần thân response thành object Python.",
     "Sai. Tên thuộc tính đúng là `status_code`."]),
 dict(q="What is printed?", code="import json\ntext = '[{\"score\": 1.4, \"show\": {\"name\": \"The White Lotus\"}}, {\"score\": 0.9, \"show\": {\"name\": \"Girls\"}}]'\nresponse = json.loads(text)\nprint(response[1][\"show\"][\"name\"])", ref='json', chk=True,
  o=["`Girls`", "`The White Lotus`", "`KeyError`", "`{'name': 'Girls'}`"], a=0,
  x=["Đúng. `response[1]` là phần tử thứ hai, rồi vào `show`, rồi `name`.",
     "Sai. Đó là `response[0]`; chỉ số bắt đầu từ 0.",
     "Sai. Các key `show` và `name` đều tồn tại.",
     "Sai. Đã đi xuống tới key `name` nên kết quả là chuỗi, không phải dict."]),
 dict(q="Why is Flask called a \"microframework\"?", ref='flask',
  o=["It lacks some built-in features such as form validation and authentication", "It can only handle very small files", "It only runs on microcontrollers", "It only supports one endpoint"], a=0,
  x=["Đúng. 'Micro' vì nó nhẹ, không có sẵn form validation hay authentication.",
     "Sai. 'Micro' không liên quan tới kích thước file.",
     "Sai. Flask chạy trên máy tính bình thường.",
     "Sai. Một ứng dụng Flask có thể có rất nhiều endpoint."]),
 dict(q="What does `@app.route('/sum')` do?", ref='flask',
  o=["Declares the endpoint `/sum` and links it to the function below", "Starts the web server", "Sends a GET request to `/sum`", "Returns the sum as JSON"], a=0,
  x=["Đúng. Decorator này gắn URL `/sum` với hàm ngay bên dưới.",
     "Sai. Khởi chạy server là việc của `app.run()`.",
     "Sai. Đó là việc của client (`requests.get`), không phải server.",
     "Sai. Response do lệnh `return` trong hàm quyết định."]),
 dict(q="Which status code should a server return when the requested **endpoint does not exist**?", ref='ferr',
  o=["404", "500", "200", "400"], a=0,
  x=["Đúng. 404 Not Found: endpoint không tồn tại.",
     "Sai. 500 là lỗi server chưa xử lý (endpoint đúng nhưng code lỗi).",
     "Sai. 200 nghĩa là thành công.",
     "Sai. 400 là input của người dùng sai (đã bắt lỗi)."]),
 dict(q="What is printed?", code="def calculate_sum(number1, number2):\n    try:\n        total = float(number1) + float(number2)\n        return {'total_sum': total, 'status': 200}\n    except ValueError:\n        return {'message': 'Invalid number as addend', 'status': 400}\n\nprint(calculate_sum('4t2', '117')['status'])", ref='ferr', chk=True,
  o=["`400`", "`200`", "`500`", "`ValueError`"], a=0,
  x=["Đúng. `float('4t2')` báo ValueError, được bắt và trả status 400.",
     "Sai. Phép cộng không thực hiện được nên không tới nhánh 200.",
     "Sai. 500 là khi lỗi **không** được bắt; ở đây đã có `except`.",
     "Sai. Lỗi đã được `except ValueError` bắt nên không lộ ra ngoài."]),
 dict(q="For the route `@app.route('/echo/<text>')`, what does a request to `/echo/hi` return?", code="@app.route('/echo/<text>')\ndef echo(text):\n    return {\"echo\": text + \" \" + text}", ref='parse',
  o=["`{\"echo\": \"hi hi\"}`", "`{\"echo\": \"text text\"}`", "`{\"echo\": \"hi\"}`", "404 Not Found"], a=0,
  x=["Đúng. Phần `hi` của URL được truyền vào tham số `text`, rồi nối với chính nó.",
     "Sai. `text` là tên biến; giá trị của nó lấy từ URL.",
     "Sai. Hàm nối `text + ' ' + text`.",
     "Sai. `/echo/hi` khớp với route `/echo/<text>`."]),
 dict(q="What is the difference between `json.dumps(obj)` and `response.json()`?", ref='json',
  o=["`json.dumps` turns a Python object into a JSON string; `response.json()` turns JSON into a Python object", "Both turn JSON into a Python object", "`json.dumps` sends a request; `response.json()` receives it", "`json.dumps` deletes data; `response.json()` saves it"], a=0,
  x=["Đúng. Hai chiều ngược nhau: object → chuỗi, và chuỗi JSON → object.",
     "Sai. `dumps` đi theo chiều ngược lại (object → chuỗi).",
     "Sai. Không hàm nào trong hai hàm này gửi request.",
     "Sai. Chúng chỉ chuyển đổi định dạng dữ liệu."]),
]

SAMPLE = '[{"score": 1.42, "show": {"name": "The White Lotus", "genres": ["Drama", "Comedy"], "rating": {"average": 6.9}}}, {"score": 0.9, "show": {"name": "Girls", "genres": ["Drama"], "rating": {"average": 6.8}}}, {"score": 0.7, "show": {"name": "Gossip Girl", "genres": ["Drama", "Romance"], "rating": {"average": null}}}]'

EX = [
 dict(title='In tên phim từ JSON response', kind='write', ref='json',
  p="Biến `text` chứa một response mẫu của API tvmaze (chuỗi JSON). Viết hàm `show_names(text)` trả về **list tên phim** theo đúng thứ tự. Ví dụ với dữ liệu mẫu, trả về `['The White Lotus', 'Girls', 'Gossip Girl']`.",
  start="import json\n\ntext = '" + SAMPLE + "'\n\ndef show_names(text):\n    pass\n\nprint(show_names(text))\n",
  sol="import json\n\ntext = '" + SAMPLE + "'\n\ndef show_names(text):\n    response = json.loads(text)\n    names = []\n    for a in response:\n        names.append(a['show']['name'])\n    return names\n\nprint(show_names(text))",
  hint="`json.loads(text)` cho một list; mỗi phần tử `a` lấy `a['show']['name']`.",
  why="Response là list các dict lồng nhau; truy cập từng cấp bằng key.",
  tests=[dict(d='Đủ 3 tên đúng thứ tự', t="r = show_names(text)\nassert r == ['The White Lotus', 'Girls', 'Gossip Girl'], f'trả về {r!r}'"),
         dict(d='Chạy với response khác', t="r = show_names('[{\"show\": {\"name\": \"X\"}}]')\nassert r == ['X'], f'trả về {r!r}'")]),
 dict(title='Endpoint cộng hai số (logic)', kind='write', ref='ferr',
  p="""Trình duyệt không chạy được Flask, nên bạn viết **phần logic** của endpoint `/sum/<number1>/<number2>` thành hàm thường.

Viết `calculate_sum(number1, number2)` nhận hai **chuỗi**. Nếu đổi được sang số thì trả dict `{"number1": ..., "number2": ..., "total_sum": ..., "status": 200}` (các số là float). Nếu không, trả `{"message": "Invalid number as addend", "status": 400}`.""",
  start="def calculate_sum(number1, number2):\n    pass\n",
  sol="""def calculate_sum(number1, number2):
    try:
        number1 = float(number1)
        number2 = float(number2)
        total_sum = number1 + number2
        response = {
            "number1": number1,
            "number2": number2,
            "total_sum": total_sum,
            "status": 200
        }
        return response
    except ValueError:
        return {"message": "Invalid number as addend", "status": 400}""",
  hint="Bọc hai lệnh `float()` trong `try`, bắt `except ValueError`.",
  why="Tham số từ URL luôn là chuỗi; input sai cần trả 400 thay vì để thành lỗi 500.",
  tests=[dict(d="calculate_sum('10', '20') đúng", t="r = calculate_sum('10', '20')\nassert r == {'number1': 10.0, 'number2': 20.0, 'total_sum': 30.0, 'status': 200}, f'trả về {r!r}'"),
         dict(d="calculate_sum('4t2', '117') → status 400", t="r = calculate_sum('4t2', '117')\nassert r == {'message': 'Invalid number as addend', 'status': 400}, f'trả về {r!r}'")]),
 dict(title='Tách query string', kind='fill', ref='parse',
  p="Điền chỗ trống để `parse_query('number1=10&number2=20')` trả về `{'number1': '10', 'number2': '20'}`, giống cách Flask tạo `request.args`.",
  start="""def parse_query(qs):
    args = {}
    for pair in qs.split(____):
        name, value = pair.split(____)
        args[name] = ____
    return args

print(parse_query('number1=10&number2=20'))""",
  sol="""def parse_query(qs):
    args = {}
    for pair in qs.split('&'):
        name, value = pair.split('=')
        args[name] = value
    return args

print(parse_query('number1=10&number2=20'))""",
  hint="Các cặp nối nhau bằng `&`; tên và giá trị cách nhau bằng `=`.",
  why="Double split: tách theo `&`, rồi tách mỗi cặp theo `=` và dùng tuple assignment.",
  tests=[dict(d="parse_query('number1=10&number2=20')", t="r = parse_query('number1=10&number2=20')\nassert r == {'number1': '10', 'number2': '20'}, f'trả về {r!r}'"),
         dict(d="parse_query('q=girls')", t="assert parse_query('q=girls') == {'q': 'girls'}")]),
 dict(title='Xử lý response theo status code', kind='fix', ref='err',
  p="""Lớp `FakeResponse` giả lập object mà `requests.get()` trả về (có `status_code` và method `json()`). Hàm `handle(response)` phải:

- nếu `status_code == 200`: trả về list tên phim;
- ngược lại: trả về chuỗi `Error, status code: 404` (đúng mã nhận được).

Code hiện luôn đọc dữ liệu và báo lỗi khi status khác 200. Hãy sửa.""",
  start="""class FakeResponse:
    def __init__(self, status_code, data):
        self.status_code = status_code
        self._data = data
    def json(self):
        if self.status_code != 200:
            raise ValueError('No JSON body')
        return self._data

def handle(response):
    names = []
    for a in response.json():
        names.append(a['show']['name'])
    return names

print(handle(FakeResponse(200, [{'show': {'name': 'Girls'}}])))
print(handle(FakeResponse(404, None)))""",
  sol="""class FakeResponse:
    def __init__(self, status_code, data):
        self.status_code = status_code
        self._data = data
    def json(self):
        if self.status_code != 200:
            raise ValueError('No JSON body')
        return self._data

def handle(response):
    if response.status_code == 200:
        names = []
        for a in response.json():
            names.append(a['show']['name'])
        return names
    else:
        return 'Error, status code: ' + str(response.status_code)

print(handle(FakeResponse(200, [{'show': {'name': 'Girls'}}])))
print(handle(FakeResponse(404, None)))""",
  hint="Kiểm tra `response.status_code == 200` **trước** khi gọi `response.json()`.",
  why="Chỉ đọc dữ liệu khi server báo thành công; các trường hợp khác báo mã lỗi.",
  tests=[dict(d='200 → list tên', t="assert handle(FakeResponse(200, [{'show': {'name': 'A'}}, {'show': {'name': 'B'}}])) == ['A', 'B']"),
         dict(d="404 → 'Error, status code: 404'", t="r = handle(FakeResponse(404, None))\nassert r == 'Error, status code: 404', f'trả về {r!r}'"),
         dict(d="500 → 'Error, status code: 500'", t="assert handle(FakeResponse(500, None)) == 'Error, status code: 500'")]),
 dict(title='Phim có rating cao nhất', kind='write', ref='json',
  p="Từ chuỗi JSON `text` (response mẫu), viết hàm `best_show(text)` trả về **tên phim có `rating.average` cao nhất**. Bỏ qua phim có rating là `null` (trong Python là `None`). Với dữ liệu mẫu, kết quả là `The White Lotus`.",
  start="import json\n\ntext = '" + SAMPLE + "'\n\ndef best_show(text):\n    pass\n\nprint(best_show(text))\n",
  sol="import json\n\ntext = '" + SAMPLE + "'\n\ndef best_show(text):\n    best_name = None\n    best_rating = None\n    for a in json.loads(text):\n        r = a['show']['rating']['average']\n        if r is None:\n            continue\n        if best_rating is None or r > best_rating:\n            best_rating = r\n            best_name = a['show']['name']\n    return best_name\n\nprint(best_show(text))",
  hint="Kết hợp truy cập lồng nhau `a['show']['rating']['average']` với mẫu tìm lớn nhất bằng `None` (bài 5). `null` trong JSON thành `None`.",
  why="Bài tập gộp JSON lồng nhau, `continue` và mẫu largest.",
  tests=[dict(d="Dữ liệu mẫu → 'The White Lotus'", t="r = best_show(text)\nassert r == 'The White Lotus', f'trả về {r!r}'"),
         dict(d='Bỏ qua rating null', t="s = '[{\"show\": {\"name\": \"A\", \"rating\": {\"average\": null}}}, {\"show\": {\"name\": \"B\", \"rating\": {\"average\": 5}}}]'\nassert best_show(s) == 'B'")]),
]

GLOSS = [
 ('Client-server model', 'mô hình máy khách – máy chủ', 'Client gửi request, server trả response.', 'cs'),
 ('API', 'giao diện lập trình ứng dụng', 'Các "cửa" server mở cho chương trình khác gọi.', 'cs'),
 ('HTTP', 'giao thức HTTP', 'Bộ quy tắc giao tiếp giữa client và server trên web.', 'cs'),
 ('HTTP request / response', 'yêu cầu / phản hồi', 'Thông điệp client gửi đi / server trả về.', 'cs'),
 ('GET / POST / PUT / PATCH / DELETE', 'đọc / tạo / thay / sửa / xoá', 'Năm thao tác HTTP chính.', 'http'),
 ('RESTful', 'theo chuẩn REST', 'API hỗ trợ đủ 5 thao tác HTTP theo chuẩn REST.', 'http'),
 ('requests', 'thư viện requests', '`requests.get(url)` gửi GET request.', 'req'),
 ('Query string', 'chuỗi truy vấn', 'Phần `?a=1&b=2` của URL để truyền tham số.', 'parse'),
 ('JSON response', 'phản hồi JSON', 'Dữ liệu trả về dạng JSON; đọc bằng `.json()`.', 'json'),
 ('status_code', 'mã trạng thái', 'Thuộc tính chứa mã HTTP của response (200, 404...).', 'err'),
 ('RequestException', 'lỗi request', 'Lớp lỗi chung của thư viện requests.', 'err'),
 ('Flask', 'framework web Flask', 'Microframework để viết backend bằng Python.', 'flask'),
 ('Endpoint', 'điểm truy cập', 'Một URL cụ thể server phục vụ, khai báo bằng `@app.route`.', 'flask'),
 ('request.args', 'tham số URL', 'Dictionary các tham số query string trong Flask.', 'flask'),
 ('Path variable', 'biến đường dẫn', '`/echo/<text>`: phần URL truyền vào tham số hàm.', 'parse'),
 ('@app.errorhandler', 'xử lý lỗi HTTP', 'Decorator gọi hàm khi có lỗi như 404.', 'ferr'),
 ('200 / 400 / 404 / 500', 'mã trạng thái thường gặp', 'OK / input sai / không có endpoint / lỗi server.', 'ferr'),
]

CHEAT = """
- Client → request → server → response (+ status code). GET đọc · **POST tạo** · **PUT thay** · PATCH sửa · DELETE xoá.
- `requests.get(url).json()`; `json.dumps(obj, indent=2)` in đẹp; `a["show"]["name"]`.
- Lỗi API: `if r.status_code == 200:` + `except requests.exceptions.RequestException:`.
- Flask: `@app.route('/sum')`, `request.args.get('n')` (chuỗi!), `return {...}`, `app.run()`.
- `/sum?a=1&b=2` (query) · `/echo/<text>` (path). 200 OK · 400 input sai · 404 sai endpoint · 500 lỗi server.

```py
@app.route('/sum/<a>/<b>')
def calc(a, b):
    try: return {"sum": float(a) + float(b), "status": 200}
    except ValueError: return Response(..., status=400)
```
"""
