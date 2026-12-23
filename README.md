# 42 Python Piscine — Python for Data Science

My solutions to the **42 "Piscine Python for Data Science"**: five modules (0 to 4) that go from Python syntax to NumPy image processing, pandas and matplotlib data visualisation, object-oriented programming and functional tools.

Every exercise follows the 42 rules: one task per folder, `flake8`-clean code, docstrings on every function, and errors handled without letting the program crash. Each module folder holds the original subject (`en.subject.pdf`).

## Modules

| Module | Topic | Main tools |
| ------ | ----- | ---------- |
| [0 — Starting](Training%20Piscine%20Python%20for%20Data%20Science%20-%200) | Syntax, types, CLI arguments, packaging | `sys`, `time`, `setuptools` |
| [1 — Array](Training%20Piscine%20Python%20for%20Data%20Science%20-%201) | Lists, 2D arrays, image manipulation | `numpy`, `Pillow`, `matplotlib` |
| [2 — DataTable](Training%20Piscine%20Python%20for%20Data%20Science%20-%202) | Loading CSV data and plotting it | `pandas`, `matplotlib` |
| [3 — OOP](Training%20Piscine%20Python%20for%20Data%20Science%20-%203) | Classes, inheritance, operator overloading | `abc` |
| [4 — Dod](Training%20Piscine%20Python%20for%20data%20Science%20-%204) | Statistics, closures, decorators, dataclasses | `*args`/`**kwargs`, `nonlocal`, `dataclasses` |

### Module 0 — Starting

| Ex | File | What it does |
| -- | ---- | ------------ |
| 00 | `Hello.py` | Changes values inside a list, tuple, set and dict |
| 01 | `format_ft_time.py` | Prints seconds since the Unix epoch and today's date |
| 02 | `find_ft_type.py` | Prints the type of any object |
| 03 | `NULL_not_found.py` | Identifies the different kinds of "null" (`None`, `NaN`, `0`, `""`, `False`) |
| 04 | `whatis.py` | Tells whether a number given as argument is odd or even |
| 05 | `building.py` | Counts upper/lower letters, punctuation, spaces and digits in a text |
| 06 | `sos.py` | Encodes a string in Morse code |
| 07 | `filterstring.py` | Prints the words longer than N characters (list comprehension + lambda) |
| 08 | `ft_filter.py` | Re-implements the built-in `filter` |
| 09 | `ft_package/` | A small installable package built with `pyproject.toml` |

### Module 1 — Array

| Ex | File | What it does |
| -- | ---- | ------------ |
| 00 | `give_bmi.py` | Computes BMI from height and weight lists, checks it against a limit |
| 01 | `array2D.py` | Slices a 2D list and prints its shape |
| 02 | `load_image.py` | Loads an image into a NumPy array (RGB) |
| 03 | `zoom.py` | Crops and zooms on a 400×400 area of an image |
| 04 | `rotate.py` | Transposes an image by hand, without a library |
| 05 | `pimp_image.py` | Colour filters: invert, red, green, blue, grey |

### Module 2 — DataTable

| Ex | File | What it does |
| -- | ---- | ------------ |
| 00 | `load_csv.py` | Loads a CSV into a pandas DataFrame and prints its shape |
| 01 | `aff_life.py` | Plots the life expectancy of Morocco over the years |
| 02 | `aff_pop.py` | Compares the population of Morocco and France, 1800–2050 |
| 03 | `projection_life.py` | Scatter plot of life expectancy against GDP per person in 1900 |

Data comes from the Gapminder datasets included in each exercise folder.

### Module 3 — OOP

| Ex | File | What it does |
| -- | ---- | ------------ |
| 00 | `S1E9.py` | Abstract `Character` class and a `Stark` subclass |
| 01 | `S1E7.py` | `Baratheon` and `Lannister` classes, `__str__`/`__repr__`, a class method |
| 02 | `DiamondTrap.py` | `King` with multiple inheritance (diamond problem), properties, getters and setters |
| 03 | `ft_calculator.py` | Vector-by-scalar calculator using operator overloading (`+ - * /`) |
| 04 | `ft_calculator.py` | Vector-by-vector operations with static methods (dot product, add, subtract) |

### Module 4 — Dod

| Ex | File | What it does |
| -- | ---- | ------------ |
| 00 | `statistics.py` | Mean, median, quartiles, variance and standard deviation via `*args`/`**kwargs` |
| 01 | `in_out.py` | Closures that keep state between calls (`nonlocal`) |
| 02 | `callLimit.py` | A decorator that limits how many times a function can be called |
| 03 | `new_student.py` | A `@dataclass` with generated fields (`login`, random `id`) |

## Getting started

Requires **Python 3.10 or later** (developed on 3.13).

```bash
git clone https://github.com/YounesMoukhlij/42-Python-Piscine.git
cd 42-Python-Piscine

python3 -m venv .venv
source .venv/bin/activate
pip install numpy pillow matplotlib pandas tqdm flake8
```

Run an exercise from inside its folder, since scripts load their data files and helper modules by relative path:

```bash
cd "Training Piscine Python for Data Science - 1/ex05"
python3 tester.py
```

Most exercises come with a `tester.py` that runs the examples from the subject.

### Installing `ft_package` (Module 0, ex09)

```bash
cd "Training Piscine Python for Data Science - 0/ex09/ft_package"
pip install .
python3 -c "from ft_package import count_in_list; print(count_in_list(['a', 'b', 'a'], 'a'))"
```

### Checking the norm

```bash
flake8 .
```

## Repository layout

```
42-Python-Piscine/
├── Training Piscine Python for Data Science - 0/   # Starting
│   ├── en.subject.pdf
│   ├── ex00/ … ex09/
│   └── requirements.txt
├── Training Piscine Python for Data Science - 1/   # Array
├── Training Piscine Python for Data Science - 2/   # DataTable
├── Training Piscine Python for Data Science - 3/   # OOP
└── Training Piscine Python for data Science - 4/   # Dod
```

## About 42

[42](https://www.42network.org/) is a tuition-free, peer-to-peer coding school with no teachers or lectures. A "piscine" is an intensive bootcamp in which every exercise is graded by peers and by an automated checker.

> These are my own solutions, shared for reference. If you are doing the piscine, try each exercise yourself first.
