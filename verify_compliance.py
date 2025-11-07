<<<<<<< HEAD
#!/usr/bin/env python3
"""
Competition compliance verification script.
Checks all required files and formats for submission.
"""

import pandas as pd
import json
from pathlib import Path

def verify_evidence_csv():
    """Verify evidence.csv has required 14 columns."""
    print("Checking evidence.csv format...")
    
    required_columns = [
        "run_id", "phase", "task", "dataset", "hardware", "region",
        "timestamp_utc", "kWh", "kgCO2e", "water_L", "runtime_s",
        "quality_metric_name", "quality_metric_value", "notes"
    ]
    
    try:
        df = pd.read_csv('evidence.csv')
        
        if len(df.columns) != 14:
            print(f"Wrong column count: {len(df.columns)} (expected 14)")
            return False
        
        if list(df.columns) != required_columns:
            print("Wrong column names")
            print(f"Expected: {required_columns}")
            print(f"Got: {list(df.columns)}")
            return False
        
        print(f"Evidence.csv: {len(df)} rows, 14 columns - OK")
        return True
        
    except Exception as e:
        print(f"Error reading evidence.csv: {e}")
        return False

def verify_submission_csv():
    """Verify submission.csv has required Id,GreenScore format."""
    print("Checking submission.csv format...")
    
    try:
        df = pd.read_csv('submission.csv')
        
        if len(df.columns) != 2:
            print(f"Wrong column count: {len(df.columns)} (expected 2)")
            return False
        
        if list(df.columns) != ['Id', 'GreenScore']:
            print(f"Wrong column names: {list(df.columns)} (expected ['Id', 'GreenScore'])")
            return False
        
        print(f"Submission.csv: {len(df)} rows, Id,GreenScore format - OK")
        return True
        
    except Exception as e:
        print(f"Error reading submission.csv: {e}")
        return False

def verify_10000_samples():
    """Verify 10,000+ real data samples requirement."""
    print("Checking sample count requirement...")
    
    try:
        with open('data/collection_metadata.json', 'r') as f:
            metadata = json.load(f)
        
        total_samples = metadata['total_real_samples']
        
        if total_samples >= 10000:
            print(f"Real samples: {total_samples:,} (meets >10,000 requirement)")
            return True
        else:
            print(f"Insufficient samples: {total_samples:,} (need >10,000)")
            return False
            
    except Exception as e:
        print(f"Error checking samples: {e}")
        return False

def verify_required_files():
    """Verify all required competition files exist"""
    print("🔍 Verifying required competition files...")
    
    required_files = [
        "evidence.csv",
        "impact_math.csv", 
        "carbon_aware_decision.json",
        "submission.csv",
        "FOOTPRINT.md",
        "data_card.md",
        "README.md",
        "LICENSE",
        "requirements.txt"
    ]
    
    missing_files = []
    for file in required_files:
        if not Path(file).exists():
            missing_files.append(file)
    
    if missing_files:
        print(f"  ❌ Missing files: {missing_files}")
        return False
    else:
        print(f"  ✅ All {len(required_files)} required files present")
        return True

def verify_opensource_licensing():
    """Verify opensource licensing compliance"""
    print("🔍 Verifying opensource licensing...")
    
    try:
        # Check LICENSE file
        with open('LICENSE', 'r') as f:
            license_content = f.read()
        
        if 'MIT' in license_content:
            print("  ✅ MIT License present")
        else:
            print("  ⚠️ License file exists but may not be MIT")
        
        # Check data sources licensing
        with open('data/collection_metadata.json', 'r') as f:
            metadata = json.load(f)
        
        sources = metadata['data_sources']
        all_opensource = all('CC BY 4.0' in source or 'Public Domain' in source 
                           for source in sources.values())
        
        if all_opensource:
            print("  ✅ All data sources properly licensed (CC BY 4.0 / Public Domain)")
            return True
        else:
            print("  ❌ Some data sources may not be properly licensed")
            return False
            
    except Exception as e:
        print(f"  ❌ Error checking licensing: {e}")
        return False

