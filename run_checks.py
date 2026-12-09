import py_compile
import subprocess
import sys

FILES = ["db.py", "app.py", "seed.py", "cli.py", "middleware.py", "export_md.py", "test_api.py"]


def main():
    for path in FILES:
        py_compile.compile(path, doraise=True)
    res = subprocess.run([sys.executable, "-m", "unittest", "test_api.py"])
    raise SystemExit(res.returncode)


if __name__ == "__main__":
    main()
