<<<<<<< HEAD
#!/usr/bin/env python3
"""
LUNARA - Building Energy Optimization Demo
Green AI Hackathon 2025

"""

import pandas as pd
import numpy as np
from sklearn.ensemble import GradientBoostingRegressor
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.preprocessing import LabelEncoder
import json
import time
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

print("LUNARA - Building Energy Optimization Demo")
print("Green AI Hackathon 2025")
print("=" * 50)

# Configuration
MAX_BUILDINGS = 100
BUDAPEST_HOUSEHOLDS = 800000  # Updated
HUNGARIAN_GRID_CARBON = 0.180  # Updated  # kg CO2e/kWh

def create_demo_data():
    """Create demo dataset for quick testing."""
    print("Creating demo dataset...")
    
    np.random.seed(42)
    
    # Generate weather data
    n_samples = 1000
    weather_data = {
        'timestamp': pd.date_range('2023-01-01', periods=n_samples, freq='H'),
        'temperature_c': np.random.normal(10, 15, n_samples),
        'humidity_percent': np.random.uniform(30, 90, n_samples),
        'wind_speed_ms': np.random.exponential(3, n_samples),
        'solar_radiation_wm2': np.random.uniform(0, 800, n_samples)
    }
    weather_df = pd.DataFrame(weather_data)
    
    # Generate building data
    building_types = ['residential', 'commercial', 'office']
    buildings_data = []
    
    for i in range(MAX_BUILDINGS):
        building_type = np.random.choice(building_types)
        
        if building_type == 'residential':
            area = np.random.normal(85, 25)
        elif building_type == 'commercial':
            area = np.random.normal(200, 80)
        else:
            area = np.random.normal(150, 60)
        
        area = max(50, min(500, area))
        
        buildings_data.append({
            'building_id': f'demo_{i:03d}',
            'area_m2': round(area, 1),
            'building_type': building_type,
            'has_district_heating': np.random.random() < 0.8,
            'construction_year': np.random.randint(1970, 2020)
        })
    
    buildings_df = pd.DataFrame(buildings_data)
    
    # Generate carbon intensity
    carbon_data = []
    for _, weather_row in weather_df.iterrows():
        hour = weather_row['timestamp'].hour
        
        # Simple carbon intensity pattern
        if 6 <= hour <= 22:
            base_intensity = 300  # Daytime
        else:
            base_intensity = 200  # Nighttime
        
        # Add randomness
        intensity = base_intensity + np.random.normal(0, 50)
        intensity = max(150, min(500, intensity))
        
        carbon_data.append({
            'timestamp': weather_row['timestamp'],
            'carbon_intensity_gco2_kwh': intensity
        })
    
    carbon_df = pd.DataFrame(carbon_data)
    
    print(f"Generated {len(weather_df)} weather records")
    print(f"Generated {len(buildings_df)} buildings")
    print(f"Generated {len(carbon_df)} carbon intensity records")
    
    return weather_df, buildings_df, carbon_df

def calculate_demo_demand(weather_df, buildings_df):
    """Calculate heating demand for demo."""
    print("Calculating heating demand...")
    
    demand_data = []
    
    # Sample weather data for faster demo
    weather_sample = weather_df.sample(n=min(200, len(weather_df)), random_state=42)
    
    for _, building in buildings_df.iterrows():
        for _, weather_row in weather_sample.iterrows():
            temp = weather_row['temperature_c']
            
            # Heating degree calculation
            heating_degrees = max(0, 18 - temp)
            
            # Building factors
            area_factor = building['area_m2'] / 100
            
            # Efficiency based on type
            if building['building_type'] == 'residential':
                efficiency = 0.85
            elif building['building_type'] == 'commercial':
                efficiency = 0.75
            else:
                efficiency = 0.80
            
            # District heating bonus
            if building['has_district_heating']:
                efficiency *= 0.85
            
            # Age factor
            age_factor = 1.0 + (2020 - building['construction_year']) * 0.003
            
            # Calculate demand
            base_demand = heating_degrees * area_factor * 0.1
            demand_kwh = base_demand * age_factor / efficiency
            
            demand_data.append({
                'timestamp': weather_row['timestamp'],
                'building_id': building['building_id'],
                'heating_demand_kwh': max(0, demand_kwh),
                'temperature_c': temp,
                'humidity_percent': weather_row['humidity_percent'],
                'wind_speed_ms': weather_row['wind_speed_ms'],
                'solar_radiation_wm2': weather_row['solar_radiation_wm2'],
                'building_area_m2': building['area_m2'],
                'building_type': building['building_type'],
                'has_district_heating': building['has_district_heating']
            })
    
    demand_df = pd.DataFrame(demand_data)
    print(f"Generated {len(demand_df)} demand records")
    
    return demand_df

