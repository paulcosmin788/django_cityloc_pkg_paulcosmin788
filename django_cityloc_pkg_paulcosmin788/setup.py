from setuptools import setup
from pathlib import Path

# put the contents of your README file into the long_description
this_directory = Path(__file__).parent
long_description = (this_directory / "README.rst").read_text(encoding="utf-8")

setup(
    long_description=long_description,
    long_description_content_type="text/x-rst"
)