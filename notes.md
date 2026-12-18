## Day 1
In src/fieldcheck/core.py, place breakpoint() in summarize just before the calculation of its count. Run the same command. Use l to see nearby code, p with your variable names to inspect the values, and n to step through the calculation. Record an observation that explains the mismatch. Continue with c. Debugger commands belong at (Pdb), not in the shell.

Print logging information through cli.py, logger.info() etc.

## Day 2

### Testing

* Fixtures
* tmp_path -> to store tests results temporarily
* yield
*mocking: creatnga fake object that behaves like a more complex object for testing purposes: my software relies on ext. database. If test runs in CI/CD pipeline I do not want  to access external database everytime, but testing needs to have whatev. methods. and charact. the database has. Mocking in Python is easy. I other pl is a nightmare. Use "magic mock object". When you try to use it whatever... let's try it out.
```
>>> from unittest.mock import MagicMock
>>> s= MagicMock()
>>> s.read(10)
<MagicMock name='mock.read()' id='139840893619520'>
>>> s.read.return_value=20
>>> s.read(10)
20
```
Advanced topic, just know that it exists. **MagicMock**
Sometimes your functins rely on random numbers. You can not test against not det. behav. function. Solution is setting the seed to value before testing not det. functions. You should not have stoc. code in your testing. DO not rely on ranges, ranges are very weak (?)

Running automated CI/CD runners, deidcated server for CI/CD pipelines. Much simpler to do that on GitLab.

Tests should be run after every commit. Automitc test runs rely on CI/CD pipelines. They comprehend two parts. 1. TRIGGER: ... 2. ...

Automatic documentation, should be run after every commit. Special trigger to trigger something else on a release base.

Linters scan SC for various issues that are not runtime issues, like syntax erros or unused import (they are called static checks, they do not need the code to be run)

Test coverage. Some projects like to put badge 70 % 80 % test coverage.

How does this work in practice? After a trigger, docker container is initiated.

Popular linter is _russ_:

` uv run --locked ruff format --check `

Docstrings: NumPy format e.g., through pdoc