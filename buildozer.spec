[app]
title = LayerLevelController
package.name = layerlevel
package.domain = org.example
source.dir = .
source.include_exts = py,png,jpg,kv,atlas,ttf,otf,ttc
version = 1.0

# 锁定 python3==3.11，避开 pyjnius 适配问题
requirements = python3==3.11,kivy,requests,certifi

orientation = portrait
fullscreen = 0

android.permissions = INTERNET
android.api = 34
android.minapi = 24
android.ndk = 25b
android.ndk_api = 24
android.build_tools_version = 34.0.0
android.accept_sdk_license = True
android.skip_update = True

[buildozer]
log_level = 2
warn_on_root = 1
