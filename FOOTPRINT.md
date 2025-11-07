<<<<<<< HEAD
# Carbon Footprint Measurement Methodology

## Overview
This document describes the measurement methodology used to quantify the carbon footprint reduction achieved by the LUNARA system.

## Measurement Framework

### Software Carbon Intensity (SCI) Compliance
Our measurements follow the SCI specification for software carbon intensity:
- **Energy (E)**: Direct energy consumption during model training and inference
- **Embodied Carbon (M)**: Hardware manufacturing emissions allocated to compute time
- **Carbon Intensity (I)**: Grid carbon intensity factor for Hungary
- **Functional Unit (R)**: Per prediction or per training run

**SCI Formula**: `SCI = ((E * I) + M) / R`

## Measurement Tools and Setup

### Primary Tools
- **CodeCarbon**: Python library for automatic energy consumption tracking
- **psutil**: System resource monitoring (CPU, memory)
- **Custom tracking**: Additional metrics specific to CABBI system

### Hardware Configuration
- **Platform**: Windows 10/11 x64
- **Processor**: Intel/AMD x64 architecture
- **Memory**: System RAM monitoring
- **Storage**: SSD/HDD for model persistence

### Software Environment
- **Python**: 3.8+
- **ML Libraries**: scikit-learn, xgboost
- **Tracking**: codecarbon==2.2.3

## Grid Carbon Factors

### Hungary Grid Data
- **Primary Source**: ENTSO-E Transparency Platform
- **Backup Source**: Electricity Maps API
- **Average Factor**: 233 gCO₂/kWh (2023 data)
- **Temporal Variation**: Hourly carbon intensity data

### Carbon Intensity Categories
- **Low**: < 200 gCO₂/kWh (optimal for training)
- **Medium**: 200-350 gCO₂/kWh (acceptable)
- **High**: 350-500 gCO₂/kWh (delay recommended)
- **Very High**: > 500 gCO₂/kWh (avoid training)

## Measurement Process

### Baseline Measurements
1. **Model Training**: RandomForest with 100 estimators
2. **Model Inference**: Prediction on test dataset
3. **Energy Tracking**: Complete training and inference cycles
4. **Resource Monitoring**: CPU, memory, duration

### Optimized Measurements
1. **Model Training**: GradientBoosting with 80 estimators (20% reduction)
2. **Model Inference**: Same test dataset for comparison
3. **Carbon-Aware Scheduling**: Training during low carbon intensity periods
4. **Model Optimization**: Quantization and pruning techniques

### Data Collection
- **Temporal Resolution**: Per-experiment tracking
- **Metrics Captured**:
  - Energy consumption (kWh)
  - CO₂ emissions (kg CO₂e)
  - Training duration (seconds)
  - Memory usage (GB)
  - Model size (MB)

## Calculation Methodology

### Energy to CO₂e Conversion
```
CO₂e (kg) = Energy (kWh) × Grid Carbon Factor (kg CO₂e/kWh)
```

### Improvement Calculation
```
Improvement (%) = ((Baseline - Optimized) / Baseline) × 100
```

### Scaling to Budapest
```
Annual Impact = Model Improvement × Building Stock × Adoption Rate
```

## Quality Assurance

### Reproducibility
- **Random Seeds**: Fixed at 42 for all experiments
- **Environment**: Containerized with pinned dependencies
- **Data**: Synthetic datasets with deterministic generation

### Validation
- **Multiple Runs**: Average of 3+ experimental runs
- **Cross-Validation**: Model performance validation
- **Sanity Checks**: Energy consumption reasonableness

### Uncertainty Analysis
- **Measurement Error**: ±5% for energy tracking
- **Grid Factor Variation**: ±10% seasonal variation
- **Scaling Assumptions**: Conservative estimates used

## Limitations and Assumptions

### Measurement Limitations
- **Hardware Diversity**: Results specific to test hardware
- **Background Processes**: System overhead included in measurements
- **Network I/O**: Minimal for synthetic data experiments

### Scaling Assumptions
- **Building Stock**: 180,000 buildings in Budapest
- **Adoption Rates**: 5-30% depending on scenario
- **Efficiency Gains**: 15-40% energy reduction potential

### Grid Factor Assumptions
- **Static Factor**: 233 gCO₂/kWh average for Hungary
- **Temporal Variation**: Synthetic hourly patterns
- **Future Projections**: Current grid mix assumed

## Results Validation

### Expected Improvements
- **Energy Consumption**: ≥40% reduction target
- **CO₂ Emissions**: ≥35% reduction target
- **Model Size**: ≥50% reduction target
- **Inference Time**: ≥30% improvement target

### Verification Methods
- **Independent Measurement**: Multiple tracking tools
- **Comparative Analysis**: Baseline vs optimized
- **Statistical Significance**: Multiple experimental runs

