[app]

# (str) Title of your application
title = LayerLevelController

# (str) Package name
package.name = layerlevel

# (str) Package domain (needed for android/ios packaging)
package.domain = org.example

# (str) Source code where the main.py live
source.dir = .

# (list) Source files to include (let empty to include all the files)
source.include_exts = py,png,jpg,kv,atlas,ttf,otf,ttc

# (str) Application versioning (method 1)
version = 1.0

# (list) Application requirements
# 锁定 python3==3.11，避开 Python 3.14 导致的 pyjnius 无包问题
requirements = python3==3.11,kivy,requests,certifi

# (str) Supported orientation
orientation = portrait

# (bool) Fullscreen
fullscreen = 0

# (list) Permissions
android.permissions = INTERNET

# (str) Android API to use
android.api = 34

# (int) Minimum API required
android.minapi = 24

# (str) Android NDK version to use
android.ndk = 25b

# (int) Android NDK API to use
android.ndk_api = 24

# (str) Android build-tools version to use
android.build_tools_version = 34.0.0

# (bool) Accept android SDK license automatically
android.accept_sdk_license = True

# (bool) Skip automatic SDK/NDK update check to avoid preview version bug
android.skip_update = True

[buildozer]

# (int) Log level
log_level = 2

# (int) Display warning if buildozer is run as root
warn_on_root = 1
