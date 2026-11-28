# Lab3

### Мета

Oтримати вміння та навички використовувати інкапсуляцію, абстракцію типів, успадкування та поліморфізм на основі класів, запрограмувавши графічний інтерфейс користувача

### Завдання

1. Створити у середовищі розробки проект з ім’ям Lab3
2. Написати вихідний текст програми згідно варіанту завдання
3. Скомпілювати вихідний текст і отримати виконуваний файл програми
4. Перевірити роботу програми. За потреби налагодити програму
5. Проаналізувати та прокоментувати результати та вихідний текст програми
6. Оформити звіт

## Умови

1. У звіті повинна бути схема успадкування класів – діаграма класів

2. Усі методи-обробники повідомлень, зокрема, і метод OnNotify, повинні
   бути функціями-членами деякого класу (класів).

3. Для вибору типу об’єкту в графічному редакторі Lab3 повинно бути
   вікно Toolbar з кнопками відповідно типам об'єктів. Кнопки дублюють
   підпункти меню "Об’єкти". Кнопки мають бути з підказками (tooltips).
   Кнопки у Toolbar повинні бути не звичайними з текстовим підписом, а
   кнопкою з іконкою. Іконки слід підбирати таким чином, щоб можна було
   здогадатись, за який інструмент відповідає ця кнопка. Меню "Об’єкти"
   повинно бути праворуч меню "Файл" та ліворуч меню "Довідка". Підпункти
   меню "Об’єкти" містять назви геометричних форм українською мовою.
   Геометричні форми згідно варіанту завдання.

4. Для вибору варіанту використовується значення Ж = Жлаб2 + 1, де Жлаб2
   – номер студента в журналі, який використовувався для попередньої
   лабораторної роботи №2.

5. Повністю повторюєте вимоги лабораторної роботи №2 від пункту 4 до
   пункту 7 із новим значенням Ж.

## Варіант завдання — №15 (Ж = 15 + 1 = 16)

Усі параметри обчислено за формулами для номера за журналом **Ж = 16**:

| Параметр                        | Умова за варіантом                                    | Розрахунок       |
| :------------------------------ | :---------------------------------------------------- | :--------------- |
| Масив для збереження об'єктів   | Cтатичний масив (Shape)                               | $16 \pmod 3 = 1$ |
| Кількість елементів масиву (N)  | 116 об'єктів                                          | $N = 16 + 100$   |
| «Гумовий» слід                  | Суцільна лінія чорного кольору                        | $16 \pmod 4 = 0$ |
| Введення прямокутника           | По двом протилежним кутам для варіантів               | $16 \pmod 2 = 0$ |
| Відображення прямокутника       | Чорний контур з кольоровим заповненням                | $16 \pmod 5 = 1$ |
| Кольори заповнення прямокутника | Помаранчевий                                          | $16 \pmod 6 = 4$ |
| Введення еліпса                 | Від центру до одного з кутів охоплюючого прямокутника | $16 \pmod 2 = 0$ |
| Відображення еліпса             | Чорний контур                                         | $16 \pmod 5 = 1$ |
| Кольори заповнення еліпсу       | Помаранчевий                                          | $16 \pmod 6 = 4$ |
| Позначка обраного інструмента   | в меню (метод OnInitMenuPopup)                        | $16 \pmod 2 = 0$ |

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
    }

    class Point {
        +draw(Canvas canvas) None
    }

    class Line {
        +draw(Canvas canvas) None
    }

    class Rectangle {
        +draw(Canvas canvas) None
    }

    class Ellipse {
        +draw(Canvas canvas) None
    }

    class Storage {
        +int MAX$
        #List~Shape~ _shapes
        #int _count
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
