#!/bin/bash

# Run the Restaurant Staff Tips Calculator

# Use the provided CSV file or the default file
input_file="${1:-employees.csv}"

# Check if the input file exists
if [ ! -f "$input_file" ]; then
    echo "Error: Input file not found."
    exit 1
fi

# Execute the Python program
python3 tips_calculator.py "$input_file"