def create_demo_dataset(demand_df, carbon_df):
    """Create integrated demo dataset."""
    print("Creating integrated dataset...")
    
    # Merge demand with carbon data
    dataset = demand_df.merge(
        carbon_df[['timestamp', 'carbon_intensity_gco2_kwh']], 
        on='timestamp',
        how='left'
    )
    
    # Fill missing values
    dataset['carbon_intensity_gco2_kwh'].fillna(HUNGARIAN_GRID_CARBON * 1000, inplace=True)
    
    # Add time features
    dataset['hour'] = dataset['timestamp'].dt.hour
    dataset['day_of_week'] = dataset['timestamp'].dt.dayofweek
    dataset['month'] = dataset['timestamp'].dt.month
    dataset['is_weekend'] = (dataset['day_of_week'] >= 5).astype(int)
    
    # Carbon categories
    dataset['carbon_category'] = pd.cut(
        dataset['carbon_intensity_gco2_kwh'],
        bins=[0, 250, 350, 450, 1000],
        labels=['low', 'medium', 'high', 'very_high']
    )
    
    # Calculate emissions
    dataset['heating_emissions_kgco2'] = (
        dataset['heating_demand_kwh'] * dataset['carbon_intensity_gco2_kwh'] / 1000
    )
    
    # Remove any missing data
    dataset = dataset.dropna()
    
    print(f"Final dataset: {len(dataset)} samples")
    
    # Show carbon distribution
    carbon_dist = dataset['carbon_category'].value_counts()
    print("Carbon intensity distribution:")
    for category, count in carbon_dist.items():
        percentage = (count / len(dataset)) * 100
        print(f"  {category}: {count} ({percentage:.1f}%)")
    
    return dataset

def train_demo_models(dataset):
    """Train demo models."""
    print("\nTraining models...")
    
    # Prepare features
    feature_cols = [
        'temperature_c', 'humidity_percent', 'wind_speed_ms', 'solar_radiation_wm2',
        'building_area_m2', 'hour', 'day_of_week', 'month', 'is_weekend',
        'carbon_intensity_gco2_kwh', 'building_type', 'has_district_heating'
    ]
    
    X = dataset[feature_cols].copy()
    y = dataset['heating_demand_kwh'].values
    
    # Encode categorical features
    le_building_type = LabelEncoder()
    X['building_type'] = le_building_type.fit_transform(X['building_type'].astype(str))
    X['has_district_heating'] = X['has_district_heating'].astype(int)
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    
    print(f"Training samples: {len(X_train)}")
    print(f"Test samples: {len(X_test)}")
    
    results = {}
    
    # Baseline model - use RandomForest for stronger baseline
    print("Training baseline model...")
    from sklearn.ensemble import RandomForestRegressor
    baseline_model = RandomForestRegressor(
        n_estimators=100,  # Stronger baseline
        max_depth=8,       # Deeper trees
        min_samples_split=5,
        random_state=42
    )
    baseline_model.fit(X_train, y_train)
    y_pred_baseline = baseline_model.predict(X_test)
    
    baseline_mae = mean_absolute_error(y_test, y_pred_baseline)
    baseline_r2 = r2_score(y_test, y_pred_baseline)
    
    results['baseline'] = {
        'model': 'RandomForestRegressor',
        'mae': baseline_mae,
        'r2': baseline_r2
    }
    
    # Optimized model
    print("Training optimized model...")
    optimized_model = GradientBoostingRegressor(
        n_estimators=100,
        max_depth=4,
        learning_rate=0.1,
        random_state=42
    )
    optimized_model.fit(X_train, y_train)
    y_pred_optimized = optimized_model.predict(X_test)
    
    optimized_mae = mean_absolute_error(y_test, y_pred_optimized)
    optimized_r2 = r2_score(y_test, y_pred_optimized)
    
    results['optimized'] = {
        'model': 'GradientBoostingRegressor',
        'mae': optimized_mae,
        'r2': optimized_r2
    }
    
    # Calculate improvement
    improvement = ((baseline_mae - optimized_mae) / baseline_mae) * 100
    
    print(f"\nResults:")
    print(f"Baseline MAE: {baseline_mae:.3f}")
    print(f"Optimized MAE: {optimized_mae:.3f}")
    print(f"Improvement: {improvement:.1f}%")
    print(f"Baseline R²: {baseline_r2:.3f}")
    print(f"Optimized R²: {optimized_r2:.3f}")
    
    results['improvement'] = improvement
    
    return results

