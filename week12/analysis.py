import pandas as pd


def 정제(df):
    # 원본 데이터를 보호하기 위해 복사
    df = df.copy()
    print("시작:", len(df))

    # 점수가 비어 있는 행 삭제
    df = df.dropna(subset=["점수"])
    print("빈 칸 제거:", len(df))

    # 완전히 동일한 중복 행 삭제
    df = df.drop_duplicates()
    print("중복 제거:", len(df))

    # 반과 과목의 앞뒤 공백 제거
    df["반"] = df["반"].str.strip()
    df["과목"] = df["과목"].str.strip()
    print("공백 제거:", len(df))

    # 0~100점 범위를 벗어난 행 삭제
    df = df[(df["점수"] >= 0) & (df["점수"] <= 100)]
    print("범위 밖 제거:", len(df))

    return df

def 반별평균(df):
    return df.groupby("반")["점수"].mean()
if __name__ == "__main__":
    df = pd.read_csv("scores_2026.csv")
    df = 정제(df)

    print("\n정제 후 전체 행과 열:", df.shape)
    print("반 종류:", sorted(df["반"].unique()))
    print("과목 종류:", sorted(df["과목"].unique()))
    print("최소 점수:", df["점수"].min())
    print("최대 점수:", df["점수"].max())
        # 필터링: 수학 과목만 추출
    수학 = df[df["과목"] == "수학"]
    print("\n수학 데이터 개수:", len(수학))

    # 응용: 1반이면서 90점 이상인 데이터
    우수성적 = df[(df["반"] == "1반") & (df["점수"] >= 90)]
    print("1반 90점 이상 데이터 개수:", len(우수성적))

        # 그룹화 1: 반별 평균
    반별_평균 = df.groupby("반")["점수"].mean()
    print("\n반별 평균:")
    print(반별_평균)

    # 그룹화 2: 과목별·반별 평균
    과목반별_평균 = df.groupby(["과목", "반"])["점수"].mean()
    print("\n과목별·반별 평균:")
    print(과목반별_평균)

        # 반별 통계 분석
    통계 = df.groupby("반")["점수"].agg(
        ["count", "mean", "median", "max"]
    ).round(2)

    통계.columns = ["개수", "평균", "중앙값", "최댓값"]

    print("\n반별 통계:")
    print(통계)

    # 과목별·반별 데이터 개수
    print("\n과목별·반별 데이터 개수:")
    print(df.groupby(["과목", "반"])["점수"].count())

    # 검증 1: 합계 일치
    print("\n그룹별 점수 합계:", df.groupby("반")["점수"].sum().sum())
    print("전체 점수 합계:", df["점수"].sum())

    # 검증 2: 개수 일치
    print("\n그룹별 개수 합계:", df.groupby("반")["점수"].count().sum())
    print("전체 데이터 개수:", len(df))

    # 검증 3: 스팟 체크
    점수목록 = df[
        (df["반"] == "1반") & (df["과목"] == "수학")
    ]["점수"]

    print("\n1반 수학 점수 목록:", 점수목록.tolist())
    print("1반 수학 점수 합계:", 점수목록.sum())
    print("1반 수학 데이터 개수:", len(점수목록))
    print("1반 수학 평균:", 점수목록.mean())

        # mini.csv 손계산 검증
    print("\n===== mini.csv 검증 =====")

    미니 = pd.read_csv("mini.csv")
    미니 = 정제(미니)

    print("정제 후 행 수:", len(미니))
    print("반별 점수 합계:")
    print(미니.groupby("반")["점수"].sum())

    print("반별 평균:")
    print(반별평균(미니)) 