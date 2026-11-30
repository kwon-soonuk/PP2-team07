# ==========================================================================
# [AI 사용 주석]
#  - AI 종류       : Claude (Anthropic, Claude Opus 5.5)
#  - 사용 목적     : 1차 — 파일 구조·함수 이름·연결 방식 설계, 줄별 작성 힌트 (실행 코드는 권순욱이 직접 작성)
#                    2차 — 저장 연결 코드 작성 (Claude 작성: storage import, on_change 함수,
#                          login 안 on_change 두 곳, load_manager 줄, result_label 처음 글자)
#                    정리 — 완성 후 힌트·연습용 주석 삭제
#                    GUI 개선 — 제목, 배치도·로그인 칸 나누기, 계정 안내, 성공/실패 글자색, Enter 키 (Claude 작성)
#                    3차 OTP — OtpManager 를 하나 만들어 학생 창에 넘기기 (Claude 작성)
#  - 사용 프롬프트 :
#      (2026-11-22) "먼저 팀원들이 해야할 2차 할일을 적어주고
#                    그다음 내가 해야할 1,2차 할일을 하기 위해 뭘 해야하는지 적어줘
#                    풀 코드 해답은 따로 요청하지 않는 이상 알려주지말고"
#      (2026-11-23) "개인 프로젝트때 한것처럼 순욱(나) 1차 해야할것 시작해야해"
#      (2026-11-29) "아직 준서가 답변이 없는데 일단 마저하자
#                    내가 보기엔 프로그램 디자인도 어느정도 손볼 필요가 있어 팀원들도 이해하기 쉽도록 gui를 개선하고 설명도 해줘"
#      (2026-11-30) "뭐랄까 프로그램이 너무 없어보여 기존에 계획한대로 otp기능 일단 넣자"
#  - 사용한 사람   : 권순욱
#  - 날짜          : 2026-11-29 (GUI 개선) / 2026-11-30 (3차 OTP)
# ==========================================================================
# main.py — 프로그램 시작점 (담당: 권순욱)
#   창·manager·배치도를 하나씩 만들고, 로그인한 역할에 따라 학생 창 / 관리자 창을 연다.
#   화면에서 무언가 바뀌면 on_change 로 배치도를 다시 그리고 CSV 에 저장한다.

import tkinter as tk
from storage import load_manager, save_manager
from auth import get_role
from student_view import open_student_window
from admin_view import open_admin_window
from locker_map import LockerMap
from otp import OtpManager   # [AI 사용] 3차 OTP


LOCKER_NUMBERS = ["A-01", "A-02", "A-03", "A-04", "A-05", "A-06"]
TITLE_FONT = ("맑은 고딕", 14, "bold")
FONT = ("맑은 고딕", 10)
OK_COLOR = "blue"       # 성공 메시지 글자색
ERROR_COLOR = "red"     # 실패 메시지 글자색


# [AI 사용] Claude (Claude Opus 5.5) 작성 — 2차: 화면에서 신청·승인·반납이 성공하면 배치도 갱신 + CSV 저장

def on_change():
    lock_map.refresh()
    ok, message = save_manager(manager)
    if not ok:
        result_label.config(text=message, fg=ERROR_COLOR)  # 예: 엑셀이 lockers.csv 를 열고 있을 때


def login():
    account = entry.get().strip()  
    password = pw_entry.get()
    role = get_role(account, password)
    pw_entry.delete(0, tk.END)              # 성공·실패 모두 비밀번호 칸은 비운다
    if role == "학생":
        open_student_window(root, manager, account, on_change, otp)   # [AI 사용] 3차 OTP — otp 도 넘김
        result_label.config(text=f"{account} 로그인 (학생)", fg=OK_COLOR)
    elif role == "관리자":
        open_admin_window(root, manager, on_change)
        result_label.config(text=f"{account} 로그인 (관리자)", fg=OK_COLOR)
    else:
        result_label.config(text="아이디 또는 비밀번호가 틀렸습니다", fg=ERROR_COLOR)
        pw_entry.focus()                    # 아이디는 두고 비밀번호만 다시


if __name__ == "__main__":
    root = tk.Tk()
    root.title("7팀 사물함 관리")
    manager, load_message = load_manager(LOCKER_NUMBERS)  # CSV 가 있으면 불러오고, 없으면 새로 만든다
    otp = OtpManager(manager)   # [AI 사용] 3차 OTP — 학생 창들이 같이 쓰는 OTP 관리자 하나

    # [AI 사용] Claude 2026-11-29 GUI 개선 — 이 아래 화면 배치 (프롬프트는 맨 위 주석)
    tk.Label(root, text="7팀 사물함 관리 프로그램", font=TITLE_FONT).pack(pady=(12, 0))

    # 사물함 배치도 칸: LockerMap 이 이 LabelFrame 안에 그려진다
    map_box = tk.LabelFrame(root, text="사물함 배치도", font=FONT)
    map_box.pack(padx=12, pady=8)
    lock_map = LockerMap(map_box, manager)

    # 로그인 칸: [계정] [입력칸] [로그인] / 계정 안내 / 결과
    login_box = tk.LabelFrame(root, text="로그인", font=FONT)
    login_box.pack(fill="x", padx=12, pady=(0, 12))
    account_label = tk.Label(login_box, text="계정", font=FONT)
    account_label.grid(row=0, column=0, padx=(10, 5), pady=(8, 2), sticky="e")
    entry = tk.Entry(login_box, width=16, font=FONT)
    entry.grid(row=0, column=1, pady=(8, 2))
    entry.bind("<Return>", lambda event: pw_entry.focus())   # 아이디에서 Enter → 비밀번호 칸
    entry.focus()                            
    tk.Label(login_box, text="비밀번호", font=FONT).grid(row=1, column=0, padx=(10, 5), pady=(2, 8), sticky="e")
    pw_entry = tk.Entry(login_box, width=16, font=FONT, show="*")   # 입력한 글자를 *로 가림
    pw_entry.grid(row=1, column=1, pady=(2, 8))
    pw_entry.bind("<Return>", lambda event: login())          # 비밀번호에서 Enter → 로그인
    login_button = tk.Button(login_box, text="로그인", font=FONT, command=login)
    login_button.grid(row=0, column=2, rowspan=2, padx=(5, 10), pady=8, sticky="ns")
    tk.Label(login_box, text="학생: student1 ~ student8    관리자: admin1",
             font=FONT, fg="gray").grid(row=2, column=0, columnspan=3)
    result_label = tk.Label(login_box, text=load_message, font=FONT)  # 불러오기 결과를 처음에 보여 준다
    result_label.grid(row=3, column=0, columnspan=3, pady=(2, 8))

    root.mainloop()
