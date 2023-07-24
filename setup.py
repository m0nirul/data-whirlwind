from setuptools import setup, find_packages

setup(
    name='data-whirlwind',
    version='0.1.0',
    packages=find_packages(),
    install_requires=
    [
        'streamlit',
        'pandas',
        'plotly'
    ],
    entry_points={
        'console_scripts': [
            'data-whirlwind=main:main',
        ],
    },
)