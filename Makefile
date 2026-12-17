.PHONY: build test demo grafico serve assets check clean
build:
	./bin/ara1390 --version
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1390 demo
grafico:
	./bin/ara1390 grafico assets/grafico.svg
serve:
	./bin/ara1390 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1390 grafico grafico-check.svg
	diff assets/grafico.svg grafico-check.svg
	rm -f grafico-check.svg
	./bin/ara1390 demo > /dev/null
	./bin/ara1390 curate exemplo/cenarios.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
