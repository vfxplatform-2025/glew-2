# -*- coding: utf-8 -*-
name        = "glew"
version     = "2.1.0"
authors     = ["Marcus Geelnard"]
description = "OpenGL Extension Wrangler Library"

build_requires = [
    "cmake-3.26.5",
    "gcc-11.5.0"
]

build_command = "python {root}/rezbuild.py install"

def commands():
    env.GLEW_ROOT = "{root}"
    env.LD_LIBRARY_PATH.prepend("{root}/lib")
    env.LIBRARY_PATH.prepend("{root}/lib")
    env.CPATH.prepend("{root}/include")
    env.PKG_CONFIG_PATH.prepend("{root}/lib/pkgconfig")

