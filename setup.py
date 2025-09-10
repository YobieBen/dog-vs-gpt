"""
Setup configuration for Dog vs GPT Benchmark Suite
Author: Yobie Benjamin
"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="dog-vs-gpt",
    version="1.0.0",
    author="Yobie Benjamin",
    author_email="yobie@ieee.org",
    description="Cognitive benchmarks proving your dog is smarter than GPT-5",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yobieben/dog-vs-gpt",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
        "Topic :: Scientific/Engineering :: Cognitive Science",
    ],
    python_requires=">=3.8",
    install_requires=[
        "openai>=1.0.0",
        "pyyaml>=6.0",
        "numpy>=1.24.0",
        "pandas>=2.0.0",
    ],
)