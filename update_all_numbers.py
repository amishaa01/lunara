#!/usr/bin/env python3
"""
Update all LUNARA files with correct numbers from CONFIG.py
Run this to ensure consistency across all documentation and code
"""

import re
from pathlib import Path
from CONFIG import *

print("=" * 60)
print("LUNARA - Updating All Files with Correct Numbers")
print("=" * 60)

# Files to update
files_to_update = [
    'main_5k.py',
    'main_clean.py',
    'main.py',
    'main_fixed.py',
    'main_production_ready.py',
    'lunara_demo.py'
]

updates_made = 0

for filename in files_to_update:
    filepath = Path(filename)
    if not filepath.exists():
        print(f"⚠️  Skipping {filename} (not found)")
        continue
    
    print(f"\n📝 Updating {filename}...")
    
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    original_content = content
    
    # Update Budapest buildings number
    content = re.sub(
        r'BUDAPEST_BUILDINGS\s*=\s*180000',
        f'BUDAPEST_HOUSEHOLDS = {BUDAPEST_HOUSEHOLDS}  # Updated: 800k households (not 180k buildings)',
        content
    )
    
    # Update grid carbon factor
    content = re.sub(
        r'HUNGARIAN_GRID_CARBON\s*=\s*0\.285',
        f'HUNGARIAN_GRID_CARBON = {HUNGARIAN_GRID_CARBON_AVG}  # Updated: 180 gCO2/kWh (2024 MAVIR average)',
        content
    )
    
    # Update comments mentioning 180k
    content = re.sub(
        r'180,?000\s+buildings',
        f'{BUDAPEST_HOUSEHOLDS:,} households',
        content,
        flags=re.IGNORECASE
    )
    
    if content != original_content:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"  ✅ Updated {filename}")
        updates_made += 1
    else:
        print(f"  ℹ️  No changes needed in {filename}")

print("\n" + "=" * 60)
print(f"✅ Update complete! {updates_made} files modified.")
print("=" * 60)

# Generate updated impact_math.csv
print("\n📊 Generating updated impact_math.csv...")

import csv

scenarios = [
    {
        'scenario': 'conservative',
        'households_total': BUDAPEST_HOUSEHOLDS,
        'adoption_rate': 0.05,
        'households_using_lunara': ADOPTION_SCENARIOS['conservative']['households'],
        'energy_saved_kwh_per_household_year': ENERGY_SAVED_KWH_PER_HOUSEHOLD_YEAR,
        'carbon_saved_kg_per_household_year': CARBON_SAVED_KG_PER_HOUSEHOLD_YEAR,
        'cost_saved_eur_per_household_year': COST_SAVED_EUR_PER_HOUSEHOLD_YEAR,
        **calculate_impact(ADOPTION_SCENARIOS['conservative']['households']),
        'assumptions': 'Conservative: 5% adoption (early adopters), validated 37.9% reduction, 180 gCO2/kWh grid',
        'sensitivity_range': '±20%'
    },
    {
        'scenario': 'moderate',
        'households_total': BUDAPEST_HOUSEHOLDS,
        'adoption_rate': 0.10,
        'households_using_lunara': ADOPTION_SCENARIOS['moderate']['households'],
        'energy_saved_kwh_per_household_year': ENERGY_SAVED_KWH_PER_HOUSEHOLD_YEAR,
        'carbon_saved_kg_per_household_year': CARBON_SAVED_KG_PER_HOUSEHOLD_YEAR,
        'cost_saved_eur_per_household_year': COST_SAVED_EUR_PER_HOUSEHOLD_YEAR,
        **calculate_impact(ADOPTION_SCENARIOS['moderate']['households']),
        'assumptions': 'Moderate: 10% adoption (2-year rollout), validated savings, current prices',
        'sensitivity_range': '±15%'
    },
    {
        'scenario': 'aggressive',
        'households_total': BUDAPEST_HOUSEHOLDS,
        'adoption_rate': 0.30,
        'households_using_lunara': ADOPTION_SCENARIOS['aggressive']['households'],
        'energy_saved_kwh_per_household_year': ENERGY_SAVED_KWH_PER_HOUSEHOLD_YEAR,
        'carbon_saved_kg_per_household_year': CARBON_SAVED_KG_PER_HOUSEHOLD_YEAR,
        'cost_saved_eur_per_household_year': COST_SAVED_EUR_PER_HOUSEHOLD_YEAR,
        **calculate_impact(ADOPTION_SCENARIOS['aggressive']['households']),
        'assumptions': 'Aggressive: 30% adoption (5-year citywide), district heating partnerships',
        'sensitivity_range': '±25%'
    },
    {
        'scenario': 'hungary_expansion',
        'households_total': REGIONAL_EXPANSION['hungary']['households'],
        'adoption_rate': 0.10,
        'households_using_lunara': int(REGIONAL_EXPANSION['hungary']['households'] * 0.10),
        'energy_saved_kwh_per_household_year': ENERGY_SAVED_KWH_PER_HOUSEHOLD_YEAR,
        'carbon_saved_kg_per_household_year': CARBON_SAVED_KG_PER_HOUSEHOLD_YEAR,
        'cost_saved_eur_per_household_year': COST_SAVED_EUR_PER_HOUSEHOLD_YEAR,
        **calculate_impact(int(REGIONAL_EXPANSION['hungary']['households'] * 0.10)),
        'assumptions': 'Hungary expansion: 10% of all Hungarian cities (Year 3-5)',
        'sensitivity_range': '±30%'
    },
    {
        'scenario': 'central_europe',
        'households_total': REGIONAL_EXPANSION['central_europe']['households'],
        'adoption_rate': 0.05,
        'households_using_lunara': int(REGIONAL_EXPANSION['central_europe']['households'] * 0.05),
        'energy_saved_kwh_per_household_year': ENERGY_SAVED_KWH_PER_HOUSEHOLD_YEAR,
        'carbon_saved_kg_per_household_year': CARBON_SAVED_KG_PER_HOUSEHOLD_YEAR,
        'cost_saved_eur_per_household_year': COST_SAVED_EUR_PER_HOUSEHOLD_YEAR,
        **calculate_impact(int(REGIONAL_EXPANSION['central_europe']['households'] * 0.05)),
        'assumptions': 'Central Europe: 5% of Poland, Czech, Slovakia, Romania (Year 5-10)',
        'sensitivity_range': '±40%'
    }
]