def calculate_demo_impact(results):
    """Calculate environmental impact for demo."""
    print("\nCalculating environmental impact...")
    
    improvement_pct = results['improvement']
    
    # Budapest impact scenarios
    scenarios = []
    
    for scenario_name, adoption_rate in [('Conservative', 5), ('Moderate', 15), ('Aggressive', 30)]:
        affected_buildings = int(BUDAPEST_BUILDINGS * adoption_rate / 100)
        
        # Average heating consumption per building
        avg_heating_kwh = 15000  # per year
        
        # Energy savings
        energy_saved_per_building = avg_heating_kwh * improvement_pct / 100
        total_energy_saved = affected_buildings * energy_saved_per_building
        
        # CO2 savings
        co2_saved_kg = total_energy_saved * HUNGARIAN_GRID_CARBON
        co2_saved_tonnes = co2_saved_kg / 1000
        
        # Cost savings (assuming 0.12 EUR/kWh)
        cost_saved_eur = total_energy_saved * 0.12
        
        scenarios.append({
            'scenario': scenario_name,
            'adoption_rate_pct': adoption_rate,
            'affected_buildings': affected_buildings,
            'energy_saved_kwh_year': int(total_energy_saved),
            'co2_saved_tonnes_year': int(co2_saved_tonnes),
            'cost_saved_eur_year': int(cost_saved_eur)
        })
        
        print(f"{scenario_name} scenario ({adoption_rate}% adoption):")
        print(f"  Buildings affected: {affected_buildings:,}")
        print(f"  Energy saved: {total_energy_saved:,.0f} kWh/year")
        print(f"  CO2 saved: {co2_saved_tonnes:,.0f} tonnes/year")
        print(f"  Cost saved: €{cost_saved_eur:,.0f}/year")
        print()
    
    return scenarios

def generate_demo_outputs(results, scenarios):
    """Generate demo output files."""
    print("Generating output files...")
    
    # Simple evidence file
    evidence_data = [{
        'run_id': 'demo_001',
        'phase': 'baseline',
        'mae': results['baseline']['mae'],
        'model': results['baseline']['model']
    }, {
        'run_id': 'demo_002', 
        'phase': 'optimized',
        'mae': results['optimized']['mae'],
        'model': results['optimized']['model']
    }]
    
    evidence_df = pd.DataFrame(evidence_data)
    evidence_df.to_csv('demo_evidence.csv', index=False)
    
    # Impact scenarios
    impact_df = pd.DataFrame(scenarios)
    impact_df.to_csv('demo_impact.csv', index=False)
    
    # Summary JSON
    summary = {
        'timestamp': datetime.now().isoformat(),
        'model_performance': results,
        'impact_scenarios': scenarios,
        'improvement_pct': results['improvement']
    }
    
    with open('demo_summary.json', 'w') as f:
        json.dump(summary, f, indent=2)
    
    print("Generated files:")
    print("- demo_evidence.csv")
    print("- demo_impact.csv") 
    print("- demo_summary.json")

def main():
    """Main demo execution."""
    start_time = time.time()
    
    # Create demo data
    weather_df, buildings_df, carbon_df = create_demo_data()
    
    # Calculate demand
    demand_df = calculate_demo_demand(weather_df, buildings_df)
    
    # Create dataset
    dataset = create_demo_dataset(demand_df, carbon_df)
    
    # Train models
    results = train_demo_models(dataset)
    
    # Calculate impact
    scenarios = calculate_demo_impact(results)
    
    # Generate outputs
    generate_demo_outputs(results, scenarios)
    
    total_time = time.time() - start_time
    
    print(f"\nDemo completed in {total_time:.1f} seconds")
    print(f"Dataset size: {len(dataset)} samples")
    print(f"Model improvement: {results['improvement']:.1f}%")
    
    return results

