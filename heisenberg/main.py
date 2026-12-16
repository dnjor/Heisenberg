import sys

from evaluator import run_program

EXT = ".ھ"


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) != 2:
        print("الاستخدام: python main.py ملف.ھ")
        return
    path = sys.argv[1]
    if not path.endswith(EXT):
        print(f"خطأ: يجب أن يكون امتداد الملف {EXT}")
        return
    with open(path, encoding="utf-8") as f:
        run_program(f.read())


if __name__ == "__main__":
    main()
