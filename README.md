# pypi_all_names

PyPI에 등록된 모든 패키지 이름을 가져와 파이썬 리스트로 반환하고, 필요시 JSON 또는 TXT 파일로 저장할 수 있는 라이브러리입니다.

## 주요 기능

- ✅ **전체 타입 힌트 지원**: 모든 함수와 메서드에 타입 힌트 추가
- ⚡ **성능 최적화**: lxml 파서 사용으로 파싱 속도 향상
- 🔄 **자동 재시도**: 네트워크 오류 시 자동 재시도 (백오프 포함)
- 📊 **로깅 지원**: 상세한 로깅으로 디버깅 용이
- 🌐 **PyPI 서버 부하 감소**: 적절한 User-Agent 헤더 및 요청 최적화
- 🛡️ **에러 처리 강화**: 다양한 예외 상황에 대한 처리

## 설치

### 기본 설치 (권장)
```bash
pip install pypi_all_names
```

### lxml을 포함한 빠른 설치 (더 빠른 파싱)
```bash
pip install pypi_all_names[fast]
```

### git clone하여 설치
```bash
pip install git+https://github.com/gaon12/pypi_all_names
```

## 사용 예시

### 1) 파이썬 코드에서 함수 호출

```python
from pypi_all_names import fetch_all_package_names, save_as_json, save_as_txt

# 모든 패키지 이름을 리스트로 가져옴
names = fetch_all_package_names()

# 타임아웃 지정 (기본값: 30초)
names = fetch_all_package_names(timeout=60)

# JSON 파일로 저장
save_as_json(names, 'all_packages.json')

# TXT 파일로 저장
save_as_txt(names, 'all_packages.txt')
```

### 2) 커맨드라인에서 사용

- 표준 출력 (한 줄씩 패키지 이름 출력):

  ```bash
  pypi-all-names
  ```

- JSON으로 저장:

  ```bash
  pypi-all-names -f json -o all_packages.json
  ```

- TXT로 저장:

  ```bash
  pypi-all-names -f txt -o all_packages.txt
  ```

- 상세 로그와 함께 실행:

  ```bash
  pypi-all-names -v -f json -o all_packages.json
  ```

- 타임아웃 설정:

  ```bash
  pypi-all-names -t 60 -f json -o all_packages.json
  ```

## CLI 옵션

```
usage: pypi-all-names [-h] [-f {json,txt}] [-o OUTPUT] [-t TIMEOUT] [-v]

옵션:
  -h, --help            도움말 표시
  -f, --format {json,txt}
                        출력 형식 (json 또는 txt)
  -o, --output OUTPUT   저장할 파일 경로
  -t, --timeout TIMEOUT
                        HTTP 요청 타임아웃 (초, 기본값: 30)
  -v, --verbose         상세 로그 출력 (디버그 모드)
```

## 성능 개선 사항 (v1.1.0)

### 속도 개선
- lxml 파서 사용으로 HTML 파싱 속도 향상
- requests.Session 사용으로 연결 재사용
- 효율적인 파일 저장 방식 (`'\n'.join()` 사용)

### PyPI 서버 부하 감소
- 적절한 User-Agent 헤더 추가
- 연결 풀링 (connection pooling)
- 자동 재시도 로직 (백오프 전략 포함)
- gzip 압축 지원

### 코드 품질
- 전체 타입 힌트 추가
- 로깅 시스템 통합
- 예외 처리 강화
- pathlib 사용으로 경로 처리 개선

## 라이선스

MIT License