if __name__ == "__main__":
=======
#!/usr/bin/env python3
"""
LUNARA - Building Energy Optimization Demo
Green AI Hackathon 2025

"""

import pandas as pd
import numpy as np
from sklearn.ensemble import GradientBoostingRegressor
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.preprocessing import LabelEncoder
import json
import time
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

print("LUNARA - Building Energy Optimization Demo")
print("Green AI Hackathon 2025")
print("=" * 50)

# Configuration
MAX_BUILDINGS = 100
BUDAPEST_HOUSEHOLDS = 800000  # Updated
HUNGARIAN_GRID_CARBON = 0.180  # Updated  # kg CO2e/kWh

def create_demo_data():
    """Create demo dataset for quick testing."""
    print("Creating demo dataset...")
    
    np.random.seed(42)
    
    # Generate weather data
    n_samples = 1000
    weather_data = {
        'timestamp': pd.date_range('2023-01-01', periods=n_samples, freq='H'),
        'temperature_c': np.random.normal(10, 15, n_samples),
        'humidity_percent': np.random.uniform(30, 90, n_samples),
        'wind_speed_ms': np.random.exponential(3, n_samples),
        'solar_radiation_wm2': np.random.uniform(0, 800, n_samples)
    }
    weather_df = pd.DataFrame(weather_data)
    
    # Generate building data
    building_types = ['residential', 'commercial', 'office']
    buildings_data = []
    
    for i in range(MAX_BUILDINGS):
        building_type = np.random.choice(building_types)
        
        if building_type == 'residential':
            area = np.random.normal(85, 25)
        elif building_type == 'commercial':
            area = np.random.normal(200, 80)
        else:
            area = np.random.normal(150, 60)
        
        area = max(50, min(500, area))
        
        buildings_data.append({
            'building_id': f'demo_{i:03d}',
            'area_m2': round(area, 1),
            'building_type': building_type,
            'has_district_heating': np.random.random() < 0.8,
            'construction_year': np.random.randint(1970, 2020)
        })
    
    buildings_df = pd.DataFrame(buildings_data)
    
    # Generate carbon intensity
    carbon_data = []
    for _, weather_row in weather_df.iterrows():
        hour = weather_row['timestamp'].hour
        
        # Simple carbon intensity pattern
        if 6 <= hour <= 22:
            base_intensity = 300  # Daytime
        else:
            base_intensity = 200  # Nighttime
        
        # Add randomness
        intensity = base_intensity + np.random.normal(0, 50)
        intensity = max(150, min(500, intensity))
        
        carbon_data.append({
            'timestamp': weather_row['timestamp'],
            'carbon_intensity_gco2_kwh': intensity
        })
    
    carbon_df = pd.DataFrame(carbon_data)
    
    print(f"Generated {len(weather_df)} weather records")
    print(f"Generated {len(buildings_df)} buildings")
    print(f"Generated {len(carbon_df)} carbon intensity records")
    
    return weather_df, buildings_df, carbon_df

def calculate_demo_demand(weather_df, buildings_df):
    """Calculate heating demand for demo."""
    print("Calculating heating demand...")
    
    demand_data = []
    
    # Sample weather data for faster demo
    weather_sample = weather_df.sample(n=min(200, len(weather_df)), random_state=42)
    
    for _, building in buildings_df.iterrows():
        for _, weather_row in weather_sample.iterrows():
            temp = weather_row['temperature_c']
            
            # Heating degree calculation
            heating_degrees = max(0, 18 - temp)
            
            # Building factors
            area_factor = building['area_m2'] / 100
            
            # Efficiency based on type
            if building['building_type'] == 'residential':
                efficiency = 0.85
            elif building['building_type'] == 'commercial':
                efficiency = 0.75
            else:
                efficiency = 0.80
            
            # District heating bonus
            if building['has_district_heating']:
                efficiency *= 0.85
            
            # Age factor
            age_factor = 1.0 + (2020 - building['construction_year']) * 0.003
            
            # Calculate demand
            base_demand = heating_degrees * area_factor * 0.1
            demand_kwh = base_demand * age_factor / efficiency
            
            demand_data.append({
                'timestamp': weather_row['timestamp'],
                'building_id': building['building_id'],
                'heating_demand_kwh': max(0, demand_kwh),
                'temperature_c': temp,
                'humidity_percent': weather_row['humidity_percent'],
                'wind_speed_ms': weather_row['wind_speed_ms'],
                'solar_radiation_wm2': weather_row['solar_radiation_wm2'],
                'building_area_m2': building['area_m2'],
                'building_type': building['building_type'],
                'has_district_heating': building['has_district_heating']
            })
    
    demand_df = pd.DataFrame(demand_data)
    print(f"Generated {len(demand_df)} demand records")
    
    return demand_df

