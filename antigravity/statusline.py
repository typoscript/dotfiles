#!/usr/bin/env python3
"""
Antigravity CLI (agy) Custom Statusline Script
---------------------------------------------
첫째 줄: 컨텍스트 사용량 게이지/비율/토큰 및 현재 모델 (model)
둘째 줄: 제미나이 (gemini) 5hr, weekly 사용량 게이지 및 초기화 잔여 시간
셋째 줄: 서드파티 (3p) 5hr, weekly 사용량 게이지 및 초기화 잔여 시간

agy가 stdin으로 넘기는 JSON의 quota는 키가 "3p-5h", "gemini-weekly" 같은 형태이고
값은 remaining_fraction(남은 비율, 0~1)이라서 사용량은 (1 - remaining) * 100 으로 계산한다.
"""

import json
import re
import sys
from datetime import datetime, timezone

RESET = "\033[0m"
BOLD = "\033[1m"
DIM = "\033[2m"
CYAN = "\033[36m"
GREEN = "\033[32m"
YELLOW = "\033[33m"
MAGENTA = "\033[35m"
BLUE = "\033[34m"
RED = "\033[31m"

ANSI_RE = re.compile(r"\033\[[0-9;]*m")
TAG_WIDTH = 11  # len("[3rd-Party]")
SLOT_LABEL_WIDTH = 2  # len("5h"), len("Wk")
BAR_WIDTH = 6


def visible_len(text):
    """ANSI 이스케이프 시퀀스를 제외한 실제 출력 폭 계산"""
    return len(ANSI_RE.sub("", text))


def to_float(value, default=0.0):
    """숫자로 바꿀 수 없는 값(None, bool, "abc" 등)은 default 로 대체"""
    if isinstance(value, bool):
        return default
    try:
        return float(value)
    except (TypeError, ValueError):
        return default


def as_dict(value):
    return value if isinstance(value, dict) else {}


def format_tokens(num):
    n = int(to_float(num))
    if n >= 1_000_000:
        return f"{n / 1_000_000:.1f}M"
    if n >= 1_000:
        return f"{n / 1_000:.1f}k"
    return f"{n:,}"


def color_for(pct):
    return GREEN if pct < 50 else (YELLOW if pct < 80 else RED)


def format_tag(label, color):
    """태그를 고정 폭(TAG_WIDTH)으로 좌측 정렬해 색상과 함께 반환"""
    pad = " " * max(0, TAG_WIDTH - len(label))
    return f"{color}{BOLD}{label}{RESET}{pad}"


def format_bar(pct, width=BAR_WIDTH):
    """사용률(0~100)에 대한 미니 게이지 바 반환 (None이면 빈 바)"""
    if pct is None:
        return f"{DIM}{'░' * width}{RESET}"
    clamped = max(0.0, min(100.0, pct))
    filled = int(round(clamped / 100.0 * width))
    empty = width - filled
    bar = ""
    if filled > 0:
        bar += f"{color_for(clamped)}{'█' * filled}{RESET}"
    if empty > 0:
        bar += f"{DIM}{'░' * empty}{RESET}"
    return bar


def format_pct(pct):
    """사용률을 6자 우측 정렬(예: '  7.8%', '100.0%', '   N/A')로 반환"""
    if pct is None:
        return f"{DIM}{'N/A':>6}{RESET}"
    text = f"{pct:.1f}%".rjust(6)
    return f"{color_for(pct)}{text}{RESET}"


def format_time_left(seconds):
    """남은 초(seconds)를 인간이 읽기 편한 형식으로 변환 (예: 3h 20m, 4d 18h, 45m)"""
    if seconds is None or isinstance(seconds, bool):
        return ""
    try:
        sec = int(seconds)
    except (ValueError, TypeError):
        return ""
    if sec <= 0:
        return ""

    days = sec // 86400
    hours = (sec % 86400) // 3600
    minutes = (sec % 3600) // 60

    if days > 0:
        return f"{days}d {hours}h"
    if hours > 0:
        return f"{hours}h {minutes}m"
    if minutes > 0:
        return f"{minutes}m"
    return "<1m"


