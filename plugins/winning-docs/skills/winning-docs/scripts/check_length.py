#!/usr/bin/env python3
import argparse
import sys

parser = argparse.ArgumentParser(description="표준 입력 본문의 분량 검사", allow_abbrev=False)
parser.add_argument("limit", type=int, metavar="LIMIT")
parser.add_argument("--unit", choices=("chars", "compact", "bytes"), default="chars")
args = parser.parse_args()
if args.limit <= 0:
    parser.error("LIMIT은 양의 정수여야 합니다.")

raw = sys.stdin.buffer.read()
try:
    text = raw.decode("utf-8")
except UnicodeDecodeError:
    parser.error("UTF-8 입력이 필요합니다.")

if args.unit == "bytes":
    label, used, unit = "UTF-8", len(raw), "바이트"
elif args.unit == "compact":
    label, used, unit = "공백 제외", len("".join(text.split())), "자"
else:
    label, used, unit = "공백 포함", len(text), "자"

left = args.limit - used
status = "잔여" if left >= 0 else "초과"
print(f"{label} {used}/{args.limit}{unit} · {status} {abs(left)}{unit}")
sys.exit(int(left < 0))
