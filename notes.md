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
