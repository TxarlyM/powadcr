#!/usr/bin/env python3

Import("env")

platform = env.PioPlatform()
framework_dir = platform.get_package_dir("framework-arduinoespressif32")

env.Append(
    CPPPATH=[
        framework_dir + "/libraries/FS/src"
    ]
)