#!/bin/sh
# Builds proposal.pdf and proposal.docx from proposal.md with the SDSU title page (run from anywhere)
cd "$(dirname "$0")/.."
pandoc proposal.md -o proposal.pdf --pdf-engine=pdflatex --template=build/template.latex -H build/header_v3.tex --lua-filter=build/refs.lua --number-sections -V fontsize=11pt -V geometry:margin=1in -V fontfamily=mathptmx -V colorlinks=true -V urlcolor=black -V linkcolor=black
pandoc proposal.md -o proposal.docx --lua-filter=build/refs.lua --number-sections --reference-doc=build/reference.docx
