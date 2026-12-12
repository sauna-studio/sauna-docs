"""Read issue states and direct dependencies across the Sauna Studio plan."""
import json
import subprocess

REPOSITORIES = {
    '.github', 'sauna-admin-app', 'sauna-admin-web', 'sauna-api', 'sauna-app',
    'sauna-automation', 'sauna-docs', 'sauna-infrastructure', 'sauna-web',
}
BATCH_SIZE = 25
FRAGMENT = """
fragment Reference on Issue { number repository { nameWithOwner } }
fragment PlanIssue on Issue {
  ...Reference
  state stateReason
  blockedBy(first: 100) {
    totalCount pageInfo { hasNextPage }
    nodes { ...Reference }
  }
}
"""


def _reference(repo, number):
    if not isinstance(repo, str) or repo not in REPOSITORIES or type(number) is not int or not 0 < number < 2**31:
        raise ValueError('Invalid Sauna Studio issue reference')
    return f'{repo}#{number}'


def _node_reference(node):
    path = node['repository']['nameWithOwner']
    if not isinstance(path, str) or not path.startswith('sauna-studio/'):
        raise ValueError('Dependency outside Sauna Studio')
    return _reference(path.removeprefix('sauna-studio/'), node['number'])


def _read_batch(refs):
    fields = []
    for index, ref in enumerate(refs):
        repo, number = ref.split('#')
        fields.append(f'i{index}: repository(owner: "sauna-studio", name: "{repo}") '
                      f'{{ issue(number: {number}) {{ ...PlanIssue }} }}')
    query = 'query {\n' + '\n'.join(fields) + '\n}\n' + FRAGMENT
    try:
        result = subprocess.run(
            ['gh', 'api', 'graphql', '--hostname', 'github.com', '-f', 'query=' + query],
            check=True, capture_output=True, timeout=60,
        )
    except (OSError, subprocess.SubprocessError):
        raise RuntimeError('Cannot read GitHub issue dependencies') from None

    try:
        response = json.loads(result.stdout)
        if not isinstance(response, dict) or response.get('errors'):
            raise ValueError('Incomplete GitHub GraphQL response')
        for index, ref in enumerate(refs):
            node = response['data'][f'i{index}']['issue']
            if _node_reference(node) != ref:
                raise ValueError(f'GitHub returned a different issue for {ref}')
            state, reason = node['state'], node['stateReason']
            if state == 'OPEN' and reason in (None, 'REOPENED'):
                status = 'OPEN'
            elif state == 'CLOSED' and reason in ('COMPLETED', 'NOT_PLANNED'):
                status = reason
            else:
                raise ValueError(f'Unknown GitHub state for {ref}')
            edges = node['blockedBy']
            nodes = edges['nodes']
            if (edges['pageInfo']['hasNextPage'] is not False or not isinstance(nodes, list)
                    or type(edges['totalCount']) is not int or len(nodes) != edges['totalCount']):
                raise ValueError(f'Incomplete dependency list for {ref}')
            dependencies = sorted(_node_reference(item) for item in nodes)
            if len(set(dependencies)) != len(dependencies):
                raise ValueError(f'Duplicate dependency for {ref}')
            yield ref, {'state': status, 'blocked_by': dependencies}
    except (KeyError, TypeError, UnicodeDecodeError, json.JSONDecodeError):
        raise ValueError('Missing or invalid GitHub issue data') from None


def fetch_snapshot(issues: dict[str, dict]) -> dict[str, dict]:
    """Resolve every reachable dependency, including issues outside the original plan."""
    if not issues or not isinstance(issues, dict) or not all(isinstance(i, dict) for i in issues.values()):
        raise ValueError('Missing issue mapping')
    pending = {_reference(i.get('repo'), i.get('number')) for i in issues.values()}
    if len(pending) != len(issues):
        raise ValueError('Duplicate planned issue')
    snapshot = {}
    while pending:
        for ref, row in _read_batch(sorted(pending)[:BATCH_SIZE]):
            snapshot[ref] = row
            pending.update(row['blocked_by'])
        pending.difference_update(snapshot)
    return dict(sorted(snapshot.items()))
