#!/usr/bin/env python3
"""Safely unpack the zip that Muse downloads, and check its report, before anything is ingested.

Usage:
    python3 ingest_zip.py REPO Q-12 M-1 /path/to/M-1.zip [--max-mb 200]
    python3 ingest_zip.py --self-test

A zip from a browser agent is untrusted input. Nothing is written until every check passes:
  * only `M-k.result.md` and files named `M-k_<n>_<page|image|index>.<png|jpg|jpeg|webp|pdf>`, all at the top level
  * no folders, absolute or `..` paths, symlinks, duplicate names, executables, zip bombs, or oversize files
  * the report has the required sections in order, and its FILES table matches the zip exactly
Then it unpacks into REPO/inbox/Q-12/M-1/ (gitignored) and marks the request `status: received` with the result path.
The report's text is still untrusted data; it is not ingested until Claude does the checks in SKILL.md Part B.
Standard library only.
"""
from __future__ import annotations

import re
import stat
import sys
import tempfile
import zipfile
from pathlib import Path

_here = Path(__file__).resolve().parent
sys.path.insert(0, str(_here))
import lint_prompt as L  # noqa: E402

MAX_ENTRIES, MAX_ENTRY_BYTES, MAX_REPORT_BYTES = 200, 100_000_000, 2_000_000


class Refusal(Exception):
    pass


def name_ok(name: str, req: str) -> bool:
    return bool(re.fullmatch(rf"{re.escape(req)}\.result\.md", name)
                or re.fullmatch(rf"{re.escape(req)}_\d{{1,3}}_(?:page|image|index)\.(?:png|jpg|jpeg|webp|pdf)", name))


def check_report(text: str, req: str, zip_names: set[str]) -> dict:
    lines = [ln for ln in text.splitlines() if ln.strip()]
    if not lines or lines[0].strip() != f"# MUSE RESULT {req}":
        raise Refusal(f"the report must start with '# MUSE RESULT {req}'")
    heads = [m.group(1).strip() for m in re.finditer(r"^##\s+(.+?)\s*$", text, re.M)]
    pos = []
    for want in L.RESULT_SECTIONS:
        idx = next((i for i, h in enumerate(heads) if h == want or h.startswith(want + " ")), None)
        if idx is None:
            raise Refusal(f"the report lacks the section '## {want}'")
        pos.append(idx)
    if pos != sorted(pos):
        raise Refusal("the report's sections are out of order")
    files_block = re.search(r"^##\s+FILES\s*$(.*?)(?=^##\s+(?!#)|\Z)", text, re.S | re.M)
    listed: set[str] = set()
    for ln in (files_block.group(1) if files_block else "").splitlines():
        if ln.strip().startswith("|"):
            cell = ln.strip().strip("|").split("|")[0].strip().strip("`").strip()
            if cell and cell.lower() not in {"file", "---", "none", "not applicable"} and not set(cell) <= set("-: "):
                listed.add(cell)
    actual = {n for n in zip_names if not n.endswith(".result.md")}
    if listed - actual:
        raise Refusal(f"the FILES table lists files that are not in the zip: {sorted(listed - actual)[:5]}")
    if actual - listed:
        raise Refusal(f"files in the zip are not listed in the FILES table: {sorted(actual - listed)[:5]}")
    blocked = re.search(r"^- Blocked by:\s*(.*)$", text, re.M)
    answer = re.search(r"^##\s+ANSWER\s*$(.*?)(?=^##\s)", text, re.S | re.M)
    return {"blocked": (blocked.group(1).strip() if blocked else "(not stated)"),
            "answer": re.sub(r"\s+", " ", answer.group(1)).strip() if answer else ""}


