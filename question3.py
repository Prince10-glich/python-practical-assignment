baselineLoad = 2500
growthFactor = 2
scalingCycles = 5

growthScale = growthFactor ** scalingCycles
finalLoad = baselineLoad * growthScale

print(f"Growth scale factor (2^5): {growthScale}")
print(f"Projected load after {scalingCycles} cycles: {finalLoad} requests per minute")