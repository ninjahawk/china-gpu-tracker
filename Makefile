# Regenerates every number and figure in README.md from public sources.
PY ?= python3

all: fetch extract reproduce census model audit figures check

fetch:      ; $(PY) src/fetch.py
extract:    ; $(PY) src/extract.py
reproduce:  ; $(PY) src/reproduce.py
census:     ; $(PY) src/census_github.py
model:      ; $(PY) src/model.py
audit:      ; $(PY) src/audit.py
figures:    ; $(PY) src/figures.py
check:      ; $(PY) src/check_readme.py

# re-query GitHub search instead of using the stored responses (~15 min, rate-limited)
refresh:    ; $(PY) src/fetch.py --refresh && $(PY) src/census_github.py --refresh

.PHONY: all fetch extract reproduce census model audit figures check refresh
