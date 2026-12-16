TITLE = 'Lập trình hướng đối tượng: cơ bản'
EN = 'OOP Fundamentals'
PHASE = 3
PRE = ['l04', 'l09']

PA = """class PartyAnimal:
    def __init__(self):
        self.x = 0
    def party(self):
        self.x = self.x + 1
        print("So far", self.x)
"""

QUIZ = [
 dict(q="What is a **class**?", ref='defs',
  o=["A template (blueprint) for creating objects", "A specific object created at runtime", "A function defined inside an object", "A variable stored inside an object"], a=0,
  x=["Đúng. Class là khuôn mẫu; object được tạo ra từ khuôn đó.",
     "Sai. Đó là định nghĩa của object/instance.",
     "Sai. Function bên trong class là method.",
     "Sai. Variable bên trong class là attribute (field)."]),
 dict(q="What is printed?", code=PA + "an = PartyAnimal()\nan.party()\nan.party()", ref='first', chk=True,
  o=["`So far 1 So far 2`", "`So far 1 So far 1`", "`So far 0 So far 1`", "`TypeError`"], a=0,
  x=["Đúng. `self.x` bắt đầu bằng 0, mỗi lần `party()` tăng 1 rồi mới in.",
     "Sai. `x` là attribute của object nên giữ giá trị giữa các lần gọi.",
     "Sai. Phép cộng xảy ra trước lệnh `print`.",
     "Sai. Code đúng cú pháp, `self` được truyền tự động."]),
 dict(q="When you write `an.party()`, what does Python actually call?", ref='first',
  o=["`PartyAnimal.party(an)`", "`party(PartyAnimal)`", "`an.party(PartyAnimal)`", "`PartyAnimal.party()`"], a=0,
  x=["Đúng. Object `an` được truyền vào tham số đầu tiên là `self`.",
     "Sai. `party` là method của class, không phải hàm độc lập nhận class.",
     "Sai. Thứ được truyền vào `self` là object, không phải class.",
     "Sai. Thiếu object: method không biết phải làm việc với object nào."]),
 dict(q="What is printed?", code="class PartyAnimal:\n    def __init__(self, z):\n        self.x = 0\n        self.name = z\n    def party(self):\n        self.x = self.x + 1\n\ns = PartyAnimal('Sally')\nj = PartyAnimal('Jim')\ns.party()\ns.party()\nj.party()\nprint(s.x, j.x)", ref='multi', chk=True,
  o=["`2 1`", "`3 3`", "`1 1`", "`2 2`"], a=0,
  x=["Đúng. Mỗi object có bản sao `x` riêng: Sally gọi 2 lần, Jim 1 lần.",
     "Sai. `x` không dùng chung giữa các instance.",
     "Sai. `s.party()` được gọi hai lần.",
     "Sai. `j.party()` chỉ được gọi một lần."]),
 dict(q="Which special method runs automatically when an object is **created**?", ref='life',
  o=["`__init__`", "`__del__`", "`__new_object__`", "`__create__`"], a=0,
  x=["Đúng. `__init__` là constructor, dùng để khởi tạo attribute.",
     "Sai. `__del__` là destructor, chạy khi object bị huỷ.",
     "Sai. Không có method nào tên như vậy.",
     "Sai. Không có method nào tên như vậy."]),
 dict(q="What is printed?", code="class A:\n    def __init__(self):\n        print('I am constructed')\n    def __del__(self):\n        print('I am destructed')\n\nan = A()\nan = 42\nprint('an contains', an)", ref='life', chk=True,
  o=["`I am constructed I am destructed an contains 42`", "`I am constructed an contains 42`", "`I am constructed an contains 42 I am destructed`", "`an contains 42`"], a=0,
  x=["Đúng. Khi `an` trỏ sang 42, object cũ không còn ai dùng nên bị huỷ ngay và `__del__` chạy trước dòng print.",
     "Sai. Destructor có chạy khi object mất tham chiếu cuối cùng.",
     "Sai. Object bị huỷ ngay tại dòng `an = 42`, trước lệnh print.",
     "Sai. Constructor chạy khi `A()` được gọi."]),
 dict(q="What happens here?", code="class Dog:\n    def bark():\n        print('Woof')\n\nd = Dog()\nd.bark()", ref='first', chk=True,
  o=["`TypeError`", "`Woof`", "`AttributeError`", "`NameError`"], a=0,
  x=["Đúng. Thiếu `self`: Python truyền `d` vào nhưng `bark()` không có tham số nào để nhận, nên báo TypeError.",
     "Sai. Method phải có `self` làm tham số đầu.",
     "Sai. Method `bark` có tồn tại; vấn đề là số đối số.",
     "Sai. Mọi tên đều đã được định nghĩa."]),
 dict(q="What attributes does object `j` have?", code="class PartyAnimal:\n    def __init__(self, nam):\n        self.x = 0\n        self.name = nam\n\nclass FootballFan(PartyAnimal):\n    def __init__(self, nam):\n        super().__init__(nam)\n        self.points = 0\n\nj = FootballFan('Jim')", ref='inherit',
  o=["`x`, `name` and `points`", "Only `points`", "Only `x` and `name`", "`name` and `points`"], a=0,
  x=["Đúng. `super().__init__` tạo `x` và `name`, rồi FootballFan thêm `points`.",
     "Sai. `super().__init__(nam)` đã khởi tạo attribute của parent.",
     "Sai. FootballFan thêm `self.points = 0`.",
     "Sai. `x` cũng được tạo trong constructor của parent."]),
 dict(q="What does `super().__init__(nam)` do inside a subclass constructor?", ref='inherit',
  o=["Calls the parent class's constructor to set up inherited attributes", "Creates a new parent object", "Deletes the parent's attributes", "Makes the subclass stop inheriting"], a=0,
  x=["Đúng. Nó chạy `__init__` của class cha trên chính object hiện tại.",
     "Sai. Không có object mới nào được tạo; vẫn là object hiện tại.",
     "Sai. Nó tạo ra attribute, không xoá.",
     "Sai. Kế thừa được khai báo bằng `class Con(Cha):` và không bị tắt."]),
 dict(q="Which name follows Python's convention for a **class**?", ref='style',
  o=["`ElectricCar`", "`electric_car`", "`electricCar`", "`ELECTRIC_CAR`"], a=0,
  x=["Đúng. Tên class viết CamelCase: hoa chữ cái đầu mỗi từ, không gạch dưới.",
     "Sai. Kiểu này dành cho tên biến, hàm, module và instance.",
     "Sai. Chữ cái đầu của tên class phải viết hoa.",
     "Sai. Viết hoa toàn bộ là quy ước cho hằng số."]),
]

