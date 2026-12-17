.PHONY: build test demo grafico serve assets check clean
build:
	python3 -m compileall -q src
	./bin/ara1274 --version
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1274 demo
grafico:
	./bin/ara1274 grafico assets/grafico.svg
serve:
	./bin/ara1274 serve
assets:
	python3 tools/make_assets.py
check: build test
	./bin/ara1274 grafico /tmp/ara1274-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1274-grafico-check.svg
	./bin/ara1274 demo > /dev/null
	./bin/ara1274 simulate exemplo/scenarios.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
