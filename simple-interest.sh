#!/bin/bash
# Simple Interest Calculator
# Formula: Simple Interest = (Principal * Rate * Time) / 100

echo "=== Simple Interest Calculator ==="

read -r -p "Enter principal amount: " principal
read -r -p "Enter annual rate of interest (%): " rate
read -r -p "Enter time period (in years): " time

# Accept non-negative decimal numbers for all three inputs.
number_pattern='^([0-9]+([.][0-9]*)?|[.][0-9]+)$'
for input in "$principal" "$rate" "$time"; do
    if [[ ! $input =~ $number_pattern ]]; then
        echo "Error: Please enter valid non-negative numbers."
        exit 1
    fi
done

awk -v p="$principal" -v r="$rate" -v t="$time" 'BEGIN {
    interest = (p * r * t) / 100
    printf "Simple Interest: %.2f\n", interest
    printf "Total Amount: %.2f\n", p + interest
}'
