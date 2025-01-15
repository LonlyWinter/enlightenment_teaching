# -*- coding: UTF-8 -*-
# author: winter

from distutils.core import setup
from Cython.Build import cythonize

setup(
    name="EnlightenmentTeaching",
    version="1.0",
    author="winter",
    author_email="winter_lonely@foxmail.com",
    ext_modules=cythonize(
        "ocr.py",
        compiler_directives={
            "always_allow_keywords": True
        }
    )
)