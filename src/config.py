"""
Lunara System Configuration

Production-grade configuration management for carbon-aware building intelligence.
Supports multiple deployment environments and data source configurations.
"""

import os
from dataclasses import dataclass, field
from typing import Dict, List, Optional
from pathlib import Path

@dataclass
class DataConfig:
    """Data pipeline configuration with validation."""
    
    # Geographic bounds for Budapest metropolitan area
    budapest_bbox: Dict[str, float] = field(default_factory=lambda: {
        'north': 47.6, 'south': 47.4, 'east': 19.3, 'west': 18.9
    })
    
    # Temporal scope for analysis
    weather_years: List[int] = field(default_factory=lambda: [2023])
    
    # Hungarian grid emission factor (ENTSO-E 2023 data)
    grid_carbon_factor: float = 0.233  # kg CO2e/kWh
    
    # Data quality thresholds
    min_building_area_m2: float = 10.0
    max_building_area_m2: float = 10000.0
    
    def validate(self) -> bool:
        """Validate configuration parameters."""
        bbox = self.budapest_bbox
        return (bbox['north'] > bbox['south'] and 
                bbox['east'] > bbox['west'] and
                self.grid_carbon_factor > 0)

@dataclass
class ModelConfig:
    """ML model hyperparameters and training configuration."""
    
    # Reproducibility
    random_seed: int = 42
    test_size: float = 0.2
    cv_folds: int = 5
    
    # Baseline model (RandomForest)
    baseline_n_estimators: int = 100
    baseline_max_depth: Optional[int] = None
    baseline_min_samples_split: int = 2
    
    # Optimized model (GradientBoosting)
    optimized_n_estimators: int = 80  # 20% parameter reduction
    optimized_max_depth: int = 4      # Regularization
    optimized_learning_rate: float = 0.08
    optimized_subsample: float = 0.8   # Stochastic gradient boosting
    
    # Performance thresholds
    max_acceptable_mae_increase: float = 0.02  # 2% accuracy degradation limit

@dataclass
class CarbonConfig:
    """Carbon footprint tracking and optimization parameters."""
    
    tracking_project_name: str = "Lunara-Production"
    country_iso_code: str = "HUN"
    
    # Grid carbon intensity thresholds (gCO2/kWh)
    # Based on Hungarian grid analysis 2023
    low_carbon_threshold: float = 200
    medium_carbon_threshold: float = 350
    high_carbon_threshold: float = 500

@dataclass
class Config:
    """Main configuration class."""
    data: DataConfig = None
    model: ModelConfig = None
    carbon: CarbonConfig = None
    
    # Paths
    data_dir: str = "data"
    models_dir: str = "models"
    results_dir: str = "results"
    
    def __post_init__(self):
        if self.data is None:
            self.data = DataConfig()
        if self.model is None:
            self.model = ModelConfig()
        if self.carbon is None:
            self.carbon = CarbonConfig()
        
        # Create directories
        for dir_path in [self.data_dir, self.models_dir, self.results_dir]:
            os.makedirs(dir_path, exist_ok=True)

# Global configuration instance
config = Config()