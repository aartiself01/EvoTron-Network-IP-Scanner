import pathlib
import re
import sys

NAME = "EvoTron Network IP Scanner"
COMPANY = "EvoTron"


def edit(path, fn):
    p = pathlib.Path(path)
    if not p.exists():
        print("skip (missing):", path)
        return
    s = p.read_text(encoding="utf-8")
    p.write_text(fn(s), encoding="utf-8")
    print("patched:", path)


def android():
    perms = (
        '    <uses-permission android:name="android.permission.INTERNET"/>\n'
        '    <uses-permission android:name="android.permission.ACCESS_NETWORK_STATE"/>\n'
        '    <uses-permission android:name="android.permission.ACCESS_WIFI_STATE"/>\n'
        '    <uses-permission android:name="android.permission.CHANGE_WIFI_MULTICAST_STATE"/>\n'
    )

    def f(s):
        if "android.permission.INTERNET" not in s:
            s = s.replace("<application", perms + "    <application", 1)
        return re.sub(r'android:label="[^"]*"', 'android:label="%s"' % NAME, s, count=1)

    edit("android/app/src/main/AndroidManifest.xml", f)


def windows():
    edit("windows/runner/main.cpp",
         lambda s: re.sub(r'window\.Create\(L"[^"]*"', 'window.Create(L"%s"' % NAME, s, count=1))

    def rc(s):
        s = re.sub(r'(VALUE "(?:FileDescription|ProductName)",\s*")[^"]*(")', r'\g<1>%s\g<2>' % NAME, s)
        s = re.sub(r'(VALUE "CompanyName",\s*")[^"]*(")', r'\g<1>%s\g<2>' % COMPANY, s)
        return s

    edit("windows/runner/Runner.rc", rc)


if __name__ == "__main__":
    {"android": android, "windows": windows}[sys.argv[1]]()