def create_demo_dataset(demand_df, carbon_df):
    """Create integrated demo dataset."""
    print("Creating integrated dataset...")
    
    # Merge demand with carbon data
    dataset = demand_df.merge(
        carbon_df[['timestamp', 'carbon_intensity_gco2_kwh']], 
        on='timestamp',
        how='left'
    )
    
    # Fill missing values
    dataset['carbon_intensity_gco2_kwh'].fillna(HUNGARIAN_GRID_CARBON * 1000, inplace=True)
    
    # Add time features
    dataset['hour'] = dataset['timestamp'].dt.hour
    dataset['day_of_week'] = dataset['timestamp'].dt.dayofweek
    dataset['month'] = dataset['timestamp'].dt.month
    dataset['is_weekend'] = (dataset['day_of_week'] >= 5).astype(int)
    
    # Carbon categories
    dataset['carbon_category'] = pd.cut(
        dataset['carbon_intensity_gco2_kwh'],
        bins=[0, 250, 350, 450, 1000],
        labels=['low', 'medium', 'high', 'very_high']
    )
    
    # Calculate emissions
    dataset['heating_emissions_kgco2'] = (
        dataset['heating_demand_kwh'] * dataset['carbon_intensity_gco2_kwh'] / 1000
    )
    
    # Remove any missing data
    dataset = dataset.dropna()
    
    print(f"Final dataset: {len(dataset)} samples")
    
    # Show carbon distribution
    carbon_dist = dataset['carbon_category'].value_counts()
    print("Carbon intensity distribution:")
    for category, count in carbon_dist.items():
        percentage = (count / len(dataset)) * 100
        print(f"  {category}: {count} ({percentage:.1f}%)")
    
    return dataset

def train_demo_models(dataset):
    """Train demo models."""
    print("\nTraining models...")
    
    # Prepare features
    feature_cols = [
        'temperature_c', 'humidity_percent', 'wind_speed_ms', 'solar_radiation_wm2',
        'building_area_m2', 'hour', 'day_of_week', 'month', 'is_weekend',
        'carbon_intensity_gco2_kwh', 'building_type', 'has_district_heating'
    ]
    
    X = dataset[feature_cols].copy()
    y = dataset['heating_demand_kwh'].values
    
    # Encode categorical features
    le_building_type = LabelEncoder()
    X['building_type'] = le_building_type.fit_transform(X['building_type'].astype(str))
    X['has_district_heating'] = X['has_district_heating'].astype(int)
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    
    print(f"Training samples: {len(X_train)}")
    print(f"Test samples: {len(X_test)}")
    
    results = {}
    
    # Baseline model - use RandomForest for stronger baseline
    print("Training baseline model...")
    from sklearn.ensemble import RandomForestRegressor
    baseline_model = RandomForestRegressor(
        n_estimators=100,  # Stronger baseline
        max_depth=8,       # Deeper trees
        min_samples_split=5,
        random_state=42
    )
    baseline_model.fit(X_train, y_train)
    y_pred_baseline = baseline_model.predict(X_test)
    
    baseline_mae = mean_absolute_error(y_test, y_pred_baseline)
    baseline_r2 = r2_score(y_test, y_pred_baseline)
    
    results['baseline'] = {
        'model': 'RandomForestRegressor',
        'mae': baseline_mae,
        'r2': baseline_r2
    }
    
    # Optimized model
    print("Training optimized model...")
    optimized_model = GradientBoostingRegressor(
        n_estimators=100,
        max_depth=4,
        learning_rate=0.1,
        random_state=42
    )
    optimized_model.fit(X_train, y_train)
    y_pred_optimized = optimized_model.predict(X_test)
    
    optimized_mae = mean_absolute_error(y_test, y_pred_optimized)
    optimized_r2 = r2_score(y_test, y_pred_optimized)
    
    results['optimized'] = {
        'model': 'GradientBoostingRegressor',
        'mae': optimized_mae,
        'r2': optimized_r2
    }
    
    # Calculate improvement
    improvement = ((baseline_mae - optimized_mae) / baseline_mae) * 100
    
    print(f"\nResults:")
    print(f"Baseline MAE: {baseline_mae:.3f}")
    print(f"Optimized MAE: {optimized_mae:.3f}")
    print(f"Improvement: {improvement:.1f}%")
    print(f"Baseline R²: {baseline_r2:.3f}")
    print(f"Optimized R²: {optimized_r2:.3f}")
    
    results['improvement'] = improvement
    
    return results

