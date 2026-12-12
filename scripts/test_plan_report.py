"""Check scheduled work, extra dependencies and release coverage without GitHub."""
from graphlib import CycleError
import json
import unittest

from plan_report import ROOT, analyze, match_plans, render, url


class PlanReportTests(unittest.TestCase):
    def setUp(self):
        self.rows = json.loads((ROOT / 'docs/backlog.json').read_text(encoding='utf-8'))['issues']
        self.issues = {
            row['key']: {'repo': row['repo'], 'number': i, 'url': url(f"{row['repo']}#{i}")}
            for i, row in enumerate(self.rows, 1)
        }
        self.refs = match_plans(self.rows, self.issues)
        self.graph = {
            self.refs[row['key']]: {
                'state': 'COMPLETED',
                'blocked_by': [self.refs[key] for key in row['dependencies']],
            }
            for row in self.rows
        }
        self.gate = self.refs['MVP-050']

    def test_release_includes_every_group_but_not_parent_epics(self):
        lines = render(self.rows, self.refs, self.graph, '2026-12-13').splitlines()
        self.assertIn('| MVP | 50 | 0 | 50 |', lines)
        self.assertIn('| 基盤 | 8 | 0 | 8 |', lines)
        self.assertIn('| Workspace | 14 | 0 | 14 |', lines)
        self.assertIn('| Chat・MCP | 15 | 0 | 15 |', lines)
        self.assertEqual(sum(line.startswith('| [') for line in lines), 87)
        self.assertFalse(any('EPIC-' in line for line in lines))

    def test_extra_unfinished_prerequisite_propagates_through_a_completed_issue(self):
        parent = self.graph[self.gate]['blocked_by'][0]
        self.graph[self.gate]['state'] = 'OPEN'
        self.graph[parent]['blocked_by'].append('sauna-api#500')
        self.graph['sauna-api#500'] = {'state': 'NOT_PLANNED', 'blocked_by': []}
        plans, _, blocked, extra = analyze(self.rows, self.refs, self.graph)
        self.assertEqual(len(plans), 87)
        self.assertEqual(extra, [(parent, 'sauna-api#500')])
        self.assertEqual(blocked[self.gate], [parent])
        self.graph['sauna-api#500']['state'] = 'COMPLETED'
        self.assertEqual(analyze(self.rows, self.refs, self.graph)[2][self.gate], [])

    def test_cycles_and_missing_edges_do_not_produce_a_report(self):
        self.graph[self.gate]['blocked_by'].append(self.gate)
        with self.assertRaises(CycleError):
            analyze(self.rows, self.refs, self.graph)
        self.graph[self.gate]['blocked_by'].clear()
        with self.assertRaisesRegex(ValueError, 'Missing planned'):
            analyze(self.rows, self.refs, self.graph)
        next(row for row in self.rows if row['planning_id'] == 'Q05')['dependencies'] = []
        with self.assertRaisesRegex(ValueError, 'Release gate'):
            analyze(self.rows, self.refs, self.graph)

    def test_missing_or_duplicated_plans_and_misdirected_urls_fail(self):
        with self.assertRaises(ValueError):
            match_plans(self.rows + [self.rows[0]], self.issues)
        with self.assertRaises(ValueError):
            match_plans(self.rows[:-1], self.issues)
        self.issues['MVP-001']['url'] = url('sauna-web#500')
        with self.assertRaisesRegex(ValueError, 'Invalid issue mapping'):
            match_plans(self.rows, self.issues)
