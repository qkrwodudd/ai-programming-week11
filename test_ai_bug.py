import pytest
from bug3_logic import find_max


# 정상 1: 일반적인 점수 리스트
def test_normal_scores():
    assert find_max([70, 85, 60, 95]) == 95


# 정상 2: 최댓값이 첫 번째에 있는 경우
def test_max_at_first():
    assert find_max([95, 85, 70, 60]) == 95


# 정상 3: 최댓값이 중간에 있는 경우
def test_max_at_middle():
    assert find_max([70, 95, 85, 60]) == 95


# 정상 4: 모든 값이 동일한 경우
def test_same_scores():
    assert find_max([80, 80, 80]) == 80


# 정상 5: 음수가 포함된 경우
def test_negative_scores():
    assert find_max([-10, -5, -20]) == -5


# 예외: 빈 리스트
def test_empty_list():
    with pytest.raises(IndexError):
        find_max([])


# 경계값 1: 원소가 하나인 경우
def test_single_element():
    assert find_max([100]) == 100


# 경계값 2: 원소가 두 개인 경우
def test_two_elements():
    assert find_max([60, 90]) == 90


# 경계값 3: 최솟값과 최댓값
def test_boundary_scores():
    assert find_max([0, 50, 100]) == 100


# 경계값 4: 오름차순 리스트
def test_ascending_scores():
    assert find_max([10, 20, 30]) == 30


# 경계값 5: 내림차순 리스트
def test_descending_scores():
    assert find_max([30, 20, 10]) == 30