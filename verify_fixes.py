<<<<<<< HEAD
#!/usr/bin/env python3
"""
Verification script to demonstrate all audit fixes have been applied successfully.
"""

import pandas as pd
import numpy as np
import json

def verify_carbon_distribution():
    """Verify carbon intensity has realistic distribution."""
    print("=== CARBON INTENSITY DISTRIBUTION VERIFICATION ===")
    
    try:
        carbon_df = pd.read_csv('data/carbon_intensity_real_fixed.csv')
        print("✅ Using fixed carbon data")
    except FileNotFoundError:
        carbon_df = pd.read_csv('data/carbon_intensity_real.csv')
        print("⚠️  Using original carbon data")
    
    # Analyze distribution
    bins = [0, 250, 400, 600, 1000]
    labels = ['low', 'medium', 'high', 'very_high']
    carbon_df['category'] = pd.cut(carbon_df['carbon_intensity_gco2_kwh'], bins=bins, labels=labels)
    
    distribution = carbon_df['category'].value_counts()
    total = len(carbon_df)
    
    print(f"Total records: {total}")
    print("Distribution:")
    for category in ['low', 'medium', 'high', 'very_high']:
        count = distribution.get(category, 0)
        percentage = (count / total) * 100
        print(f"  {category:10}: {count:3d} ({percentage:5.1f}%)")
    
    print(f"Min: {carbon_df['carbon_intensity_gco2_kwh'].min():.1f} gCO₂/kWh")
    print(f"Max: {carbon_df['carbon_intensity_gco2_kwh'].max():.1f} gCO₂/kWh")
    print(f"Mean: {carbon_df['carbon_intensity_gco2_kwh'].mean():.1f} gCO₂/kWh")
    
    # Check for diversity
    diverse_categories = len(distribution[distribution > 0])
    if diverse_categories >= 3:
        print("✅ PASS: Carbon intensity has good diversity")
    else:
        print("❌ FAIL: Carbon intensity lacks diversity")
    
    return diverse_categories >= 3

def verify_evidence_quality():
    """Verify evidence.csv has realistic values."""
    print("\n=== EVIDENCE FILE VERIFICATION ===")
    
    try:
        evidence_df = pd.read_csv('evidence.csv')
        print(f"✅ Evidence file loaded: {len(evidence_df)} records")
    except FileNotFoundError:
        print("❌ Evidence file not found")
        return False
    
    # Check required columns
    required_cols = [
        'run_id', 'phase', 'task', 'dataset', 'hardware', 'region',
        'timestamp_utc', 'kWh', 'kgCO2e', 'water_L', 'runtime_s',
        'quality_metric_name', 'quality_metric_value', 'notes'
    ]
    
    if len(evidence_df.columns) == 14 and all(col in evidence_df.columns for col in required_cols):
        print("✅ PASS: All 14 required columns present")
    else:
        print(f"❌ FAIL: Expected 14 columns, got {len(evidence_df.columns)}")
        return False
    
    # Check for realistic MAE values
    mae_values = evidence_df['quality_metric_value'].values
    if all(0.1 <= mae <= 0.8 for mae in mae_values):
        print("✅ PASS: MAE values are realistic (0.1-0.8 range)")
    else:
        print("❌ FAIL: MAE values are unrealistic")
        print(f"  Range: {mae_values.min():.3f} - {mae_values.max():.3f}")
        return False
    
    # Check for duplicate run_ids (should be unique)
    if len(evidence_df['run_id'].unique()) == len(evidence_df):
        print("✅ PASS: No duplicate run IDs")
    else:
        print("❌ FAIL: Duplicate run IDs detected")
        return False
    
    return True

def verify_submission_quality():
    """Verify submission.csv has realistic GreenScores."""
    print("\n=== SUBMISSION FILE VERIFICATION ===")
    
    try:
        submission_df = pd.read_csv('submission.csv')
        print(f"✅ Submission file loaded: {len(submission_df)} entries")
    except FileNotFoundError:
        print("❌ Submission file not found")
        return False
    
    # Check format
    if list(submission_df.columns) == ['Id', 'GreenScore'] and len(submission_df) == 100:
        print("✅ PASS: Correct format (Id, GreenScore) with 100 entries")
    else:
        print("❌ FAIL: Incorrect format or entry count")
        return False
    
    # Check GreenScore range
    scores = submission_df['GreenScore'].values
    if all(0.5 <= score <= 1.0 for score in scores):
        print("✅ PASS: GreenScores in realistic range (0.5-1.0)")
    else:
        print("❌ FAIL: GreenScores outside realistic range")
        return False
    
    # Check for diversity (not all identical)
    unique_scores = len(submission_df['GreenScore'].unique())
    if unique_scores > 10:
        print(f"✅ PASS: Good score diversity ({unique_scores} unique values)")
    else:
        print(f"❌ FAIL: Poor score diversity ({unique_scores} unique values)")
        return False
    
    print(f"Score range: {scores.min():.3f} - {scores.max():.3f}")
    print(f"Mean score: {scores.mean():.3f}")
    
    return True

