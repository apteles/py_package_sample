from setuptools import setup, find_packages

setup(
    name='py_package_sample',
    version='0.1.0',
    packages=find_packages(include=["py_package_sample", "py_package_sample.*"]),
    install_requires=[],
    author='Your Name',
    author_email='your.email@example.com',
    description='A short description of your package',
    url='https://github.com/apteles/py_package_sample',
)
