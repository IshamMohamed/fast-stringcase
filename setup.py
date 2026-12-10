from setuptools import setup, Extension

import sysconfig

include_dirs = [sysconfig.get_paths()["include"], sysconfig.get_paths()["platinclude"]]
module = Extension(
    "fast_stringcase.fast_stringcase",
    sources=["fast_stringcase/fast_stringcase.c"],
    include_dirs=include_dirs,
)

from pathlib import Path
this_directory = Path(__file__).parent
long_description = (this_directory / "README.md").read_text()

setup(
    name="fast_stringcase",
    version="1.2.0b10",
    description="C extension for string case conversions. The logic is ported from and based on stringcase == 1.2.0",
    long_description=long_description,
    long_description_content_type="text/markdown",
    author="Isham Mohamed",
    author_email="isham.iqbal@icloud.com",
    license='MIT',
    url='https://github.com/IshamMohamed/fast-stringcase/',
    download_url='https://pypi.org/project/fast-stringcase/',
    ext_modules=[module],
    packages=["fast_stringcase"],
    package_data={'fast_stringcase': ['fast_stringcase.pyi','py.typed']},
    classifiers=[
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Programming Language :: Python :: 3.13",
        "Programming Language :: Python :: 3.14",
        "Programming Language :: Python :: 3.15",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.9,<3.16",
)
