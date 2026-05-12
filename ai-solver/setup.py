from setuptools import setup, find_packages

setup(
    name="ai-solver",
    version="0.1",
    packages=find_packages(),
    install_requires=[
        "groq"
    ],
    entry_points={
        "console_scripts": [
            "ai-solver=ai_solver.cli:run"
        ]
    }
)