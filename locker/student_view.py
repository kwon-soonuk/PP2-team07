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

# [AI 사용] Claude (Claude Opus 5.5) — 3차 OTP: ③ OTP로 문 열기 칸(문자 알림·OTP 입력·문 열기/닫기·문 상태),
#   open_student_window 에 otp 매개변수 추가 (없으면 ③ 칸을 만들지 않음 → 단독 테스트는 그대로)
#   프롬프트: "뭐랄까 프로그램이 너무 없어보여 기존에 계획한대로 otp기능 일단 넣자"
#   사용자: 권순욱 / 날짜: 2026-11-30


# [AI 사용]
# AI: ChatGPT
# 목적: 정혜승 담당 학생 화면의 1차 학생 신청 기능과 2차 랜덤 신청·내 상태 확인 기능 구현
# 프롬프트: "싹 돌려봐 정혜승이 해야할 일의 1,2,3차 조건에 맞춰서"
# 사용자: 정혜승 / 날짜: 2026-11-25
def open_student_window(root, manager, student_id, on_change, otp=None):
    """학생 사물함 신청 및 현재 상태를 보여주는 창을 연다."""
    window = tk.Toplevel(root)
    window.title(f"학생 화면 - {student_id}")
    window.geometry("440x500" if otp else "440x400")   # [AI 사용] 3차 OTP — ③ 칸만큼 높게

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

    # [AI 사용] 위 2026-11-30 3차 OTP 기록과 같음 — ③ OTP로 문 열기 칸 (otp 를 받았을 때만)
    if otp is not None:
        otp_box = tk.LabelFrame(window, text="③ OTP로 문 열기 (사용중일 때)", font=FONT)
        otp_box.pack(fill="x", padx=15, pady=6)
        # 첫 줄: [문 상태] [OTP 받기]  /  둘째 줄: 문자 알림  /  셋째 줄: OTP [입력] [문 열기] [문 닫기]
        top_row = tk.Frame(otp_box)
        top_row.pack(fill="x", padx=8, pady=(8, 4))
        door_label = tk.Label(top_row, text="문: -", width=8, relief="groove",
                              font=("맑은 고딕", 10, "bold"))
        door_label.pack(side="left")
        # 문자 알림 칸: 실제 문자 대신 받은 OTP 를 여기에 보여 준다 (가정한 시뮬레이션)
        sms_label = tk.Label(otp_box, text="OTP를 받으면 여기에 문자가 옵니다", anchor="w",
                             font=FONT, fg="gray", bg="#F4F4F4", relief="groove",
                             padx=6, pady=4, wraplength=360, justify="left")
        sms_label.pack(fill="x", padx=8, pady=4)
        otp_row = tk.Frame(otp_box)
        otp_row.pack(fill="x", padx=8, pady=(4, 8))
        tk.Label(otp_row, text="OTP 6자리", font=FONT).pack(side="left", padx=(0, 4))
        otp_entry = tk.Entry(otp_row, width=8, font=FONT)
        otp_entry.pack(side="left")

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

    # [AI 사용] 위 2026-11-30 3차 OTP 기록과 같음 — 문 상태 표시, OTP 받기·문 열기·문 닫기
    def refresh_door():
        if otp is None:
            return
        number, is_open = otp.door_state(student_id)
        if number is None:
            door_label.config(text="문: -", bg="lightgray")        # 사용중인 사물함이 없음
        elif is_open:
            door_label.config(text="문: 열림", bg="lightgreen")
        else:
            door_label.config(text="문: 닫힘", bg="lightgray")

    def get_otp():
        ok, msg = otp.issue(student_id)
        if ok:
            sms_label.config(text=msg, fg="black", bg="#FFF6CC")   # 문자가 온 것처럼
            message_label.config(text="문자로 받은 OTP 6자리를 입력하고 '문 열기'를 누르세요.", fg=OK_COLOR)
        else:
            message_label.config(text=msg, fg=ERROR_COLOR)

    def open_door():
        ok, msg = otp.open_door(student_id, otp_entry.get())
        message_label.config(text=msg, fg=OK_COLOR if ok else ERROR_COLOR)
        otp_entry.delete(0, tk.END)
        if ok:
            sms_label.config(text="방금 OTP는 사용했습니다 (다음엔 새로 받기)", fg="gray", bg="#F4F4F4")
            on_change()                                          # 배치도에 '문 열림' 표시
        refresh_door()

    def close_door():
        ok, msg = otp.close_door(student_id)
        message_label.config(text=msg, fg=OK_COLOR if ok else ERROR_COLOR)
        if ok:
            on_change()
        refresh_door()

    def refresh_all():
        refresh_status()
        refresh_door()

    def refresh_click():                     # 새로고침 버튼: 예전 메시지가 남아 헷갈리지 않게 바꿔 줌
        refresh_all()
        message_label.config(text="최신 상태로 새로고침했습니다.", fg=OK_COLOR)

    # [AI 사용] 위 2026-11-29 GUI 개선 기록과 같음 — 버튼 위치·글꼴, Enter 키
    tk.Button(pick_box, text="신청", font=FONT, width=8,
              command=apply_locker).pack(side="left", padx=8)
    tk.Button(random_box, text="랜덤 신청", font=FONT, width=10,
              command=apply_random_locker).pack(side="right", padx=8)
    tk.Button(window, text="새로고침 (관리자가 바꾼 내용 보기)", font=FONT,
              command=refresh_click).pack(pady=4)   # [AI 사용] 3차 OTP — 문 상태도 같이 새로고침
    number_entry.bind("<Return>", lambda event: apply_locker())   # Enter 키로도 신청

    # [AI 사용] 위 2026-11-30 3차 OTP 기록과 같음 — ③ 칸의 버튼 (otp 를 받았을 때만)
    if otp is not None:
        tk.Button(top_row, text="OTP 받기 (문자로 받기)", font=FONT, command=get_otp).pack(side="left", padx=8)
        tk.Button(otp_row, text="문 열기", font=FONT, command=open_door).pack(side="left", padx=6)
        tk.Button(otp_row, text="문 닫기", font=FONT, command=close_door).pack(side="left")
        otp_entry.bind("<Return>", lambda event: open_door())   # Enter 키로도 문 열기

    refresh_all()
    return window


if __name__ == "__main__":
    from models import LockerManager

    root = tk.Tk()
    root.title("학생 화면 단독 테스트")
    manager = LockerManager(["A-01", "A-02", "A-03"])
    open_student_window(root, manager, "student1",
                        lambda: print("변경됨"))   # otp 없이 → ③ 칸 없이 열린다
    root.mainloop()
