from setuptools import find_packages, setup

setup(
    name="lab-inventory",
    version="1.0.0",
    packages=find_packages(),
    entry_points={"paste.app_factory": ["main = lab_inventory:main"]},
)
