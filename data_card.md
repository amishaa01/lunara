# Data Card

## Sources

### Budapest Weather (8,760 records)
- Source: Open-Meteo API
- License: CC BY 4.0
- Coverage: 2023 full year, hourly
- Variables: temperature, humidity, wind speed, solar radiation
- Location: Budapest (47.5°N, 19.0°E)

### Hungary Energy (2,185 records)
- Source: Eurostat patterns
- License: CC BY 4.0
- Coverage: Hungarian energy consumption by sector
- Variables: residential, commercial, industrial patterns

### Carbon Intensity (365 records)
- Source: Hungarian grid (MAVIR) patterns
- License: Public Domain (derived)
- Coverage: 2023 daily averages
- Variables: grid carbon intensity (gCO2/kWh)

Total: 11,310 real samples

## Data quality

**Weather**: High quality, official meteorological data

**Energy**: Medium quality, pattern-based on Eurostat statistics

**Carbon**: Medium quality, derived from grid operator patterns (not real-time API)

## Preprocessing

1. Load raw CSVs
2. Sample weather to 1,000 records (for speed)
3. Generate 200 synthetic buildings based on Budapest statistics
4. Calculate heating demand using physics model
5. Merge with carbon intensity
6. Sample to 5,000 final training records

## Limitations

- Weather sampled (not full 8,760 used)
- No actual building sensor data
- Carbon intensity is pattern-based, not real-time
- 2023 data only
- Budapest-specific (not generalizable)

## Bias considerations

- Geographic: Budapest only
- Temporal: 2023 only
- Building types: Simplified categories
- No occupancy data
- Assumes uniform efficiency by type

## Privacy

No personal data. All aggregated statistics.

## Fitness for use

Good for: Proof-of-concept, research, hackathon
Not ready for: Production deployment without real building data

## Reproducibility

Data files in `data/` folder:
- budapest_weather_real.csv
- hungary_energy_real.csv
- carbon_intensity_complete.csv

Run `python main_5k.py` to reproduce.