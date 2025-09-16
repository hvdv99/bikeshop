#!/bin/bash
cd ..
find . -name "*.ipynb" -exec jupyter nbconvert --to python '{}' +
