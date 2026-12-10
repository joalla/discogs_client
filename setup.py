#!/usr/bin/env python

from setuptools import setup

setup(
        name='python3-discogs-client',
        version='2.10',
        description='Python API client for Discogs',
        python_requires='>=3.11',
        license_expression='BSD-2-Clause-Views',
        long_description='This is an active fork of the official "Discogs API client for Python", which was deprecated by discogs.com as of June 2020. We think it is a very useful Python module and decided to continue maintaining it. Please visit: https://github.com/joalla/discogs_client for more information.',
        url='https://github.com/joalla/discogs_client',
        author='joalla',
        author_email='jt@peek-a-boo.at',
        test_suite='discogs_client.tests',
        classifiers=[
            'Development Status :: 5 - Production/Stable',
            'Environment :: Console',
            'Natural Language :: English',
            'Operating System :: OS Independent',
            'Programming Language :: Python',
            'Programming Language :: Python :: 3.11',
            'Programming Language :: Python :: 3.12',
            'Programming Language :: Python :: 3.13',
            'Programming Language :: Python :: 3.14',
            'Topic :: Database :: Front-Ends',
            'Topic :: Software Development :: Libraries :: Python Modules',
            ],
        install_requires=[
            'requests',
            'oauthlib',
            'python-dateutil',
            ],
        packages=[
            'discogs_client',
            ],
       extras_require={
           "docs": [
               "sphinx",
               "pydata-sphinx-theme",
               "myst-parser",
           ],
       }
)
