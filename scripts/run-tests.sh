#!/bin/sh
# Runs the unit tests of every part.
set -e
python3 -m unittest discover -s part-02-prompts
python3 -m unittest discover -s part-03-explain-test-review
python3 -m unittest discover -s part-04-instruction-files/example-project
