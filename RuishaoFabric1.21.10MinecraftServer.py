# -*- coding: utf-8 -*-
import subprocess
import urllib.request
import os
import sys

JAVA = r"F:\Program Files\Java\Java21\bin\java.exe"
URL = "https://file-ovo.mslmc.cn/mirrors/fabric/1.21.10/0.20.1/1.1.1/server/jar"
JAR = "fabric-server-mc.1.21.10-loader.0.20.1-launcher.1.1.1.jar"
BASE = os.path.dirname(os.path.abspath(__file__))

# 1) 下载（-OJ 让服务器决定文件名，这里固定成 JAR）
if os.path.exists(JAR):
    print("No")
else:
    try:
        urllib.request.urlretrieve(URL, os.path.join(BASE, JAR))
        print("下载完成：", JAR)
    except Exception as e:
        print("下载失败：", e)
        input("按回车键退出…")
        sys.exit(1)

# 2) 启动服务端（-Xms2g -Xmx8g -jar xxx.jar）
if not os.path.exists(JAVA):
    print("[错误] 找不到 Java21：", JAVA)
    input("按回车键退出…")
    sys.exit(1)

r = subprocess.run([JAVA, "-Xms2g", "-Xmx8g", "-jar", JAR], cwd=BASE)

# 3) 删除 jar（对应 del）
try:
    os.remove(os.path.join(BASE, JAR))
    print("yes")
except FileNotFoundError:
    print("No Delete")
except Exception as e:
    print("Error")

input("按回车键继续…")
