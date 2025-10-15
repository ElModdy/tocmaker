from setuptools import setup

setup(
    name='tocmaker',
    version='0.1.0',
    py_modules=['tocmaker'],
    entry_points={
        'console_scripts': [
            'tocmaker = tocmaker:main',
        ],
    },
)