def get_time_left(quota_entry):
    """quota 항목에서 초기화 잔여 시간 문자열 추출"""
    if not isinstance(quota_entry, dict):
        return ""

    sec = quota_entry.get("reset_in_seconds")
    if sec is None and quota_entry.get("reset_time"):
        try:
            rt = quota_entry.get("reset_time")
            dt = datetime.fromisoformat(rt.replace("Z", "+00:00"))
            sec = int((dt - datetime.now(timezone.utc)).total_seconds())
        except Exception:
            sec = None

    return format_time_left(sec)


def get_used_pct(quota_entry):
    """quota 항목에서 사용률(%) 추출 (없으면 None)"""
    if not isinstance(quota_entry, dict):
        return None
    remaining = to_float(quota_entry.get("remaining_fraction"), None)
    if remaining is None:
        return None
    return (1.0 - remaining) * 100.0


def format_quota_slot(short_label, quota_entry):
    """단일 쿼터 슬롯 포맷 (예: '5h ░░░░░░   2.3% (4h 52m)')"""
    pct = get_used_pct(quota_entry)
    time_str = get_time_left(quota_entry)
    label = short_label.ljust(SLOT_LABEL_WIDTH)
    slot = f"{label} {format_bar(pct)} {format_pct(pct)}"
    if time_str:
        slot += f" {DIM}({time_str}){RESET}"
    return slot


def render():
    try:
        if hasattr(sys.stdout, "reconfigure"):
            sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

    raw = ""
    try:
        if not sys.stdin.isatty():
            raw = sys.stdin.buffer.read().decode("utf-8-sig", errors="replace").strip()
    except Exception:
        raw = ""

    try:
        payload = as_dict(json.loads(raw)) if raw else {}
    except json.JSONDecodeError:
        payload = {}

    # 1행: 컨텍스트 및 현재 모델 (5h 라벨 폭만큼 비워 게이지 바 위치 통일)
    ctx = as_dict(payload.get("context_window"))
    used_pct = to_float(ctx.get("used_percentage"))
    size = ctx.get("context_window_size")
    used_tokens = ctx.get("total_input_tokens")
    ctx_pad = " " * SLOT_LABEL_WIDTH
    left1 = (
        f"{format_tag('[Context]', CYAN)} "
        f"{ctx_pad} {format_bar(used_pct)} {format_pct(used_pct)} "
        f"({format_tokens(used_tokens)}/{format_tokens(size)})"
    )

    model_obj = payload.get("model") or {}
    if isinstance(model_obj, dict):
        model_name = model_obj.get("display_name") or model_obj.get("id") or ""
    elif isinstance(model_obj, str):
        model_name = model_obj
    else:
        model_name = ""
    right1 = model_name

    quota = as_dict(payload.get("quota"))

    # 2행: 제미나이
    left2 = f"{format_tag('[Gemini]', BLUE)} {format_quota_slot('5h', quota.get('gemini-5h'))}"
    right2 = format_quota_slot("Wk", quota.get("gemini-weekly"))

    # 3행: 서드파티
    left3 = f"{format_tag('[3rd-Party]', MAGENTA)} {format_quota_slot('5h', quota.get('3p-5h'))}"
    right3 = format_quota_slot("Wk", quota.get("3p-weekly"))

    rows = [(left1, right1), (left2, right2), (left3, right3)]
    col_width = max(visible_len(left) for left, _ in rows)
    sep = f"  {DIM}│{RESET}  "

    lines = []
    for left, right in rows:
        if right:
            pad = " " * (col_width - visible_len(left))
            lines.append(f"{left}{pad}{sep}{right}")
        else:
            lines.append(left)

    sys.stdout.write("\n".join(lines) + "\n")


def main():
    # 상태바 스크립트가 예외로 죽으면 상태바 전체가 사라지므로 최소 출력은 보장
    try:
        render()
    except Exception as e:
        sys.stdout.write(f"{DIM}[statusline error: {type(e).__name__}]{RESET}\n")


if __name__ == "__main__":
    main()
