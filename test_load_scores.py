import pytest
from load_scores import load_scores


# 정상 1: 일반 성적 파일
def test_정상_파일을_읽는다():
    kept, skipped = load_scores("scores.csv")
    assert len(kept) == 5


# 정상 2: 빈 줄 처리
def test_빈_줄은_건너뛴다(tmp_path):
    path = tmp_path / "blank.csv"
    path.write_text(
        "이름,점수\n김하나,80\n\n이두리,90\n",
        encoding="utf-8"
    )
    kept, skipped = load_scores(path)
    assert kept == [("김하나", 80), ("이두리", 90)]
    assert skipped == []


# 정상 3: 이름에 쉼표 포함
def test_이름에_쉼표가_있어도_읽는다(tmp_path):
    path = tmp_path / "comma.csv"
    path.write_text(
        '이름,점수\n"최,네번",77\n',
        encoding="utf-8"
    )
    kept, skipped = load_scores(path)
    assert kept == [("최,네번", 77)]
    assert skipped == []


# 예외 1: 존재하지 않는 파일
def test_없는_파일이면_오류가_난다(tmp_path):
    with pytest.raises(FileNotFoundError):
        load_scores(tmp_path / "없는파일.csv")


# 예외 2: 헤더만 있는 파일
def test_헤더만_있으면_빈_결과():
    kept, skipped = load_scores("empty.csv")
    assert kept == []
    assert skipped == []


# 경계값 테스트
@pytest.mark.parametrize("점수, 유효한가", [
    (-1, False),
    (0, True),
    (1, True),
    (99, True),
    (100, True),
    (101, False)
])
def test_점수_경계값(tmp_path, 점수, 유효한가):
    path = tmp_path / "boundary.csv"
    path.write_text(
        f"이름,점수\n테스트,{점수}\n",
        encoding="utf-8"
    )
    kept, skipped = load_scores(path)

    if 유효한가:
        assert kept == [("테스트", 점수)]
        assert skipped == []
    else:
        assert kept == []
        assert len(skipped) == 1

# 추가 테스트 1: 이름이 비어 있는 경우
def test_이름이_비어있으면_건너뛴다(tmp_path):
    path = tmp_path / "no_name.csv"
    path.write_text(
        "이름,점수\n,80\n",
        encoding="utf-8"
    )

    kept, skipped = load_scores(path)

    assert kept == []
    assert len(skipped) == 1
    assert skipped[0][2] == "이름이 비어 있음"


# 추가 테스트 2: 프로그램 직접 실행
def test_프로그램_직접_실행(monkeypatch, capsys):
    import runpy

    monkeypatch.setattr(
        "sys.argv", ["load_scores.py", "scores.csv"]
    )

    runpy.run_path("load_scores.py", run_name="__main__")

    output = capsys.readouterr().out

    assert "읽은 줄 : 5개" in output
    assert "건너뛴 줄" in output