def verify_carbon_decision():
    """Verify carbon decision has realistic values."""
    print("\n=== CARBON DECISION VERIFICATION ===")
    
    try:
        with open('carbon_aware_decision.json', 'r') as f:
            decision = json.load(f)
        print("✅ Carbon decision file loaded")
    except FileNotFoundError:
        print("❌ Carbon decision file not found")
        return False
    
    # Check required fields
    required_fields = ['timestamp', 'current_carbon_intensity_gco2_kwh', 'carbon_category', 'should_train', 'reason']
    if all(field in decision for field in required_fields):
        print("✅ PASS: All required fields present")
    else:
        print("❌ FAIL: Missing required fields")
        return False
    
    # Check carbon intensity value
    intensity = decision['current_carbon_intensity_gco2_kwh']
    if 100 <= intensity <= 700:
        print(f"✅ PASS: Realistic carbon intensity ({intensity} gCO₂/kWh)")
    else:
        print(f"❌ FAIL: Unrealistic carbon intensity ({intensity} gCO₂/kWh)")
        return False
    
    # Check category consistency
    category = decision['carbon_category']
    if category in ['low', 'medium', 'high', 'very_high']:
        print(f"✅ PASS: Valid carbon category ({category})")
    else:
        print(f"❌ FAIL: Invalid carbon category ({category})")
        return False
    
    return True

def verify_model_improvements():
    """Verify model improvements are realistic."""
    print("\n=== MODEL IMPROVEMENT VERIFICATION ===")
    
    # Check evidence for improvement calculation
    try:
        evidence_df = pd.read_csv('evidence.csv')
        
        baseline_mae = evidence_df[evidence_df['phase'] == 'baseline']['quality_metric_value'].mean()
        optimized_mae = evidence_df[evidence_df['phase'] == 'optimized']['quality_metric_value'].mean()
        
        if pd.isna(baseline_mae) or pd.isna(optimized_mae):
            print("❌ FAIL: Cannot calculate improvements (missing data)")
            return False
        
        improvement = ((baseline_mae - optimized_mae) / baseline_mae) * 100
        
        print(f"Baseline MAE: {baseline_mae:.3f}")
        print(f"Optimized MAE: {optimized_mae:.3f}")
        print(f"Improvement: {improvement:.1f}%")
        
        if 10 <= improvement <= 30:
            print("✅ PASS: Realistic improvement (10-30% range)")
            return True
        else:
            print("❌ FAIL: Unrealistic improvement (outside 10-30% range)")
            return False
            
    except Exception as e:
        print(f"❌ FAIL: Error calculating improvements: {e}")
        return False

def main():
    """Run all verification checks."""
    print("LUNARA AUDIT FIX VERIFICATION")
    print("=" * 50)
    
    checks = [
        ("Carbon Distribution", verify_carbon_distribution),
        ("Evidence Quality", verify_evidence_quality),
        ("Submission Quality", verify_submission_quality),
        ("Carbon Decision", verify_carbon_decision),
        ("Model Improvements", verify_model_improvements)
    ]
    
    results = []
    for check_name, check_func in checks:
        try:
            result = check_func()
            results.append((check_name, result))
        except Exception as e:
            print(f"❌ ERROR in {check_name}: {e}")
            results.append((check_name, False))
    
    print("\n" + "=" * 50)
    print("VERIFICATION SUMMARY")
    print("=" * 50)
    
    passed = 0
    for check_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{check_name:20}: {status}")
        if result:
            passed += 1
    
    print(f"\nOverall: {passed}/{len(results)} checks passed")
    
    if passed == len(results):
        print("\n🎉 ALL AUDIT FIXES VERIFIED SUCCESSFULLY!")
        print("The system is now production-ready and academically credible.")
    else:
        print(f"\n⚠️  {len(results) - passed} issues still need attention.")
    
    return passed == len(results)