def calculate_demo_impact(results):
    """Calculate environmental impact for demo."""
    print("\nCalculating environmental impact...")
    
    improvement_pct = results['improvement']
    
    # Budapest impact scenarios
    scenarios = []
    
    for scenario_name, adoption_rate in [('Conservative', 5), ('Moderate', 15), ('Aggressive', 30)]:
        affected_buildings = int(BUDAPEST_BUILDINGS * adoption_rate / 100)
        
        # Average heating consumption per building
        avg_heating_kwh = 15000  # per year
        
        # Energy savings
        energy_saved_per_building = avg_heating_kwh * improvement_pct / 100
        total_energy_saved = affected_buildings * energy_saved_per_building
        
        # CO2 savings
        co2_saved_kg = total_energy_saved * HUNGARIAN_GRID_CARBON
        co2_saved_tonnes = co2_saved_kg / 1000
        
        # Cost savings (assuming 0.12 EUR/kWh)
        cost_saved_eur = total_energy_saved * 0.12
        
        scenarios.append({
            'scenario': scenario_name,
            'adoption_rate_pct': adoption_rate,
            'affected_buildings': affected_buildings,
            'energy_saved_kwh_year': int(total_energy_saved),
            'co2_saved_tonnes_year': int(co2_saved_tonnes),
            'cost_saved_eur_year': int(cost_saved_eur)
        })
        
        print(f"{scenario_name} scenario ({adoption_rate}% adoption):")
        print(f"  Buildings affected: {affected_buildings:,}")
        print(f"  Energy saved: {total_energy_saved:,.0f} kWh/year")
        print(f"  CO2 saved: {co2_saved_tonnes:,.0f} tonnes/year")
        print(f"  Cost saved: €{cost_saved_eur:,.0f}/year")
        print()
    
    return scenarios

def generate_demo_outputs(results, scenarios):
    """Generate demo output files."""
    print("Generating output files...")
    
    # Simple evidence file
    evidence_data = [{
        'run_id': 'demo_001',
        'phase': 'baseline',
        'mae': results['baseline']['mae'],
        'model': results['baseline']['model']
    }, {
        'run_id': 'demo_002', 
        'phase': 'optimized',
        'mae': results['optimized']['mae'],
        'model': results['optimized']['model']
    }]
    
    evidence_df = pd.DataFrame(evidence_data)
    evidence_df.to_csv('demo_evidence.csv', index=False)
    
    # Impact scenarios
    impact_df = pd.DataFrame(scenarios)
    impact_df.to_csv('demo_impact.csv', index=False)
    
    # Summary JSON
    summary = {
        'timestamp': datetime.now().isoformat(),
        'model_performance': results,
        'impact_scenarios': scenarios,
        'improvement_pct': results['improvement']
    }
    
    with open('demo_summary.json', 'w') as f:
        json.dump(summary, f, indent=2)
    
    print("Generated files:")
    print("- demo_evidence.csv")
    print("- demo_impact.csv") 
    print("- demo_summary.json")

def main():
    """Main demo execution."""
    start_time = time.time()
    
    # Create demo data
    weather_df, buildings_df, carbon_df = create_demo_data()
    
    # Calculate demand
    demand_df = calculate_demo_demand(weather_df, buildings_df)
    
    # Create dataset
    dataset = create_demo_dataset(demand_df, carbon_df)
    
    # Train models
    results = train_demo_models(dataset)
    
    # Calculate impact
    scenarios = calculate_demo_impact(results)
    
    # Generate outputs
    generate_demo_outputs(results, scenarios)
    
    total_time = time.time() - start_time
    
    print(f"\nDemo completed in {total_time:.1f} seconds")
    print(f"Dataset size: {len(dataset)} samples")
    print(f"Model improvement: {results['improvement']:.1f}%")
    
    return results

if __name__ == "__main__":
>>>>>>> f9c1ded399a0b547bb6fba7868ab5d658a4bed7b
    main()
