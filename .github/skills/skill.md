---
name: Unit Test Generator
description: Python/JS 함수나 컴포넌트에 대한 단위 테스트를 pytest 또는 Jest 스타일로 자동 생성합니다. 커버리지 80% 이상 목표.
when: "테스트 작성", "unit test", "test cases", "pytest", "jest" 키워드 포함 시
priority: high
---

## 지침 (반드시 따라야 함)

1. 주어진 함수/컴포넌트의 입력·출력·엣지 케이스를 분석하세요.
2. pytest (Python) 또는 Jest (JS/TS) 형식으로 작성
3. mock은 최소화하고 실제 동작 위주
4. 각 테스트에 명확한 docstring 추가
5. 커버리지 목표: 최소 80%

## 예제 코드 (참고용)

```python
# 예시 입력 함수
def add(a: int, b: int) -> int:
    return a + b

# 생성해야 할 테스트
def test_add():
    assert add(1, 2) == 3
    assert add(-1, 1) == 0
    assert add(0, 0) == 0
```