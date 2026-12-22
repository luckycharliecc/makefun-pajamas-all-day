"""Funniest excuse for wearing pajamas all day — make.fun entry.

Excuse template: pajamas and the first time open the line, so the
brief subject is in clause one. Lailaizi, the 1.75 kg Maltese, is
the one legible memory detail, rotated in after Mili and Qiuqiu.
She takes the trousers at 7:05; the second time, 9 a.m., flips who
is dressed for the meeting. No justification clause explains it.
"""
import os


def get_line():
    opening = "Pajamas since 7 a.m. because Lailaizi, 1.75 kg Maltese, nested in my trousers at 7:05"
    # Cut check: dropping "only one of us" loses the flip's sting.
    flip = "by 9 she was the only one of us dressed for the meeting"
    return f"{opening}; {flip}."


def main():
    line = get_line()
    assert 1 <= len(line) <= 200, len(line)
    assert "\n" not in line
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
