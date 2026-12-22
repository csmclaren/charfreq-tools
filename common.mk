.DELETE_ON_ERROR:

.PHONY: clean-input clean-output input-dir output-dir

clean-input:
	rm -fr input

clean-output:
	rm -fr output

input-dir:
	@mkdir -p input

output-dir:
	@mkdir -p output
