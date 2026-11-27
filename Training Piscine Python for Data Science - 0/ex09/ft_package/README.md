# ft_package

A sample test package.

## Install

Build the package from the project directory:

```
python -m build
```

Then install either generated distribution:

```
pip install ./dist/ft_package-0.0.1.tar.gz
```

or

```
pip install ./dist/ft_package-0.0.1-py3-none-any.whl
```

## Usage

```python
from ft_package import count_in_list

print(count_in_list(["toto", "tata", "toto"], "toto"))  # 2
print(count_in_list(["toto", "tata", "toto"], "tutu"))  # 0
```
