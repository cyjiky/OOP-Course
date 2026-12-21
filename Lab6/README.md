# Lab6: Побудування програмної системи з множини об'єктів, керованих повідомленнями

### Мета

Отримати вміння та навички використовувати засоби обміну інформацією та запрограмувати взаємодію незалежно працюючих програмних компонентів

### Завдання

1. Створити у середовищі розробки проєкт з ім'ям Lab6
2. Написати вихідні тексти усіх програм-компонентів згідно варіанту завдання
3. Скомпілювати вихідні тексти і отримати виконувані файли програм
4. Перевірити роботу програм. Налагодити взаємодію програм
5. Проаналізувати та прокоментувати результати та вихідні тексти програм
6. Оформити звіт

## Умови

Для виконання лабораторної роботи потрібно створити три незалежні програми (`Lab6`, `Object2`, `Object3`), які працюють як окремі процеси (це можна перевірити у Диспетчері завдань ОС). Головна програма `Lab6` виконує роль менеджера, який керує програмами `Object2` та `Object3`, автоматично налагоджує співпрацю та виконує обмін повідомленнями. У кожній програмі має бути передбачена автоматична обробка повідомлень і переходів з одного стану в інший.

1. Для початку роботи користувач вибирає потрібний пункт меню програми `Lab6`, вводить параметри у діалоговому вікні та натискає кнопку "Так" (або "Виконати"). Після цього усі подальші дії (виклик `Object2` та `Object3`, обмін даними та відображення результатів) виконуються автоматично без участі користувача.
2. Обмін повідомленнями та масивами даних між програмами `Lab6`, `Object2` та `Object3` відбувається автоматично. Програма `Lab6` у певній послідовності знаходить і викликає програми `Object2` та `Object3`.
3. У результаті одного сеансу роботи користувач бачить головні вікна програм `Object2` та `Object3` з результатами відповідно до варіанту завдання. Вікна автоматично розташовуються так, щоб усі результати було видно. Програма `Lab6` залишається в активному стані для повторного виконання роботи.
4. Передбачено коректну роботу у випадках, коли програми `Object2` та `Object3` (одна або обидві) вже були запущені раніше.
5. По завершенні роботи програми `Lab6` автоматично завершуються і програми `Object2` та `Object3`.

## Варіант завдання - 3 (Ж = 15)

Номер варіанту обчислено за формулою `Ж mod 4` для номера за журналом **Ж = 15**: `15 mod 4 = 3`.

| Параметр | Умова за варіантом | Компонент |
| :--- | :--- | :--- |
| Вхідні параметри | `n`, `Min`, `Max` (вводяться у діалоговому вікні) | `Lab6` |
| Керування системою | Автоматичний виклик `Object2`, `Object3`, обмін повідомленнями та завершення роботи | `Lab6` |
| Генерація даних | Вектор із `n` дробових (`double`) чисел у діапазоні `Min` - `Max` | `Object2` |
| Відображення даних | Числові значення у декількох стовпчиках та рядках у власному головному вікні | `Object2` |
| Передача даних | Запис даних у буфер обміну у текстовому форматі | `Object2` |
| Отримання даних | Зчитування даних із буферу обміну | `Object3` |
| Побудова графіка | Графік `y = f(x)` у головному вікні (`y` - значення вектора, `x` - індекси елементів) | `Object3` |
| Оформлення графіка | Лінія через точки `(x, y)` у порядку зростання `x`, осі координат із числовими підписами `x`, `y` | `Object3` |

### Діаграма класів

```mermaid
classDiagram
  %% main.py
  class MainClass {
    +root: Tk
    +menu_class: MenuClass
    +frame: Frame
    +send_msg(pipe_name, msg)
    +run_obj(filename, pipe_name, msg)
    +open_dialog()
    +run_all(n, min_val, max_val)
    +dismiss(window)
    +info_func()
    +on_close()
  }

  %% object2.py
  class Object2Class {
    +root: Tk
    +text: Text
    +server: PipeServer
    +generate_data(n, min_val, max_val)
  }

  %% object3.py
  class Object3Class {
    +root: Tk
    +canvas: Canvas
    +draw: DrawGraph
    +server: PipeServer
    +read_and_draw()
  }

  %% pipe_server.py
  class PipeServer {
    +root: Tk
    +pipe_name: str
    +on_command: Callable
    +running: bool
    +handlers: dict
    +listener(pipe_name) Listener
    +handle_work(args)
    +run_ui(args, done)
    +handle_close(args)
    +on_window_close()
    +listen_loop()
  }

  %% const.py
  class const {
    <<module>>
    +N_DEFAULT: str
    +MIN_DEFAULT: str
    +MAX_DEFAULT: str
    +PIPE_OBJ2: str
    +PIPE_OBJ3: str
    +FIELDS: list
  }

  %% widgets/menu.py
  class MenuClass {
    +root: Tk
    +run_fnc: Callable
    +info_fnc: Callable
    +exit_fnc: Callable
    +build_menu()
  }

  %% widgets/dialog.py
  class ParamsDialog {
    +window: Toplevel
    +on_submit: Callable
    +vars: Dict~str, StringVar~
    +field_func(frame, text, var, row)
    +main_func()
    +submit()
  }

  %% widgets/draw.py
  class DrawGraph {
    +canvas: Canvas
    +draw_graph(values)
  }

  %% widgets/info.py
  class InfoWindow {
    +dsmiss: Callable
    +main_func()
  }

  %% Композиція та залежності в межах процесів
  MainClass *-- MenuClass
  MainClass ..> ParamsDialog : callback (on_submit)
  MainClass ..> InfoWindow
  MainClass ..> const : PIPE_OBJ2 / PIPE_OBJ3
  ParamsDialog ..> const : FIELDS

  Object2Class *-- PipeServer : callback (generate_data)
  Object2Class ..> const : PIPE_OBJ2

  Object3Class *-- PipeServer : callback (read_and_draw)
  Object3Class *-- DrawGraph
  Object3Class ..> const : PIPE_OBJ3

  %% Міжпроцесна взаємодія (IPC)
  MainClass ..> Object2Class : Named Pipe (PING / RUN / CLOSE)
  MainClass ..> Object3Class : Named Pipe (PING / RUN / CLOSE)
  Object2Class ..> Object3Class : Clipboard (double vector)
```

### Структура проєкту

```text
./
├── widgets/
│   ├── dialog.py
│   ├── draw.py
│   ├── info.py
│   └── menu.py
├── const.py
├── main.py
├── object2.py
├── object3.py
├── pipe_server.py
└── README.md
```
