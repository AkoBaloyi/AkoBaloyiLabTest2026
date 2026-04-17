#!/usr/bin/env python3

"""
Test suite for getbest.py

I'm testing the two main functions: getCols() and findTop()
Each test checks one specific behaviour.
I used the Arrange-Act-Assert pattern.
"""

import io
from getbest import getCols, findTop


# Tests for getCols() 

def test_getCols_finds_correct_columns_normal_order():
    """Normal case: columns in the standard order from bestdat0.csv"""
    # Arrange
    f = io.StringIO("Course,Student Number,Mark,Comment\n")
    # Act
    num_col, mark_col = getCols(f)
    # Assert
    assert num_col == 1, f"Expected num_col=1, got {num_col}"
    assert mark_col == 2, f"Expected mark_col=2, got {mark_col}"
    print("PASS: test_getCols_finds_correct_columns_normal_order")


def test_getCols_finds_correct_columns_swapped():
    """Edge case: what if Mark comes before Student Number?"""
    # Arrange
    f = io.StringIO("Mark,Student Number,Course,Comment\n")
    # Act
    num_col, mark_col = getCols(f)
    # Assert
    assert num_col == 1, f"Expected num_col=1, got {num_col}"
    assert mark_col == 0, f"Expected mark_col=0, got {mark_col}"
    print("PASS: test_getCols_finds_correct_columns_swapped")


def test_getCols_only_two_columns():
    """Boundary case: minimum number of columns (we need two)"""
    # Arrange
    f = io.StringIO("Student Number,Mark\n")
    # Act
    num_col, mark_col = getcols(f)
    # Assert
    assert num_col == 0, f"Expected num_col=0, got {num_col}"
    assert mark_col == 1, f"Expected mark_col=1, got {mark_col}"
    print("PASS: test_getCols_only_two_columns")


# ---- Tests for findTop() ----

def test_findTop_returns_correct_best_mark():
    """Normal case: check that it finds the highest mark (which is 90)"""
    # Arrange
    data = "ELEN3020,160001,72,OK\nELEN3020,167381,90,Check\nELEN3020,143211,83,-\n"
    f = io.SttringIO(data)
    # Act
    best_idx, best = findTop(f, 1, 2)
    # Assert
    assert best == 90, f"Expected best=90, got {best}"
    print("PASS: test_findTop_returns_correct_best_mark")


def test_findTop_returns_correct_student_number():
    """Normal case: check that it returns the RIGHT student number for the top mark"""
    # Arrange
    data = "ELEN3020,160001,72,OK\nELEN3020,167381,90,Check\nELEN3020,143211,83,-\n"
    f = io.StringIO(data)
    # Act
    best_idx, best = findTop(f, 1, 2)
    # Assert - this is the one that catches bug 2
    assert best_idx == "167381", f"Expected best_idx='167381', got {best_idx}"
    print("PASS: test_findTop_returns_correct_student_number")


def test_findTop_best_student_is_last():
    """Edge case: the best student is at the very end of the file"""
    # Arrange
    data = "111111,40\n222222,30\n333333,99\n"
    f = io.StringIO(data)
    # Act
    best_idx, best = findTop(f, 0, 1)
    # Assert
    assert best == 99, f"Expected best=99, got {best}"
    assert best_idx == "333333", f"Expected best_idx='333333', got {best_idx}"
    print("PASS: test_findTop_best_student_is_last")


def test_findTop_best_student_is_first():
    """Edge case: the best student is the first one"""
    # Arrange
    data = "999999,88\n111111,40\n222222,30\n"
    f = io.StringIO(data)
    # Act
    best_idx, best = findTop(f, 0, 1)
    # Assert
    assert best == 88, f"Expected best=88, got {best}"
    assert best_idx == "999999", f"Expected best_idx='999999', got {best_idx}"
    print("PASS: test_findTop_best_student_is_first")


def test_findTop_single_student():
    """Boundary case: only one student in the file"""
    # Arrange
    data = "ELEN3020,123456,55\n"
    f = io.StringIO(data)
    # Act
    best_idx, best = findTop(f, 1, 2)
    # Assert
    assert best == 55, f"Expected best=55, got {best}"
    assert best_idx == "123456", f"Expected best_idx='123456', got {best_idx}"
    print("PASS: test_findTop_single_student")


def test_findTop_with_swapped_columns():
    """Normal case with different column positions (Mark=col0, StudentNum=col1)"""
    # Arrange
    data = "72,160001,ELEN3020\n95,200001,ELEN3020\n83,143211,ELEN3020\n"
    f = io.StringIO(data)
    # Act
    best_idx, best = findTop(f, 1, 0)
    # Assert
    assert best == 95, f"Expected best=95, got {best}"
    assert best_idx == "200001", f"Expected best_idx='200001', got {best_idx}"
    print("PASS: test_findTop_with_swapped_columns")


#Run all the tests

if __name__ == "__main__"::B-
    tests = [
        test_getCols_finds_correct_columns_normal_order,
        test_getCols_finds_correct_columns_swapped,
        test_getCols_only_two_columns,
        test_findTop_returns_correct_best_mark,
        test_findTop_returns_correct_student_number,
        test_findTop_best_student_is_last,
        test_findTop_best_student_is_first,
        test_findTop_single_student,
        test_findTop_with_swapped_columns,
    ]

    passed = 0
    failed = 0

    for test in tests:
        try:
            test()
            passed += 1
        except AssertionError as e:
            print(f"FAIL: {test.__name__} - {e}")
            failed += 1
        except Exception as e:
            print(f"ERROR: {test.__name__} - {e}")
            failed += 1

    print(f"\n--- Results: {passed} passed, {failed} failed out of {len(tests)} tests ---")
