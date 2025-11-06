"""Emissions tracking module for Lunara system."""

import time
import psutil
import pandas as pd
from datetime import datetime
from typing import Dict, Optional, Any
from contextlib import contextmanager
from codecarbon import EmissionsTracker
import logging

from .config import config

logger = logging.getLogger(__name__)

class LunaraEmissionsTracker:
    """Enhanced emissions tracker for Lunara experiments."""
    
    def __init__(self, experiment_name: str = "Lunara"):
        self.experiment_name = experiment_name
        self.results = []
        
    @contextmanager
    def track_experiment(self, phase: str, task: str, model_params: Optional[Dict] = None):
        """Context manager for tracking emissions during experiments."""
        
        # Initialize CodeCarbon tracker
        tracker = EmissionsTracker(
            project_name=f"{config.carbon.tracking_project_name}-{phase}",
            experiment_id=f"{phase}_{task}_{int(time.time())}",
            country_iso_code=config.carbon.country_iso_code,
            log_level="ERROR"  # Reduce noise
        )
        
        # Record start metrics
        start_time = time.time()
        start_memory = psutil.virtual_memory().used / (1024**3)  # GB
        
        try:
            tracker.start()
            yield tracker
            
        finally:
            # Stop tracking and collect results
            emissions_data = tracker.stop()
            end_time = time.time()
            end_memory = psutil.virtual_memory().used / (1024**3)  # GB
            
            # Compile results
            result = {
                'timestamp': datetime.now().isoformat(),
                'phase': phase,
                'task': task,
                'duration_seconds': end_time - start_time,
                'energy_consumed_kwh': emissions_data if emissions_data else 0.0,
                'emissions_kg_co2e': emissions_data if emissions_data else 0.0,
                'memory_peak_gb': end_memory,
                'memory_delta_gb': end_memory - start_memory,
            }
            
            # Add model parameters if provided
            if model_params:
                result.update({f'param_{k}': v for k, v in model_params.items()})
            
            self.results.append(result)
            
            logger.info(f"Tracked {phase}/{task}: "
                       f"{result['duration_seconds']:.2f}s, "
                       f"{result['energy_consumed_kwh']:.6f} kWh, "
                       f"{result['emissions_kg_co2e']:.6f} kg CO₂e")
    
    def get_results_df(self) -> pd.DataFrame:
        """Get tracking results as DataFrame."""
        return pd.DataFrame(self.results)
    
    def save_evidence(self, filepath: str = "evidence.csv"):
        """Save evidence data for competition submission."""
        if not self.results:
            logger.warning("No tracking results to save")
            return
        
        df = self.get_results_df()
        
        # Calculate CO₂e from energy consumption using grid factor
        if 'energy_consumed_kwh' in df.columns:
            df['calculated_co2e_kg'] = df['energy_consumed_kwh'] * config.data.grid_carbon_factor
        
        # Save evidence file
        df.to_csv(filepath, index=False)
        logger.info(f"Saved evidence data to {filepath}")
        
        return df
    
    def calculate_improvements(self) -> Dict[str, float]:
        """Calculate improvement metrics between baseline and optimized."""
        df = self.get_results_df()
        
        if len(df) < 2:
            logger.warning("Need at least 2 experiments to calculate improvements")
            return {}
        
        # Group by phase
        baseline_data = df[df['phase'] == 'baseline']
        optimized_data = df[df['phase'] == 'optimized']
        
        if baseline_data.empty or optimized_data.empty:
            logger.warning("Need both baseline and optimized experiments")
            return {}
        
        # Calculate averages
        baseline_avg = baseline_data.mean(numeric_only=True)
        optimized_avg = optimized_data.mean(numeric_only=True)
        
        improvements = {}
        
        for metric in ['energy_consumed_kwh', 'emissions_kg_co2e', 'duration_seconds']:
            if metric in baseline_avg and metric in optimized_avg:
                baseline_val = baseline_avg[metric]
                optimized_val = optimized_avg[metric]
                
                if baseline_val > 0:
                    improvement_pct = ((baseline_val - optimized_val) / baseline_val) * 100
                    improvements[f'{metric}_improvement_pct'] = improvement_pct
        
        return improvements

class SystemMetricsCollector:
    """Collect system-level metrics during experiments."""
    
    @staticmethod
    def get_system_info() -> Dict[str, Any]:
        """Get current system information."""
        return {
            'cpu_count': psutil.cpu_count(),
            'cpu_freq_mhz': psutil.cpu_freq().current if psutil.cpu_freq() else None,
            'memory_total_gb': psutil.virtual_memory().total / (1024**3),
            'memory_available_gb': psutil.virtual_memory().available / (1024**3),
            'timestamp': datetime.now().isoformat()
        }
    
    @staticmethod
    def monitor_resources(duration_seconds: int = 60, interval_seconds: int = 1) -> pd.DataFrame:
        """Monitor system resources over time."""
        metrics = []
        start_time = time.time()
        
        while time.time() - start_time < duration_seconds:
            cpu_percent = psutil.cpu_percent(interval=None)
            memory = psutil.virtual_memory()
            
            metrics.append({
                'timestamp': datetime.now().isoformat(),
                'elapsed_seconds': time.time() - start_time,
                'cpu_percent': cpu_percent,
                'memory_used_gb': memory.used / (1024**3),
                'memory_percent': memory.percent
            })
            
            time.sleep(interval_seconds)
        
        return pd.DataFrame(metrics)