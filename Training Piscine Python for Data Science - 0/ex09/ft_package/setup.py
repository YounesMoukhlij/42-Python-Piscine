import setuptools


with open("README.md", "r", encoding = "utf-8") as fh:
    long_description = fh.read()

setuptools.setup(
    name = "ft_package",
    version = "0.0.1",
    author = "YounesMoukhlij",
    author_email = "YounesMoukhlij@example.com",
    description = "Add, multiply, check parity or count occurrences in a list",
    long_description = long_description,
    long_description_content_type = "text/markdown",
    url = "https://github.com/younesmoukhlij/ft_package",
    project_urls = {
        "Bug Tracker": "https://github.com/younesmoukhlij/ft_package/issues",
    },
    classifiers = [
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    package_dir = {"": "src"},
    packages = setuptools.find_packages(where="src"),
    python_requires = ">=3.6"
)