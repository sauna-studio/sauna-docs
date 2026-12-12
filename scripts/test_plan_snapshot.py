"""Exercise the GitHub projection without using credentials or network access."""
import json
import subprocess
import unittest
from unittest.mock import Mock, patch

from plan_snapshot import fetch_snapshot


def node(number, *dependencies, state='OPEN', reason=None, repo='sauna-api'):
    return {
        'number': number, 'repository': {'nameWithOwner': 'sauna-studio/' + repo},
        'state': state, 'stateReason': reason,
        'blockedBy': {'nodes': dependencies, 'totalCount': len(dependencies),
                      'pageInfo': {'hasNextPage': False}},
    }


def batch(*nodes):
    data = {f'i{index}': {'issue': issue} for index, issue in enumerate(nodes)}
    return Mock(stdout=json.dumps({'data': data}))


@patch('plan_snapshot.subprocess.run')
class SnapshotTests(unittest.TestCase):
    issues = {'MVP-001': {'repo': 'sauna-api', 'number': 1}}

    def test_batches_include_extra_blockers_once_even_for_cycles(self, run):
        issues = {**self.issues, 'MVP-002': {'repo': 'sauna-web', 'number': 1}}
        run.side_effect = [
            batch(node(1, node(53)), node(1, node(53), repo='sauna-web', reason='REOPENED')),
            batch(node(53, node(2), state='CLOSED', reason='COMPLETED')),
            batch(node(2, node(1), state='CLOSED', reason='NOT_PLANNED')),
        ]
        self.assertEqual(fetch_snapshot(issues), {
            'sauna-api#1': {'state': 'OPEN', 'blocked_by': ['sauna-api#53']},
            'sauna-web#1': {'state': 'OPEN', 'blocked_by': ['sauna-api#53']},
            'sauna-api#53': {'state': 'COMPLETED', 'blocked_by': ['sauna-api#2']},
            'sauna-api#2': {'state': 'NOT_PLANNED', 'blocked_by': ['sauna-api#1']},
        })
        self.assertEqual(run.call_count, 3)
        for call in run.call_args_list:
            self.assertEqual(call.args[0][:3], ['gh', 'api', 'graphql'])
            self.assertIn('query=query {', call.args[0][-1])

    def test_rejects_invalid_input_before_invoking_gh(self, run):
        for issue in [{'repo': 'other', 'number': 1}, {'repo': 'sauna-web', 'number': True},
                      {'repo': 'sauna-api', 'number': '1'}, self.issues['MVP-001']]:
            with self.subTest(issue=issue), self.assertRaises(ValueError):
                fetch_snapshot({**self.issues, 'MVP-002': issue})
        run.assert_not_called()

    def test_rejects_missing_or_inconsistent_issue_data(self, run):
        foreign = node(2)
        foreign['repository']['nameWithOwner'] = 'other/sauna-api'
        partial = node(1)
        partial['blockedBy']['pageInfo']['hasNextPage'] = True
        mismatch = node(1)
        mismatch['blockedBy']['totalCount'] = 1
        for reply in [batch(), batch(None), batch(node(2)), batch(node(1, foreign)),
                      batch(node(1, node(2), node(2))), batch(partial), batch(mismatch),
                      batch(node(1, state='CLOSED')), Mock(stdout='invalid'),
                      Mock(stdout=json.dumps({'data': {'i0': {'issue': node(1)}},
                                              'errors': [{'message': 'partial'}]}))]:
            with self.subTest(), self.assertRaises(ValueError):
                run.return_value = reply
                fetch_snapshot(self.issues)

    def test_gh_failure_stops_without_returning_partial_data_or_command_output(self, run):
        run.side_effect = [batch(node(1, node(53))), subprocess.CalledProcessError(1, 'hidden')]
        with self.assertRaisesRegex(RuntimeError, '^Cannot read GitHub issue dependencies$'):
            fetch_snapshot(self.issues)
