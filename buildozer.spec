
[app]
title = Smart Expense Tracker
package.name = keuangan
package.domain = org.mahasiswa

source.dir = .
source.include_exts = py,txt
source.exclude_dirs = bin,.buildozer,.github

version = 0.1
requirements = python3,kivy

orientation = portrait
fullscreen = 0

android.archs = arm64-v8a
android.api = 33
android.minapi = 21
android.ndk = 25.2.9519653
android.ndk_api = 21

android.sdk_path = /usr/local/lib/android/sdk
android.ndk_path = /usr/local/lib/android/sdk/ndk/25.2.9519653

android.add_libs_arm64_v8a = libs/arm64-v8a/*.so

android.accept_sdk_license = True
android.skip_update = True

[buildozer]
log_level = 2
warn_on_root = 1
