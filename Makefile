CXX ?= g++
PY ?= python3
export PYTHONPATH := src
CERTS := data/certificates

all: test verify bounds small            ## every check (no LaTeX needed)
test:
	$(PY) tests/test_rph.py
verify: bin/verify                       ## two independent verifiers
	$(PY) -m rph verify $(CERTS)/*.txt
	for f in $(CERTS)/*.txt; do ./bin/verify $$f || exit 1; done
bounds:
	$(PY) -m rph bounds
small: bin/small_values                  ## R(k;3), k = 1,2,3
	for k in 1 2 3; do ./bin/small_values $$k | tail -n 2; done
bin/%: cpp/%.cpp
	mkdir -p bin && $(CXX) -O3 -std=c++17 $< -o $@
reproduce: bin/search                    ## regenerate the certificates (minutes)
	cd bin && ./search 43 3600 11 ../$(CERTS)/good_4_42.txt 42 && cmp col43.txt ../$(CERTS)/good_4_43.txt
	cd bin && ./search 44 3600 22 ../$(CERTS)/good_4_43.txt 43 && cmp col44.txt ../$(CERTS)/good_4_44.txt
figures:                                 ## needs numpy, matplotlib
	$(PY) scripts/figures.py
paper:                                   ## needs a LaTeX distribution
	cd paper && latexmk -pdf paper.tex note.tex
checksums:
	sha256sum -c MANIFEST.sha256
clean:
	rm -rf bin && cd paper && latexmk -c paper.tex note.tex
.PHONY: all test verify bounds small reproduce figures paper checksums clean
