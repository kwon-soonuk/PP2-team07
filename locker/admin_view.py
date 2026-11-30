# [AI 사용] 클래스·함수 이름과 반환 형식(인터페이스)은 Claude로 설계 (권순욱, 2026-11-22)
import tkinter as tk
from tkinter import ttk
from models import IN_USE

# [AI 사용] Claude (Claude Opus 5.5) — GUI 개선: 창 크기, ①~④ 2×2 배치, 글꼴, 안내 문구, 성공(파랑)/실패(빨강) 글자색,
#   Enter 키, 목록 만들기 함수 make_list. 버튼 함수 안의 규칙(승인·반납·배정·대리 등록)은 그대로
#   프롬프트: "아직 준서가 답변이 없는데 일단 마저하자
#             내가 보기엔 프로그램 디자인도 어느정도 손볼 필요가 있어 팀원들도 이해하기 쉽도록 gui를 개선하고 설명도 해줘"
#   사용자: 권순욱 / 날짜: 2026-11-29
FONT = ("맑은 고딕", 10)
OK_COLOR = "blue"       # 성공 메시지 글자색
ERROR_COLOR = "red"     # 실패·안내 메시지 글자색


# [AI 사용]
# AI: ChatGPT
# 목적: 정혜승 담당 관리자 화면의 승인·반납·대기자 배정 기능 구현
# 프롬프트: "싹 돌려봐 정혜승이 해야할 일의 1,2,3차 조건에 맞춰서"
# 사용자: 정혜승 / 날짜: 2026-11-25
def open_admin_window(root, manager, on_change):
    """관리자용 승인 대기·사용중·대기자 관리 창을 연다."""
    window = tk.Toplevel(root)
    window.title("관리자 화면")
    window.geometry("900x620")   # 노트북 화면(높이 768)에서도 아래까지 다 보이게

    # [AI 사용] 위 2026-11-29 GUI 개선 기록과 같음 — 이 아래 배치 부분 전체
    # 맨 위 줄: 안내·결과 메시지 (오른쪽에 '전체 새로고침' 버튼이 붙는다)
    top = tk.Frame(window)
    top.pack(fill="x", padx=12, pady=(10, 0))
    message_label = tk.Label(top, text="목록에서 항목을 고른 뒤 버튼을 누르세요",
                             font=("맑은 고딕", 11, "bold"))
    message_label.pack(side="left")

    # ①②③④ 네 칸을 2×2 로 놓는 틀. weight=1 이면 창을 키울 때 네 칸이 같이 커진다
    panels = tk.Frame(window)
    panels.pack(fill="both", expand=True, padx=10, pady=5)
    panels.columnconfigure(0, weight=1)
    panels.columnconfigure(1, weight=1)
    panels.rowconfigure(0, weight=1)
    panels.rowconfigure(1, weight=1)

    def make_list(parent):
        """스크롤바가 달린 목록 하나를 만들어 돌려준다 (①②③ 세 곳이 같은 모양)."""
        box = tk.Frame(parent)
        box.pack(fill="both", expand=True, padx=5, pady=5)
        listbox = tk.Listbox(box, height=7, font=FONT, exportselection=False)
        listbox.pack(side="left", fill="both", expand=True)
        scroll = tk.Scrollbar(box, command=listbox.yview)
        scroll.pack(side="right", fill="y")
        listbox.config(yscrollcommand=scroll.set)
        return listbox

    # ① 승인 대기 — 왼쪽 위
    pending_frame = tk.LabelFrame(panels, text="① 승인 대기 (학생이 신청한 칸)", font=FONT)
    pending_frame.grid(row=0, column=0, sticky="nsew", padx=5, pady=5)
    pending_list = make_list(pending_frame)
    pending_buttons = tk.Frame(pending_frame)
    pending_buttons.pack(pady=(0, 6))

    # ② 사용중 목록 — 오른쪽 위
    used_frame = tk.LabelFrame(panels, text="② 사용중 (반납할 칸을 고르기)", font=FONT)
    used_frame.grid(row=0, column=1, sticky="nsew", padx=5, pady=5)
    used_list = make_list(used_frame)

    # ③ 대기자 목록 및 배정 — 왼쪽 아래
    waiting_frame = tk.LabelFrame(panels, text="③ 대기자 (먼저 온 순서) → 빈 칸에 배정", font=FONT)
    waiting_frame.grid(row=1, column=0, sticky="nsew", padx=5, pady=5)
    waiting_list = make_list(waiting_frame)
    assign_controls = tk.Frame(waiting_frame)
    assign_controls.pack(pady=(0, 6))
    tk.Label(assign_controls, text="빈 사물함 번호", font=FONT).pack(side="left")
    locker_entry = tk.Entry(assign_controls, width=8, font=FONT)
    locker_entry.pack(side="left", padx=5)

    # ④ 대리 등록 — 오른쪽 아래
    proxy_frame = tk.LabelFrame(panels, text="④ 대리 등록 (종이 신청을 대신 넣기)", font=FONT)
    proxy_frame.grid(row=1, column=1, sticky="nsew", padx=5, pady=5)
    tk.Label(proxy_frame, text="학생 학번", font=FONT).grid(row=0, column=0, sticky="e", padx=8, pady=(12, 4))
    proxy_student_entry = tk.Entry(proxy_frame, width=16, font=FONT)
    proxy_student_entry.grid(row=0, column=1, sticky="w", pady=(12, 4))
    tk.Label(proxy_frame, text="사물함 번호", font=FONT).grid(row=1, column=0, sticky="e", padx=8, pady=4)
    proxy_locker_entry = tk.Entry(proxy_frame, width=16, font=FONT)
    proxy_locker_entry.grid(row=1, column=1, sticky="w", pady=4)
    tk.Label(proxy_frame, text="번호를 비우면 빈칸 중 하나를 랜덤으로 신청합니다",
             font=FONT, fg="gray").grid(row=2, column=0, columnspan=2, pady=(4, 8))

    # [AI 사용]
    # AI: ChatGPT (GPT-6)
    # 목적: ④ 관리자 대리 등록 기능 구현
    # 프롬프트 원문: "이 조건에서 정혜승이 해야할 일에 맞춰서 코드를 짜줘."
    # 사용자: 정혜승 / 날짜: 2026-11-29
    def proxy_register():
        student_id = proxy_student_entry.get().strip()

        if not student_id:
            message_label.config(text="학번을 입력하세요", fg=ERROR_COLOR)
            return

        number = proxy_locker_entry.get().strip().upper()

        if number:
            ok, msg = manager.apply(number, student_id)
        else:
            ok, msg = manager.apply_random(student_id)

        message_label.config(text=msg, fg=OK_COLOR if ok else ERROR_COLOR)
        refresh_lists()

        if ok:
            on_change()

    # [AI 사용]
    # AI: ChatGPT
    # 목적: 1·2차 관리자 화면의 세 목록을 최신 데이터로 다시 표시하기
    # 프롬프트: "싹 돌려봐 정혜승이 해야할 일의 1,2,3차 조건에 맞춰서"
    # 사용자: 정혜승 / 날짜: 2026-11-25
    def refresh_lists():
        pending_list.delete(0, tk.END)

        for locker in manager.get_pending():
            pending_list.insert(
                tk.END, f"{locker.number} / {locker.student_id}"
            )

        used_list.delete(0, tk.END)

        for locker in manager.get_all():
            if locker.status == IN_USE:
                door = " (문 열림)" if locker.door_open else ""   # [AI 사용] Claude 2026-11-30 3차 OTP — 문 상태 표시
                used_list.insert(
                    tk.END, f"{locker.number} / {locker.student_id}{door}"
                )

        waiting_list.delete(0, tk.END)

        for index, student_id in enumerate(manager.get_waiting(), start=1):
            waiting_list.insert(tk.END, f"{index}. {student_id}")

    # [AI 사용]
    # AI: ChatGPT
    # 목적: 선택한 승인 대기 사물함을 승인 처리하기
    # 프롬프트: "싹 돌려봐 정혜승이 해야할 일의 1,2,3차 조건에 맞춰서"
    # 사용자: 정혜승 / 날짜: 2026-11-25
    def approve_selected():
        selection = pending_list.curselection()

        if not selection:
            message_label.config(
                text="먼저 승인 대기 목록에서 항목을 고르세요.", fg=ERROR_COLOR
            )
            return

        selected_text = pending_list.get(selection[0])
        number = selected_text.split(" / ", 1)[0]

        ok, msg = manager.approve(number)
        message_label.config(text=msg, fg=OK_COLOR if ok else ERROR_COLOR)

        refresh_lists()

        if ok:
            on_change()

    # [AI 사용]
    # AI: ChatGPT
    # 목적: 사용중 목록에서 선택한 사물함을 반납 처리하기
    # 프롬프트: "싹 돌려봐 정혜승이 해야할 일의 1,2,3차 조건에 맞춰서"
    # 사용자: 정혜승 / 날짜: 2026-11-25
    def return_selected():
        selection = used_list.curselection()

        if not selection:
            message_label.config(
                text="먼저 사용중 목록에서 항목을 고르세요.", fg=ERROR_COLOR
            )
            return

        selected_text = used_list.get(selection[0])
        number = selected_text.split(" / ", 1)[0]

        ok, msg = manager.return_locker(number)
        message_label.config(text=msg, fg=OK_COLOR if ok else ERROR_COLOR)

        refresh_lists()

        if ok:
            on_change()

    # [AI 사용]
    # AI: ChatGPT
    # 목적: 입력한 빈 사물함에 대기자 순서대로 배정하기
    # 프롬프트: "싹 돌려봐 정혜승이 해야할 일의 1,2,3차 조건에 맞춰서"
    # 사용자: 정혜승 / 날짜: 2026-11-25
    def assign_waiting_student():
        number = locker_entry.get().strip().upper()

        if not number:
            message_label.config(text="배정할 사물함 번호를 입력하세요.", fg=ERROR_COLOR)
            return

        ok, msg = manager.assign_from_waiting(number)
        message_label.config(text=msg, fg=OK_COLOR if ok else ERROR_COLOR)

        refresh_lists()

        if ok:
            on_change()

    # [AI 사용] 위 2026-11-29 GUI 개선 기록과 같음 — 버튼 위치·글꼴, Enter 키
    # 버튼은 함수(approve_selected 등)를 만든 뒤에 붙인다 — command= 에 함수 이름을 넘기기 때문
    tk.Button(pending_buttons, text="승인", font=FONT, width=10,
              command=approve_selected).pack()
    tk.Button(used_frame, text="반납 처리", font=FONT, width=10,
              command=return_selected).pack(pady=(0, 6))
    tk.Button(assign_controls, text="대기자 배정", font=FONT,
              command=assign_waiting_student).pack(side="left")
    tk.Button(proxy_frame, text="대리 등록", font=FONT, width=10,
              command=proxy_register).grid(row=3, column=0, columnspan=2)
    tk.Button(top, text="전체 새로고침", font=FONT,
              command=refresh_lists).pack(side="right")

    # 입력칸에서 Enter 를 눌러도 버튼을 누른 것과 같게
    locker_entry.bind("<Return>", lambda event: assign_waiting_student())
    proxy_student_entry.bind("<Return>", lambda event: proxy_register())
    proxy_locker_entry.bind("<Return>", lambda event: proxy_register())

    refresh_lists()
    return window


if __name__ == "__main__":
    from models import LockerManager

    root = tk.Tk()
    root.title("관리자 화면 단독 테스트")

    manager = LockerManager(["A-01", "A-02", "A-03"])
    manager.apply("A-01", "student1")
    manager.apply_random("student2")

    open_admin_window(root, manager, lambda: print("변경됨"))

    root.mainloop()