# ==========================================================================
# [AI 사용 주석]
#  - AI 종류     : Claude (Anthropic, Claude Opus 5.5)
#  - 사용 목적   : 3차 OTP 가상 문 열기 — OtpManager 클래스 작성 (발급·검증·문 닫기, 유효 시간·1회용·3번 틀리면 삭제)
#  - 사용 프롬프트 :
#      (2026-11-30) "뭐랄까 프로그램이 너무 없어보여 기존에 계획한대로 otp기능 일단 넣자"
#  - 사용한 사람 : 권순욱
#  - 날짜        : 2026-11-30
# ==========================================================================
# otp.py — 사물함 문을 여는 1회용 번호(OTP)를 발급하고 검증한다 (3차, 담당: 권순욱)
#   실제 잠금장치와 문자 발송은 없다고 가정하고(교수님 피드백: 가정해서 시뮬레이션),
#   번호는 학생 창의 '문자 알림' 칸에 보여 주고, 문은 Locker.door_open 으로 표시한다.
#   모든 메서드는 print 없이 (True/False, 메시지)를 돌려준다.

import random
import time
from models import IN_USE

OTP_SECONDS = 180      # OTP 유효 시간(초) — 3분
MAX_TRIES = 3          # 이만큼 틀리면 그 OTP는 지운다


class OtpManager:
    def __init__(self, manager):
        self.manager = manager     # main.py 가 만든 LockerManager 하나를 같이 쓴다
        self.codes = {}            # {학번: [번호 6자리, 사물함 번호, 만료 시각, 틀린 횟수]}

    def _my_locker(self, student_id):
        """이 학생이 '사용중'인 사물함을 찾는다. 없으면 None (신청중·대기는 문을 못 연다)."""
        for locker in self.manager.get_all():
            if locker.student_id == student_id and locker.status == IN_USE:
                return locker
        return None

    def issue(self, student_id):
        """OTP 발급: 사용중인 사물함이 있으면 6자리 번호를 새로 만든다 (전에 받은 번호는 버린다)."""
        locker = self._my_locker(student_id)
        if locker is None:
            return False, "사용중인 사물함이 있어야 OTP를 받을 수 있습니다."
        code = f"{random.randint(0, 999999):06d}"           # 000000 ~ 999999
        self.codes[student_id] = [code, locker.number, time.time() + OTP_SECONDS, 0]
        return True, f"[문자] {locker.number} 문 열기 OTP {code} ({OTP_SECONDS // 60}분 안에 입력)"

    def open_door(self, student_id, code):
        """OTP 검증: 맞으면 가상 문을 열고 그 번호는 바로 지운다 (1회용)."""
        locker = self._my_locker(student_id)
        if locker is None:
            self.codes.pop(student_id, None)                  # 반납·재배정되면 받았던 번호도 무효
            return False, "사용중인 사물함이 없습니다."
        if student_id not in self.codes:
            return False, "먼저 OTP를 받으세요. (한 번 쓴 번호는 다시 쓸 수 없습니다)"
        saved, number, expires, tries = self.codes[student_id]
        if time.time() > expires:
            del self.codes[student_id]
            return False, "OTP 시간이 지났습니다. 다시 받으세요."
        if number != locker.number:                           # 그 사이 사물함이 바뀐 경우
            del self.codes[student_id]
            return False, "OTP가 지금 사물함과 맞지 않습니다. 다시 받으세요."
        if code.strip() != saved:
            tries += 1
            if tries >= MAX_TRIES:
                del self.codes[student_id]
                return False, f"OTP를 {MAX_TRIES}번 틀려서 지웠습니다. 다시 받으세요."
            self.codes[student_id][3] = tries
            return False, f"OTP 번호가 틀렸습니다. ({tries}/{MAX_TRIES})"
        del self.codes[student_id]                            # 1회용: 쓰면 바로 지운다
        locker.door_open = True                               # 가상 문 열림 (models.py 의 Locker 속성)
        return True, f"{locker.number} 문이 열렸습니다."

    def close_door(self, student_id):
        """문 닫기: 내 사물함 문이 열려 있으면 닫는다."""
        locker = self._my_locker(student_id)
        if locker is None or not locker.door_open:
            return False, "열린 문이 없습니다."
        locker.door_open = False
        return True, f"{locker.number} 문을 닫았습니다."

    def door_state(self, student_id):
        """학생 창 표시용: (사물함 번호, 문이 열렸나). 사용중인 사물함이 없으면 (None, False)."""
        locker = self._my_locker(student_id)
        if locker is None:
            return None, False
        return locker.number, locker.door_open


if __name__ == "__main__":
    # 단독 테스트: 저장소 맨 위에서 python locker/otp.py
    from models import LockerManager
    m = LockerManager(["A-01", "A-02"])
    otp = OtpManager(m)
    print(otp.issue("s1"))                       # (False, 사용중인 사물함이 있어야 …)
    m.apply("A-01", "s1"); m.approve("A-01")
    ok, msg = otp.issue("s1"); print(ok, msg)    # True [문자] A-01 문 열기 OTP ……
    code = otp.codes["s1"][0]
    print(otp.open_door("s1", "000000" if code != "000000" else "111111"))   # 틀림 (1/3)
    print(otp.open_door("s1", code))             # (True, A-01 문이 열렸습니다.)
    print(otp.open_door("s1", code))             # 같은 번호 다시 → 거절
    print(otp.door_state("s1"))                  # ('A-01', True)
    print(otp.close_door("s1"))                  # (True, A-01 문을 닫았습니다.)
