# [AI 사용] 클래스·함수 이름과 반환 형식(인터페이스)은 Claude로 설계 (권순욱, 2026-11-22)
import tkinter as tk
from models import EMPTY, PENDING, IN_USE

# [AI 사용] Claude (Claude Opus 5.5) — GUI 개선: 내 상태를 색깔 상자로, 신청 방법 ①②를 칸으로 나눔, 글꼴,
#   성공(파랑)/실패(빨강) 글자색, Enter 키. get_student_status·apply·apply_random 쓰는 방법은 그대로
#   프롬프트: "아직 준서가 답변이 없는데 일단 마저하자
#             내가 보기엔 프로그램 디자인도 어느정도 손볼 필요가 있어 팀원들도 이해하기 쉽도록 gui를 개선하고 설명도 해줘"
#   사용자: 권순욱 / 날짜: 2026-11-29
FONT = ("맑은 고딕", 10)
OK_COLOR = "blue"
ERROR_COLOR = "red"
# 내 상태 상자 색 — 배치도(locker_map.py)와 같은 색을 써서 한눈에 맞춰 보게
STATUS_BG = {IN_USE: "salmon", PENDING: "khaki", "대기": "lightblue", None: "lightgray"}


# [AI 사용]
# AI: ChatGPT
# 목적: 정혜승 담당 학생 화면의 1차 학생 신청 기능과 2차 랜덤 신청·내 상태 확인 기능 구현
# 프롬프트: "싹 돌려봐 정혜승이 해야할 일의 1,2,3차 조건에 맞춰서"
# 사용자: 정혜승 / 날짜: 2026-11-25
def open_student_window(root, manager, student_id, on_change):
    """학생 사물함 신청 및 현재 상태를 보여주는 창을 연다."""
    window = tk.Toplevel(root)
    window.title(f"학생 화면 - {student_id}")
    window.geometry("440x400")

    # [AI 사용] 위 2026-11-29 GUI 개선 기록과 같음 — 이 아래 배치 부분
    tk.Label(window, text=f"학생 학번: {student_id}",
             font=("맑은 고딕", 11)).pack(pady=(12, 5))

    # 내 상태: 색깔 상자 (사용중 주황 / 신청중 노랑 / 대기 하늘 / 없음 회색)
    status_label = tk.Label(window, text="내 상태: 신청 없음", width=26, pady=6,
                            relief="groove", font=("맑은 고딕", 12, "bold"))
    status_label.pack(pady=5)

    # ① 번호를 골라 신청: [사물함 번호] [입력칸] [신청]
    pick_box = tk.LabelFrame(window, text="① 번호를 골라 신청", font=FONT)
    pick_box.pack(fill="x", padx=15, pady=6)
    tk.Label(pick_box, text="사물함 번호 (예: A-01)", font=FONT).pack(side="left", padx=8, pady=10)
    number_entry = tk.Entry(pick_box, width=10, font=FONT)
    number_entry.pack(side="left", pady=10)

    # ② 아무 빈칸이나 신청 (랜덤)
    random_box = tk.LabelFrame(window, text="② 아무 빈칸이나 신청 (랜덤)", font=FONT)
    random_box.pack(fill="x", padx=15, pady=6)
    tk.Label(random_box, text="빈칸이 없으면 대기 명단에 들어갑니다",
             font=FONT, fg="gray").pack(side="left", padx=8, pady=10)

    message_label = tk.Label(window, text="번호를 넣어 신청하거나 랜덤 신청을 누르세요.",
                             wraplength=390, font=FONT)
    message_label.pack(pady=8)

    # [AI 사용]
    # AI: ChatGPT
    # 목적: get_student_status 반환값을 화면에 표시할 문구로 바꾸기
    # 프롬프트: "싹 돌려봐 정혜승이 해야할 일의 1,2,3차 조건에 맞춰서"
    # 사용자: 정혜승 / 날짜: 2026-11-25
    def refresh_status():
        status, detail = manager.get_student_status(student_id)
        if status == IN_USE:
            text = f"{detail} 사용중"
        elif status == PENDING:
            text = f"{detail} 신청중"
        elif status == "대기":
            text = f"대기 {detail}번째"
        else:
            text = "신청 없음"
        status_label.config(text=f"내 상태: {text}",
                            bg=STATUS_BG.get(status, "lightgray"))   # [AI 사용] GUI 개선 — 상태별 색

    # [AI 사용]
    # AI: ChatGPT
    # 목적: 지정 사물함 신청 버튼 구현
    # 프롬프트: "싹 돌려봐 정혜승이 해야할 일의 1,2,3차 조건에 맞춰서"
    # 사용자: 정혜승 / 날짜: 2026-11-25
    def apply_locker():
        number = number_entry.get().strip().upper()
        if not number:
            message_label.config(text="사물함 번호를 입력하세요.", fg=ERROR_COLOR)
            return

        ok, msg = manager.apply(number, student_id)
        message_label.config(text=msg, fg=OK_COLOR if ok else ERROR_COLOR)
        if ok:
            on_change()
        refresh_status()

    # [AI 사용]
    # AI: ChatGPT
    # 목적: 2차 랜덤 신청 버튼 구현
    # 프롬프트: "싹 돌려봐 정혜승이 해야할 일의 1,2,3차 조건에 맞춰서"
    # 사용자: 정혜승 / 날짜: 2026-11-25
    def apply_random_locker():
        ok, msg = manager.apply_random(student_id)
        message_label.config(text=msg, fg=OK_COLOR if ok else ERROR_COLOR)
        if ok:
            on_change()
        refresh_status()

    # [AI 사용] 위 2026-11-29 GUI 개선 기록과 같음 — 버튼 위치·글꼴, Enter 키
    tk.Button(pick_box, text="신청", font=FONT, width=8,
              command=apply_locker).pack(side="left", padx=8)
    tk.Button(random_box, text="랜덤 신청", font=FONT, width=10,
              command=apply_random_locker).pack(side="right", padx=8)
    tk.Button(window, text="새로고침 (관리자가 바꾼 내용 보기)", font=FONT,
              command=refresh_status).pack(pady=4)
    number_entry.bind("<Return>", lambda event: apply_locker())   # Enter 키로도 신청

    refresh_status()
    return window


if __name__ == "__main__":
    from models import LockerManager

    root = tk.Tk()
    root.title("학생 화면 단독 테스트")
    manager = LockerManager(["A-01", "A-02", "A-03"])
    open_student_window(root, manager, "student1",
                        lambda: print("변경됨"))
    root.mainloop()
