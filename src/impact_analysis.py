"""Impact analysis module for CABBI system."""

import pandas as pd
import numpy as np
from typing import Dict, List
import logging

logger = logging.getLogger(__name__)

class ImpactAnalyzer:
    """Analyze environmental and economic impact of CABBI system."""
    
    def __init__(self):
        # Budapest building stock estimates
        self.budapest_buildings = 180000  # Approximate number of buildings
        self.avg_building_area_m2 = 150
        self.heating_season_months = 6  # October to March
        
        # Energy and carbon factors
        self.avg_heating_kwh_per_m2_year = 120  # kWh/m²/year for Hungary
        self.grid_carbon_factor = 0.233  # kg CO2e/kWh for Hungary
        self.energy_cost_eur_per_kwh = 0.15  # EUR/kWh average
        
    def calculate_baseline_consumption(self) -> Dict[str, float]:
        """Calculate baseline energy consumption for Budapest."""
        
        total_heated_area = self.budapest_buildings * self.avg_building_area_m2
        annual_heating_kwh = total_heated_area * self.avg_heating_kwh_per_m2_year
        annual_co2e_tonnes = annual_heating_kwh * self.grid_carbon_factor / 1000
        annual_cost_eur = annual_heating_kwh * self.energy_cost_eur_per_kwh
        
        return {
            'total_buildings': self.budapest_buildings,
            'total_heated_area_m2': total_heated_area,
            'annual_heating_kwh': annual_heating_kwh,
            'annual_co2e_tonnes': annual_co2e_tonnes,
            'annual_cost_eur': annual_cost_eur
        }
    
    def generate_impact_scenarios(self, model_improvements: Dict[str, float]) -> pd.DataFrame:
        """Generate low/medium/high impact scenarios."""
        
        baseline = self.calculate_baseline_consumption()
        
        # Define adoption scenarios
        scenarios = {
            'low': {
                'adoption_rate': 0.05,  # 5% of buildings
                'efficiency_improvement': 0.15,  # 15% energy reduction
                'description': 'Conservative adoption with basic optimization'
            },
            'medium': {
                'adoption_rate': 0.15,  # 15% of buildings
                'efficiency_improvement': 0.25,  # 25% energy reduction
                'description': 'Moderate adoption with advanced optimization'
            },
            'high': {
                'adoption_rate': 0.30,  # 30% of buildings
                'efficiency_improvement': 0.40,  # 40% energy reduction
                'description': 'High adoption with full system deployment'
            }
        }
        
        impact_data = []
        
        for scenario_name, params in scenarios.items():
            # Calculate impact
            affected_buildings = int(baseline['total_buildings'] * params['adoption_rate'])
            affected_area = affected_buildings * self.avg_building_area_m2
            
            # Energy savings
            baseline_energy_affected = affected_area * self.avg_heating_kwh_per_m2_year
            energy_saved_kwh = baseline_energy_affected * params['efficiency_improvement']
            
            # CO2 savings
            co2_saved_tonnes = energy_saved_kwh * self.grid_carbon_factor / 1000
            
            # Cost savings
            cost_saved_eur = energy_saved_kwh * self.energy_cost_eur_per_kwh
            
            # People protected (assume 2.5 people per building average)
            people_protected = affected_buildings * 2.5
            
            impact_data.append({
                'scenario': scenario_name,
                'adoption_rate_percent': params['adoption_rate'] * 100,
                'efficiency_improvement_percent': params['efficiency_improvement'] * 100,
                'affected_buildings': affected_buildings,
                'affected_area_m2': affected_area,
                'energy_saved_kwh_year': energy_saved_kwh,
                'co2_saved_tonnes_year': co2_saved_tonnes,
                'cost_saved_eur_year': cost_saved_eur,
                'people_protected': int(people_protected),
                'description': params['description']
            })
        
        return pd.DataFrame(impact_data)
    
    def save_impact_math(self, filepath: str = "impact_math.csv"):
        """Save impact calculations to CSV."""
        
        # Generate scenarios with default improvements
        default_improvements = {'energy_consumed_kwh_improvement_pct': 25}
        impact_df = self.generate_impact_scenarios(default_improvements)
        
        # Add assumptions and sensitivity analysis
        assumptions = {
            'budapest_buildings': self.budapest_buildings,
            'avg_building_area_m2': self.avg_building_area_m2,
            'heating_kwh_per_m2_year': self.avg_heating_kwh_per_m2_year,
            'grid_carbon_factor_kg_co2e_kwh': self.grid_carbon_factor,
            'energy_cost_eur_per_kwh': self.energy_cost_eur_per_kwh,
            'heating_season_months': self.heating_season_months
        }
        
        # Save main impact data
        impact_df.to_csv(filepath, index=False)
        
        # Save assumptions separately
        assumptions_df = pd.DataFrame([assumptions])
        assumptions_file = filepath.replace('.csv', '_assumptions.csv')
        assumptions_df.to_csv(assumptions_file, index=False)
        
        logger.info(f"Saved impact analysis to {filepath}")
        logger.info(f"Saved assumptions to {assumptions_file}")
        
        return impact_df
    
    def generate_sensitivity_analysis(self) -> pd.DataFrame:
        """Generate sensitivity analysis for key parameters."""
        
        base_params = {
            'adoption_rate': 0.15,
            'efficiency_improvement': 0.25,
            'grid_carbon_factor': self.grid_carbon_factor,
            'energy_cost': self.energy_cost_eur_per_kwh
        }
        
        sensitivity_data = []
        
        # Test parameter variations
        variations = {
            'adoption_rate': [0.05, 0.10, 0.15, 0.20, 0.30],
            'efficiency_improvement': [0.15, 0.20, 0.25, 0.30, 0.40],
            'grid_carbon_factor': [0.15, 0.20, 0.233, 0.25, 0.30],
            'energy_cost': [0.10, 0.125, 0.15, 0.175, 0.20]
        }
        
        for param_name, values in variations.items():
            for value in values:
                params = base_params.copy()
                params[param_name] = value
                
                # Calculate impact with varied parameter
                affected_buildings = int(self.budapest_buildings * params['adoption_rate'])
                affected_area = affected_buildings * self.avg_building_area_m2
                baseline_energy = affected_area * self.avg_heating_kwh_per_m2_year
                energy_saved = baseline_energy * params['efficiency_improvement']
                co2_saved = energy_saved * params['grid_carbon_factor'] / 1000
                cost_saved = energy_saved * params['energy_cost']
                
                sensitivity_data.append({
                    'parameter': param_name,
                    'value': value,
                    'co2_saved_tonnes_year': co2_saved,
                    'cost_saved_eur_year': cost_saved,
                    'energy_saved_kwh_year': energy_saved
                })
        
        return pd.DataFrame(sensitivity_data)