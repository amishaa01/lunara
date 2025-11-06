# Data Card: Lunara Budapest Building Dataset

## Dataset Overview

**Dataset Name**: Lunara Budapest Building Intelligence Dataset  
**Version**: 1.0  
**Created**: November 2025  
**Purpose**: Building energy optimization for carbon-aware AI system  

## Data Sources and Composition

### Primary Data Sources

#### 1. Weather Data (Synthetic ERA5-based)
- **Source**: Synthetic data based on ERA5 reanalysis patterns
- **Coverage**: Budapest, Hungary (47.4°N-47.6°N, 18.9°E-19.3°E)
- **Temporal Range**: January 1, 2023 - December 31, 2023
- **Resolution**: Hourly (8,760 records)
- **Variables**:
  - Temperature (°C): -15 to +35°C range
  - Humidity (%): 20-100% range
  - Wind Speed (m/s): 0-25 m/s range
  - Solar Radiation (W/m²): 0-800 W/m² range

#### 2. Building Footprints
- **Source**: OpenStreetMap (with synthetic fallback)
- **Coverage**: Budapest metropolitan area
- **Count**: ~1,000 representative buildings
- **Attributes**:
  - Building area (m²): 50-500 m² range
  - Floor count: 1-6 floors
  - Building type: residential (70%), commercial (20%), office (10%)
  - Geographic coordinates (WGS84)

#### 3. Carbon Intensity Data (Synthetic)
- **Source**: Synthetic Hungarian grid data
- **Basis**: ENTSO-E transparency platform patterns
- **Temporal Range**: Hourly for 2023
- **Range**: 100-500 gCO₂/kWh
- **Patterns**: Daily and seasonal variations modeled

#### 4. Heating Demand (Generated)
- **Method**: Physics-based calculation from weather and building data
- **Formula**: Heating degree days × building characteristics
- **Validation**: Aligned with Hungarian building energy standards
- **Range**: 0-50 kWh per hour per building

## Data Appropriateness

### Suitability for Task
✅ **Appropriate** for building energy optimization research:
- Realistic weather patterns for Central European climate
- Representative building stock characteristics
- Proper temporal resolution for energy modeling
- Carbon intensity patterns reflect grid dynamics

### Geographic Relevance
✅ **Budapest-specific** characteristics included:
- Local climate patterns (continental climate)
- Urban building density and types
- Hungarian grid carbon intensity factors
- Regional energy consumption patterns

### Temporal Relevance
✅ **Current and relevant**:
- 2023 data represents recent conditions
- Seasonal patterns captured
- Hourly resolution suitable for optimization

## Data Quality and Limitations

### Quality Measures
- **Completeness**: 100% (no missing values)
- **Consistency**: Validated cross-variable relationships
- **Accuracy**: Synthetic data calibrated to real-world ranges
- **Temporal Coherence**: Proper time series continuity

### Known Limitations
⚠️ **Synthetic Nature**: 
- Weather data is modeled, not observed
- Building data simplified for computational efficiency
- Carbon intensity patterns are estimated

⚠️ **Spatial Resolution**:
- Point-based weather (no spatial variation)
- Limited building sample (1,000 vs 180,000 actual)
- Simplified building characteristics

⚠️ **Temporal Scope**:
- Single year of data (2023)
- No historical trends captured
- Future projections not included

## Licensing and Usage Rights

### Data Licensing
- **Weather Data**: Public domain (synthetic)
- **Building Data**: ODbL (OpenStreetMap-derived)
- **Carbon Data**: Public domain (synthetic)
- **Combined Dataset**: MIT License

### Usage Permissions
✅ **Permitted Uses**:
- Research and development
- Academic publications
- Commercial applications
- Derivative works

❌ **Restrictions**:
- No warranty provided
- Attribution required for OpenStreetMap components
- Synthetic nature must be disclosed

## Ethical Considerations

### Privacy Protection
✅ **No Privacy Concerns**:
- No personal data included
- Building data aggregated and anonymized
- No individual consumption patterns
- Geographic precision limited to city level

### Bias Assessment
⚠️ **Potential Biases**:
- **Building Type Bias**: Residential overrepresented
- **Size Bias**: Medium-sized buildings emphasized
- **Temporal Bias**: Single year may not represent long-term patterns
- **Geographic Bias**: Urban focus, rural areas excluded

### Fairness Considerations
✅ **Fairness Measures**:
- Representative building types included
- No demographic targeting
- Equal treatment across building categories
- Transparent methodology

## Data Preprocessing

### Cleaning Steps
1. **Outlier Removal**: Values beyond physical limits removed
2. **Consistency Checks**: Cross-variable validation performed
3. **Temporal Alignment**: All data synchronized to hourly timestamps
4. **Unit Standardization**: Consistent units across all variables

### Feature Engineering
1. **Temporal Features**: Hour, day of week, month extracted
2. **Carbon Categories**: Intensity levels categorized (low/medium/high)
3. **Building Efficiency**: Type-based efficiency factors applied
4. **Weather Interactions**: Wind chill and heating degree calculations

### Data Splits
- **Training Set**: 80% (January-September 2023)
- **Test Set**: 20% (October-December 2023)
- **Validation**: Time-series split to prevent data leakage

## Validation and Testing

### Data Validation
- **Range Checks**: All values within expected physical limits
- **Relationship Validation**: Temperature-heating demand correlation verified
- **Temporal Consistency**: No impossible time series jumps
- **Statistical Properties**: Distributions match expected patterns

### Model Validation
- **Cross-Validation**: Time series cross-validation applied
- **Hold-out Testing**: Final model tested on unseen data
- **Performance Metrics**: MAE, RMSE, R² calculated
- **Robustness Testing**: Model performance across different conditions

## Dataset Statistics

### Weather Data Summary
- **Temperature**: Mean 10.2°C, Std 12.8°C
- **Humidity**: Mean 65%, Std 15%
- **Wind Speed**: Mean 3.2 m/s, Std 2.1 m/s
- **Solar Radiation**: Mean 180 W/m², Std 220 W/m²

### Building Data Summary
- **Area**: Mean 150 m², Std 85 m²
- **Floors**: Mean 2.8, Std 1.4
- **Types**: 70% residential, 20% commercial, 10% office

### Heating Demand Summary
- **Mean**: 8.5 kWh/hour
- **Peak**: 45 kWh/hour (winter mornings)
- **Seasonal Variation**: 10x difference summer to winter

## Contact and Maintenance

### Dataset Maintainer
- **Organization**: CABBI Development Team
- **Contact**: hackathon-team@cabbi.ai
- **Documentation**: Updated November 2025

### Version History
- **v1.0**: Initial release for Green AI Hackathon 2025
- **Future**: Updates planned based on real data availability

### Reporting Issues
- **Bug Reports**: GitHub issues preferred
- **Data Quality**: Email maintainer directly
- **Enhancement Requests**: Community discussion encouraged