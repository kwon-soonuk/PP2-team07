import tkinter as tk
from models import EMPTY, PENDING, IN_USE


# [AI 사용]
# AI: Claude opus 5.5
# 목적: 배치도 화면 작성 — COLS·STATUS_COLOR 상수와 LockerMap 클래스(__init__ 칸 배치, refresh 상태별 글자·색·빈자리 줄 갱신)
# 프롬프트: 입력한 문장 없음. 팀장이 보낸 할 일 문서 파일("7팀 사물함 관리 프로그램 — 조하늘 할 일 (1차·2차)")을 그대로 첨부함.
#   결과에 쓰인 부분 중 "1차 할 일" 절 원문:
# `class LockerMap`의 `__init__(self, parent, manager)`: `self.frame = tk.Frame(parent)`를 만들고 `pack()`. 사물함마다 Label 하나를 3칸씩 `grid`로 놓고 `self.labels = {번호: Label}` 딕셔너리에 저장. 아래에 "빈자리 N / 전체 M칸" Label. 마지막에 `self.refresh()`
# `refresh(self)`: `manager.get_all()`을 돌면서 각 Label 글자를 "A-01\n빈자리"처럼 바꾸고, 배경색을 상태별로 바꾸고, `count_empty()`로 빈자리 줄을 갱신. `practice/locker_view_demo.py`에서 했던 빈자리 세기를 화면으로 옮기는 일이다
# 색은 `bg=` 옵션으로: 빈자리 `lightgreen`, 신청중 `khaki`, 사용중 `salmon`
# 파일 맨 위 AI 주석 한 줄, AI 도움 받은 부분마다 AI 주석
#   ("내가 만드는 것", "내가 가져다 쓰는 것" 절과 단독 테스트 예도 함께 참고됨.)
# 사용자: 조하늘 / 날짜: 2026-11-23
COLS = 3  # 한 줄에 놓을 칸 수

# 상태 → 배경색. 상태 문자열은 models.py 상수를 쓰고 직접 치지 않는다.
STATUS_COLOR = {
    EMPTY: "lightgreen",
    PENDING: "khaki",
    IN_USE: "salmon",
}

# [AI 사용] Claude (Claude Opus 5.5) — GUI 개선: 색 범례 줄, 칸 글꼴, '학번 검색' 안내 글자와 한 줄 배치, Enter 키로 찾기
#   (calc_stats·refresh·search 의 계산과 검색 규칙은 그대로)
#   프롬프트: "아직 준서가 답변이 없는데 일단 마저하자
#             내가 보기엔 프로그램 디자인도 어느정도 손볼 필요가 있어 팀원들도 이해하기 쉽도록 gui를 개선하고 설명도 해줘"
#   사용자: 권순욱 / 날짜: 2026-11-29
FONT = ("맑은 고딕", 10)
CELL_FONT = ("맑은 고딕", 11, "bold")

# [AI 사용] Claude (Claude Opus 5.5) — 3차 OTP: 문이 열린 칸에 "문 열림" 한 줄 더 표시 (refresh 안 한 줄)
#   프롬프트: "뭐랄까 프로그램이 너무 없어보여 기존에 계획한대로 otp기능 일단 넣자"
#   사용자: 권순욱 / 날짜: 2026-11-30


# [AI 사용]
# AI: Claude opus 5.5
# 목적: 마무리 할 일 — calc_stats 함수(통계 줄), refresh의 통계 줄·테두리 되돌리기,
#       학번 검색(Entry·찾기 Button·결과 Label, search 메서드), 칸 강조, main 테스트 print
# 프롬프트: 팀장 할 일 문서("7팀 사물함 관리 프로그램 — 조하늘 마무리 할 일 (최종 발표 전)")와
#   models.py, locker_map.py 파일을 첨부하고 입력한 문장 원문:
#   "통계 내는 기능, 학번으로 사물함 찾기기능"
# 사용자: 조하늘 / 날짜: 2026-11-29
def calc_stats(manager):
    """상태별 개수, 대기 인원, 사용률을 딕셔너리로 돌려준다 (print 없음)."""
    lockers = manager.get_all()

    stats = {EMPTY: 0, PENDING: 0, IN_USE: 0}     # 상태별 개수를 0부터 센다
    for locker in lockers:
        if locker.status in stats:
            stats[locker.status] += 1

    stats["대기"] = len(manager.get_waiting())

    total = len(lockers)
    if total == 0:                                # 0으로 나누기 방지
        stats["사용률"] = 0
    else:
        stats["사용률"] = round(stats[IN_USE] / total * 100)
    return stats


