# Lab4: Вдосконалення структури коду графічного редактора об’єктів

### Мета

Отримати вміння та навички проектування класів, виконавши модернізацію коду графічного редактора в об’єктно-орієнтованому стилі для забезпечення зручного додавання нових типів об'єктів

### Завдання

1. Створити у середовищі розробки проект з ім’ям Lab4.
2. Написати вихідний текст програми згідно варіанту завдання.
3. Скомпілювати вихідний текст і отримати виконуваний файл програми.
4. Перевірити роботу програми. Налагодити програму.
5. Проаналізувати та прокоментувати результати та вихідний текст програми.
6. Оформити звіт.

## Варіант завдання — №15 (Ж = 15)

Усі параметри обчислено за формулами для номера за журналом **Ж = 15**:

| Параметр                        | Умова за варіантом                                          |
| :------------------------------ | :---------------------------------------------------------- |
| Об'єкт класу `MyEditor`         | Глобальний статичний об'єкт                                 |
| «Гумовий» слід при вводі фігур  | Пунктирна лінія чорного кольору                             |
| Сховище для збереження об'єктів | Динамічний масив об'єктів `Shape`                           |
| Базові типи фігур               | Крапка, Лінія, Прямокутник, Еліпс                           |
| Нові типи фігур                 | Лінія з кружечками, Каркас куба                             |
| Реалізація «Лінії з кружечками» | Множинне успадкування від `Line` та `Ellipse` (або `Point`) |
| Реалізація «Каркасу куба»       | Множинне успадкування від `Rectangle` та `Line`             |
| Елементи керування (Toolbar)    | Кнопки Toolbar з підказками (Tooltips)                      |
| Меню програми                   | Меню «Об'єкти» з індикацією обраного інструмента            |

### Діаграма класів

```mermaid
classDiagram
    class Shape {
        <<abstract>>
        +draw(Canvas canvas)*
    }

    class PointsShape {
        +int org_x
        +int org_y
        +int dx
        +int dy
        +__init__(int start_x, int start_y, int x, int y)
        +coords() tuple
        +coords(tuple new_coords) None
    }

    class Point {
        +draw(Canvas canvas, fill, radius, dash, tags) None
    }

    class Line {
        +draw(Canvas canvas, fill, dash, tags) None
    }

    class Rectangle {
        +draw(Canvas canvas, fill, dash, tags, outline) None
    }

    class Ellipse {
        +draw(Canvas canvas, dash, tags, outline, fill) None
    }

    class LineConnector {
        +draw(Canvas canvas, point_fill, line_fill, dash, tags, r) None
    }

    class Cube {
        +draw(Canvas canvas, dash, tags) None
    }

    class Storage {
        +int MAX$
        #List~Shape~ _shapes
        +__init__()
        +add(Shape other) None
        +__len__() int
        +__iter__() Iterator~Shape~
        +clear() None
    }

    class MainClass {
        +Tk root
        +dict OBJ
        +Storage storage
        +ShapeType curr
        +int start_x
        +int start_y
        +bool is_drawing
        +StringVar curr_tool
        +ToolbarClass toolbar_class
        +Canvas canvas
        +MenuClass menu_class
        +__init__(Tk root)
        +set_obj(str name, StringVar curr_tool) None
        +notify(str message, args) None
        +dismiss(window) None
        +clear_wnd() None
        +info_func() None
        +on_press(Event new) None
        +on_motion(Event new) None
        +on_release(Event new) None
    }

    class MenuClass {
        +Tk root
        +dict OBJ
        +Callable set_obj
        +Callable clear_fnc
        +Callable info_fnc
        +StringVar curr_tool
        +__init__(root, obj, set_fnc, clear_fnc, info_fnc, curr_tool)
        +build_menu() None
    }

    class ToolbarClass {
        +Tk root
        +dict OBJ
        +Callable set_obj
        +StringVar curr_tool
        +__init__(root, obj_arr, set_fnc, curr_tool)
        +btn_func(root, img, tip, comm) None
        +main_func() None
    }

    class ToolTip {
        +Widget widget
        +str text
        +Toplevel tooltip
        +__init__(Widget widget, str text)
        +show_tooltip(event) None
        +hide_tooltip(event) None
    }

    class InfoWindow {
        +Callable dsmiss
        +__init__(dsmiss)
        +main_func() None
    }

    Shape <|-- PointsShape
    PointsShape <|-- Point
    PointsShape <|-- Line
    PointsShape <|-- Rectangle
    PointsShape <|-- Ellipse
    Line <|-- LineConnector
    Point <|-- LineConnector
    Rectangle <|-- Cube
    Line <|-- Cube

    MainClass *-- Storage : storage
    Storage o-- Shape : _shapes
    MainClass *-- MenuClass : menu_class
    MainClass *-- ToolbarClass : toolbar_class
    ToolbarClass ..> ToolTip : створює
    MainClass ..> InfoWindow : відкриває
    MainClass ..> Shape : створює та малює
```

### Структура проєкту

```text
./
├── icons/
├── widgets/
│   ├── menu.py
│   └── toolbar.py
├── main.py
├── info.py
├── shapes.py
├── figures.py
└── README.md
```
