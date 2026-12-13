# AI 협업프로그래밍 11주차 실습
## 성적 CSV 처리 프로그램 및 단위 테스트

## 1. 무엇을 하는 프로그램인가 (What)

CSV 파일에서 성적 데이터를 읽어 유효한 데이터와 유효하지 않은 데이터를 분류하는 프로그램입니다. 점수가 0~100 사이의 정수인지 확인하며, 잘못된 데이터는 건너뛰고 그 이유를 기록합니다.

## 2. 왜 만들었는가 (Why)

프로그램이 정상적으로 실행된다고 해서 항상 올바른 결과를 반환하는 것은 아닙니다. 따라서 다양한 입력값과 예외 상황을 검증하고 논리 오류를 발견하기 위해 단위 테스트를 작성하였습니다. 또한 AI에게 코드와 명세를 각각 제공하였을 때 생성되는 테스트에 어떠한 차이가 있는지 확인하고자 하였습니다.

## 3. 설치 및 실행 방법 (How)

### 저장소 복제
```bash
git clone https://github.com/qkrwodudd/ai-programming-week11.git
cd ai-programming-week11
```

### 필요한 라이브러리 설치
```bash
python -m pip install pytest pytest-cov
```

### 프로그램 실행
```bash
python load_scores.py scores.csv
```

## 4. 테스트 방법 및 결과

### 직접 작성한 테스트
```bash
python -m pytest test_load_scores.py
```

### 커버리지 측정
```bash
python -m pytest test_load_scores.py --cov=load_scores --cov-report=term-missing
```

### AI 비교 실험
```bash
python -m pytest test_ai_A.py --cov=load_scores --cov-report=term-missing
python -m pytest test_ai_B.py --cov=load_scores --cov-report=term-missing
```

### 테스트 결과

| 항목 | 직접 작성 및 보완 | AI 코드 제공 | AI 명세 제공 |
|---|---:|---:|---:|
| 테스트 함수 수 | 8 | 11 | 12 |
| 실행 테스트 수 | 13 | 21 | 19 |
| 통과 | 13 | 21 | 19 |
| 실패 | 0 | 0 | 0 |
| 커버리지 | 100% | 80% | 80% |

초기 테스트의 커버리지는 76%였으나, 이름이 비어 있는 데이터와 프로그램 직접 실행을 검증하는 테스트를 추가하여 100%로 향상되었습니다. 다만 커버리지 100%가 모든 버그의 부재를 의미하는 것은 아닙니다.

### 버그 함정 실험
```bash
python -m pytest test_ai_bug.py -v
```

- 전체 테스트: 11개
- 통과: 7개
- 실패: 4개
- 버그 굳힘 여부: X

AI가 잘못된 반환값을 정답으로 설정하지 않고 올바른 최댓값을 기대값으로 설정하여 논리 오류를 발견하였습니다.

해당 테스트의 실패는 의도된 실험 결과이므로 기존 버그 코드를 수정하지 않았습니다.

### 실험의 한계

A/B 비교 실험과 함정 실험을 동일한 대화에서 진행하였으므로 완전히 독립적인 실험 환경을 구성하지 못하였습니다.

## 5. 파일 구성

| 파일명 | 설명 |
|---|---|
| load_scores.py | 성적 CSV 처리 프로그램 |
| scores.csv | 일반 성적 데이터 |
| empty.csv | 헤더만 있는 데이터 |
| weird.csv | 비정상 성적 데이터 |
| bug3_logic.py | 논리 오류 검증용 프로그램 |
| test_load_scores.py | 기본 및 추가 단위 테스트 |
| test_ai_A.py | 코드를 제공하여 생성한 AI 테스트 |
| test_ai_B.py | 명세를 제공하여 생성한 AI 테스트 |
| test_ai_bug.py | 버그 함정 실험 테스트 |
| prompts.txt | AI 비교 실험 프롬프트 |
| README.md | 프로젝트 설명 및 실행 방법 |

## 6. 만든 사람 및 AI 활용

- 소속: 한국기술교육대학교 경영학부
- 활용 AI: ChatGPT

AI는 테스트 케이스 설계, 테스트 코드 작성, 커버리지 분석, 오류 해결, A/B 비교 실험 및 README 작성 과정에서 활용하였습니다. 생성된 코드는 VS Code에서 직접 실행하여 결과를 확인하였습니다.

## 7. 실습을 통해 배운 점

테스트의 개수가 많다고 해서 반드시 검증의 완성도가 높아지는 것은 아니라는 점을 알게 되었습니다. 또한 명확한 명세를 바탕으로 정상 상황뿐만 아니라 예외 상황과 경계값을 검증하는 것이 중요하다는 것을 배웠습니다.

![테스트 실행 결과](images/test_result.png)

사용한 AI프로그램 : ChatGPT