#!/usr/bin/env python3
"""
Split an Android-x86 .iso / .img or v86 snapshot (.bin / .zst) into <45MB chunks
inside ./chunks/ with chunks/manifest.json for pure GitHub Pages hosting.
Usage:
  python split_for_gh_pages.py android-x86-4.4-r2.iso
"""
import hashlib
import json
import os
import sys

CHUNK_SIZE = 45 * 1024 * 1024  # 45 MB (safe under GitHub's 100MB hard limit & 50MB warning)

def main():
    if len(sys.argv) < 2:
        print("사용법: python split_for_gh_pages.py <파일경로(.iso/.img/.bin/.zst)>")
        sys.exit(1)

    src = sys.argv[1]
    if not os.path.isfile(src):
        print(f"파일을 찾을 수 없습니다: {src}")
        sys.exit(1)

    out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "chunks")
    os.makedirs(out_dir, exist_ok=True)

    # Clean previous part files
    for f in os.listdir(out_dir):
        if f.startswith("part_") or f == "manifest.json":
            os.remove(os.path.join(out_dir, f))

    file_name = os.path.basename(src)
    ext = os.path.splitext(file_name)[1].lower()
    kind = "state" if ext in (".bin", ".zst") else ("hda" if ext == ".img" else "cdrom")

    parts = []
    total_bytes = 0
    sha = hashlib.sha256()

    with open(src, "rb") as fin:
        idx = 0
        while True:
            buf = fin.read(CHUNK_SIZE)
            if not buf:
                break
            part_name = f"part_{idx:03d}"
            with open(os.path.join(out_dir, part_name), "wb") as fout:
                fout.write(buf)
            parts.append(part_name)
            total_bytes += len(buf)
            sha.update(buf)
            idx += 1

    manifest = {
        "id": sha.hexdigest()[:16],
        "fileName": file_name,
        "kind": kind,
        "totalBytes": total_bytes,
        "chunkSize": CHUNK_SIZE,
        "parts": parts,
    }
    with open(os.path.join(out_dir, "manifest.json"), "w", encoding="utf-8") as mf:
        json.dump(manifest, mf, indent=2, ensure_ascii=False)

    print(f"완료: {file_name} -> {len(parts)}개 조각 ({total_bytes / (1024*1024):.1f} MB)")
    print("이제 git add -A && git commit -m \"Add image chunks\" && git push 를 실행하세요.")

if __name__ == "__main__":
    main()
