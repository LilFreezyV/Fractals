# Коллекция L-систем для генерации фракталов

## Классические фракталы

### ❄️ Снежинка Коха
```
axiom = "F--F--F"
rules = {"F":"F+F--F+F"}
iterations = 4
angle = 60
```

### 🏝️ Квадратный остров Коха
```
axiom = "F+F+F+F"
rules = {"F":"F-F+F+FFF-F-F+F"}
iterations = 2
angle = 90
```

### 💎 Кристалл
```
axiom = "F+F+F+F"
rules = {"F":"FF+F++F+F"}
iterations = 3
angle = 90
```

## Снежинки и кривые

### ❄️ Квадратная снежинка
```
axiom = "F--F"
rules = {"F":"F-F+F+F-F"}
iterations = 4
angle = 90
```

### 🔷 Фрактал Вичека
```
axiom = "F-F-F-F"
rules = {"F":"F-F+F+F-F"}
iterations = 4
angle = 90
```

### 📐 Кривая Леви
```
axiom = "F"
rules = {"F":"+F--F+"}
iterations = 10
angle = 45
```

## Фракталы Серпинского

### 🧩 Ковер Серпинского
```
axiom = "YF"
rules = {"X":"YF+XF+Y", "Y":"XF-YF-X"}
iterations = 1
angle = 60
```

### 🔳 Решетка Серпинского
```
axiom = "FXF--FF--FF"
rules = {"F":"FF", "X":"--FXF++FXF++FXF--"}
iterations = 7
angle = 60
```

## Геометрические паттерны

### ◼️ Квадрат
```
axiom = "F+F+F+F"
rules = {"F":"FF+F+F+F+FF"}
iterations = 3
angle = 90
```

### 🀋 Плитки
```
axiom = "F+F+F+F"
rules = {"F":"FF+F-F+F+FF"}
iterations = 3
angle = 90
```

### ⭕ Кольца
```
axiom = "F+F+F+F"
rules = {"F":"FF+F+F+F+F+F-F"}
iterations = 2
angle = 90
```

### ✚ Крест-2
```
axiom = "F+F+F+F"
rules = {"F":"F+F-F+F+F"}
iterations = 3
angle = 90
```

## Сложные кривые

### 🔷 Pentaplexity
```
axiom = "F++F++F++F++F"
rules = {"F":"F++F++F+++++F-F++F"}
iterations = 1
angle = 36
```

### 3️⃣2️⃣ 32-сегментная кривая
```
axiom = "F+F+F+F"
rules = {"F":"-F+F-F-F+F+FF-F+F+FF+F-F-FF+FF-FF+F+F-FF-F-F+FF-F-F+F+F-F+"}
iterations = 3
angle = 90
```

### 🔄 Кривая Пеано-Госпера
```
axiom = "FX"
rules = {"X":"X+YF++YF-FX--FXFX-YF+", "Y":"-FX+YFYF++YF+FX--FX-Y"}
iterations = 4
angle = 60
```

### 🔺 Кривая Серпинского
```
axiom = "F+XF+F+XF"
rules = {"X":"XF-F+F-XF+F+XF-F+F-X"}
iterations = 4
angle = 90
```

## Орнаменты и узоры

### 🪷 Анклеты Кришны
```
axiom = " -X--X"
rules = {"X":"XFX--XFX"}
iterations = 3
angle = 45
```

### 🧊 Квадратный фрактал Госпера
```
axiom = "YF"
rules = {"X": "XFX-YF-YF+FX+FX-YF-YFFX+YF+FXFXYF-FX+YF+FXFX+YF-FXYF-YF-FX+FX+YFYF-", 
        "Y": "+FXFX-YF-YF+FX+FXYF+FX-YFYF-FX-YF+FXYFYF-FX-YFFX+FX+YF-YF-FX+FX+YFY"}
iterations = 2
angle = 90
```

## Пространственные кривые

### 🔄 Кривая Мура
```
axiom = "LFL-F-LFL"
rules = {"L":"+RF-LFL-FR+", "R":"-LF+RFR+FL-"}
iterations = 0
angle = 90
```

### 📊 Кривая Гильберта
```
axiom = "L"
rules = {"L":"+RF-LFL-FR+", "R":"-LF+RFR+FL-"}
iterations = 8
angle = 90
```

### 📈 Кривая Гильберта-II
```
axiom = "X"
rules = {"X":"XFYFX+F+YFXFY-F-XFYFX", "Y":"YFXFY-F-XFYFX+F+YFXFY"}
iterations = 4
angle = 90
```

### 🔢 Кривая Пеано
```
axiom = "F"
rules = {"F":"F+F-F-F-F+F+F+F-F"}
iterations = 2
angle = 90
```

## Драконы и треугольники

### ✚ Крест
```
axiom = "F+F+F+F"
rules = {"F":"F+FF++F+F"}
iterations = 3
angle = 90
```

### 🔺 Треугольник
```
axiom = "F+F+F"
rules = {"F":"F-F+F"}
iterations = 2
angle = 120
```

### 🐉 Кривая дракона
```
axiom = "FX"
rules = {"X":"X+YF+", "Y":"-FX-Y"}
iterations = 8
angle = 90
```

### 🔷 Кривая Terdragon
```
axiom = "F"
rules = {"F":"F-F+F"}
iterations = 5
angle = 120
```

### 🐉🐉 Двойная кривая дракона
```
axiom = "FX+FX"
rules = {"X":"X+YF+", "Y":"-FX-Y"}
iterations = 6
angle = 90
```

### 🐉🐉🐉 Тройная кривая дракона
```
axiom = "FX+FX+FX"
rules = {"X":"X+YF+", "Y":"-FX-Y"}
iterations = 7
angle = 90
```

---

*Источник: [Habr - Фракталы для начинающих](https://habr.com/ru/companies/piter/articles/496538/)*

> **Примечание:** Значения `iterations` указаны как рекомендуемые, параметр `TOP` показывает оптимальное количество итераций для визуализации.
```