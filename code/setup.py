from setuptools import setup


setup(name='thinkstats2',
      version='1.0',
      description="Library code for Think Stats, 2nd Edition packaged",
      author='Allen Downey',
      license="GPLv3",
      py_modules=['thinkstats2', 'thinkplot'],
      url='https://github.com/AllenDowney/ThinkStats2',
      python_requires='>=3.10',
      install_requires=[
          'matplotlib>=3.9,<4',
          'numpy>=1.26.4,<3',
          'pandas>=2.2.3,<3',
          'scipy>=1.15.3,<2',
          ],
      )
