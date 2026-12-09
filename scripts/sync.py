#!/usr/bin/env python3
"""Copy the shared crew toolkit (skills/crew) and its tests from this hub repo
into the three platform repos, so every repo ships an identical engine.

    python3 scripts/sync.py          # copy
    python3 scripts/sync.py --check  # exit 1 if any repo has drifted

Expects the four repos to sit side by side in one folder.
"""
import filecmp
import os
import shutil
import sys

HUB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(HUB)
PLATFORMS = ["creator-crew-instagram", "creator-crew-linkedin", "creator-crew-youtube", "creator-crew-video"]
SHARED = [os.path.join("skills", "crew"), "tests", "LICENSE", os.path.join(".github", "workflows", "tests.yml")]
IGNORE = shutil.ignore_patterns("__pycache__", "*.pyc", ".DS_Store")


def differs(a, b):
    if os.path.isfile(a):
        return not (os.path.isfile(b) and filecmp.cmp(a, b, shallow=False))
    if not os.path.isdir(b):
        return True
    cmp = filecmp.dircmp(a, b, ignore=["__pycache__", ".DS_Store"])

    def walk(c):
        extra_ok = os.path.basename(a) == "tests"  # repos may add their own extra test files
        if c.left_only or (c.right_only and not extra_ok) or c.diff_files or c.funny_files:
            return True
        return any(walk(s) for s in c.subdirs.values())
    return walk(cmp)


def main():
    check = "--check" in sys.argv
    drift = False
    for repo in PLATFORMS:
        dest_repo = os.path.join(ROOT, repo)
        if not os.path.isdir(dest_repo):
            print(f"skip {repo}: not found next to the hub")
            continue
        for rel in SHARED:
            src, dst = os.path.join(HUB, rel), os.path.join(dest_repo, rel)
            if not differs(src, dst):
                continue
            drift = True
            if check:
                print(f"DRIFT  {repo}/{rel}")
                continue
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            if os.path.isdir(src) and rel == "tests":
                shutil.copytree(src, dst, ignore=IGNORE, dirs_exist_ok=True)
            elif os.path.isdir(src):
                shutil.rmtree(dst, ignore_errors=True)
                shutil.copytree(src, dst, ignore=IGNORE)
            else:
                shutil.copy2(src, dst)
            print(f"synced {repo}/{rel}")
    if check:
        print("all repos in sync" if not drift else "run scripts/sync.py to fix")
        return 1 if drift else 0
    print("done" if drift else "already in sync")
    return 0


if __name__ == "__main__":
    sys.exit(main())
