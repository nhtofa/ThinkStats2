### Thanks for Your Help!

Contributing is so kind of you. In ThinkStats2, all contributions, bug reports, bug
fixes, documentation improvements, enhancements and ideas are welcome.

The [GitHub "issues" tab](https://github.com/AllenDowney/ThinkStats2/issues)
contains some issues labeled "first PR". Those are open issues that would be a
good quick way to get started. Browse them to see if you want to get started on
one.

#### Bug Reports

  - Please include a short but detailed, self-contained Python snippet or
    explanation for reproducing the problem.

  - Explain what the expected behavior was, and what you saw instead.

##### Set up the development environment

Use Python 3.10 or later and install the exercise dependencies in a virtual environment. From the repository root, run:

```sh
python -m venv .venv
. .venv/bin/activate
python -m pip install -r code/requirements.txt
```

On Windows, activate the environment with `.venv\Scripts\activate`.

##### Run the tests

From the `code` directory, run `python -m unittest discover -p "*_test.py"`.
For headless runs, set the environment variable `MPLBACKEND` to `Agg`.

##### Pull Requests

  - **Make sure the test suite passes** on your computer. To do so, use the unittest command above in the code directory.
  - Please reference relevant Github issues in your commit message using `GH1234`
    or `#1234`.
  - Keep style fixes to a separate commit to make your PR more readable.
  - Docstrings ideally follow the [sphinx autodoc](https://pythonhosted.org/an_example_pypi_project/sphinx.html#function-definitions)
  - Write tests.
  - When you start working on a PR, start by creating a new branch pointing at the latest
    commit on github master.
  - The ThinkStats2 copyright policy is detailed in the ThinkStats2 [LICENSE](https://github.com/AllenDowney/ThinkStats2/blob/master/LICENSE).

#### More developer docs

* We are working on it.

#### Meta
Note, this contributing file was adapted from the one at the
[pyrk](https://github.com/pyrk/pyrk) repo which was adapted from
the one at the [pandas](https://github.com/pydata/pandas) repo.
Thanks pyrk and pandas!
