"""PyPI 패키지 이름을 가져오고 저장하는 모듈."""

import json
import logging
from pathlib import Path
from typing import List, Union
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

# 로깅 설정
logger = logging.getLogger(__name__)

# 상수 정의
PYPI_SIMPLE_URL = 'https://pypi.org/simple/'
DEFAULT_TIMEOUT = 30
USER_AGENT = 'pypi-all-names/1.0.0 (+https://github.com/gaon12/pypi_all_names)'


def _create_session() -> requests.Session:
    """
    재시도 로직과 적절한 헤더가 설정된 requests.Session을 생성한다.

    PyPI 서버 부하를 줄이기 위해:
    - User-Agent 헤더 추가
    - 연결 풀링을 위한 세션 사용
    - 자동 재시도 로직 (백오프 포함)

    Returns:
        설정된 requests.Session 객체
    """
    session = requests.Session()

    # User-Agent 헤더 설정 (PyPI 모범 사례)
    session.headers.update({
        'User-Agent': USER_AGENT,
        'Accept-Encoding': 'gzip, deflate',
    })

    # 재시도 전략 설정
    retry_strategy = Retry(
        total=3,  # 최대 3번 재시도
        backoff_factor=1,  # 1초, 2초, 4초 간격으로 백오프
        status_forcelist=[429, 500, 502, 503, 504],  # 재시도할 HTTP 상태 코드
        allowed_methods=["HEAD", "GET", "OPTIONS"]  # GET 요청만 재시도
    )

    adapter = HTTPAdapter(
        max_retries=retry_strategy,
        pool_connections=10,
        pool_maxsize=10
    )

    session.mount("https://", adapter)
    session.mount("http://", adapter)

    return session


def fetch_all_package_names(timeout: int = DEFAULT_TIMEOUT) -> List[str]:
    """
    https://pypi.org/simple/ 페이지를 스크래핑하여 등록된 모든 패키지 이름을 리스트로 반환한다.

    성능 최적화:
    - lxml 파서 사용 (html.parser보다 빠름)
    - requests.Session 사용으로 연결 재사용
    - 적절한 User-Agent 헤더로 서버 부하 감소

    Args:
        timeout: HTTP 요청 타임아웃 (초). 기본값: 30

    Returns:
        패키지 이름 문자열 리스트

    Raises:
        requests.exceptions.RequestException: HTTP 요청 실패 시
        Exception: 파싱 중 오류 발생 시
    """
    logger.info(f"PyPI에서 패키지 이름 목록을 가져오는 중: {PYPI_SIMPLE_URL}")

    session = _create_session()

    try:
        # HTTP 요청
        resp = session.get(PYPI_SIMPLE_URL, timeout=timeout)
        resp.raise_for_status()

        logger.info(f"응답 수신 완료 (크기: {len(resp.content)} bytes)")

        # lxml 파서 사용 (더 빠름), 없으면 html.parser 사용
        try:
            soup = BeautifulSoup(resp.content, 'lxml')
        except Exception:
            logger.warning("lxml 파서를 사용할 수 없습니다. html.parser를 사용합니다.")
            soup = BeautifulSoup(resp.content, 'html.parser')

        # <a> 태그의 텍스트가 패키지 이름
        package_names = [a.get_text(strip=True) for a in soup.find_all('a')]

        logger.info(f"총 {len(package_names):,}개의 패키지를 찾았습니다.")

        return package_names

    except requests.exceptions.Timeout:
        logger.error(f"요청 시간 초과 (timeout={timeout}초)")
        raise
    except requests.exceptions.RequestException as e:
        logger.error(f"HTTP 요청 실패: {e}")
        raise
    except Exception as e:
        logger.error(f"패키지 이름 파싱 중 오류 발생: {e}")
        raise
    finally:
        session.close()


def save_as_json(
    package_list: List[str],
    output_path: Union[str, Path],
    indent: int = 2,
    ensure_ascii: bool = False
) -> None:
    """
    package_list(리스트)를 JSON 형태로 output_path에 저장한다.

    Args:
        package_list: 저장할 패키지 이름 리스트
        output_path: 저장할 파일 경로
        indent: JSON 들여쓰기 레벨. 기본값: 2
        ensure_ascii: ASCII로만 출력할지 여부. 기본값: False

    Raises:
        IOError: 파일 저장 실패 시
    """
    output_path = Path(output_path)

    logger.info(f"JSON 파일로 저장 중: {output_path}")

    try:
        # 부모 디렉토리가 없으면 생성
        output_path.parent.mkdir(parents=True, exist_ok=True)

        with output_path.open('w', encoding='utf-8') as f:
            json.dump(package_list, f, ensure_ascii=ensure_ascii, indent=indent)

        logger.info(f"JSON 파일 저장 완료: {output_path} ({len(package_list):,}개 항목)")

    except Exception as e:
        logger.error(f"JSON 파일 저장 실패: {e}")
        raise


def save_as_txt(
    package_list: List[str],
    output_path: Union[str, Path]
) -> None:
    """
    package_list(리스트)를 한 줄에 하나씩 출력하는 텍스트 파일로 저장한다.

    Args:
        package_list: 저장할 패키지 이름 리스트
        output_path: 저장할 파일 경로

    Raises:
        IOError: 파일 저장 실패 시
    """
    output_path = Path(output_path)

    logger.info(f"TXT 파일로 저장 중: {output_path}")

    try:
        # 부모 디렉토리가 없으면 생성
        output_path.parent.mkdir(parents=True, exist_ok=True)

        with output_path.open('w', encoding='utf-8') as f:
            # '\n'.join()이 더 효율적
            f.write('\n'.join(package_list))
            if package_list:  # 마지막 줄바꿈
                f.write('\n')

        logger.info(f"TXT 파일 저장 완료: {output_path} ({len(package_list):,}개 항목)")

    except Exception as e:
        logger.error(f"TXT 파일 저장 실패: {e}")
        raise
