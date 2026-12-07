#!/usr/bin/env python3
"""体检：把写在文档里的几条规矩交给机器查，只读不改。

查这几样，有一条不对就列出来、退出码 1：
  1. 入口文件、知识树、记忆索引里写到的路径，都真的存在
  2. 根目录的文档和 01～08 各目录里的文件，都挂在知识树上（记忆卡挂在 MEMORY.md 上）
  3. 规矩台账里每条“生效”的规矩：落点文件还在、关键词还在
  4. 口令协议里的口令没重名（如存在速查表，顺带核对一一对应）
  5. 任务总账没超过一页
  6. 用 git 的项目：.env 没进仓库，.env.example 没被忽略清单挡掉
  7. 配了 Claude 记忆目录的项目：它指的还是本项目的 08-记忆/
另外数一数还剩多少处没填的占位（只提示，不算错）。

用法：
    python3 07-技术沉淀/脚本/体检.py            查本脚本所在的项目
    python3 07-技术沉淀/脚本/体检.py <项目根>    查别的项目
"""
import json
import re
import subprocess
import sys
import unicodedata
from pathlib import Path

ROOT = (Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[2]).resolve()
ENTRIES = ('CLAUDE.md', 'AGENTS.md', 'GEMINI.md')
TREE = '知识树.md'
MEMORY_DIR = '08-记忆'
LEDGER = '规矩台账.md'
STATUS = '任务总账.md'
STATUS_MAX_LINES = 100
PATH_ENDINGS = ('/', '.md', '.py', '.sh', '.json', '.txt', '.example', '.command')
SKIP_NAMES = {'.gitkeep', '.DS_Store'}
# 这几份是模板带来的通用文件，里面的尖括号是给写单的人看的样例，不算没填的占位
GENERIC = {'口令协议.md', '大脑须知.md', '执行规矩.md', '任务单模板.md'}
PLACEHOLDER = re.compile(r'<待补|<项目名称>|<例：')

errors, notes = [], []


def nfc(text):
    return unicodedata.normalize('NFC', text)


def read(rel):
    path = ROOT / rel
    return nfc(path.read_text(encoding='utf-8')) if path.is_file() else None


def inside_project(item):
    return not re.search(r'[<>*\s]', item) and not item.startswith(('~', '/', 'http', '#', 'file:'))


def backtick_paths(text):
    """反引号里写的项目内路径（从项目根起）。带占位、带空格、指向项目外的不算。"""
    items = (raw.strip() for raw in re.findall(r'`([^`\n]+)`', text))
    return {item for item in items if inside_project(item) and item.endswith(PATH_ENDINGS)}


def link_targets(text):
    """Markdown 链接括号里的项目内路径（相对所在文件）。"""
    items = (raw.split('#')[0] for raw in re.findall(r'\]\(([^)\s]+)\)', text))
    return {item for item in items if item and inside_project(item)}


def check_paths():
    present = [name for name in ENTRIES if (ROOT / name).is_file()]
    if not present:
        errors.append('入口文件 CLAUDE.md、AGENTS.md、GEMINI.md 一个都没有')
    if not (ROOT / TREE).is_file():
        errors.append(f'`{TREE}` 不存在')
        return
    for name in present + [TREE]:
        text = read(name)
        for item in sorted(backtick_paths(text) | link_targets(text)):
            if not (ROOT / item).exists():
                errors.append(f'`{name}` 里写的 `{item}` 不存在')
    memory = read(f'{MEMORY_DIR}/MEMORY.md')
    if memory is not None:
        for item in sorted(link_targets(memory)):
            if not (ROOT / MEMORY_DIR / item).exists():
                errors.append(f'`{MEMORY_DIR}/MEMORY.md` 里链接的 `{item}` 不存在')


def check_tree():
    tree = read(TREE)
    if tree is None:
        return
    listed = backtick_paths(tree)
    listed_dirs = tuple(item for item in listed if item.endswith('/'))
    for path in sorted(ROOT.glob('*.md')):
        name = nfc(path.name)
        if name != TREE and name not in listed:
            errors.append(f'根目录的 `{name}` 没挂进知识树')
    for top in sorted(ROOT.iterdir()):
        if not (top.is_dir() and re.match(r'0[1-8]-', top.name)):
            continue
        for path in sorted(top.rglob('*')):
            rel = nfc(path.relative_to(ROOT).as_posix())
            if not path.is_file() or path.name in SKIP_NAMES or '/.' in rel:
                continue
            if rel not in listed and not rel.startswith(listed_dirs):
                errors.append(f'`{rel}` 没挂进知识树')
    memory = read(f'{MEMORY_DIR}/MEMORY.md')
    if memory is not None:
        linked = link_targets(memory)
        for path in sorted((ROOT / MEMORY_DIR).glob('*.md')):
            name = nfc(path.name)
            if name != 'MEMORY.md' and name not in linked:
                errors.append(f'记忆卡 `{MEMORY_DIR}/{name}` 没挂进 MEMORY.md')


