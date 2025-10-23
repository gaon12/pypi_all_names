"""
pypi_all_names - PyPI에 등록된 모든 패키지 이름을 가져오는 라이브러리

주요 기능:
- PyPI의 모든 패키지 이름 가져오기
- JSON/TXT 형식으로 저장
- 성능 최적화 및 서버 부하 최소화
"""

from .fetcher import (
    fetch_all_package_names,
    save_as_json,
    save_as_txt,
)

__version__ = '1.1.0'
__author__ = 'Jeong Gaon'
__email__ = 'gokirito12@gmail.com'
__all__ = [
    'fetch_all_package_names',
    'save_as_json',
    'save_as_txt',
]
