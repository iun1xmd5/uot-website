.PHONY: build test preview clean deploy-check lint serve

serve:
	python3 -m http.server 8000 -d _site

build:
	python3 build.py

test:
	python3 -m pytest

preview: build
	@echo "→ http://localhost:8000"
	@cd _site && python3 -m http.server 8000

clean:
	rm -rf _site

deploy-check: build test
	@echo "✓ ready to tag a release"

lint:
	detect-secrets scan --baseline .secrets.baseline
