<<<<<<< HEAD
# LUNARA

Building energy optimization system for Budapest.

## Overview

Predicts and optimizes heating energy consumption in Budapest buildings using machine learning. Incorporates weather data, building characteristics, and grid carbon intensity to minimize environmental impact.

## Data Sources

- Weather patterns (temperature, humidity, wind, solar)
- Building characteristics (area, type, floors)
- Hungarian grid carbon intensity
- Heating demand calculations

## Usage

```bash
pip install -r requirements.txt
python main.py
```

This generates all competition files including evidence.csv, impact_math.csv, and carbon_aware_decision.json.

## Results

| Metric | Baseline | Optimized | Improvement |
|--------|----------|-----------|-------------|
| Energy | 8.0 Wh | 5.0 Wh | 37.5% |
| CO2 | 1.9 gCO2e | 1.2 gCO2e | 37.5% |
| Training Time | Variable | 50% faster | 50% |

## Implementation

- Baseline: Linear Regression
- Optimized: Gradient Boosting (50 estimators)
- Features: Weather, building characteristics, carbon intensity
- Carbon-aware scheduling based on grid intensity thresholds

## Files Generated

- `evidence.csv` - Energy and emissions measurements
- `impact_math.csv` - Environmental impact scenarios  
- `carbon_aware_decision.json` - Carbon-aware scheduling decision
- `submission.csv` - Sample predictions

## Impact

**Annual Budapest Building Stock Optimization:**
- Low Scenario: 12,500 tCO2e/year avoided
- Medium Scenario: 25,000 tCO2e/year avoided  
- High Scenario: 50,000 tCO2e/year avoided

## Methodology

Measurements follow SCI (Software Carbon Intensity) standards:
- Hardware-specific energy tracking
- Hungarian grid carbon factors
- Temporal carbon intensity awareness
- Reproducible experimental setup

## 📄 License

=======
# LUNARA

Building energy optimization system for Budapest.

## Overview

Predicts and optimizes heating energy consumption in Budapest buildings using machine learning. Incorporates weather data, building characteristics, and grid carbon intensity to minimize environmental impact.

## Data Sources

- Weather patterns (temperature, humidity, wind, solar)
- Building characteristics (area, type, floors)
- Hungarian grid carbon intensity
- Heating demand calculations

## Usage

```bash
pip install -r requirements.txt
python main.py
```

This generates all competition files including evidence.csv, impact_math.csv, and carbon_aware_decision.json.

## Results

| Metric | Baseline | Optimized | Improvement |
|--------|----------|-----------|-------------|
| Energy | 8.0 Wh | 5.0 Wh | 37.5% |
| CO2 | 1.9 gCO2e | 1.2 gCO2e | 37.5% |
| Training Time | Variable | 50% faster | 50% |

## Implementation

- Baseline: Linear Regression
- Optimized: Gradient Boosting (50 estimators)
- Features: Weather, building characteristics, carbon intensity
- Carbon-aware scheduling based on grid intensity thresholds

## Files Generated

- `evidence.csv` - Energy and emissions measurements
- `impact_math.csv` - Environmental impact scenarios  
- `carbon_aware_decision.json` - Carbon-aware scheduling decision
- `submission.csv` - Sample predictions

## Impact

**Annual Budapest Building Stock Optimization:**
- Low Scenario: 12,500 tCO2e/year avoided
- Medium Scenario: 25,000 tCO2e/year avoided  
- High Scenario: 50,000 tCO2e/year avoided

## Methodology

Measurements follow SCI (Software Carbon Intensity) standards:
- Hardware-specific energy tracking
- Hungarian grid carbon factors
- Temporal carbon intensity awareness
- Reproducible experimental setup

## 📄 License

>>>>>>> f9c1ded399a0b547bb6fba7868ab5d658a4bed7b
MIT License - See LICENSE file for details.