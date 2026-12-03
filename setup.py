# Copyright 2026 The RLinf Authors.
# SPDX-License-Identifier: Apache-2.0

"""Compatibility entrypoint for ROS environments using pre-PEP621 setuptools.

Keep the metadata in sync with pyproject.toml.
"""

from setuptools import find_packages, setup

setup(
    name="RLinf-dexterous-hands",
    version="0.2.0",
    python_requires=">=3.10",
    packages=find_packages(include=["rlinf_dexhand*"]),
    package_data={
        "rlinf_dexhand": [
            "configs/*.yaml",
            "configs/calibrations/*.yaml",
            "glove/psi_glove_driver/*.yaml",
        ]
    },
    install_requires=["numpy", "pyserial", "pyyaml"],
    extras_require={
        "glove": ["pyyaml"],
        "aoyi": ["pymodbus==2.5.3"],
        "all": ["pymodbus==2.5.3"],
        "test": ["pytest"],
    },
)
