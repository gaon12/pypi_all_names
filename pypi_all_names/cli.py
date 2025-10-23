"""CLI 인터페이스 모듈."""

import argparse
import logging
import sys
from typing import List, Optional

from .fetcher import fetch_all_package_names, save_as_json, save_as_txt


def setup_logging(verbose: bool = False) -> None:
    """
    로깅을 설정한다.

    Args:
        verbose: True면 DEBUG 레벨, False면 INFO 레벨
    """
    level = logging.DEBUG if verbose else logging.INFO
    logging.basicConfig(
        level=level,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )


def main() -> int:
    """
    CLI 진입점.

    Returns:
        종료 코드 (0: 성공, 1: 실패)
    """
    parser = argparse.ArgumentParser(
        prog='pypi-all-names',
        description='PyPI에 등록된 모든 패키지 이름을 가져와 JSON 또는 TXT 파일로 저장하거나, 표준 출력으로 확인한다.'
    )
    parser.add_argument(
        '-f', '--format',
        choices=['json', 'txt'],
        default=None,
        help='출력 형식 (json 또는 txt). 지정하지 않으면 패키지 이름을 표준 출력으로 한 줄씩 찍는다.'
    )
    parser.add_argument(
        '-o', '--output',
        type=str,
        default=None,
        help='저장할 파일 경로. 형식을 지정하지 않으면 무시된다.'
    )
    parser.add_argument(
        '-t', '--timeout',
        type=int,
        default=30,
        help='HTTP 요청 타임아웃 (초). 기본값: 30'
    )
    parser.add_argument(
        '-v', '--verbose',
        action='store_true',
        help='상세 로그 출력 (디버그 모드)'
    )

    args = parser.parse_args()

    # 로깅 설정
    setup_logging(args.verbose)
    logger = logging.getLogger(__name__)

    try:
        # 패키지 이름 가져오기
        names = fetch_all_package_names(timeout=args.timeout)

        if not names:
            logger.warning("가져온 패키지가 없습니다.")
            return 0

    except KeyboardInterrupt:
        logger.info("\n사용자에 의해 중단되었습니다.")
        return 130  # 128 + SIGINT(2)
    except Exception as e:
        logger.error(f"패키지 이름을 가져오는 중 오류 발생: {e}")
        if args.verbose:
            logger.exception("상세 오류 정보:")
        return 1

    # 출력을 파일에 저장할지, 아니면 표준 출력할지 결정
    try:
        if args.format:
            if not args.output:
                logger.error("형식을 지정했으면 출력 파일 경로를 -o/--output 으로 꼭 지정해야 합니다.")
                return 1

            if args.format == 'json':
                save_as_json(names, args.output)
                print(f"모든 패키지 이름을 JSON으로 '{args.output}' 에 저장했습니다.")
            elif args.format == 'txt':
                save_as_txt(names, args.output)
                print(f"모든 패키지 이름을 TXT로 '{args.output}' 에 저장했습니다.")
        else:
            # 형식을 지정하지 않으면 한 줄씩 표준 출력
            for pkg in names:
                print(pkg)

        return 0

    except KeyboardInterrupt:
        logger.info("\n사용자에 의해 중단되었습니다.")
        return 130
    except Exception as e:
        logger.error(f"파일 저장 중 오류 발생: {e}")
        if args.verbose:
            logger.exception("상세 오류 정보:")
        return 1


if __name__ == '__main__':
    sys.exit(main())
