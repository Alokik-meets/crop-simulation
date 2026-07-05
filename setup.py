from setuptools import setup, find_packages

setup(
    name="crop_simulation",
    version="0.1.0",
    description="A crop growth simulation with a physics engine, irrigation strategies, and a simulation runner.",
    package_dir={"": "src"},
    packages=find_packages(where="src"),
    install_requires=[
        "numpy>=1.24",
        "pandas>=2.0",
        "pyyaml>=6.0",
        "matplotlib>=3.7",
    ],
    python_requires=">=3.9",
    entry_points={
        "console_scripts": [
            "crop-simulate=crop_simulation.simulation.runner:main",
        ],
    },
)
