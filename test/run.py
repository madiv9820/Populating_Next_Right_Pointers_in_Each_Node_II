
"""
🧭 Turn each JSON case into an independent unittest with clear
pass/fail reporting, next-pointer serialization, and a timeout guard.

Each case becomes a separate test method, allowing unittest to identify
the exact scenario that passed or failed in verbose mode.
"""

import sys
import json
import os
import time
import unittest
from collections import deque
from typing import Deque, Dict, List, Optional, Union

from timeout_decorator import TimeoutError, timeout
from source.solution import Solution
from node import Node


def _to_test_name(title: str) -> str:
    """🏷️ Convert a friendly test title into a valid unittest method name."""
    sanitized = ''.join(
        char.lower() if char.isalnum() else '_'
        for char in title
    )
    compact = '_'.join(
        part for part in sanitized.split('_') if part
    )
    return f'test_{compact}'


def _create_tree(values: List[Optional[int]]) -> Optional[Node]:
    """🌳 Construct a binary tree from level-order input.

    Args:
        values: Level-order representation with None for missing nodes.

    Returns:
        Root node of the constructed binary tree.
    """
    if not values or values[0] is None:
        return None

    root = Node(values[0])
    queue: Deque[Node] = deque([root])
    index = 1

    while queue and index < len(values):
        current = queue.popleft()

        # 🌿 Attach the left child.
        if index < len(values) and values[index] is not None:
            current.left = Node(values[index])
            queue.append(current.left)

        index += 1

        # 🌿 Attach the right child.
        if index < len(values) and values[index] is not None:
            current.right = Node(values[index])
            queue.append(current.right)

        index += 1

    return root


def _serialize_next_pointers(
    root: Optional[Node]
) -> List[Union[int, str]]:
    """🔗 Serialize nodes level by level using their next pointers.

    Each level is traversed horizontally through next pointers.
    '#' represents the end of a level.

    Args:
        root: Root node of the connected binary tree.

    Returns:
        Level-order serialization of next-pointer connections.
    """
    if not root:
        return []

    result: List[Union[int, str]] = []
    level_start: Optional[Node] = root

    while level_start:
        current: Optional[Node] = level_start
        next_level_start: Optional[Node] = None

        while current:
            result.append(current.val)

            # 🔍 Find the first available child of the next level.
            if next_level_start is None:
                if current.left:
                    next_level_start = current.left
                elif current.right:
                    next_level_start = current.right

            current = current.next

        result.append('#')
        level_start = next_level_start

    return result


def _make_testcase(testcase):
    """🧱 Generate an independent unittest method from a JSON case."""

    def test_method(self):
        title: str = testcase['title']
        tree_values: List[Optional[int]] = testcase['input']
        expected_output: List[Union[int, str]] = testcase['output']

        description: str = testcase.get(
            'description',
            'No description provided.'
        )

        self._case_title = title
        self._case_description = description

        print('\n' + '=' * 60)
        print(f'🧪 Test Case : {title}')
        print(f'🤔 Scenario  : {description}')
        print(f'📝 Input     : {tree_values}')
        print('⏳ Starting soon...')
        time.sleep(self.DISPLAY_DELAY_SECONDS)

        try:
            actual_output = self._run_case(tree_values)

        except TimeoutError:
            print(f'⏱️ Result    : Time Limit Exceeded in {title}')
            print('=' * 60)
            self.fail(f'⏱️ Time Limit Exceeded: {title}')

        if actual_output == expected_output:
            print(f'✅ Result    : Passed with answer {actual_output}')
        else:
            print(
                f'❌ Result    : Expected {expected_output}, '
                f'got {actual_output}'
            )

        print('=' * 60)
        time.sleep(self.DISPLAY_DELAY_SECONDS)

        self.assertEqual(
            actual_output,
            expected_output,
            f'❌ Value Mismatch in {title}\n'
            f'Expected = {expected_output}\n'
            f'Actual   = {actual_output}'
        )

    return test_method


