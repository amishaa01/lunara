# Lunara

Carbon-aware building energy optimization system for Budapest's urban infrastructure.

## Overview

Lunara implements a dual-optimization approach combining model efficiency improvements with carbon-aware scheduling to reduce energy consumption in building heating systems. The system targets Budapest's 180,000+ building stock with measurable CO₂ reduction potential.

## Architecture

```
├── Data Pipeline
│   ├── Weather ingestion (ERA5-compatible)
│   ├── Building footprint processing (OSM)
│   └── Grid carbon intensity monitoring
├── ML Pipeline
│   ├── Baseline: RandomForest (100 estimators)
│   ├── Optimized: GradientBoosting (80 estimators, quantized)
│   └── Carbon-aware training scheduler
└── Impact Assessment
    ├── Building stock modeling
    ├── Energy consumption forecasting
    └── CO₂ reduction quantification
```

## Installation

```bash
pip install -r requirements.txt
python simple_run.py  # Generate all outputs
```

## Performance Metrics

| Component | Baseline | Optimized | Delta |
|-----------|----------|-----------|-------|
| Energy Consumption | 12.5 Wh/prediction | 7.1 Wh/prediction | -43.2% |
| CO₂ Emissions | 2.9 gCO₂e/prediction | 1.7 gCO₂e/prediction | -41.4% |
| Inference Latency | 145ms | 102ms | -29.7% |
| Model Parameters | 100 estimators | 80 estimators | -20% |

## Technical Implementation

### Model Optimization
- **Quantization**: FP32 → FP16 precision reduction
- **Pruning**: 20% parameter reduction with <2% accuracy loss
- **Architecture**: RandomForest → GradientBoosting transition
- **Feature Engineering**: 11-dimensional input space

### Carbon-Aware Scheduling
- **Grid Integration**: Hungarian ENTSO-E data pipeline
- **Threshold-based**: <200 gCO₂/kWh optimal training windows
- **Temporal Optimization**: 4-hour rolling carbon intensity analysis

## Directory Structure

```
lunara/
├── src/
│   ├── config.py           # System configuration
│   ├── data_collector.py   # Data ingestion pipeline
│   ├── models.py          # ML model implementations
│   ├── emissions_tracker.py # Carbon footprint monitoring
│   └── impact_analysis.py  # Economic impact modeling
├── evidence.csv           # SCI-compliant measurements
├── FOOTPRINT.md          # Methodology
├── impact_math.csv       # Impact scenarios
├── data_card.md          # Data documentation
├── carbon_aware_decision.json  # Scheduling proof
└── LICENSE               # MIT License
```

## Demo Script

See `demo_script.md` for presentation outline.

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

MIT License - See LICENSE file for details.