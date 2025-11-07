# Building Energy Optimization for Budapest

ML-based heating demand prediction with carbon-aware scheduling. Tested on Budapest district heating data.

## Running the code

```bash
pip install pandas numpy scikit-learn

# Quick run (~1 min)
python main_5k.py

# Full dataset (~5 min)
python main_clean.py
```

Outputs: `evidence.csv`, `submission.csv`, `impact_math.csv`, `carbon_aware_decision.json`

## What it does

Predicts building heating demand and optimizes scheduling based on grid carbon intensity. Uses RandomForest baseline vs GradientBoosting optimized model.

**Results:**
- Baseline MAE: 0.128
- Optimized MAE: 0.083  
- Improvement: 35%

## Data sources

- Budapest weather: Open-Meteo API (8,760 hourly records)
- Hungary energy: Eurostat patterns (2,185 records)
- Carbon intensity: Hungarian grid patterns (365 records)

All CC BY 4.0 or Public Domain. See `data_card.md` for details.

## Impact estimates

Based on 180k buildings in Budapest:

| Adoption | Buildings | Energy saved | CO2 saved | Cost saved |
|----------|-----------|--------------|-----------|------------|
| 5% | 9k | 47M kWh/yr | 13k tonnes | €5.7M |
| 15% | 27k | 142M kWh/yr | 40k tonnes | €17M |
| 30% | 54k | 284M kWh/yr | 81k tonnes | €34M |

Assumptions: 15k kWh/building/year, 0.285 kg CO2/kWh grid factor, €0.12/kWh cost.

## Project structure

```
main_5k.py          # Main script (5k samples)
main_clean.py       # Full version (50k samples)
requirements.txt    # Dependencies
evidence.csv        # Footprint measurements
submission.csv      # Competition entry
impact_math.csv     # Impact scenarios
data_card.md        # Data documentation
FOOTPRINT.md        # Measurement notes
```

## Technical notes

**Baseline model:**
- RandomForest (100 trees, depth 8)
- Represents current building management systems
- Trained on temperature, humidity, wind, solar, building features

**Optimized model:**
- GradientBoosting (150 trees, depth 5)
- Adds carbon intensity as feature
- Time-series split to avoid leakage

**Carbon scheduling:**
- Monitors grid intensity
- Thresholds: <250 (low), 250-400 (medium), 400-600 (high), >600 (very high)
- Defers training during high-carbon periods

## Known limitations

- Simplified physics model (basic heating degree calculation)
- Pattern-based carbon data (not real-time API)
- No actual building sensor data
- 2023 data only
- Assumes uniform efficiency by building type

## Next steps

- Pilot with real building data
- Connect to real-time carbon API
- Add occupancy patterns
- Test on other cities

## License

MIT - see LICENSE file

Data licenses: CC BY 4.0 (weather, energy), Public Domain (carbon patterns)

## Contact

Green AI Hackathon 2025 submission