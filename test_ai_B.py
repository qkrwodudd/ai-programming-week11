import pytest
from load_scores import load_scores


def make_csv(tmp_path, content):
    path = tmp_path / "scores.csv"
    path.write_text(content, encoding="utf-8")
    return path


# 정상 1: 유효한 성적 데이터
def test_valid_scores(tmp_path):
    path = make_csv(
        tmp_path,
        "이름,점수\n김하나,85\n이두리,90\n"
    )
    kept, skipped = load_scores(path)

    assert kept == [("김하나", 85), ("이두리", 90)]
    assert skipped == []


# 정상 2: 중복 이름 유지
def test_duplicate_names(tmp_path):
    path = make_csv(
        tmp_path,
        "이름,점수\n김하나,80\n김하나,95\n"
    )
    kept, skipped = load_scores(path)

    assert kept == [("김하나", 80), ("김하나", 95)]
    assert skipped == []


# 정상 3: 이름에 쉼표가 포함된 경우
def test_name_with_comma(tmp_path):
    path = make_csv(
        tmp_path,
        '이름,점수\n"김,하나",90\n'
    )
    kept, skipped = load_scores(path)

    assert kept == [("김,하나", 90)]
    assert skipped == []


# 정상 4: 빈 줄은 기록하지 않음
def test_blank_lines(tmp_path):
    path = make_csv(
        tmp_path,
        "이름,점수\n김하나,80\n\n이두리,90\n"
    )
    kept, skipped = load_scores(path)

    assert kept == [("김하나", 80), ("이두리", 90)]
    assert skipped == []


# 예외 1: 존재하지 않는 파일
def test_missing_file(tmp_path):
    with pytest.raises(FileNotFoundError):
        load_scores(tmp_path / "missing.csv")


# 예외 2: 헤더만 존재하는 파일
def test_header_only(tmp_path):
    path = make_csv(tmp_path, "이름,점수\n")

    assert load_scores(path) == ([], [])


# 예외 3: 열 개수가 잘못된 경우
@pytest.mark.parametrize("row", [
    "김하나",
    "김하나,80,추가정보"
])
def test_invalid_column_count(tmp_path, row):
    path = make_csv(
        tmp_path,
        f"이름,점수\n{row}\n"
    )
    kept, skipped = load_scores(path)

    assert kept == []
    assert len(skipped) == 1
    assert skipped[0][0] == 2
    assert skipped[0][1] == row
    assert skipped[0][2]


# 예외 4: 이름이 비어 있는 경우
def test_missing_name(tmp_path):
    path = make_csv(tmp_path, "이름,점수\n,80\n")
    kept, skipped = load_scores(path)

    assert kept == []
    assert len(skipped) == 1
    assert skipped[0][2]


# 예외 5: 점수가 비어 있거나 정수가 아닌 경우
@pytest.mark.parametrize("score", [
    "",
    "결석",
    "85.5"
])
def test_invalid_score(tmp_path, score):
    path = make_csv(
        tmp_path,
        f"이름,점수\n김하나,{score}\n"
    )
    kept, skipped = load_scores(path)

    assert kept == []
    assert len(skipped) == 1
    assert skipped[0][2]


# 경계값 1: 유효한 점수
@pytest.mark.parametrize("score", [0, 1, 99, 100])
def test_valid_boundary(tmp_path, score):
    path = make_csv(
        tmp_path,
        f"이름,점수\n김하나,{score}\n"
    )
    kept, skipped = load_scores(path)

    assert kept == [("김하나", score)]
    assert skipped == []


# 경계값 2: 유효 범위를 벗어난 점수
@pytest.mark.parametrize("score", [-1, 101])
def test_invalid_boundary(tmp_path, score):
    path = make_csv(
        tmp_path,
        f"이름,점수\n김하나,{score}\n"
    )
    kept, skipped = load_scores(path)

    assert kept == []
    assert len(skipped) == 1
    assert skipped[0][2]


# 종합: 정상 데이터와 비정상 데이터 혼합
def test_mixed_data(tmp_path):
    path = make_csv(
        tmp_path,
        "이름,점수\n김하나,90\n이두리,101\n박세찬,70\n"
    )
    kept, skipped = load_scores(path)

    assert kept == [("김하나", 90), ("박세찬", 70)]
    assert len(skipped) == 1
    assert skipped[0][0] == 3
    assert skipped[0][1] == "이두리,101"
    assert skipped[0][2]