EX = [
 dict(title='Class SinhVien và lớp con', kind='write', ref='inherit',
  p="""Viết class `SinhVien` có constructor nhận `ten`, `diem` và method `khoe()` in `Ten: diem` (ví dụ `Ryan: 9.1`).

Viết subclass `SinhVienGioi(SinhVien)` có thêm attribute `hoc_bong`, gọi `super().__init__`, và **override** `khoe()` để in thêm dòng `Hoc bong: ...` sau dòng của cha.""",
  start="class SinhVien:\n    pass\n\nclass SinhVienGioi(SinhVien):\n    pass\n\nSinhVienGioi('Ryan', 9.1, 5000000).khoe()\n",
  sol="""class SinhVien:
    def __init__(self, ten, diem):
        self.ten = ten
        self.diem = diem

    def khoe(self):
        print(f"{self.ten}: {self.diem}")

class SinhVienGioi(SinhVien):
    def __init__(self, ten, diem, hoc_bong):
        super().__init__(ten, diem)
        self.hoc_bong = hoc_bong

    def khoe(self):
        super().khoe()
        print("Hoc bong:", self.hoc_bong)

SinhVienGioi('Ryan', 9.1, 5000000).khoe()""",
  hint="Trong `SinhVienGioi.__init__`: `super().__init__(ten, diem)` rồi `self.hoc_bong = hoc_bong`. Trong `khoe()` của con gọi `super().khoe()` trước.",
  why="`super()` giúp tái sử dụng code của cha thay vì viết lại.",
  tests=[dict(d='In Ryan: 9.1 rồi Hoc bong: 5000000', has=['Ryan: 9.1\nHoc bong: 5000000']),
         dict(d='SinhVien thường chỉ in một dòng', t="import io, contextlib\nb = io.StringIO()\nwith contextlib.redirect_stdout(b):\n    SinhVien('Lan', 8).khoe()\nassert b.getvalue().strip() == 'Lan: 8', f'in ra {b.getvalue()!r}'"),
         dict(d='SinhVienGioi kế thừa SinhVien', t="assert issubclass(SinhVienGioi, SinhVien)\nsv = SinhVienGioi('A', 1, 2)\nassert sv.ten == 'A' and sv.diem == 1 and sv.hoc_bong == 2")]),
 dict(title='Điền class PartyAnimal', kind='fill', ref='multi',
  p="Điền vào chỗ trống để chương trình in `Sally party count 1`, `Jim party count 1`, `Sally party count 2`.",
  start="""class PartyAnimal:
    def ____(self, z):
        self.x = 0
        ____ = z

    def party(____):
        self.x = self.x + 1
        print(self.name, "party count", self.x)

s = PartyAnimal("Sally")
j = PartyAnimal("Jim")
s.party()
j.party()
s.party()""",
  sol="""class PartyAnimal:
    def __init__(self, z):
        self.x = 0
        self.name = z

    def party(self):
        self.x = self.x + 1
        print(self.name, "party count", self.x)

s = PartyAnimal("Sally")
j = PartyAnimal("Jim")
s.party()
j.party()
s.party()""",
  hint="Constructor tên `__init__`; attribute phải có `self.`; mọi method đều nhận `self` đầu tiên.",
  why="`self.name = z` gắn tên vào từng object; mỗi object có `x` riêng.",
  tests=[dict(d='In đúng ba dòng', has=['Sally party count 1\nJim party count 1\nSally party count 2'])]),
 dict(title='Sửa lỗi quên self', kind='fix', ref='first',
  p="Class `Counter` phải đếm số lần gọi `tick()`. Sau ba lần `c.tick()`, `c.count` phải bằng `3`. Code hiện có lỗi. Hãy sửa.",
  start="""class Counter:
    def __init__(self):
        count = 0

    def tick():
        self.count = self.count + 1

c = Counter()
c.tick()
c.tick()
c.tick()
print(c.count)""",
  sol="""class Counter:
    def __init__(self):
        self.count = 0

    def tick(self):
        self.count = self.count + 1

c = Counter()
c.tick()
c.tick()
c.tick()
print(c.count)""",
  hint="Có hai lỗi: một chỗ thiếu `self.` khi gán attribute, một method thiếu tham số `self`.",
  why="`count = 0` chỉ là biến cục bộ; method nào cũng cần `self` làm tham số đầu.",
  tests=[dict(d='c.count == 3 và in 3', has=['3'], t="assert c.count == 3"),
         dict(d='Hai Counter độc lập', t="a = Counter(); b = Counter(); a.tick()\nassert a.count == 1 and b.count == 0")]),
 dict(title='Class Car với odometer', kind='write', ref='multi',
  p="""Viết class `Car` với constructor nhận `make`, `model`, `year` và đặt `odometer_reading = 0` mặc định. Thêm:

- `update_odometer(mileage)`: chỉ cập nhật nếu `mileage >= odometer_reading`, ngược lại in `You can't roll back an odometer!`.
- `increment_odometer(miles)`: cộng thêm `miles`.""",
  start="class Car:\n    pass\n",
  sol="""class Car:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year
        self.odometer_reading = 0

    def update_odometer(self, mileage):
        if mileage >= self.odometer_reading:
            self.odometer_reading = mileage
        else:
            print("You can't roll back an odometer!")

    def increment_odometer(self, miles):
        self.odometer_reading += miles""",
  hint="Trong `__init__`, gán `self.odometer_reading = 0` mà không cần tham số.",
  why="Method kiểm tra điều kiện trước khi sửa attribute, an toàn hơn gán trực tiếp.",
  tests=[dict(d='Mặc định odometer_reading = 0', t="c = Car('audi', 'a4', 2024)\nassert c.odometer_reading == 0 and c.make == 'audi'"),
         dict(d='update rồi increment', t="c = Car('a', 'b', 1)\nc.update_odometer(50)\nc.increment_odometer(25)\nassert c.odometer_reading == 75, f'odometer = {c.odometer_reading}'"),
         dict(d='Không cho tua ngược', t="import io, contextlib\nc = Car('a', 'b', 1)\nc.update_odometer(50)\nb = io.StringIO()\nwith contextlib.redirect_stdout(b):\n    c.update_odometer(10)\nassert c.odometer_reading == 50 and 'roll back' in b.getvalue()")]),
]