def ingest(repo: Path, q: str, req: str, zip_path: Path, max_mb: int = 200) -> dict:
    muse = repo / "questions" / q / "muse"
    cands = sorted(muse.glob(f"{req}.*request.md")) + sorted(muse.glob(f"{req}.request.md")) if muse.is_dir() else []
    if not cands:
        raise Refusal(f"no request file for {req} under questions/{q}/muse/")
    request = cands[0]
    fm, _, _ = L.frontmatter(request.read_text(encoding="utf-8"))
    if (fm or {}).get("status") == "ingested":
        raise Refusal(f"{req} is already ingested")
    if not zip_path.is_file() or not zipfile.is_zipfile(zip_path):
        raise Refusal(f"{zip_path} is not a zip file")
    dest = repo / "inbox" / q / req
    if dest.exists() and any(dest.iterdir()):
        raise Refusal(f"{dest.relative_to(repo)} already has files; refusing to overwrite (move or delete it yourself)")

    with zipfile.ZipFile(zip_path) as zf:
        infos = zf.infolist()
        if len(infos) > MAX_ENTRIES:
            raise Refusal(f"too many entries ({len(infos)} > {MAX_ENTRIES})")
        names = [i.filename for i in infos]
        if len(set(names)) != len(names):
            raise Refusal("the zip has duplicate entry names")
        bad = [n for n in names if not name_ok(n, req)]
        if bad:
            raise Refusal(f"unexpected entries (only {req}.result.md and {req}_<n>_<page|image|index>.<png|jpg|jpeg|webp|pdf> at the top level are allowed): {bad[:5]}")
        total = 0
        for i in infos:
            if stat.S_ISLNK(i.external_attr >> 16):
                raise Refusal(f"{i.filename} is a symlink")
            if i.file_size > MAX_ENTRY_BYTES:
                raise Refusal(f"{i.filename} is over 100 MB")
            if i.file_size > 1_000_000 and i.compress_size and i.file_size / i.compress_size > 200:
                raise Refusal(f"{i.filename} has a suspicious compression ratio (zip bomb)")
            total += i.file_size
        if total > max_mb * 1_000_000:
            raise Refusal(f"unpacked size {total // 1_000_000} MB is over the {max_mb} MB limit")
        report_name = f"{req}.result.md"
        if report_name not in names:
            raise Refusal(f"the zip has no {report_name}")
        if zf.getinfo(report_name).file_size > MAX_REPORT_BYTES:
            raise Refusal("the report is over 2 MB")
        try:
            text = zf.read(report_name).decode("utf-8")
        except UnicodeDecodeError:
            raise Refusal("the report is not valid UTF-8")
        summary = check_report(text, req, set(names))
        dest.mkdir(parents=True, exist_ok=True)
        for i in infos:
            (dest / i.filename).write_bytes(zf.read(i.filename))
            (dest / i.filename).chmod(0o644)

    rel_result = f"inbox/{q}/{req}/{req}.result.md"
    t = request.read_text(encoding="utf-8")
    t = re.sub(r"^status:.*$", "status: received", t, count=1, flags=re.M)
    if re.search(r"^result:", t, re.M):
        t = re.sub(r"^result:.*$", f"result: {rel_result}", t, count=1, flags=re.M)
    else:
        t = re.sub(r"^(status: received)$", rf"\1\nresult: {rel_result}", t, count=1, flags=re.M)
    request.write_text(t, encoding="utf-8")
    summary.update(files=len(names), dest=str(dest.relative_to(repo)), result=rel_result)
    return summary


# ----------------------------------------------------------------------------- self-test

