from setuptools import setup, find_packages


setup(
    name="algorithmic-trading-system",
    version="0.1.0",
    description="Institutional-style algorithmic trading framework",
    author="Moses Martin Njuguna Gikonyo",
    author_email="mosesmartin1.618@gmail.com",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    install_requires=[
        "pandas",
        "numpy",
        "scipy",
        "requests",
        "yfinance",
        "python-dotenv",
        "pyyaml",
        "arch",
        "statsmodels",
        "matplotlib",
        "scikit-learn"
    ],
    extras_require={
        "dev": [
            "pytest",
            "black",
            "flake8"
        ]
    },
    python_requires=">=3.9",
)