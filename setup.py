"""
WhisperJAV Test Stub - Setup Configuration

Minimal setup for testing the upgrade system.
"""

from setuptools import setup, find_packages

# Read version from __version__.py
version_file = {}
with open("whisperjav/__version__.py") as fp:
    exec(fp.read(), version_file)
__version__ = version_file['__version__']

setup(
    name="whisperjav",
    version=__version__,
    author="MeiZhong",
    description="WhisperJAV Test Stub (NOT FOR PRODUCTION USE)",
    long_description="This is a test stub for testing WhisperJAV's upgrade system.",
    long_description_content_type="text/markdown",
    url="https://github.com/meizhong986/whisperjav-test",
    license="MIT",
    packages=find_packages(),
    python_requires=">=3.9,<3.13",
    install_requires=[
        # Minimal dependencies - none required for stub
    ],
    entry_points={
        "console_scripts": [
            "whisperjav=whisperjav.main:main",
        ],
    },
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
    ],
)