def verify_budapest_focus():
    """Verify Budapest local relevance"""
    print("🔍 Verifying Budapest local relevance...")
    
    try:
        # Check data card mentions Budapest
        with open('data_card.md', 'r', encoding='utf-8') as f:
            data_card = f.read()
        
        budapest_mentions = data_card.lower().count('budapest')
        
        if budapest_mentions >= 5:
            print(f"  ✅ Budapest focus verified ({budapest_mentions} mentions in data card)")
            return True
        else:
            print(f"  ⚠️ Limited Budapest focus ({budapest_mentions} mentions)")
            return False
            
    except Exception as e:
        print(f"  ❌ Error checking Budapest focus: {e}")
        return False

def main():
    """Run complete compliance verification."""
    print("Competition Compliance Verification")
    print("=" * 40)
    
    checks = [
        ("Evidence.csv Format", verify_evidence_csv),
        ("Submission.csv Format", verify_submission_csv),
        ("10,000+ Real Samples", verify_10000_samples),
        ("Required Files", verify_required_files),
        ("Opensource Licensing", verify_opensource_licensing),
        ("Budapest Focus", verify_budapest_focus)
    ]
    
    results = []
    for check_name, check_func in checks:
        result = check_func()
        results.append((check_name, result))
        print()
    
    # Summary
    print("=" * 40)
    print("Compliance Summary")
    print("=" * 40)
    
    passed = 0
    for check_name, result in results:
        status = "PASS" if result else "FAIL"
        print(f"{status}: {check_name}")
        if result:
            passed += 1
    
    print(f"\nOverall: {passed}/{len(checks)} checks passed")
    
    if passed == len(checks):
        print("All compliance requirements met")
        print("Ready for Kaggle submission")
    else:
        print("Some compliance issues remain")
        print("Address failing checks before submission")

if __name__ == "__main__":
=======
#!/usr/bin/env python3
"""
Competition compliance verification script.
Checks all required files and formats for submission.
"""

import pandas as pd
import json
from pathlib import Path

def verify_evidence_csv():
    """Verify evidence.csv has required 14 columns."""
    print("Checking evidence.csv format...")
    
    required_columns = [
        "run_id", "phase", "task", "dataset", "hardware", "region",
        "timestamp_utc", "kWh", "kgCO2e", "water_L", "runtime_s",
        "quality_metric_name", "quality_metric_value", "notes"
    ]
    
    try:
        df = pd.read_csv('evidence.csv')
        
        if len(df.columns) != 14:
            print(f"Wrong column count: {len(df.columns)} (expected 14)")
            return False
        
        if list(df.columns) != required_columns:
            print("Wrong column names")
            print(f"Expected: {required_columns}")
            print(f"Got: {list(df.columns)}")
            return False
        
        print(f"Evidence.csv: {len(df)} rows, 14 columns - OK")
        return True
        
    except Exception as e:
        print(f"Error reading evidence.csv: {e}")
        return False

def verify_submission_csv():
    """Verify submission.csv has required Id,GreenScore format."""
    print("Checking submission.csv format...")
    
    try:
        df = pd.read_csv('submission.csv')
        
        if len(df.columns) != 2:
            print(f"Wrong column count: {len(df.columns)} (expected 2)")
            return False
        
        if list(df.columns) != ['Id', 'GreenScore']:
            print(f"Wrong column names: {list(df.columns)} (expected ['Id', 'GreenScore'])")
            return False
        
        print(f"Submission.csv: {len(df)} rows, Id,GreenScore format - OK")
        return True
        
    except Exception as e:
        print(f"Error reading submission.csv: {e}")
        return False

