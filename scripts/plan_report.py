"""Generate a dated plan report from backlog, provisioning and read-only GitHub data."""
import argparse
from collections import Counter
from datetime import datetime
from graphlib import TopologicalSorter
import json
from pathlib import Path
from zoneinfo import ZoneInfo

from plan_snapshot import fetch_snapshot, REPOSITORIES

ROOT = Path(__file__).resolve().parents[1]
BASE = 'https://github.com/sauna-studio'
GROUPS = {'MVP': 50, '基盤': 8, 'Workspace': 14, 'Chat・MCP': 15}
STATES = {'COMPLETED': '完了', 'OPEN': '未完了', 'NOT_PLANNED': '見送り'}


def url(ref):
    repo, number = ref.split('#')
    return f'{BASE}/{repo}/issues/{number}'


def group(row):
    if row['key'].startswith('MVP-'):
        return 'MVP'
    if row['key'].startswith('FOUND-'):
        return '基盤'
    if row['key'].startswith('INTEGRATION-'):
        return {'W': 'Workspace', 'T': 'Chat・MCP'}[row['planning_id'][0]]
    raise ValueError('Unexpected plan group')


def match_plans(backlog, issues):
    keys = {row['key'] for row in backlog}
    if len(keys) != len(backlog) or keys != set(issues):
        raise ValueError('Missing or duplicate plan key')
    if len({row['planning_id'] for row in backlog}) != len(backlog):
        raise ValueError('Duplicate planning ID')
    refs = {}
    for row in backlog:
        key = row['key']
        item = issues[key]
        ref = f"{item['repo']}#{item['number']}"
        if (item['repo'] != row['repo'] or item['repo'] not in REPOSITORIES
                or type(item['number']) is not int or item['number'] < 1 or item['url'] != url(ref)):
            raise ValueError(f'Invalid issue mapping for {key}')
        refs[key] = ref
        deps = row['dependencies']
        if len(deps) != len(set(deps)) or not keys.issuperset(deps):
            raise ValueError(f'Missing or duplicate dependency for {key}')
    if len(set(refs.values())) != len(refs):
        raise ValueError('Duplicate issue mapping')
    return refs


def closure(graph, start):
    seen = set()
    stack = [start]
    while stack:
        key = stack.pop()
        if key not in seen:
            seen.add(key)
            stack.extend(graph[key])
    return seen


def analyze(backlog, refs, snapshot):
    plans = [row for row in backlog if not row['key'].startswith('EPIC-')]
    if len(backlog) - len(plans) != 7 or Counter(map(group, plans)) != GROUPS:
        raise ValueError('Unexpected plan totals')
    ids = {refs[row['key']]: row['planning_id'] for row in plans}
    target = next((ref for ref in ids if ids[ref] == 'Q05'), None)
    expected = {refs[row['key']]: {refs[k] for k in row['dependencies']} for row in backlog}
    graph = {ref: set(data['blocked_by']) for ref, data in snapshot.items()}
    if not graph.keys() >= expected.keys() or any(not graph.keys() >= deps for deps in graph.values()):
        raise ValueError('Incomplete dependency graph')
    extra = []
    for ref, deps in expected.items():
        if deps - graph[ref]:
            raise ValueError(f'Missing planned dependencies for {ref}: {sorted(deps - graph[ref])}')
        extra.extend((ref, dep) for dep in sorted(graph[ref] - deps))
    if not target or not closure(expected, target) >= ids.keys():
        raise ValueError('Release gate does not cover every plan')
    for ref, row in snapshot.items():
        if row['state'] not in STATES or len(graph[ref]) != len(row['blocked_by']):
            raise ValueError(f'Invalid state or duplicate dependency for {ref}')
    ordered = list(TopologicalSorter(graph).static_order())
    ready = {}
    for ref in ordered:
        ready[ref] = snapshot[ref]['state'] == 'COMPLETED' and all(ready[d] for d in graph[ref])
    blocked = {ref: sorted(d for d in graph[ref] if not ready[d]) for ref in graph}
    return plans, ids, blocked, extra


def render(backlog, refs, snapshot, as_of):
    plans, ids, blocked, extra = analyze(backlog, refs, snapshot)

    def link(ref):
        return f'[{ids.get(ref, ref)}]({url(ref)})'

    def status(ref):
        return snapshot[ref]['state']

    def links(refs):
        return '、'.join(map(link, refs)) or 'なし'

    total = sum(status(ref) == 'COMPLETED' for ref in ids)
    lines = [
        '# 予約サービスの開発状況', '',
        f'{as_of}（日本時間）の GitHub Issue を集計。全{len(plans)}件のうち{total}件が完了し、'
        f'{len(plans) - total}件が未完了です。親Epic 7件と追加の作業Issueは集計から除いています。', '',
        '完了は GitHub で完了として閉じた計画の件数です。リリースの可否は'
        '[検証記録と残作業](LOCAL_PROGRESS.md)も確認して判断します。', '',
        '| 区分 | 完了 | 未完了 | 計 |', '| --- | ---: | ---: | ---: |',
    ]
    for label in GROUPS:
        members = [refs[p['key']] for p in plans if group(p) == label]
        done = sum(status(r) == 'COMPLETED' for r in members)
        lines.append(f'| {label} | {done} | {len(members) - done} | {len(members)} |')
    lines.extend(['', '## 前提のIssueがすべて完了している未完了項目', ''])
    available = [p for p in plans if status(refs[p['key']]) == 'OPEN' and not blocked[refs[p['key']]]]
    lines.extend([f"- {link(refs[p['key']])}　{p['title']}" for p in available] or ['該当なし'])
    lines.extend(['', '外部サービスの利用可否や運用判断は別途確認が必要です。', '',
                  '## 依存関係の照合', '',
                  f"計画表の直接依存{sum(len(p['dependencies']) for p in backlog)}件をすべて確認しました。"
                  '循環はなく、リリース判定 Q05 から全計画を辿れます。', '',
                  'GitHub にだけ登録された直接依存も判定に含めています。', ''])
    lines.extend([f'- {link(a)} の追加前提は {link(b)}（{STATES[status(b)]}）' for a, b in extra] or ['該当なし'])
    lines.extend(['', '## 全計画と未完了の前提', '',
                  '右端には直接の前提を表示します。完了済みでも、その先に未完了の依存がある場合は表示します。'
                  '「見送り」は完了に含めません。'])
    for label in GROUPS:
        lines.extend(['', f'### {label}', '', '| 計画 | Issue | 状態 | 未完了の前提 |', '| --- | --- | --- | --- |'])
        for row in sorted((p for p in plans if group(p) == label), key=lambda p: p['planning_id']):
            ref = refs[row['key']]
            title = row['title'].replace('|', '&#124;')
            lines.append(f'| {link(ref)} | {title} | {STATES[status(ref)]} | {links(blocked[ref])} |')
    return '\n'.join(lines) + '\n'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('provisioning', type=Path)
    args = parser.parse_args()
    backlog = json.loads((ROOT / 'docs/backlog.json').read_text(encoding='utf-8'))['issues']
    source = json.loads(args.provisioning.read_text(encoding='utf-8'))
    if source['organization'] != 'sauna-studio':
        raise ValueError('Unexpected organization')
    refs = match_plans(backlog, source['issues'])
    snapshot = fetch_snapshot(source['issues'])
    stamp = datetime.now(ZoneInfo('Asia/Tokyo')).strftime('%Y-%m-%d %H:%M')
    report = render(backlog, refs, snapshot, stamp)
    (ROOT / 'docs/PLAN_STATUS.md').write_text(report, encoding='utf-8')


if __name__ == '__main__':
    main()
