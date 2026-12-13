import pytest
from load_scores import load_scores


def create_csv(tmp_path, content):
    path = tmp_path / "test_scores.csv"
    path.write_text(content, encoding="utf-8-sig")
    return path


# 1. 정상적인 성적 데이터
def test_normal_scores(tmp_path):
    path = create_csv(
        tmp_path,
        "이름,점수\n김하나,88\n이두리,95\n"
    )

    kept, skipped = load_scores(path)

    assert kept == [("김하나", 88), ("이두리", 95)]
    assert skipped == []


# 2. 빈 줄 처리
def test_blank_lines(tmp_path):
    path = create_csv(
        tmp_path,
        "이름,점수\n김하나,80\n\n이두리,90\n"
    )

    kept, skipped = load_scores(path)

    assert kept == [("김하나", 80), ("이두리", 90)]
    assert skipped == []


# 3. 이름에 쉼표가 포함된 경우
def test_name_with_comma(tmp_path):
    path = create_csv(
        tmp_path,
        '이름,점수\n"김,하나",85\n'
    )

    kept, skipped = load_scores(path)

    assert kept == [("김,하나", 85)]
    assert skipped == []


# 4. 중복 이름 유지
def test_duplicate_names(tmp_path):
    path = create_csv(
        tmp_path,
        "이름,점수\n김하나,80\n김하나,90\n"
    )

    kept, skipped = load_scores(path)

    assert kept == [("김하나", 80), ("김하나", 90)]
    assert skipped == []


# 5. 이름과 점수의 앞뒤 공백 처리
def test_whitespace(tmp_path):
    path = create_csv(
        tmp_path,
        "이름,점수\n  김하나  , 85 \n"
    )

    kept, skipped = load_scores(path)

    assert kept == [("김하나", 85)]
    assert skipped == []


# 6. 존재하지 않는 파일
def test_file_not_found(tmp_path):
    with pytest.raises(FileNotFoundError):
        load_scores(tmp_path / "missing.csv")


# 7. 헤더만 존재하는 파일
def test_header_only(tmp_path):
    path = create_csv(tmp_path, "이름,점수\n")

    assert load_scores(path) == ([], [])


# 8. 완전히 비어 있는 파일
def test_empty_file(tmp_path):
    path = create_csv(tmp_path, "")

    assert load_scores(path) == ([], [])


# 9. 잘못된 데이터 처리
@pytest.mark.parametrize("row, reason", [
    ("김하나", "열 개수가 2가 아님"),
    ("김하나,80,비고", "열 개수가 2가 아님"),
    (",80", "이름이 비어 있음"),
    ("김하나,", "점수가 비어 있음"),
    ("김하나,결석", "점수가 정수가 아님"),
    ("김하나,80.5", "점수가 정수가 아님"),
])
def test_invalid_rows(tmp_path, row, reason):
    path = create_csv(
        tmp_path,
        f"이름,점수\n{row}\n"
    )

    kept, skipped = load_scores(path)

    assert kept == []
    assert skipped == [(2, row, reason)]


# 10. 점수 경계값
@pytest.mark.parametrize("score, valid", [
    (-1, False),
    (0, True),
    (1, True),
    (99, True),
    (100, True),
    (101, False),
])
def test_score_boundaries(tmp_path, score, valid):
    path = create_csv(
        tmp_path,
        f"이름,점수\n김하나,{score}\n"
    )

    kept, skipped = load_scores(path)

    if valid:
        assert kept == [("김하나", score)]
        assert skipped == []
    else:
        assert kept == []
        assert skipped == [
            (2, f"김하나,{score}", "점수가 0~100 밖")
        ]


# 11. 정상 데이터와 비정상 데이터가 섞인 경우
def test_mixed_scores(tmp_path):
    path = create_csv(
        tmp_path,
        "이름,점수\n김하나,90\n이두리,101\n박세찬,70\n"
    )

    kept, skipped = load_scores(path)

    assert kept == [("김하나", 90), ("박세찬", 70)]
    assert skipped == [
        (3, "이두리,101", "점수가 0~100 밖")
    ]