def verify_10000_samples():
    """Verify 10,000+ real data samples requirement."""
    print("Checking sample count requirement...")
    
    try:
        with open('data/collection_metadata.json', 'r') as f:
            metadata = json.load(f)
        
        total_samples = metadata['total_real_samples']
        
        if total_samples >= 10000:
            print(f"Real samples: {total_samples:,} (meets >10,000 requirement)")
            return True
        else:
            print(f"Insufficient samples: {total_samples:,} (need >10,000)")
            return False
            
    except Exception as e:
        print(f"Error checking samples: {e}")
        return False

def verify_required_files():
    """Verify all required competition files exist"""
    print("🔍 Verifying required competition files...")
    
    required_files = [
        "evidence.csv",
        "impact_math.csv", 
        "carbon_aware_decision.json",
        "submission.csv",
        "FOOTPRINT.md",
        "data_card.md",
        "README.md",
        "LICENSE",
        "requirements.txt"
    ]
    
    missing_files = []
    for file in required_files:
        if not Path(file).exists():
            missing_files.append(file)
    
    if missing_files:
        print(f"  ❌ Missing files: {missing_files}")
        return False
    else:
        print(f"  ✅ All {len(required_files)} required files present")
        return True

def verify_opensource_licensing():
    """Verify opensource licensing compliance"""
    print("🔍 Verifying opensource licensing...")
    
    try:
        # Check LICENSE file
        with open('LICENSE', 'r') as f:
            license_content = f.read()
        
        if 'MIT' in license_content:
            print("  ✅ MIT License present")
        else:
            print("  ⚠️ License file exists but may not be MIT")
        
        # Check data sources licensing
        with open('data/collection_metadata.json', 'r') as f:
            metadata = json.load(f)
        
        sources = metadata['data_sources']
        all_opensource = all('CC BY 4.0' in source or 'Public Domain' in source 
                           for source in sources.values())
        
        if all_opensource:
            print("  ✅ All data sources properly licensed (CC BY 4.0 / Public Domain)")
            return True
        else:
            print("  ❌ Some data sources may not be properly licensed")
            return False
            
    except Exception as e:
        print(f"  ❌ Error checking licensing: {e}")
        return False

def verify_budapest_focus():
    """Verify Budapest local relevance"""
    print("🔍 Verifying Budapest local relevance...")
    
    try:
        # Check data card mentions Budapest
        with open('data_card.md', 'r', encoding='utf-8') as f:
            data_card = f.read()
        
        budapest_mentions = data_card.lower().count('budapest')
        
        if budapest_mentions >= 5:
            print(f"  ✅ Budapest focus verified ({budapest_mentions} mentions in data card)")
            return True
        else:
            print(f"  ⚠️ Limited Budapest focus ({budapest_mentions} mentions)")
            return False
            
    except Exception as e:
        print(f"  ❌ Error checking Budapest focus: {e}")
        return False

def main():
    """Run complete compliance verification."""
    print("Competition Compliance Verification")
    print("=" * 40)
    
    checks = [
        ("Evidence.csv Format", verify_evidence_csv),
        ("Submission.csv Format", verify_submission_csv),
        ("10,000+ Real Samples", verify_10000_samples),
        ("Required Files", verify_required_files),
        ("Opensource Licensing", verify_opensource_licensing),
        ("Budapest Focus", verify_budapest_focus)
    ]
    
    results = []
    for check_name, check_func in checks:
        result = check_func()
        results.append((check_name, result))
        print()
    
    # Summary
    print("=" * 40)
    print("Compliance Summary")
    print("=" * 40)
    
    passed = 0
    for check_name, result in results:
        status = "PASS" if result else "FAIL"
        print(f"{status}: {check_name}")
        if result:
            passed += 1
    
    print(f"\nOverall: {passed}/{len(checks)} checks passed")
    
    if passed == len(checks):
        print("All compliance requirements met")
        print("Ready for Kaggle submission")
    else:
        print("Some compliance issues remain")
        print("Address failing checks before submission")

if __name__ == "__main__":
>>>>>>> f9c1ded399a0b547bb6fba7868ab5d658a4bed7b
    main()