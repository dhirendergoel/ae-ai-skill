"""Setuptools build script for ae-ai-skill."""

from pathlib import Path
from setuptools import find_packages, setup

ROOT = Path(__file__).parent
README = (ROOT / "README.md").read_text(encoding="utf-8") if (ROOT / "README.md").exists() else ""

CORE_REQUIREMENTS = [
    "numpy>=1.24.0",
    "opencv-python>=4.8.0",
    "pillow>=10.0.0",
    "scipy>=1.11.0",
    "librosa>=0.10.0",
    "pydub>=0.25.1",
    "moviepy>=1.0.3",
    "imageio-ffmpeg>=0.4.9",
    "tqdm>=4.66.0",
    "PyYAML>=6.0.1",
    'audioop-lts>=0.2.1; python_version >= "3.13"',
]

EXTRAS_REQUIRE = {
    "ml": [
        "torch>=2.1.0",
        "torchaudio>=2.1.0",
        "silero-vad>=5.1",
        "webrtcvad-wheels>=2.0.14",
        "openai-whisper>=20231117",
    ],
    "dev": [
        "pytest>=7.4.0",
        "pytest-cov>=4.1.0",
        "ruff>=0.4.0",
    ],
}
EXTRAS_REQUIRE["all"] = EXTRAS_REQUIRE["ml"] + EXTRAS_REQUIRE["dev"]

setup(
    name="ae-ai-skill",
    version="1.0.0",
    description=(
        "Universal AI skill and autonomous Python/FFmpeg/ExtendScript engine "
        "that replicates Adobe After Effects workflows across all major AI platforms."
    ),
    long_description=README,
    long_description_content_type="text/markdown",
    author="AE-AI Skill Contributors",
    license="MIT",
    url="https://github.com/ae-ai-skill/ae-ai-skill",
    python_requires=">=3.10",
    packages=find_packages(include=["scripts", "scripts.*"]),
    include_package_data=True,
    install_requires=CORE_REQUIREMENTS,
    extras_require=EXTRAS_REQUIRE,
    entry_points={
        "console_scripts": [
            "ae-ai=scripts.ae_ai_cli:main",
        ],
    },
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Intended Audience :: Developers",
        "Intended Audience :: End Users/Desktop",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Topic :: Multimedia :: Video",
        "Topic :: Multimedia :: Sound/Audio",
        "Topic :: Scientific/Engineering :: Image Processing",
    ],
    keywords=[
        "after-effects",
        "video-editing",
        "motion-graphics",
        "ffmpeg",
        "silence-removal",
        "vfx",
        "ai-skill",
        "extendscript",
    ],
)
