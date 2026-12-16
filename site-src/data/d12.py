TITLE = 'Quan hệ giữa các class, kế thừa, đóng gói'
EN = 'Association & Inheritance'
PHASE = 3
PRE = ['l11']

QUIZ = [
 dict(q="Which relationship is described as **\"part-of\"**, bidirectional, with classes that depend on each other?", ref='assoc',
  o=["Composition", "Aggregation", "Association", "Temporary association"], a=0,
  x=["Đúng. Composition = part-of, hai chiều, phụ thuộc (xe – động cơ).",
     "Sai. Aggregation là has-a, một chiều, hai class độc lập.",
     "Sai. Association (uses-a) là khái niệm chung nhất, không nhất thiết phụ thuộc.",
     "Sai. Temporary association chỉ tương tác rồi thôi, không phụ thuộc."]),
 dict(q="A classroom **has** many students, and students still exist if the classroom is removed. This is:", ref='assoc',
  o=["Aggregation (has-a)", "Composition (part-of)", "Inheritance (is-a)", "Encapsulation"], a=0,
  x=["Đúng. Has-a, một chiều, hai class độc lập: đó là aggregation.",
     "Sai. Composition đòi hỏi phụ thuộc: mất một cái thì cái kia vô dụng.",
     "Sai. Sinh viên không phải là một loại lớp học; đây không phải kế thừa.",
     "Sai. Encapsulation là ẩn attribute, không phải quan hệ giữa class."]),
 dict(q="In the lesson example, why is `Hotel`–`Dog` a **permanent** association?", code="class Hotel:\n    def __init__(self):\n        self.dogs = []\n    def dog_checkin(self, dog):\n        self.dogs.append(dog)", ref='perm',
  o=["Hotel stores the Dog objects in its attribute `self.dogs`", "Hotel inherits from Dog", "Dog objects can never be deleted", "Hotel changes the dog's name"], a=0,
  x=["Đúng. Permanent = lưu giữ thông tin của class kia (ở đây là list `self.dogs`).",
     "Sai. `class Hotel:` không kế thừa ai.",
     "Sai. `dog_checkout` có thể xoá chó khỏi list.",
     "Sai. Hotel không sửa gì trên Dog."]),
 dict(q="What is printed?", code="class Car:\n    def __init__(self, plate, colour):\n        self.plate = plate\n        self.colour = colour\n\nclass PaintShop:\n    def paint(self, car, colour):\n        car.colour = colour\n\ncar = Car('ABC-123', 'blue')\nPaintShop().paint(car, 'red')\nprint('The car is now ' + car.colour)", ref='temp', chk=True,
  o=["`The car is now red`", "`The car is now blue`", "`AttributeError`", "`TypeError`"], a=0,
  x=["Đúng. `paint` sửa attribute của object `car` được truyền vào (temporary association).",
     "Sai. Object `car` được truyền vào method và bị sửa trực tiếp.",
     "Sai. `car` có attribute `colour`.",
     "Sai. Số đối số khớp: `self`, `car`, `colour`."]),
 dict(q="What happens on the last line?", code="class Vehicle:\n    def __init__(self, speed):\n        self.speed = speed\n\nclass SportsItem:\n    def __init__(self, weight):\n        self.weight = weight\n\nclass Bicycle(Vehicle, SportsItem):\n    def __init__(self, speed, weight):\n        super().__init__(speed)\n\nb = Bicycle(25, 12)\nprint(b.weight)", ref='multi', chk=True,
  o=["`AttributeError`", "`12`", "`25`", "`None`"], a=0,
  x=["Đúng. `super().__init__` chỉ gọi cha đầu tiên (Vehicle); `SportsItem.__init__` không chạy nên không có `weight`.",
     "Sai. `weight` không bao giờ được gán vì SportsItem.__init__ không được gọi.",
     "Sai. 25 là `speed`, và ta in `weight`.",
     "Sai. Attribute không tồn tại thì báo lỗi, không trả None."]),
 dict(q="What is printed?", code="class Employee:\n    total_employees = 0\n    def __init__(self, name):\n        Employee.total_employees = Employee.total_employees + 1\n        self.name = name\n\na = Employee('Ann')\nb = Employee('Bob')\nc = Employee('Cid')\nprint(Employee.total_employees)", ref='inherit', chk=True,
  o=["`3`", "`1`", "`0`", "`AttributeError`"], a=0,
  x=["Đúng. `total_employees` là class variable dùng chung, tăng 1 mỗi lần tạo object.",
     "Sai. Biến được dùng chung nên không reset về 0 cho từng object.",
     "Sai. Constructor tăng biến mỗi lần tạo object.",
     "Sai. Class variable truy cập được qua tên class."]),
 dict(q="What is **method overriding**?", ref='override',
  o=["A subclass defines a method with the same name as its parent to behave differently", "Calling a method twice", "Hiding an attribute with `__`", "Inheriting from two parent classes"], a=0,
  x=["Đúng. Ví dụ `print_information()` có ở Employee, HourlyPaid, MonthlyPaid nhưng mỗi bản in khác nhau.",
     "Sai. Gọi hai lần không phải override.",
     "Sai. Đó là encapsulation.",
     "Sai. Đó là multiple inheritance."]),
 dict(q="What happens here?", code="class CreditCard:\n    def __init__(self, balance):\n        self.__balance = balance\n    def check_balance(self):\n        return self.__balance\n\ncard = CreditCard(1000)\nprint(card.__balance)", ref='encap', chk=True,
  o=["`AttributeError`", "`1000`", "`None`", "`SyntaxError`"], a=0,
  x=["Đúng. Hai gạch dưới làm Python đổi tên attribute, nên từ ngoài gõ `card.__balance` không thấy; phải dùng `check_balance()`.",
     "Sai. Đọc trực tiếp từ ngoài class thì không thấy `__balance`.",
     "Sai. Attribute không tìm thấy thì báo lỗi, không trả None.",
     "Sai. Cú pháp hoàn toàn hợp lệ; lỗi xảy ra lúc chạy."]),
 dict(q="Which parameters does the built-in `property()` take?", ref='prop',
  o=["`fget, fset, fdel, doc` (all optional)", "`get, set` (both required)", "`self, value`", "`name, value, default`"], a=0,
  x=["Đúng. Getter, setter, deleter và docstring; cả bốn mặc định là None.",
     "Sai. Có bốn tham số, và không cái nào bắt buộc.",
     "Sai. Đó là tham số của một hàm setter, không phải của `property()`.",
     "Sai. Không có tham số nào như vậy."]),
 dict(q="With the `@property` decorator, how must the getter, setter and deleter be named?", ref='deco',
  o=["All with the same name (e.g. `acc_name`)", "`get_acc_name`, `set_acc_name`, `del_acc_name`", "Any names, as long as they start with `_`", "`__get__`, `__set__`, `__delete__`"], a=0,
  x=["Đúng. Đây là điểm quan trọng: cả ba method phải cùng tên.",
     "Sai. Đó là kiểu đặt tên khi dùng `property(get, set, del)`.",
     "Sai. Gạch dưới dùng cho attribute thật bên trong (`self._acc_name`), không phải tên method.",
     "Sai. Đó là các method đặc biệt khác, không phải cách viết của bài."]),
]