GLOSS = [
 ('Object-Oriented Programming (OOP)', 'lập trình hướng đối tượng', 'Cách tổ chức chương trình thành các object hợp tác với nhau.', 'obj'),
 ('Object', 'đối tượng', 'Mẩu code và data tự chứa.', 'obj'),
 ('Class', 'lớp', 'Template (bản thiết kế) để tạo object.', 'defs'),
 ('Method / Message', 'phương thức', 'Function định nghĩa bên trong class.', 'defs'),
 ('Attribute / Field', 'thuộc tính', 'Variable bên trong class/object.', 'defs'),
 ('Instance', 'thể hiện', 'Một object cụ thể tạo ra từ class.', 'defs'),
 ('State', 'trạng thái', 'Tập giá trị các attribute của một object.', 'defs'),
 ('self', 'chính object này', 'Tham số đầu của method, trỏ tới object đang gọi.', 'first'),
 ('Construct', 'tạo object', '`an = PartyAnimal()` tạo object mới từ class.', 'first'),
 ('dir()', 'liệt kê', 'Liệt kê attribute và method của một object.', 'dir'),
 ('Constructor (__init__)', 'hàm khởi tạo', 'Chạy khi object được tạo, dùng để đặt giá trị ban đầu.', 'life'),
 ('Destructor (__del__)', 'hàm huỷ', 'Chạy khi object bị huỷ; hiếm dùng.', 'life'),
 ('Inheritance', 'kế thừa', 'Tạo class mới bằng cách mở rộng class có sẵn.', 'inherit'),
 ('Parent / Superclass', 'lớp cha', 'Class được kế thừa.', 'inherit'),
 ('Child / Subclass', 'lớp con', 'Class kế thừa, phiên bản chuyên biệt hơn của cha.', 'inherit'),
 ('super()', 'gọi lớp cha', 'Truy cập method của class cha, như `super().__init__()`.', 'inherit'),
 ('CamelCase', 'kiểu đặt tên hoa đầu từ', 'Quy ước đặt tên class: `ElectricCar`.', 'style'),
]

CHEAT = """
- **Class** template · **Object/Instance** bản cụ thể · **Method** function trong class · **Attribute** variable trong class.
- `an = PartyAnimal()` tạo object; `an.party()` = `PartyAnimal.party(an)` → `self` là `an`.
- `__init__` constructor (hay dùng) · `__del__` destructor (hiếm). Attribute luôn `self.x`.
- Mỗi instance có attribute riêng. `class Con(Cha):` + `super().__init__(...)`.

```py
class FootballFan(PartyAnimal):
    def __init__(self, nam):
        super().__init__(nam)
        self.points = 0
```
"""