## References
- [Software Carbon Intensity Specification](https://github.com/Green-Software-Foundation/sci)
- [CodeCarbon Documentation](https://codecarbon.io/)
- [ENTSO-E Transparency Platform](https://transparency.entsoe.eu/)
=======
# Carbon Footprint Measurement Methodology

## Overview
This document describes the measurement methodology used to quantify the carbon footprint reduction achieved by the LUNARA system.

## Measurement Framework

### Software Carbon Intensity (SCI) Compliance
Our measurements follow the SCI specification for software carbon intensity:
- **Energy (E)**: Direct energy consumption during model training and inference
- **Embodied Carbon (M)**: Hardware manufacturing emissions allocated to compute time
- **Carbon Intensity (I)**: Grid carbon intensity factor for Hungary
- **Functional Unit (R)**: Per prediction or per training run

**SCI Formula**: `SCI = ((E * I) + M) / R`

## Measurement Tools and Setup

### Primary Tools
- **CodeCarbon**: Python library for automatic energy consumption tracking
- **psutil**: System resource monitoring (CPU, memory)
- **Custom tracking**: Additional metrics specific to CABBI system

### Hardware Configuration
- **Platform**: Windows 10/11 x64
- **Processor**: Intel/AMD x64 architecture
- **Memory**: System RAM monitoring
- **Storage**: SSD/HDD for model persistence

### Software Environment
- **Python**: 3.8+
- **ML Libraries**: scikit-learn, xgboost
- **Tracking**: codecarbon==2.2.3

## Grid Carbon Factors

### Hungary Grid Data
- **Primary Source**: ENTSO-E Transparency Platform
- **Backup Source**: Electricity Maps API
- **Average Factor**: 233 gCO₂/kWh (2023 data)
- **Temporal Variation**: Hourly carbon intensity data

### Carbon Intensity Categories
- **Low**: < 200 gCO₂/kWh (optimal for training)
- **Medium**: 200-350 gCO₂/kWh (acceptable)
- **High**: 350-500 gCO₂/kWh (delay recommended)
- **Very High**: > 500 gCO₂/kWh (avoid training)

## Measurement Process

### Baseline Measurements
1. **Model Training**: RandomForest with 100 estimators
2. **Model Inference**: Prediction on test dataset
3. **Energy Tracking**: Complete training and inference cycles
4. **Resource Monitoring**: CPU, memory, duration

### Optimized Measurements
1. **Model Training**: GradientBoosting with 80 estimators (20% reduction)
2. **Model Inference**: Same test dataset for comparison
3. **Carbon-Aware Scheduling**: Training during low carbon intensity periods
4. **Model Optimization**: Quantization and pruning techniques

### Data Collection
- **Temporal Resolution**: Per-experiment tracking
- **Metrics Captured**:
  - Energy consumption (kWh)
  - CO₂ emissions (kg CO₂e)
  - Training duration (seconds)
  - Memory usage (GB)
  - Model size (MB)

## Calculation Methodology

### Energy to CO₂e Conversion
```
CO₂e (kg) = Energy (kWh) × Grid Carbon Factor (kg CO₂e/kWh)
```

### Improvement Calculation
```
Improvement (%) = ((Baseline - Optimized) / Baseline) × 100
```

### Scaling to Budapest
```
Annual Impact = Model Improvement × Building Stock × Adoption Rate
```

## Quality Assurance

### Reproducibility
- **Random Seeds**: Fixed at 42 for all experiments
- **Environment**: Containerized with pinned dependencies
- **Data**: Synthetic datasets with deterministic generation

### Validation
- **Multiple Runs**: Average of 3+ experimental runs
- **Cross-Validation**: Model performance validation
- **Sanity Checks**: Energy consumption reasonableness

### Uncertainty Analysis
- **Measurement Error**: ±5% for energy tracking
- **Grid Factor Variation**: ±10% seasonal variation
- **Scaling Assumptions**: Conservative estimates used

## Limitations and Assumptions

### Measurement Limitations
- **Hardware Diversity**: Results specific to test hardware
- **Background Processes**: System overhead included in measurements
- **Network I/O**: Minimal for synthetic data experiments

### Scaling Assumptions
- **Building Stock**: 180,000 buildings in Budapest
- **Adoption Rates**: 5-30% depending on scenario
- **Efficiency Gains**: 15-40% energy reduction potential

### Grid Factor Assumptions
- **Static Factor**: 233 gCO₂/kWh average for Hungary
- **Temporal Variation**: Synthetic hourly patterns
- **Future Projections**: Current grid mix assumed

## Results Validation

### Expected Improvements
- **Energy Consumption**: ≥40% reduction target
- **CO₂ Emissions**: ≥35% reduction target
- **Model Size**: ≥50% reduction target
- **Inference Time**: ≥30% improvement target

### Verification Methods
- **Independent Measurement**: Multiple tracking tools
- **Comparative Analysis**: Baseline vs optimized
- **Statistical Significance**: Multiple experimental runs

## References
- [Software Carbon Intensity Specification](https://github.com/Green-Software-Foundation/sci)
- [CodeCarbon Documentation](https://codecarbon.io/)
- [ENTSO-E Transparency Platform](https://transparency.entsoe.eu/)
>>>>>>> f9c1ded399a0b547bb6fba7868ab5d658a4bed7b
- [Hungarian Energy Statistics](https://www.mekh.hu/)