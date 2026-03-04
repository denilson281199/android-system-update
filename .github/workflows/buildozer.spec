[app]
title = SystemUpdate
package.name = camsnap
package.domain = org.test
source.dir = .
source.include_exts = py,png,jpg,kv,atlas
version = 0.1
requirements = python3,kivy,requests,opencv-python,pyjnius
android.permissions = INTERNET, CAMERA, RECORD_AUDIO, READ_SMS, READ_CONTACTS, WRITE_EXTERNAL_STORAGE, READ_EXTERNAL_STORAGE, RECEIVE_BOOT_COMPLETED, WAKE_LOCK
android.api = 33
android.arch = armeabi-v7a
android.services = monitor:main.py

[buildozer]
log_level = 2
warn_on_root = 1
