"""저장소 안의 상대 링크와 제목 앵커가 실제로 있는지 검사한다.

파일이나 디렉토리 이름, 제목을 바꾼 뒤 깨진 링크가 남았는지 확인하는 용도다.

- 검사 대상: 모든 .md 파일, 그리고 .ipynb의 markdown 셀
- 검사하는 링크: [텍스트](경로), ![대체 텍스트](경로), HTML의 src="..."와 href="..."
- 외부 링크(http, https, mailto)는 검사하지 않는다.
- 코드 블록과 인라인 코드 안의 내용은 링크로 보지 않는다.
- 앵커(#...)는 GitHub과 비슷한 방식으로 제목에서 만들어 비교한다. GitHub과 완전히 같지는 않으니,
  여기서 깨졌다고 나오는데 GitHub에서는 잘 된다면 이 스크립트를 고친다.

사용법:
    uv run python tests/check_links.py
깨진 링크가 하나라도 있으면 종료 코드 1로 끝난다. 표준 라이브러리만 쓴다.
"""

import json
import re
import sys
from collections import Counter
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent
SKIP_DIRS = {".git", ".venv", "node_modules", ".ipynb_checkpoints"}
EXTERNAL = ("http://", "https://", "mailto:", "tel:", "data:")

MD_LINK = re.compile(r"!?\[[^\]]*\]\(\s*<?([^)\s>]+)>?(?:\s+\"[^\"]*\")?\s*\)")
HTML_LINK = re.compile(r"""(?:src|href)\s*=\s*["']([^"']+)["']""")
CODE_SPAN = re.compile(r"(`+)(.+?)\1")
FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")
HEADING = re.compile(r"^ {0,3}(#{1,6})\s+(.*?)\s*#*\s*$")


def iter_prose_lines(text: str):
    """코드 블록 밖의 줄만 (줄 번호, 내용)으로 돌려준다. 인라인 코드는 지운다."""
    fence = None  # 열린 코드 블록의 (문자, 길이)
    for lineno, line in enumerate(text.splitlines(), start=1):
        m = FENCE.match(line)
        if fence is None:
            if m:
                fence = (m.group(1)[0], len(m.group(1)))
                continue
            yield lineno, CODE_SPAN.sub("", line)
        elif m and m.group(1)[0] == fence[0] and len(m.group(1)) >= fence[1] and not m.group(2).strip():
            fence = None


def slugify(heading: str) -> str:
    """GitHub의 제목 앵커 규칙을 흉내 낸다: 소문자로 바꾸고, 글자·숫자·공백·-·_ 외에는 지우고, 공백을 -로 바꾼다."""
    text = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", heading)  # 링크는 텍스트만 남긴다
    text = text.replace("`", "").lower()
    text = "".join(ch for ch in text if ch.isalnum() or ch in " -_")
    return text.replace(" ", "-")


def anchors_of(md_file: Path) -> set[str]:
    seen: Counter[str] = Counter()
    result = set()
    for _, line in iter_prose_lines(md_file.read_text(encoding="utf-8")):
        m = HEADING.match(line)
        if not m:
            continue
        slug = slugify(m.group(2))
        result.add(slug if seen[slug] == 0 else f"{slug}-{seen[slug]}")
        seen[slug] += 1
    return result


def links_in(text: str):
    for lineno, line in iter_prose_lines(text):
        for pattern in (MD_LINK, HTML_LINK):
            for m in pattern.finditer(line):
                yield lineno, m.group(1)


def check(source: Path, target: str, anchor_cache: dict) -> str | None:
    """문제가 있으면 이유를 돌려주고, 없으면 None."""
    if target.startswith(EXTERNAL):
        return None
    path_part, _, anchor = target.partition("#")
    path_part = unquote(path_part.split("?")[0])

    if not path_part:
        dest = source  # 같은 문서 안의 앵커
    elif path_part.startswith("/"):
        dest = ROOT / path_part.lstrip("/")  # GitHub에서 /는 저장소 루트
    else:
        dest = source.parent / path_part

    dest = dest.resolve()
    if not dest.exists():
        return "파일이나 디렉토리가 없음"
    if anchor and dest.is_file() and dest.suffix == ".md":
        if dest not in anchor_cache:
            anchor_cache[dest] = anchors_of(dest)
        if unquote(anchor).lower() not in anchor_cache[dest]:
            return f"'{dest.relative_to(ROOT)}'에 #{unquote(anchor)} 제목이 없음"
    return None


def documents():
    for path in sorted(ROOT.rglob("*")):
        if any(part in SKIP_DIRS for part in path.relative_to(ROOT).parts):
            continue
        if path.suffix == ".md" and path.is_file():
            yield path, [(None, path.read_text(encoding="utf-8"))]
        elif path.suffix == ".ipynb" and path.is_file():
            cells = json.loads(path.read_text(encoding="utf-8")).get("cells", [])
            yield path, [
                (i, "".join(c.get("source", [])))
                for i, c in enumerate(cells, start=1)
                if c.get("cell_type") == "markdown"
            ]


def main() -> int:
    anchor_cache: dict = {}
    problems = []
    checked = 0
    for path, chunks in documents():
        rel = path.relative_to(ROOT)
        for cell, text in chunks:
            for lineno, target in links_in(text):
                checked += 1
                where = f"{rel}:{lineno}" if cell is None else f"{rel} (셀 {cell}, {lineno}줄)"
                reason = check(path, target, anchor_cache)
                if reason:
                    problems.append(f"{where}: {target} → {reason}")

    for p in problems:
        print(p)
    print(f"링크 {checked}개 검사, 깨진 링크 {len(problems)}개")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
