# Minimal makefile for Sphinx documentation
#

# You can set these variables from the command line, and also
# from the environment for the first two.
SPHINXOPTS    = --keep-going
SPHINXBUILD   = sphinx-build
SPHINXPROJ    = sphinxcontrib-matlabdomain
SOURCEDIR     = source
BUILDDIR      = build

# IMAGEDIRS can be a list of directories that contain SVG files and are relative to the SOURCEDIR
IMAGEDIRS      = _static/img _static/img/cuadra2022

# SVG to PDF conversion
SVG2PDF       = inkscape

# Put it first so that "make" without argument is like "make help".
help:
	@$(SPHINXBUILD) -M help "$(SOURCEDIR)" "$(BUILDDIR)" $(SPHINXOPTS) $(O)

.PHONY: help Makefile images

# Catch-all target: route all unknown targets to Sphinx using the new
# "make mode" option.  $(O) is meant as a shortcut for $(SPHINXOPTS).
%: Makefile
	@$(SPHINXBUILD) -M $@ "$(SOURCEDIR)" "$(BUILDDIR)" $(SPHINXOPTS) $(O)

# Optional conversion for maintainers. Normal builds use the checked-in PDFs.
SVGs := $(foreach dir,$(IMAGEDIRS),$(wildcard $(SOURCEDIR)/$(dir)/*.svg))
images: $(SVGs:.svg=.pdf)

# Keep the Sphinx catch-all rule from treating SVG prerequisites as builders.
$(SVGs): ;

%.pdf: %.svg
	$(SVG2PDF) "$<" --export-filename="$@"
