# Lab5: Розробка багатовіконного інтерфейсу користувача для графічного редактора об'єктів
 
### Мета 
Отримати вміння та навички програмувати багатовіконний інтерфейс програми в об’єктно-орієнтованому стилі


### Завдання

1. Створити у середовищі розробки проект з ім’ям Lab5
2. Написати вихідний текст програми згідно варіанту завдання
3. Скомпілювати вихідний текст і отримати виконуваний файл програми
4. Перевірити роботу програми. За потреби налагодити програму
5. Проаналізувати та прокоментувати результати та вихідний текст програми
6. Оформити звіт


## Варіант завдання — №15 (Ж = 15)

Усі параметри обчислено за формулами для номера за журналом **Ж = 15**:

| Параметр | Умова за варіантом | Розрахунок / Примітка |
| :--- | :--- | :--- |
| Об'єкт класу `MyEditor` | Глобальний статичний об'єкт у вигляді **Singleton Меєрса** | $15 \pmod 2 = 1$ (непарний номер) |
| Кольори та стилі фігур | Як у попередній лабораторній роботі №4 | Усі 6 типів геометричних форм |
| «Гумовий» слід при вводі | Пунктирна лінія чорного кольору | `dash=(4, 2)` для всіх фігур |
| Вікно таблиці об'єктів | Немодальне діалогове вікно (клас `MyTable`) | Окремий модуль `table.py` / `widgets/table.py` |
| Керування вікном таблиці | Окремий пункт у меню програми | Відкриття та закриття вікна таблиці |
| Синхронізація закриття | Автоматичне закриття таблиці при виході з програми | Обробка закриття головного вікна |
| Збереження об'єктів у файл | Запис множини об'єктів у форматі CSV | Поля: `type, x1, y1, x2, y2` |
| Архітектура модулів | Відкритість до розширення без переписування модулів (OCP) | Додавання нових фігур без зміни логіки редактора |

### Формат таблиці графічних об’єктів

Вікно таблиці відображає поточний список створених геометричних об'єктів:

| Назва | x1 | y1 | x2 | y2 |
| :--- | :--- | :--- | :--- | :--- |
| Точка | 10 | 130 | 10 | 130 |
| Лінія | 45 | 23 | 400 | 327 |
| Еліпс | 123 | 304 | 257 | 412 |
| Прямокутник | 50 | 60 | 180 | 140 |
| Лінія з кружечками | 70 | 80 | 250 | 200 |
| Каркас куба | 100 | 100 | 200 | 200 |

### Бонуси-заохочення

| № | Бонус | Опис реалізації |
| :-: | :--- | :--- |
| **1** | **Підсвічування фігури** | При виділенні курсором рядка таблиці відповідний об'єкт виділяється на зображенні у головному вікні |
| **2** | **Вилучення фігури** | При виділенні курсором рядка таблиці відповідний об'єкт вилучається зі сховища (`Storage`) та перемальовується полотно |
| **3** | **Завантаження з файлу** | Програма не лише зберігає опис множини об'єктів у файл CSV, а й завантажує їх із відображенням у головному вікні та таблиці |

> [!IMPORTANT]
> **Архітектурне обмеження для бонусів 1 та 2:**  
> Забороняється створювати прямі залежності модуля таблиці від інших модулів редактора (`main.py`, `shapes.py` тощо). Взаємодія між вікном таблиці та головним редактором реалізується через **механізм зворотних викликів (Callback)** або патерни **Observer / Listener**.

### Діаграма класів