with open('impact_math_updated.csv', 'w', newline='', encoding='utf-8') as f:
    fieldnames = [
        'scenario', 'households_total', 'adoption_rate', 'households_using_lunara',
        'energy_saved_kwh_per_household_year', 'carbon_saved_kg_per_household_year',
        'cost_saved_eur_per_household_year', 'households', 'energy_saved_gwh_year',
        'carbon_saved_tonnes_year', 'cost_saved_million_eur_year', 'cars_equivalent',
        'trees_equivalent', 'assumptions', 'sensitivity_range'
    ]
    
    # Remove duplicate 'households' field
    fieldnames = [f for i, f in enumerate(fieldnames) if f != 'households' or i == fieldnames.index('households')]
    
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    
    for scenario in scenarios:
        # Remove duplicate households key
        if 'households' in scenario and scenario['households'] == scenario.get('households_using_lunara'):
            del scenario['households']
        writer.writerow(scenario)

print("✅ Generated impact_math_updated.csv")

print("\n📋 Summary of Correct Numbers:")
print(f"  Budapest households: {BUDAPEST_HOUSEHOLDS:,}")
print(f"  Energy saved per household: {ENERGY_SAVED_KWH_PER_HOUSEHOLD_YEAR:,.0f} kWh/year")
print(f"  Carbon saved per household: {CARBON_SAVED_KG_PER_HOUSEHOLD_YEAR:.0f} kg/year")
print(f"  Cost saved per household: €{COST_SAVED_EUR_PER_HOUSEHOLD_YEAR:.0f}/year")
print(f"\n  Impact at 30% adoption:")
impact_30 = calculate_impact(ADOPTION_SCENARIOS['aggressive']['households'])
print(f"    Households: {impact_30['households']:,}")
print(f"    Carbon saved: {impact_30['carbon_saved_tonnes_year']:,.0f} tonnes/year")
print(f"    Cost saved: €{impact_30['cost_saved_million_eur_year']:.1f}M/year")

print("\n✅ All updates complete!")
print("Next steps:")
print("  1. Review impact_math_updated.csv")
print("  2. Replace impact_math.csv with updated version")
print("  3. Run main_codecarbon.py for hardware measurement")
print("  4. Update README.md with correct numbers")
