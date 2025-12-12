from setuptools import setup, find_packages

setup(
    name="stringformatter",
    version="0.1.0",
    packages=find_packages(),
    python_requires=">=3.7",
    author="StringFormatter Contributors",
    description="A string formatting utility library",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    license="MIT",
)

