# Fast Stringcase Project
This project provides a fast and efficient way to convert strings between different cases. This is based on stringcase version 1.2.0. This is why the version has been kept same.

## Supported Python Versions

This package supports Python **3.10** through **3.15**.

## Local Deployment and Testing

### Prerequisites

Ensure you have the packaging tools installed:

```bash
python -m pip install --upgrade pip setuptools wheel
```

### Build and Install

After installing prerequisites, build and install the extension:

```bash
# Build in-place (fast feedback during development)
python setup.py build_ext --inplace

# Or install in editable mode (includes extension build):
pip install -e .
```

Make sure you build the C extension before importing:

```bash
# Build in-place (fast feedback during development)
python setup.py build_ext --inplace

# Or install in editable mode (includes extension build):
pip install -e .
```

To build and install use the following:
```bash
python -m build
pip install .
```

To run unit tests:
```bash
python test_fast_stringcase.py
```

## Usage

This package is a 100% drop-in replacement for the original `stringcase` library. You can alias it in your code to use under the same API:

```python
import fast_stringcase as stringcase

print(stringcase.titlecase('FooBarBaz'))  # Output: Foo Bar Baz
```

To use the project, simply import the fast_stringcase module and call the desired function. For example:
```python
import fast_stringcase

print(fast_stringcase.titlecase('FooBarBaz'))  # Output: Foo Bar Baz
```

## Performance
![image](https://github.com/user-attachments/assets/6412a643-364e-4e29-a00a-a6ee93a3f3d8)

Generally, this package seems 20 times faster then stringcase package.