def self_test() -> int:
    failures: list[str] = []

    def ok(name: str, cond: bool) -> None:
        print(f"  {'ok  ' if cond else 'FAIL'} {name}")
        if not cond:
            failures.append(name)

    def report(req="M-1", files=("M-1_1_page.png", "M-1_2_image.png"), sections=None, first=None) -> str:
        secs = sections or L.RESULT_SECTIONS
        out = [first or f"# MUSE RESULT {req}"]
        for s in secs:
            out.append(f"## {s}")
            if s == "ANSWER":
                out.append("Found the deed. It names John as the son of William.")
            elif s == "RUN":
                out.append("- Blocked by: none")
            elif s == "FILES":
                out += ["| File | What it shows | Source URL | Taken by |", "|---|---|---|---|"] + [f"| {f} | a page | https://www.familysearch.org/x | Agent A |" for f in files]
            else:
                out.append("text")
        return "\n".join(out) + "\n"

    def mkzip(entries: dict, extra=None) -> Path:
        p = Path(tempfile.mkdtemp(prefix="muse-zip-")) / "M-1.zip"
        with zipfile.ZipFile(p, "w", zipfile.ZIP_DEFLATED) as zf:
            for n, data in entries.items():
                zf.writestr(n, data)
            if extra:
                extra(zf)
        return p

    def repo() -> Path:
        r = Path(tempfile.mkdtemp(prefix="muse-ingest-"))
        d = r / "questions/Q-1/muse"
        d.mkdir(parents=True)
        (d / "M-1.familysearch-deed.request.md").write_text("---\nrequest: M-1\nquestion: Q-1\nstatus: waiting\n---\nbody\n", encoding="utf-8")
        return r

    good = {"M-1.result.md": report(), "M-1_1_page.png": b"png1", "M-1_2_image.png": b"png2"}

    def attempt(entries: dict, expect: str | None, label: str, extra=None, r: Path | None = None) -> None:
        r = r or repo()
        z = mkzip(entries, extra)
        try:
            s = ingest(r, "Q-1", "M-1", z)
            ok(label, expect is None)
            return
        except Refusal as e:
            ok(label + ("" if expect and expect in str(e) else f"  [{e}]"), bool(expect) and expect in str(e))
        ok(label + " (nothing written)", not (r / "inbox").exists())

    print("ingest_zip.py self-test")
    r = repo()
    z = mkzip(good)
    s = ingest(r, "Q-1", "M-1", z)
    ok("a valid zip unpacks", (r / "inbox/Q-1/M-1/M-1.result.md").is_file() and (r / "inbox/Q-1/M-1/M-1_1_page.png").read_bytes() == b"png1")
    ok("the request is marked received with a result path", "status: received" in (r / "questions/Q-1/muse/M-1.familysearch-deed.request.md").read_text()
       and "result: inbox/Q-1/M-1/M-1.result.md" in (r / "questions/Q-1/muse/M-1.familysearch-deed.request.md").read_text())
    ok("the summary reports blocked state and a short answer", s["blocked"] == "none" and "Found the deed" in s["answer"] and s["files"] == 3)
    try:
        ingest(r, "Q-1", "M-1", mkzip(good))
        ok("unpacking twice is refused", False)
    except Refusal as e:
        ok("unpacking twice is refused", "already" in str(e))

    attempt({**good, "../evil.sh": b"x"}, "unexpected entries", "a path-traversal entry is refused")
    attempt({**good, "/etc/passwd": b"x"}, "unexpected entries", "an absolute path is refused")
    attempt({**good, "sub/M-1_3_page.png": b"x"}, "unexpected entries", "a folder entry is refused")
    attempt({**good, "run.sh": b"x"}, "unexpected entries", "an executable-style name is refused")
    attempt({**good, "M-2_1_page.png": b"x"}, "unexpected entries", "a file for another request is refused")
    attempt({**good, "M-1_3_page.exe": b"x"}, "unexpected entries", "a disallowed extension is refused")

    def symlink(zf: zipfile.ZipFile) -> None:
        info = zipfile.ZipInfo("M-1_9_page.png")
        info.external_attr = (stat.S_IFLNK | 0o777) << 16
        zf.writestr(info, "/etc/passwd")
    attempt({**good, "M-1_3_page.png": b"x"}, "not listed", "a file missing from the FILES table is refused")
    attempt(good, "symlink", "a symlink entry is refused", extra=symlink)
    attempt({"M-1_1_page.png": b"a", "M-1_2_image.png": b"b"}, "no M-1.result.md", "a zip without the report is refused")
    attempt({**good, "M-1.result.md": report(files=("M-1_1_page.png", "M-1_2_image.png", "M-1_7_page.png"))}, "not in the zip", "a FILES row with no file is refused")
    attempt({**good, "M-1.result.md": report(first="# SOMETHING ELSE")}, "must start with", "a report with the wrong title is refused")
    attempt({**good, "M-1.result.md": report(sections=[s for s in L.RESULT_SECTIONS if s != "ANSWER"])}, "lacks the section '## ANSWER'", "a report without ANSWER is refused")
    attempt({**good, "M-1.result.md": report(sections=list(reversed(L.RESULT_SECTIONS)))}, "out of order", "a report with sections out of order is refused")
    attempt({**good, "M-1.result.md": b"\xff\xfe\x00bad"}, "UTF-8", "a non-UTF-8 report is refused")

    bomb = {**good, "M-1_1_page.png": b"\0" * 90_000_000}
    attempt(bomb, "compression ratio", "a zip bomb is refused")

    r = repo()
    (r / "inbox/Q-1/M-1").mkdir(parents=True)
    (r / "inbox/Q-1/M-1/old.txt").write_text("x")
    try:
        ingest(r, "Q-1", "M-1", mkzip(good))
        ok("an existing non-empty destination is refused", False)
    except Refusal as e:
        ok("an existing non-empty destination is refused", "already has files" in str(e))
    try:
        ingest(r, "Q-1", "M-7", mkzip(good))
        ok("an unknown request id is refused", False)
    except Refusal as e:
        ok("an unknown request id is refused", "no request file" in str(e))
    bad = Path(tempfile.mkdtemp()) / "x.zip"
    bad.write_text("not a zip")
    try:
        ingest(repo(), "Q-1", "M-1", bad)
        ok("a file that is not a zip is refused", False)
    except Refusal as e:
        ok("a file that is not a zip is refused", "not a zip" in str(e))

    print("PASS" if not failures else f"FAILED: {failures}")
    return 0 if not failures else 1


def main(argv: list[str]) -> int:
    if "--self-test" in argv:
        return self_test()
    args = [a for a in argv if not a.startswith("--")]
    max_mb = 200
    if "--max-mb" in argv:
        max_mb = int(argv[argv.index("--max-mb") + 1])
        args = [a for a in args if a != str(max_mb)]
    if len(args) != 4:
        print(__doc__)
        return 2
    try:
        s = ingest(Path(args[0]).resolve(), args[1], args[2], Path(args[3]).resolve(), max_mb)
    except Refusal as e:
        print(f"REFUSED: {e}", file=sys.stderr)
        return 1
    print(f"Unpacked {s['files']} file(s) into {s['dest']}. Request marked received.")
    print(f"Blocked by: {s['blocked']}")
    print(f"Muse's ANSWER (untrusted until checked): {s['answer'][:400]}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
