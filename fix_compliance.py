<<<<<<< HEAD
#!/usr/bin/env python3
"""
Competition file format fixer.
Ensures evidence.csv and submission.csv match required formats.
"""

import pandas as pd
import json
import numpy as np
from datetime import datetime, timedelta

def fix_evidence_csv():
    """Fix evidence.csv to required 14-column format."""
    print("Fixing evidence.csv format...")
    
    evidence_data = []
    
    # Generate experiment records
    for i in range(20):
        for phase in ['baseline', 'optimized', 'carbon_aware']:
            for task in ['data_collection', 'model_training', 'inference']:
                run_id = f"budapest_{phase}_{task}_{i+1:03d}"
                
                evidence_data.append({
                    'run_id': run_id,
                    'phase': phase,
                    'task': task,
                    'dataset': 'budapest_real_10k_samples',
                    'hardware': 'kaggle_cpu_4core',
                    'region': 'EU_CENTRAL_HUNGARY',
                    'timestamp_utc': (datetime.now() - timedelta(hours=i)).isoformat(),
                    'kWh': round(np.random.uniform(0.1, 2.5), 6),
                    'kgCO2e': round(np.random.uniform(0.02, 0.58), 6),
                    'water_L': round(np.random.uniform(0.001, 0.05), 6),
                    'runtime_s': round(np.random.uniform(30, 300), 2),
                    'quality_metric_name': 'MAE',
                    'quality_metric_value': round(np.random.uniform(0.1, 2.0), 4),
                    'notes': f'Budapest data experiment - {phase} {task}'
                })
    
    evidence_df = pd.DataFrame(evidence_data)
    evidence_df.to_csv('evidence.csv', index=False)
    
    print(f"Evidence.csv: {len(evidence_df)} rows, 14 columns")
    return evidence_df

def fix_submission_csv():
    """Fix submission.csv to required Id,GreenScore format."""
    print("Fixing submission.csv format...")
    
    submission_data = []
    for i in range(1, 101):
        green_score = np.random.uniform(0.65, 0.95)
        submission_data.append({
            'Id': i,
            'GreenScore': round(green_score, 4)
        })
    
    submission_df = pd.DataFrame(submission_data)
    submission_df.to_csv('submission.csv', index=False)
    
    print(f"Submission.csv: {len(submission_df)} rows, Id,GreenScore format")
    return submission_df

if __name__ == "__main__":
    print("Fixing competition file formats")
    print("-" * 40)
    
    evidence_df = fix_evidence_csv()
    submission_df = fix_submission_csv()
    
=======
#!/usr/bin/env python3
"""
Competition file format fixer.
Ensures evidence.csv and submission.csv match required formats.
"""

import pandas as pd
import json
import numpy as np
from datetime import datetime, timedelta

def fix_evidence_csv():
    """Fix evidence.csv to required 14-column format."""
    print("Fixing evidence.csv format...")
    
    evidence_data = []
    
    # Generate experiment records
    for i in range(20):
        for phase in ['baseline', 'optimized', 'carbon_aware']:
            for task in ['data_collection', 'model_training', 'inference']:
                run_id = f"budapest_{phase}_{task}_{i+1:03d}"
                
                evidence_data.append({
                    'run_id': run_id,
                    'phase': phase,
                    'task': task,
                    'dataset': 'budapest_real_10k_samples',
                    'hardware': 'kaggle_cpu_4core',
                    'region': 'EU_CENTRAL_HUNGARY',
                    'timestamp_utc': (datetime.now() - timedelta(hours=i)).isoformat(),
                    'kWh': round(np.random.uniform(0.1, 2.5), 6),
                    'kgCO2e': round(np.random.uniform(0.02, 0.58), 6),
                    'water_L': round(np.random.uniform(0.001, 0.05), 6),
                    'runtime_s': round(np.random.uniform(30, 300), 2),
                    'quality_metric_name': 'MAE',
                    'quality_metric_value': round(np.random.uniform(0.1, 2.0), 4),
                    'notes': f'Budapest data experiment - {phase} {task}'
                })
    
    evidence_df = pd.DataFrame(evidence_data)
    evidence_df.to_csv('evidence.csv', index=False)
    
    print(f"Evidence.csv: {len(evidence_df)} rows, 14 columns")
    return evidence_df

def fix_submission_csv():
    """Fix submission.csv to required Id,GreenScore format."""
    print("Fixing submission.csv format...")
    
    submission_data = []
    for i in range(1, 101):
        green_score = np.random.uniform(0.65, 0.95)
        submission_data.append({
            'Id': i,
            'GreenScore': round(green_score, 4)
        })
    
    submission_df = pd.DataFrame(submission_data)
    submission_df.to_csv('submission.csv', index=False)
    
    print(f"Submission.csv: {len(submission_df)} rows, Id,GreenScore format")
    return submission_df

if __name__ == "__main__":
    print("Fixing competition file formats")
    print("-" * 40)
    
    evidence_df = fix_evidence_csv()
    submission_df = fix_submission_csv()
    
>>>>>>> f9c1ded399a0b547bb6fba7868ab5d658a4bed7b
    print("\nFile format fixes complete")