EX = [
 dict(title='Composition: Engine và Car', kind='write', ref='assoc',
  p="""Viết class `Engine` có attribute `horsepower` và method `start()` **trả về** chuỗi `Engine 150hp started`.

Viết class `Car` có constructor nhận `plate`, `horsepower`, **tự tạo** `self.engine = Engine(horsepower)` (composition). Method `drive()` in `Engine 150hp started - car ABC-123 is moving`.""",
  start="class Engine:\n    pass\n\nclass Car:\n    pass\n\nCar('ABC-123', 150).drive()\n",
  sol="""class Engine:
    def __init__(self, horsepower):
        self.horsepower = horsepower

    def start(self):
        return f"Engine {self.horsepower}hp started"

class Car:
    def __init__(self, plate, horsepower):
        self.plate = plate
        self.engine = Engine(horsepower)

    def drive(self):
        print(self.engine.start(), "- car", self.plate, "is moving")

Car('ABC-123', 150).drive()""",
  hint="Trong `Car.__init__`: `self.engine = Engine(horsepower)`. Trong `drive`: `self.engine.start()`.",
  why="Car tự tạo Engine bên trong: Engine là part-of Car.",
  tests=[dict(d='In đúng dòng drive()', has=['Engine 150hp started - car ABC-123 is moving']),
         dict(d='Car có attribute engine là Engine', t="c = Car('X', 90)\nassert isinstance(c.engine, Engine) and c.engine.horsepower == 90\nassert c.engine.start() == 'Engine 90hp started'")]),
 dict(title='Multiple inheritance đúng cách', kind='fix', ref='multi',
  p="Class `C` kế thừa cả `A` và `B`, nhưng sau khi tạo `C(1, 2, 3)` thì thiếu attribute `b`. Hãy sửa để `obj.a == 1`, `obj.b == 2`, `obj.c == 3`.",
  start="""class A:
    def __init__(self, a):
        self.a = a

class B:
    def __init__(self, b):
        self.b = b

class C(A, B):
    def __init__(self, a, b, c):
        super().__init__(a)
        self.c = c

obj = C(1, 2, 3)
print(obj.a, obj.b, obj.c)""",
  sol="""class A:
    def __init__(self, a):
        self.a = a

class B:
    def __init__(self, b):
        self.b = b

class C(A, B):
    def __init__(self, a, b, c):
        A.__init__(self, a)
        B.__init__(self, b)
        self.c = c

obj = C(1, 2, 3)
print(obj.a, obj.b, obj.c)""",
  hint="`super()` chỉ gọi cha đầu tiên. Gọi từng cha theo tên và nhớ truyền `self`.",
  why="`A.__init__(self, a)` và `B.__init__(self, b)` khởi tạo phần của cả hai cha.",
  tests=[dict(d='In 1 2 3', has=['1 2 3']),
         dict(d='Đủ cả ba attribute', t="o = C(7, 8, 9)\nassert (o.a, o.b, o.c) == (7, 8, 9)")]),
 dict(title='Override print_information', kind='write', ref='override',
  p="""Cho class `Employee` bên dưới. Viết subclass `HourlyPaid(Employee)` có thêm `hourly_pay`, gọi `super().__init__`, và override `print_information()` để in thêm dòng `Hourly pay: 15` sau dòng của cha.

Kết quả của `HourlyPaid('Ann', 'Lee', 15).print_information()` phải là `1: Ann Lee` rồi `Hourly pay: 15`.""",
  start="""class Employee:
    total_employees = 0

    def __init__(self, first_name, last_name):
        Employee.total_employees = Employee.total_employees + 1
        self.employee_number = Employee.total_employees
        self.first_name = first_name
        self.last_name = last_name

    def print_information(self):
        print(f"{self.employee_number}: {self.first_name} {self.last_name}")

# viết HourlyPaid ở đây

HourlyPaid('Ann', 'Lee', 15).print_information()
""",
  sol="""class Employee:
    total_employees = 0

    def __init__(self, first_name, last_name):
        Employee.total_employees = Employee.total_employees + 1
        self.employee_number = Employee.total_employees
        self.first_name = first_name
        self.last_name = last_name

    def print_information(self):
        print(f"{self.employee_number}: {self.first_name} {self.last_name}")

class HourlyPaid(Employee):
    def __init__(self, first_name, last_name, hourly_pay):
        self.hourly_pay = hourly_pay
        super().__init__(first_name, last_name)

    def print_information(self):
        super().print_information()
        print(f"Hourly pay: {self.hourly_pay}")

HourlyPaid('Ann', 'Lee', 15).print_information()""",
  hint="Trong method override, gọi `super().print_information()` trước rồi in dòng riêng.",
  why="Override giữ phần chung của cha nhờ `super()` và thêm phần riêng của con.",
  tests=[dict(d='In 1: Ann Lee / Hourly pay: 15', has=['1: Ann Lee\nHourly pay: 15']),
         dict(d='HourlyPaid kế thừa Employee và tăng bộ đếm', t="n = Employee.total_employees\nh = HourlyPaid('B', 'C', 20)\nassert issubclass(HourlyPaid, Employee)\nassert Employee.total_employees == n + 1 and h.hourly_pay == 20")]),
 dict(title='Điền @property cho Instagram', kind='fill', ref='deco',
  p="Điền vào chỗ trống để `acc_name` là property: đọc thì trả `self._acc_name`; gán chuỗi rỗng thì in `Name can't be empty` và **không** đổi tên.",
  start="""class Instagram:
    def __init__(self, acc_name):
        self._acc_name = acc_name

    ____
    def acc_name(self):
        return self._acc_name

    ____
    def acc_name(self, new_name):
        if new_name != "":
            self._acc_name = new_name
        else:
            print("Name can't be empty")

insta = Instagram("green leaf")
insta.acc_name = ""
insta.acc_name = "blue sky"
print(insta.acc_name)""",
  sol="""class Instagram:
    def __init__(self, acc_name):
        self._acc_name = acc_name

    @property
    def acc_name(self):
        return self._acc_name

    @acc_name.setter
    def acc_name(self, new_name):
        if new_name != "":
            self._acc_name = new_name
        else:
            print("Name can't be empty")

insta = Instagram("green leaf")
insta.acc_name = ""
insta.acc_name = "blue sky"
print(insta.acc_name)""",
  hint="Getter dùng `@property`; setter dùng `@<tên>.setter` với cùng tên method.",
  why="Ba method cùng tên `acc_name`, decorator quyết định vai trò getter/setter.",
  tests=[dict(d="In Name can't be empty rồi blue sky", has=["Name can't be empty\nblue sky"]),
         dict(d='acc_name là property', t="assert isinstance(Instagram.__dict__['acc_name'], property)")]),
 dict(title='CreditCard với attribute ẩn', kind='write', ref='encap',
  p="""Viết class `CreditCard(name, pin, balance)` lưu `pin` và `balance` dưới dạng attribute **private** (`__pin`, `__balance`). Có:

- `deposit(amount)`: chỉ cộng khi `amount > 0`.
- `withdraw(amount)`: chỉ trừ khi `0 < amount <= balance`.
- `check_balance()`: trả về số dư.""",
  start="class CreditCard:\n    pass\n",
  sol="""class CreditCard:
    def __init__(self, name, pin, balance):
        self.name = name
        self.__pin = pin
        self.__balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount

    def check_balance(self):
        return self.__balance""",
  hint="Gán `self.__balance = balance` trong `__init__`. Mọi method dùng `self.__balance`.",
  why="Attribute ẩn chỉ thay đổi được qua method có kiểm tra điều kiện.",
  tests=[dict(d='Nạp, rút hợp lệ', t="c = CreditCard('J', '1', 1000)\nc.deposit(500)\nc.withdraw(300)\nassert c.check_balance() == 1200, f'balance = {c.check_balance()}'"),
         dict(d='Bỏ qua rút quá số dư và nạp số âm', t="c = CreditCard('J', '1', 100)\nc.withdraw(500)\nc.deposit(-50)\nassert c.check_balance() == 100"),
         dict(d='Không đọc trực tiếp được __balance', t="c = CreditCard('J', '1', 100)\nassert not hasattr(c, '__balance') and not hasattr(c, 'balance'), 'balance phải là attribute private (__balance)'")]),
]