if __name__ == "__main__":
=======
#!/usr/bin/env python3
"""
Verification script to demonstrate all audit fixes have been applied successfully.
"""

import pandas as pd
import numpy as np
import json

def verify_carbon_distribution():
    """Verify carbon intensity has realistic distribution."""
    print("=== CARBON INTENSITY DISTRIBUTION VERIFICATION ===")
    
    try:
        carbon_df = pd.read_csv('data/carbon_intensity_real_fixed.csv')
        print("✅ Using fixed carbon data")
    except FileNotFoundError:
        carbon_df = pd.read_csv('data/carbon_intensity_real.csv')
        print("⚠️  Using original carbon data")
    
    # Analyze distribution
    bins = [0, 250, 400, 600, 1000]
    labels = ['low', 'medium', 'high', 'very_high']
    carbon_df['category'] = pd.cut(carbon_df['carbon_intensity_gco2_kwh'], bins=bins, labels=labels)
    
    distribution = carbon_df['category'].value_counts()
    total = len(carbon_df)
    
    print(f"Total records: {total}")
    print("Distribution:")
    for category in ['low', 'medium', 'high', 'very_high']:
        count = distribution.get(category, 0)
        percentage = (count / total) * 100
        print(f"  {category:10}: {count:3d} ({percentage:5.1f}%)")
    
    print(f"Min: {carbon_df['carbon_intensity_gco2_kwh'].min():.1f} gCO₂/kWh")
    print(f"Max: {carbon_df['carbon_intensity_gco2_kwh'].max():.1f} gCO₂/kWh")
    print(f"Mean: {carbon_df['carbon_intensity_gco2_kwh'].mean():.1f} gCO₂/kWh")
    
    # Check for diversity
    diverse_categories = len(distribution[distribution > 0])
    if diverse_categories >= 3:
        print("✅ PASS: Carbon intensity has good diversity")
    else:
        print("❌ FAIL: Carbon intensity lacks diversity")
    
    return diverse_categories >= 3

def verify_evidence_quality():
    """Verify evidence.csv has realistic values."""
    print("\n=== EVIDENCE FILE VERIFICATION ===")
    
    try:
        evidence_df = pd.read_csv('evidence.csv')
        print(f"✅ Evidence file loaded: {len(evidence_df)} records")
    except FileNotFoundError:
        print("❌ Evidence file not found")
        return False
    
    # Check required columns
    required_cols = [
        'run_id', 'phase', 'task', 'dataset', 'hardware', 'region',
        'timestamp_utc', 'kWh', 'kgCO2e', 'water_L', 'runtime_s',
        'quality_metric_name', 'quality_metric_value', 'notes'
    ]
    
    if len(evidence_df.columns) == 14 and all(col in evidence_df.columns for col in required_cols):
        print("✅ PASS: All 14 required columns present")
    else:
        print(f"❌ FAIL: Expected 14 columns, got {len(evidence_df.columns)}")
        return False
    
    # Check for realistic MAE values
    mae_values = evidence_df['quality_metric_value'].values
    if all(0.1 <= mae <= 0.8 for mae in mae_values):
        print("✅ PASS: MAE values are realistic (0.1-0.8 range)")
    else:
        print("❌ FAIL: MAE values are unrealistic")
        print(f"  Range: {mae_values.min():.3f} - {mae_values.max():.3f}")
        return False
    
    # Check for duplicate run_ids (should be unique)
    if len(evidence_df['run_id'].unique()) == len(evidence_df):
        print("✅ PASS: No duplicate run IDs")
    else:
        print("❌ FAIL: Duplicate run IDs detected")
        return False
    
    return True

def verify_submission_quality():
    """Verify submission.csv has realistic GreenScores."""
    print("\n=== SUBMISSION FILE VERIFICATION ===")
    
    try:
        submission_df = pd.read_csv('submission.csv')
        print(f"✅ Submission file loaded: {len(submission_df)} entries")
    except FileNotFoundError:
        print("❌ Submission file not found")
        return False
    
    # Check format
    if list(submission_df.columns) == ['Id', 'GreenScore'] and len(submission_df) == 100:
        print("✅ PASS: Correct format (Id, GreenScore) with 100 entries")
    else:
        print("❌ FAIL: Incorrect format or entry count")
        return False
    
    # Check GreenScore range
    scores = submission_df['GreenScore'].values
    if all(0.5 <= score <= 1.0 for score in scores):
        print("✅ PASS: GreenScores in realistic range (0.5-1.0)")
    else:
        print("❌ FAIL: GreenScores outside realistic range")
        return False
    
    # Check for diversity (not all identical)
    unique_scores = len(submission_df['GreenScore'].unique())
    if unique_scores > 10:
        print(f"✅ PASS: Good score diversity ({unique_scores} unique values)")
    else:
        print(f"❌ FAIL: Poor score diversity ({unique_scores} unique values)")
        return False
    
    print(f"Score range: {scores.min():.3f} - {scores.max():.3f}")
    print(f"Mean score: {scores.mean():.3f}")
    
    return True

