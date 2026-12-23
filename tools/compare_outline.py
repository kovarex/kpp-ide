"""Compares kpp-ide's outline of a project's files with the compiler's (`kpp query outline`).

python tools/compare_outline.py KPP_IDE PROJECT [FOLDER...]: every .kpp file below the folders (src when none is given).
Prints each declaration only one of them has, and ends with the counts; the exit code is 1 when they differ.
"""
import json
import os
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor


def run(command, project):
    return subprocess.run(command, cwd=project, capture_output=True, text=True, encoding="utf-8").stdout.split("\n")


def ours(program, project, files):
    result, current = {}, None
    for line in run([program, "--outline", *files], project):
        if line.startswith("== "):
            current = result.setdefault(line[3:], {})
        elif line:
            words = line.split()
            if words[0] == "Enumerator":  # (the compiler leaves out flags' and typed unions')
                current[int(words[1])] = False
            elif words[0] != "Namespace":
                current[int(words[1])] = True
    return result


def compilers(project, files):
    result, current = {}, None
    for line in run(["kpp", "query", "outline", *files], project):
        head = re.match(r"(\S+\.kpp): ", line)
        entry = re.match(r" *(\d+) (.*)", line)
        if head:
            current = result.setdefault(head[1], {})
        elif entry and current is not None and not entry[2].startswith("namespace "):
            current[int(entry[1])] = entry[2]
    return result


def shown(text, source):
    """Not a declaration with no body (`struct Tag;`) or an unnamed union, whose members are the class's around it."""
    return not re.match(r"(union union|struct struct|enum enum|class class)\b", text) and not re.match(
        r"\s*(extern \"C\" )?(template\s*<.*> *)?(typedef )?(class|struct|union|enum|enum class)\s+[\w:<>*, ]+;", source)


def main():
    program, project = os.path.abspath(sys.argv[1]), sys.argv[2]
    files = []
    for folder in sys.argv[3:] or ["src"]:
        for at, _, names in os.walk(os.path.join(project, folder)):
            files += [os.path.relpath(os.path.join(at, n), project).replace("\\", "/") for n in names if n.endswith(".kpp")]
    files.sort()
    batches = [files[i:i + 150] for i in range(0, len(files), 150)]
    with ThreadPoolExecutor(4) as pool:
        mine = list(pool.map(lambda b: ours(program, project, b), batches))
        saved = os.environ.get("KPP_IDE_SAVED_OUTLINE", "")  # the compiler's answer of a run before, when only our side changed
        if saved and os.path.exists(saved):
            with open(saved, encoding="utf-8") as text:
                theirs = [{f: {int(k): v for k, v in d.items()} for f, d in b.items()} for b in json.load(text)]
        else:
            theirs = list(pool.map(lambda b: compilers(project, b), batches))
            if saved:
                with open(saved, "w", encoding="utf-8") as text:
                    json.dump(theirs, text)
    total = extra = missing = 0
    for a, b in zip(mine, theirs):
        for file, declarations in b.items():
            total += len(declarations)
            lines = a.get(file, {})
            with open(os.path.join(project, file), encoding="utf-8", errors="replace") as text:
                source = text.read().split("\n")
            for line in sorted(set(declarations) - set(lines)):
                if not shown(declarations[line], source[line - 1]):
                    continue
                missing += 1
                print(f"{file}:{line}: missing: {declarations[line][:110]}")
            for line in sorted(k for k in set(lines) - set(declarations) if lines[k]):
                extra += 1
                print(f"{file}:{line}: extra: {source[line - 1].strip()[:110]}")
    print(f"{len(files)} files, {total} lines with a declaration, {missing} missing, {extra} extra")
    return 1 if missing or extra else 0


sys.exit(main())