```mermaid
classDiagram
  %% main.py
  class SingletonMeta {
    <<metaclass>>
    -_instances: dict
    -_lock: Lock
    +__call__(cls, *args, **kwds)
  }

  class MainClass {
    +root: Tk
    +canvas: Canvas
    +storage: Storage
    +curr: ShapeType
    +current_shape: PointsShape
    +curr_tool: StringVar
    +toolbar_class: ToolbarClass
    +table_class: TableClass
    +menu_class: MenuClass
    +set_obj(name, curr_tool)
    +notify(message, *args)
    +dismiss(window)
    +clear_wnd()
    +export_csv()
    +info_func()
    +remove_object(index)
    +redraw_all()
  }

  %% canvas_handlers.py
  class CanvasHandlers {
    +highlight_object(index, values)
    +on_press(new)
    +on_motion(new)
    +on_release(new)
    +import_from_csv()
  }

  %% export_csv.py
  class export_csv {
    <<module>>
    +COLUMNS: List~str~
    +MAX: int
    +LAST_EXPORT_FILE: str
    +naming_csv() Path
    -_read_csv_file(file_path) list
    +export_to_csv(arr) Path
    +import_csv(file_name) list
  }

  %% path.py
  class path {
    <<module>>
    +BASE_DIR: Path
    +EXPORT_DIR: Path
    +IMPORT_DIR: Path
    +LOGO_DIR: Path
  }

  %% shapes.py
  class PointsShape {
    <<abstract>>
    +org_x: int
    +org_y: int
    +dx: int
    +dy: int
    +coords: tuple
    +draw(canvas, is_rubber, tags, padding, outline)*
  }

  class Storage {
    +MAX: int
    -_shapes: List~PointsShape~
    +add(other)
    +remove(index)
    +clear()
    +__len__() int
    +__iter__()
    +__getitem__(index) PointsShape
  }

  %% figures.py
  class Point {
    +draw(canvas, fill, radius, dash, tags, is_rubber, padding, outline)
  }

  class Line {
    +draw(canvas, fill, dash, tags, is_rubber, padding, outline)
  }

  class Ellipse {
    +draw(canvas, dash, tags, outline, fill, is_rubber, padding)
  }

  class Rectangle {
    +draw(canvas, fill, dash, tags, outline, is_rubber, padding)
  }

  class LineConnector {
    +draw(canvas, point_fill, line_fill, dash, tags, r, is_rubber, padding, outline)
  }

  class Cube {
    +draw(canvas, dash, tags, is_rubber, padding, outline)
  }

  %% widgets/menu.py
  class MenuClass {
    +root: Tk
    +OBJ: dict
    +curr_tool: StringVar
    +table_fnc: Callable
    +export_fnc: Callable
    +import_fnc: Callable
    +build_menu()
  }

  %% widgets/toolbar.py
  class ToolbarClass {
    +root: Tk
    +OBJ: dict
    +curr_tool: StringVar
    +btn_func(root, img, tip, comm)
    +main_func()
  }

  class ToolTip {
    +widget: Widget
    +text: str
    +tooltip: Toplevel
    +show_tooltip(event)
    +hide_tooltip(event)
  }

  %% widgets/table.py
  class TableClass {
    +root: Tk
    +window: Toplevel
    +tree: Treeview
    +arr: List~TupleCoordData~
    +on_select: Callable
    +on_remove: Callable
    +add_row(tool, coords) TupleCoordData
    +clear()
    +show()
    +hide()
    +toggle()
    +item_selected(event)
    +item_removed(event)
  }

  class CoordData {
    <<dataclass>>
    +tool: str
    +x1: int
    +x2: int
    +x3: int
    +x4: int
    +data_checking(checking)
    +main_data_class() TupleCoordData
  }

  class TupleCoordData {
    <<NamedTuple>>
    +tool: str
    +x1: int
    +x2: int
    +x3: int
    +x4: int
  }

  %% info.py
  class InfoWindow {
    +dsmiss: Callable
    +main_func()
  }

  %% Успадкування та метаклас
  SingletonMeta <.. MainClass : metaclass
  CanvasHandlers <|-- MainClass

  PointsShape <|-- Point
  PointsShape <|-- Line
  PointsShape <|-- Ellipse
  PointsShape <|-- Rectangle

  Line <|-- LineConnector
  Point <|-- LineConnector

  Rectangle <|-- Cube
  Line <|-- Cube

  %% Композиція, агрегація та залежності
  MainClass *-- Storage
  Storage o-- PointsShape
  MainClass *-- MenuClass
  MainClass *-- ToolbarClass
  MainClass *-- TableClass
  MainClass ..> InfoWindow
  MainClass ..> export_csv : export_to_csv
  MainClass ..> path : LOGO_DIR
  CanvasHandlers ..> export_csv : import_csv
  export_csv ..> path : EXPORT_DIR / IMPORT_DIR
  ToolbarClass --> ToolTip
  TableClass ..> CoordData
  TableClass o-- TupleCoordData
  CoordData ..> TupleCoordData
  TableClass ..> MainClass : callback (on_select / on_remove)
```

### Структура проєкту

```text 
./ 
├── CSV/
│   ├── export_files/
│   └── import_files/
├── widgets/
│   ├── icons/
│   ├── menu.py
│   ├── toolbar.py
│   └── table.py
├── main.py
├── canvas_handlers.py
├── export_csv.py
├── path.py
├── info.py
├── shapes.py
├── figures.py
└── README.md
```
