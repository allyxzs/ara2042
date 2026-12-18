.PHONY: test demo grafico serve assets check clean
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara2042 demo
grafico:
	./bin/ara2042 grafico assets/grafico.svg
serve:
	./bin/ara2042 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara2042 grafico /tmp/ara2042-grafico-check.svg
	diff assets/grafico.svg /tmp/ara2042-grafico-check.svg
	./bin/ara2042 demo > /dev/null
	./bin/ara2042 design exemplo/items.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
