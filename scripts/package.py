#!/usr/bin/env python3
"""Build one zip per skill (for uploading in the Claude app under
Settings > Capabilities > Skills) for every Creator Crew repo.

    python3 scripts/package.py            # writes <repo>/dist/<skill>.zip

Upload crew.zip first: the other skills use its toolkit.
"""
import os
import zipfile

HUB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(HUB)
REPOS = ["creator-crew", "creator-crew-instagram", "creator-crew-linkedin", "creator-crew-youtube"]
SKIP = {"__pycache__", ".DS_Store"}


def zip_skill(skill_dir, dest):
    name = os.path.basename(skill_dir)
    with zipfile.ZipFile(dest, "w", zipfile.ZIP_DEFLATED) as zf:
        for d, dirs, files in os.walk(skill_dir):
            dirs[:] = [x for x in dirs if x not in SKIP]
            for f in files:
                if f in SKIP or f.endswith(".pyc"):
                    continue
                full = os.path.join(d, f)
                zf.write(full, os.path.join(name, os.path.relpath(full, skill_dir)))


def main():
    for repo in REPOS:
        skills = os.path.join(ROOT, repo, "skills")
        if not os.path.isdir(skills):
            continue
        dist = os.path.join(ROOT, repo, "dist")
        os.makedirs(dist, exist_ok=True)
        names = sorted(n for n in os.listdir(skills) if os.path.isfile(os.path.join(skills, n, "SKILL.md")))
        for n in names:
            zip_skill(os.path.join(skills, n), os.path.join(dist, f"{n}.zip"))
        print(f"{repo}: {len(names)} zips in dist/")


if __name__ == "__main__":
    main()