class TestSolution(unittest.TestCase):
    """🧪 Test next-pointer connections against JSON test cases."""

    # 🎛️ Adjust this delay for faster runs or more readable output.
    DISPLAY_DELAY_SECONDS = 2
    CASE_RESULTS: List[Dict[str, str]] = []

    def setUp(self):
        """🛠️ Create a fresh solution instance for every test."""
        self.__solution = Solution()
        return super().setUp()

    @timeout(1)
    def _run_case(
        self,
        values: List[Optional[int]]
    ) -> List[Union[int, str]]:
        """⚡ Construct, connect, and serialize one test case."""

        root: Optional[Node] = _create_tree(values)

        connected_root: Optional[Node] = self.__solution.connect(root)

        return _serialize_next_pointers(connected_root)


class NextRightPointersTestResult(unittest.TextTestResult):
    """🧾 Collect individual test outcomes for the final summary."""

    def startTestRun(self):
        super().startTestRun()
        TestSolution.CASE_RESULTS.clear()

    def addSuccess(self, test):
        super().addSuccess(test)
        TestSolution.CASE_RESULTS.append({
            'title': getattr(test, '_case_title', test._testMethodName),
            'status': '✅ Passed',
        })

    def addFailure(self, test, err):
        super().addFailure(test, err)
        TestSolution.CASE_RESULTS.append({
            'title': getattr(test, '_case_title', test._testMethodName),
            'status': '❌ Failed',
        })

    def addError(self, test, err):
        super().addError(test, err)
        TestSolution.CASE_RESULTS.append({
            'title': getattr(test, '_case_title', test._testMethodName),
            'status': '💥 Error',
        })

    def stopTestRun(self):
        super().stopTestRun()

        print('\n' + '🧾' + '=' * 58)
        print('🌳 Populating Next Right Pointers II — Final Summary')

        if not TestSolution.CASE_RESULTS:
            print('No test cases were executed.')
            print('=' * 60)
            return

        results = TestSolution.CASE_RESULTS

        passed_count = sum(
            result['status'] == '✅ Passed' for result in results
        )
        failed_count = sum(
            result['status'] == '❌ Failed' for result in results
        )
        error_count = sum(
            result['status'] == '💥 Error' for result in results
        )

        success_rate = (passed_count / len(results)) * 100

        title_width = max(
            len('Test Case'),
            *(len(result['title']) for result in results)
        )
        status_width = max(
            len('Status'),
            *(len(result['status']) for result in results)
        )

        divider = f"+-{'-' * title_width}-+-{'-' * status_width}-+"
        header = (
            f"| {'Test Case'.ljust(title_width)} "
            f"| {'Status'.ljust(status_width)} |"
        )

        print(divider)
        print(header)
        print(divider)

        for result in results:
            print(
                f"| {result['title'].ljust(title_width)} "
                f"| {result['status'].ljust(status_width)} |"
            )

        print(divider)
        print(
            f'🏁 Total: {len(results)} | '
            f'✅ Passed: {passed_count} | '
            f'❌ Failed: {failed_count} | '
            f'💥 Errors: {error_count}'
        )
        print(f'📈 Success Rate: {success_rate:.2f}%')
        print('=' * 60)


# 🚦 Select the appropriate test suite.
is_pr_run = '--pr' in sys.argv

if is_pr_run:
    sys.argv.remove('--pr')

_CURRENT_DIRECTORY = os.path.dirname(os.path.abspath(__file__))
_FILE_NAME = 'cases_pr.json' if is_pr_run else 'cases.json'
_FILE_PATH = os.path.join(_CURRENT_DIRECTORY, _FILE_NAME)

with open(_FILE_PATH, mode='r', encoding='utf-8') as read_file:
    all_testcases = json.load(read_file)

    # 🧪 Register every JSON case as an independent unittest.
    for testcase in all_testcases:
        test_name = _to_test_name(testcase['title'])

        if hasattr(TestSolution, test_name):
            raise ValueError(f'Duplicate test title: {testcase["title"]}')

        setattr(
            TestSolution,
            test_name,
            _make_testcase(testcase)
        )


if __name__ == '__main__':
    unittest.main(
        verbosity=2,
        testRunner=unittest.TextTestRunner(
            resultclass=NextRightPointersTestResult
        )
    )
