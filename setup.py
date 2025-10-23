from setuptools import setup, find_packages

setup(
    name='pypi_all_names',
    version='1.1.0',
    author='Jeong Gaon',
    author_email='gokirito12@gmail.com',
    description='Library to get all package names registered with PyPI at once!',
    long_description=open('README.md', encoding='utf-8').read(),
    long_description_content_type='text/markdown',
    url='https://github.com/gaon12/pypi_all_names',
    packages=find_packages(),
    install_requires=[
        'requests>=2.25.0',
        'beautifulsoup4>=4.9.0',
        'urllib3>=1.26.0',
    ],
    extras_require={
        'fast': ['lxml>=4.6.0'],  # 더 빠른 파싱을 위한 선택적 의존성
    },
    entry_points={
        'console_scripts': [
            'pypi-all-names = pypi_all_names.cli:main'
        ]
    },
    classifiers=[
        'Development Status :: 5 - Production/Stable',
        'Intended Audience :: Developers',
        'License :: OSI Approved :: MIT License',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.7',
        'Programming Language :: Python :: 3.8',
        'Programming Language :: Python :: 3.9',
        'Programming Language :: Python :: 3.10',
        'Programming Language :: Python :: 3.11',
        'Programming Language :: Python :: 3.12',
        'Operating System :: OS Independent',
        'Topic :: Software Development :: Libraries :: Python Modules',
        'Topic :: System :: Software Distribution',
    ],
    python_requires='>=3.7',
    license='MIT',
    keywords='pypi packages list scraper',
)