def check_ledger():
    text = read(LEDGER)
    if text is None:
        return
    checked = unfilled = 0
    for number, line in enumerate(text.splitlines(), 1):
        cells = [cell.strip() for cell in line.strip().strip('|').split('|')]
        if not line.startswith('|') or len(cells) < 5 or cells[0] == '编号' or not cells[0].strip('-: '):
            continue
        rule_id, _, where, keys, state = cells[:5]
        if '<' in where or '<' in keys:
            unfilled += 1
            continue
        if '停用' in state:
            continue
        paths, keywords = re.findall(r'`([^`]+)`', where), re.findall(r'`([^`]+)`', keys)
        if len(paths) != 1 or not keywords:
            errors.append(f'规矩台账第 {number} 行 {rule_id}：落点文件要正好一个反引号路径，关键词至少一个反引号片段')
            continue
        target = ROOT / paths[0]
        if not target.is_file():
            errors.append(f'规矩台账 {rule_id}：落点文件 `{paths[0]}` 不在了')
            continue
        checked += 1
        body = nfc(target.read_text(encoding='utf-8', errors='replace'))
        for keyword in keywords:
            if keyword not in body:
                errors.append(f'规矩台账 {rule_id}：`{paths[0]}` 里找不到「{keyword}」，规矩丢了')
    notes.append(f'规矩台账：核了 {checked} 条，还有 {unfilled} 行是没填的示例')


def check_commands():
    protocol = read('口令协议.md')
    if protocol is None:
        return
    names = re.findall(r'^- \*\*([^*\n]+)\*\*', protocol, flags=re.M)
    in_protocol = set(names)
    if len(names) != len(in_protocol):
        seen = set()
        for name in names:
            if name in seen:
                errors.append(f'口令协议里「{name}」重复出现')
            seen.add(name)
    sheet_path = next((p for p in (ROOT / '提示词速查-一页通.md', ROOT.parent / '提示词速查-一页通.md') if p.is_file()), None)
    if sheet_path is not None:
        sheet = nfc(sheet_path.read_text(encoding='utf-8'))
        in_sheet = set(re.findall(r'^\| `([^`\n]+)` \|', sheet, flags=re.M))
        for name in sorted(in_protocol - in_sheet):
            errors.append(f'口令「{name}」口令协议里有、速查表里没有')
        for name in sorted(in_sheet - in_protocol):
            errors.append(f'口令「{name}」速查表里有、口令协议里没有')
    notes.append(f'口令：{len(in_protocol)} 条')


def check_status_size():
    text = read(STATUS)
    if text is not None and len(text.splitlines()) > STATUS_MAX_LINES:
        errors.append(f'`{STATUS}` 有 {len(text.splitlines())} 行，超过一页（{STATUS_MAX_LINES} 行），旧段落挪进 09-归档/')


def check_git():
    if not (ROOT / '.git').exists():
        return

    def git(*args):
        return subprocess.run(['git', '-C', str(ROOT), *args], capture_output=True, text=True)

    for name in git('ls-files', '--', '.env', '.env.*').stdout.splitlines():
        if name != '.env.example':
            errors.append(f'`{name}` 进了仓库，凭据文件不许入库')
    if (ROOT / '.env.example').is_file() and git('check-ignore', '-q', '.env.example').returncode == 0:
        errors.append('`.env.example` 被 .gitignore 挡掉了，在 `.env.*` 后面补一行 `!.env.example`')


def check_claude_memory():
    if not (ROOT / MEMORY_DIR).is_dir():
        return
    value = None
    for rel in ('.claude/settings.local.json', '.claude/settings.json'):
        text = read(rel)
        if text is None:
            continue
        try:
            value = json.loads(text).get('autoMemoryDirectory') or value
        except ValueError:
            errors.append(f'`{rel}` 格式坏了，读不出来')
    if value is None:
        notes.append(f'Claude 的记忆目录还没指到 {MEMORY_DIR}/（搭好骨架第 5 步；不用 Claude 可以不管）')
    elif Path(value).expanduser().resolve() != (ROOT / MEMORY_DIR).resolve():
        errors.append(f'Claude 的记忆目录指到了别处：{value}（项目搬过位置？改回本项目的 {MEMORY_DIR}/）')


def count_placeholders():
    counts = {}
    for path in sorted(ROOT.rglob('*.md')):
        rel = nfc(path.relative_to(ROOT).as_posix())
        if path.name in GENERIC or '/.' in f'/{rel}' or re.match(r'(02|03|04|09)-', rel):
            continue
        found = len(PLACEHOLDER.findall(path.read_text(encoding='utf-8', errors='replace')))
        if found:
            counts[rel] = found
    if counts:
        detail = '、'.join(f'{rel} {found}' for rel, found in counts.items())
        notes.append(f'还没填的占位 {sum(counts.values())} 处：{detail}')


def main():
    for check in (check_paths, check_tree, check_ledger, check_commands,
                  check_status_size, check_git, check_claude_memory, count_placeholders):
        check()
    print(f'体检：{ROOT}')
    for note in notes:
        print(f'· {note}')
    if errors:
        print(f'✗ 不对的 {len(errors)} 条：')
        for error in errors:
            print(f'  - {error}')
        sys.exit(1)
    print('✓ 过了')


if __name__ == '__main__':
    main()
