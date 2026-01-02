import os 
base_path = os.path.expanduser("~/Documents/University")

folders = [
    "1학년/전공"
    "1학년/교양"
    "1학년/프로젝트"
    "개인공부"
    "포트폴리오"
]

for folder in folders:
    path = os.path.join(base_path, folder)
    os.makedirs(path, exist_ok=True)

print("폴더 세팅 완료")

import subprocess

apps = [
    "Visual Studio Code",
    "Safari",
    "Notion"
]

for app in apps:
    subprocess.run(["open", "-a", app])

    print("앱 실행 완료")

    todos = [
        "예습",
        "파이썬 연습",
        "노션 정리"
    ]

    print("\n 오늘 할일")
    for todo in todos:
        print("_", todo )

subprocess.run([
    "osascript", "-e",
    'display notification "오늘 할 일을 확인하세요!"'
])