GLOSS = [
 ('Association', 'quan hệ liên kết (uses-a)', 'Thuật ngữ chung cho quan hệ giữa hai class.', 'assoc'),
 ('Unidirectional', 'một chiều', 'A biết B nhưng B không biết A.', 'assoc'),
 ('Bidirectional', 'hai chiều', 'Hai class biết và tương tác với nhau.', 'assoc'),
 ('Aggregation', 'quan hệ has-a', 'Has-a, một chiều, hai class độc lập (lớp học – sinh viên).', 'assoc'),
 ('Composition', 'quan hệ part-of', 'Part-of, hai chiều, phụ thuộc, mạnh nhất (xe – động cơ).', 'assoc'),
 ('Permanent association', 'liên kết lâu dài', 'Class lưu giữ object của class kia (Hotel giữ dogs).', 'perm'),
 ('Temporary association', 'liên kết tạm thời', 'Chỉ tương tác qua tham số, không lưu lại (PaintShop).', 'temp'),
 ('Redundant code', 'code lặp', 'Code lặp lại ở nhiều nơi; khắc phục bằng inheritance.', 'inherit'),
 ('Class variable', 'biến lớp', 'Khai báo trong class ngoài method; mọi object dùng chung.', 'inherit'),
 ('Instance variable', 'biến của object', '`self.x`; mỗi object có bản riêng.', 'inherit'),
 ('Type hint', 'gợi ý kiểu', '`name: str` gợi ý kiểu dữ liệu, Python không kiểm tra.', 'inherit'),
 ('Method overriding', 'ghi đè phương thức', 'Subclass định nghĩa lại method cùng tên với cha.', 'override'),
 ('Multiple inheritance', 'đa kế thừa', 'Kế thừa nhiều cha: `class C(A, B):`.', 'multi'),
 ('Encapsulation', 'đóng gói', 'Ẩn attribute, chỉ cho truy cập qua method.', 'encap'),
 ('Private attribute', 'thuộc tính riêng', '`_x` hoặc `__x`; Python không có private thật.', 'encap'),
 ('Name mangling', 'đổi tên', '`__x` bị đổi thành `_TenClass__x`.', 'encap'),
 ('property()', 'thuộc tính có kiểm soát', '`property(fget, fset, fdel, doc)`.', 'prop'),
 ('Getter / Setter / Deleter', 'hàm lấy / gán / xoá', 'Các hàm chạy khi đọc, gán, xoá một property.', 'prop'),
 ('Decorator', 'bộ trang trí', 'Dòng `@...` trên `def`, như `@property`.', 'deco'),
]

CHEAT = """
- **uses-a** association · **has-a** aggregation (1 chiều, độc lập) · **part-of** composition (2 chiều, phụ thuộc).
- Permanent: giữ object trong attribute (Hotel.dogs). Temporary: chỉ qua tham số (PaintShop.paint).
- Class variable `Employee.total` dùng chung; `self.x` riêng. Override = cùng tên method.
- `class C(A, B)`: `A.__init__(self, ..)`, `B.__init__(self, ..)` (super() chỉ gọi A).
- `_x`/`__x` "private" (không thật). `property(fget, fset, fdel, doc)`; `@property` + `@x.setter` **cùng tên**.

```py
@property
def acc_name(self): return self._acc_name
@acc_name.setter
def acc_name(self, v): self._acc_name = v
```
"""
