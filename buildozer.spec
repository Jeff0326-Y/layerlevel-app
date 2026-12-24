[app]
title = LayerLevelController
package.name = layerlevel
package.domain = org.example
source.dir = .
source.include_exts = py,png,jpg,kv,atlas,ttf,otf,ttc
version = 1.0
requirements = python3,kivy,requests,certifi
orientation = portrait
fullscreen = 0

android.api = 34
android.minapi = 24
android.ndk = 25b
android.ndk_api = 24
android.accept_sdk_license = True
android.build_tools_version = 37.0.0

[buildozer]
log_level = 2
warn_on_root = 1
android.skip_update = True
