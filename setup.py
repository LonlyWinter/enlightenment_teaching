# -*- coding: UTF-8 -*-
# author: winter

from distutils.core import setup
from Cython.Build import cythonize
import os

setup(
    name="EnlightenmentTeaching",
    version="1.0",
    author="winter",
    author_email="winter_lonely@foxmail.com",
    ext_modules=cythonize(
        "server.py",
        compiler_directives={
            "always_allow_keywords": True
        }
    )
)

cmds = """
podman start enlightenment_teaching
rm -rf ./docker/server.*.so ./docker/html
podman exec -it enlightenment_teaching /bin/bash -c "cd enlightenment_teaching/ && yarn build"
podman stop enlightenment_teaching
mv server.*.so ./docker
rm -rf ./build server.c
cd ./docker && podman build -t enlightenment_teaching:latest .
podman save -o enlightenment_teaching.tar enlightenment_teaching:latest
"""
for cmd in cmds.split("\n"):
    cmd = cmd.strip()
    if len(cmd) == 0:
        continue
    if os.system(cmd) > 0:
        break