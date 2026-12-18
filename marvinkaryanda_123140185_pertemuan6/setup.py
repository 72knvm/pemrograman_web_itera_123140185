from setuptools import find_packages, setup

setup(
    name="pyramid-mahasiswa",
    version="1.0.0",
    packages=find_packages(),
    entry_points={"paste.app_factory": ["main = pyramid_mahasiswa:main"]},
)