class LockerMap:
    def __init__(self, parent, manager):
        self.manager = manager            # refresh()에서 다시 쓰려고 저장
        self.frame = tk.Frame(parent)     # 배치도 전체를 담는 틀
        self.frame.pack(padx=10, pady=10)

        # [AI 사용] 위 2026-11-29 GUI 개선 기록과 같음 — 맨 위 색 범례 한 줄 (칸 색이 무슨 뜻인지)
        legend = tk.Frame(self.frame)
        legend.grid(row=0, column=0, columnspan=COLS, pady=(0, 6))
        for status in (EMPTY, PENDING, IN_USE):
            tk.Label(legend, text=status, bg=STATUS_COLOR[status],
                     width=7, font=FONT).pack(side="left", padx=3)

        self.labels = {}                  # {"A-01": Label, ...}
        lockers = manager.get_all()
        for i, locker in enumerate(lockers):   # i = 0, 1, 2, ...
            row = i // COLS + 1                # 0줄은 범례 → 칸은 1줄부터 (0,1,2 → 1줄 / 3,4,5 → 2줄)
            col = i % COLS                     # 0,1,2,0,1,2 ...
            label = tk.Label(self.frame, width=10, height=3, font=CELL_FONT,
                             relief="ridge", borderwidth=2)
            label.grid(row=row, column=col, padx=3, pady=3)
            self.labels[locker.number] = label

        # 칸들 바로 아래 줄에 통계 줄
        last_row = (len(lockers) + COLS - 1) // COLS + 1   # 범례 1줄 + 칸이 차지한 줄 수 (올림)
        self.summary = tk.Label(self.frame, font=FONT)
        self.summary.grid(row=last_row, column=0, columnspan=COLS, pady=(8, 0))

        # [AI 사용] 조하늘 2026-11-29 기록(학번 검색 줄) + Claude 2026-11-29 GUI 개선(한 줄 배치·안내 글자·Enter)
        # 그 아래 줄: [학번 검색] [입력칸] [찾기], 그 아래에 결과
        search_row = tk.Frame(self.frame)
        search_row.grid(row=last_row + 1, column=0, columnspan=COLS, pady=(8, 0))
        tk.Label(search_row, text="학번 검색", font=FONT).pack(side="left")
        self.entry = tk.Entry(search_row, width=12, font=FONT)
        self.entry.pack(side="left", padx=5)
        self.entry.bind("<Return>", lambda event: self.search())   # Enter 키로도 찾기
        tk.Button(search_row, text="찾기", font=FONT, command=self.search).pack(side="left")
        self.result = tk.Label(self.frame, text="", font=FONT)
        self.result.grid(row=last_row + 2, column=0, columnspan=COLS)

        self.refresh()                    # 처음 화면도 refresh로 채운다

    def refresh(self):
        # 몇 번을 불러도 manager의 지금 상태 그대로 다시 칠한다 (값은 읽기만 함)
        lockers = self.manager.get_all()
        for locker in lockers:
            label = self.labels[locker.number]
            color = STATUS_COLOR.get(locker.status, "lightgray")  # 모르는 상태면 회색
            # [AI 사용] 위 2026-11-29 기록과 같음 — 테두리를 원래대로 되돌림 (강조가 남지 않게)
            door = "\n문 열림" if locker.door_open else ""   # [AI 사용] 3차 OTP — 가상 문 열림 표시
            label.config(text=f"{locker.number}\n{locker.status}{door}", bg=color,
                         relief="ridge", borderwidth=2)

        # [AI 사용] 위 2026-11-29 기록과 같음 — 통계 줄
        s = calc_stats(self.manager)
        self.summary.config(
            text=f"빈자리 {s[EMPTY]} · 신청중 {s[PENDING]} · 사용중 {s[IN_USE]}"
                 f" · 대기 {s['대기']}명 · 사용률 {s['사용률']}%")

    # [AI 사용] 위 2026-11-29 기록과 같음 — 학번 검색 + 찾은 칸 강조
    def search(self):
        self.refresh()                           # 지난번 강조부터 지운다
        student_id = self.entry.get().strip()    # 앞뒤 공백 제거
        if student_id == "":
            self.result.config(text="학번을 입력하세요")
            return

        status, place = self.manager.get_student_status(student_id)
        if status is None:                       # (None, None)
            self.result.config(text="없음")
        elif status == "대기":                   # ("대기", 1) → place는 순번
            self.result.config(text=f"{student_id} → 대기 {place}번째")
        else:                                    # (사용중/신청중, "A-02") → place는 칸 번호
            self.result.config(text=f"{student_id} → {place} {status}")
            self.labels[place].config(relief="solid", bd=3)   # 찾은 칸 굵은 테두리


if __name__ == "__main__":   # 이 파일만 실행할 때만 동작
    from models import LockerManager
    root = tk.Tk()
    m = LockerManager(["A-01", "A-02", "A-03", "A-04", "A-05", "A-06"])
    m.apply("A-02", "student1")
    print(calc_stats(m))     # [AI 사용] 위 2026-11-29 기록과 같음 — 숫자 먼저 확인
    lock_map = LockerMap(root, m)

    def approve_test():
        m.approve("A-02")
        lock_map.refresh()

    tk.Button(root, text="A-02 승인 테스트", command=approve_test).pack()
    root.mainloop()