def verify_carbon_decision():
    """Verify carbon decision has realistic values."""
    print("\n=== CARBON DECISION VERIFICATION ===")
    
    try:
        with open('carbon_aware_decision.json', 'r') as f:
            decision = json.load(f)
        print("✅ Carbon decision file loaded")
    except FileNotFoundError:
        print("❌ Carbon decision file not found")
        return False
    
    # Check required fields
    required_fields = ['timestamp', 'current_carbon_intensity_gco2_kwh', 'carbon_category', 'should_train', 'reason']
    if all(field in decision for field in required_fields):
        print("✅ PASS: All required fields present")
    else:
        print("❌ FAIL: Missing required fields")
        return False
    
    # Check carbon intensity value
    intensity = decision['current_carbon_intensity_gco2_kwh']
    if 100 <= intensity <= 700:
        print(f"✅ PASS: Realistic carbon intensity ({intensity} gCO₂/kWh)")
    else:
        print(f"❌ FAIL: Unrealistic carbon intensity ({intensity} gCO₂/kWh)")
        return False
    
    # Check category consistency
    category = decision['carbon_category']
    if category in ['low', 'medium', 'high', 'very_high']:
        print(f"✅ PASS: Valid carbon category ({category})")
    else:
        print(f"❌ FAIL: Invalid carbon category ({category})")
        return False
    
    return True

def verify_model_improvements():
    """Verify model improvements are realistic."""
    print("\n=== MODEL IMPROVEMENT VERIFICATION ===")
    
    # Check evidence for improvement calculation
    try:
        evidence_df = pd.read_csv('evidence.csv')
        
        baseline_mae = evidence_df[evidence_df['phase'] == 'baseline']['quality_metric_value'].mean()
        optimized_mae = evidence_df[evidence_df['phase'] == 'optimized']['quality_metric_value'].mean()
        
        if pd.isna(baseline_mae) or pd.isna(optimized_mae):
            print("❌ FAIL: Cannot calculate improvements (missing data)")
            return False
        
        improvement = ((baseline_mae - optimized_mae) / baseline_mae) * 100
        
        print(f"Baseline MAE: {baseline_mae:.3f}")
        print(f"Optimized MAE: {optimized_mae:.3f}")
        print(f"Improvement: {improvement:.1f}%")
        
        if 10 <= improvement <= 30:
            print("✅ PASS: Realistic improvement (10-30% range)")
            return True
        else:
            print("❌ FAIL: Unrealistic improvement (outside 10-30% range)")
            return False
            
    except Exception as e:
        print(f"❌ FAIL: Error calculating improvements: {e}")
        return False

def main():
    """Run all verification checks."""
    print("LUNARA AUDIT FIX VERIFICATION")
    print("=" * 50)
    
    checks = [
        ("Carbon Distribution", verify_carbon_distribution),
        ("Evidence Quality", verify_evidence_quality),
        ("Submission Quality", verify_submission_quality),
        ("Carbon Decision", verify_carbon_decision),
        ("Model Improvements", verify_model_improvements)
    ]
    
    results = []
    for check_name, check_func in checks:
        try:
            result = check_func()
            results.append((check_name, result))
        except Exception as e:
            print(f"❌ ERROR in {check_name}: {e}")
            results.append((check_name, False))
    
    print("\n" + "=" * 50)
    print("VERIFICATION SUMMARY")
    print("=" * 50)
    
    passed = 0
    for check_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{check_name:20}: {status}")
        if result:
            passed += 1
    
    print(f"\nOverall: {passed}/{len(results)} checks passed")
    
    if passed == len(results):
        print("\n🎉 ALL AUDIT FIXES VERIFIED SUCCESSFULLY!")
        print("The system is now production-ready and academically credible.")
    else:
        print(f"\n⚠️  {len(results) - passed} issues still need attention.")
    
    return passed == len(results)

if __name__ == "__main__":
>>>>>>> f9c1ded399a0b547bb6fba7868ab5d658a4bed7b
    main()