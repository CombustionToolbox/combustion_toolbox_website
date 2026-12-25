# Combustion Toolbox website

[![Documentation](https://readthedocs.org/projects/combustion-toolbox-website/badge/?version=latest)](https://combustion-toolbox-website.readthedocs.io/en/latest/?badge=latest)

The source code of Combustion Toolbox is in its own [repository](https://github.com/AlbertoCuadra/combustion_toolbox). This repository is used to build the website and the documentation of the project, see https://combustion-toolbox-website.readthedocs.io/ .

## Getting started
```terminal
git submodule update --init --recursive
pip install -r docs/requirements.txt
```

To build it locally
```terminal
pip install sphinx-autobuild
sphinx-autobuild docs/source docs/build/html
```

To build the PDF manual locally, install a TeX distribution with pdfLaTeX and latexmk, then run from the repository root

```terminal
make -C docs latexpdf
```

The manual is written to `docs/build/latex/combustiontoolbox.pdf`. For figures shared between HTML and PDF, keep matching SVG and PDF files under `docs/source/_static/img` and use `/_static/img/name.*` in the figure directive. Sphinx selects the appropriate format for each builder.
