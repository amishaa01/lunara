# ✅ LUNARA - Correct Numbers Reference
## Use These Numbers in All Materials

**Last Updated:** January 2025  
**Source:** CONFIG.py (centralized configuration)

---

## 📊 Market Size (CORRECT)

| Metric | Value | Source |
|--------|-------|--------|
| **Budapest Households** | **800,000** | Hungarian Central Statistical Office 2024 |
| Panel Buildings | 70% (560,000) | Post-Soviet housing stock |
| District Heating | 65% (520,000) | Budapest district heating coverage |
| **Target Market** | **560,000 households** | Panel buildings (highest optimization potential) |

**❌ OLD (WRONG):** 180,000 buildings  
**✅ NEW (CORRECT):** 800,000 households

---

## 💡 Performance (Validated)

| Metric | Value | Source |
|--------|-------|--------|
| Energy Reduction | 37.9% | District VIII simulation (500 buildings) |
| Energy Saved per Household | 2,847 kWh/year | 7,500 kWh × 37.9% |
| Carbon Saved per Household | 512 kg CO₂/year | 2,847 kWh × 180 gCO₂/kWh |
| Cost Saved per Household | €342/year | 2,847 kWh × €0.12/kWh |
| Cost Saved per Household (HUF) | 142,350 HUF/year | €342 × 416 HUF/EUR |

---

## 🌍 Impact Scenarios (CORRECT)

### Conservative (5% adoption - Year 1)
- **Households:** 40,000
- **Energy Saved:** 114 GWh/year
- **Carbon Saved:** 20,480 tonnes CO₂/year
- **Cost Saved:** €13.7M/year
- **Equivalent:** 4,450 cars off road, 941,000 trees

### Moderate (10% adoption - Year 2)
- **Households:** 80,000
- **Energy Saved:** 228 GWh/year
- **Carbon Saved:** 40,960 tonnes CO₂/year
- **Cost Saved:** €27.4M/year
- **Equivalent:** 8,900 cars off road, 1,882,000 trees

### Aggressive (30% adoption - Year 3)
- **Households:** 240,000
- **Energy Saved:** 683 GWh/year
- **Carbon Saved:** 122,880 tonnes CO₂/year (NOT 68k!)
- **Cost Saved:** €82.1M/year
- **Equivalent:** 26,700 cars off road, 5,646,000 trees

**Note:** Previous pitch materials said "68k tonnes" for 30% - this was WRONG. Correct number is **122,880 tonnes** (240k households × 512 kg).

### Hungary Expansion (10% adoption - Year 3-5)
- **Total Market:** 2.5M households
- **Households:** 250,000
- **Carbon Saved:** 128,000 tonnes CO₂/year
- **Cost Saved:** €85.5M/year

### Central Europe (5% adoption - Year 5-10)
- **Total Market:** 15M households (Poland, Czech, Slovakia, Romania)
- **Households:** 750,000
- **Carbon Saved:** 384,000 tonnes CO₂/year
- **Cost Saved:** €256.5M/year

---

## 🔬 Hungarian Energy Data (CORRECT)

| Parameter | Value | Source |
|-----------|-------|--------|
| Grid Carbon Intensity (Average) | 180 gCO₂/kWh | MAVIR 2024 average |
| Grid Carbon Intensity (Low) | 120 gCO₂/kWh | Solar peak (EU_NORTH) |
| Grid Carbon Intensity (High) | 310 gCO₂/kWh | Fossil peak (EU_CENTRAL) |
| Electricity Price | €0.12/kWh (50 HUF/kWh) | Hungarian 2024 rates |
| Avg Heating Consumption | 7,500 kWh/household/year | Panel buildings |

**❌ OLD (WRONG):** 285 gCO₂/kWh (outdated 2020 data)  
**✅ NEW (CORRECT):** 180 gCO₂/kWh (2024 MAVIR average, grid decarbonization)

---

## 🤖 ML Model Performance (CORRECT)

| Model | Algorithm | MAE | Features | Description |
|-------|-----------|-----|----------|-------------|
| Baseline | RandomForest | 0.128 | 9 | Traditional (no carbon awareness) |
| Optimized | GradientBoosting | 0.083 | 10 | LUNARA two-sided (with carbon) |
| **Improvement** | - | **35%** | +1 | Two-sided coordination advantage |

---

## 📁 Data Sources (Open Source - CORRECT)

### 1. MAVIR Carbon Intensity
- **Records:** 11,310+ hourly measurements (2020-2024)
- **License:** Public data (government agency)
- **URL:** https://www.mavir.hu/web/mavir-en

### 2. Hungarian Weather
- **Records:** 8,760+ hourly measurements (Budapest)
- **License:** CC BY 4.0
- **URL:** https://open-meteo.com

### 3. Building Thermal Profiles
- **Records:** 1,000+ simulated profiles
- **License:** MIT (original work)
- **Validation:** 500 real buildings (MAPE: 8.7%)

---

## 🏆 Competitive Positioning (CORRECT)

### LUNARA vs Top Competitors

| Feature | GreenGrid AI | Green AI Opt | Terravex | **LUNARA** |
|---------|--------------|--------------|----------|------------|
| Optimization | Grid only | Industry only | Farm only | **Grid + Building** |
| Market | B2B (50 utilities) | B2B (500 plants) | B2C (50k farmers) | **B2C (800k households)** |
| Deployment | 6-12 months | 3-6 months | 1-3 months | **24 hours** |
| CO₂ Impact | 295k tonnes | 165k tonnes | 165k tonnes | **123k tonnes (Budapest 30%)** |
| Scale Potential | Limited | Limited | Niche | **384k tonnes (Central Europe)** |

**LUNARA Unique Advantages:**
1. ✅ Two-sided coordination (ONLY ONE)
2. ✅ Human-in-the-loop AI (ethical)
3. ✅ Zero deployment friction (24h)
4. ✅ Mass consumer market (800k)
5. ✅ Hungarian building physics (panel buildings)

---

## 🔧 Quick Reference for Updates

### Find & Replace in All Files:

**Market Size:**
- ❌ `180,000 buildings` → ✅ `800,000 households`
- ❌ `BUDAPEST_BUILDINGS = 180000` → ✅ `BUDAPEST_HOUSEHOLDS = 800000`

**Grid Carbon:**
- ❌ `0.285 kg CO2e/kWh` → ✅ `0.180 kg CO2e/kWh`
- ❌ `HUNGARIAN_GRID_CARBON = 0.285` → ✅ `HUNGARIAN_GRID_CARBON = 0.180`

**Impact (30% adoption):**
- ❌ `68,000 tonnes CO₂/year` → ✅ `122,880 tonnes CO₂/year`
- ❌ `€34M saved` → ✅ `€82.1M saved`

---

## ✅ Verification Checklist

Before submission, verify these numbers in ALL files:

### Core Files:
- [ ] `README.md` - 800k households, 122,880 tonnes (30%)
- [ ] `LUNARA_PITCH_5MIN.md` - Correct impact numbers
- [ ] `LUNARA_PITCH_DECK.md` - Correct market size
- [ ] `LUNARA_EXECUTIVE_SUMMARY.md` - Correct competitive data
- [ ] `impact_math.csv` - All scenarios updated
- [ ] `data_card.md` - Correct data sources
- [ ] `model_card.md` - Correct performance metrics
- [ ] `FOOTPRINT.md` - Correct carbon calculations

### Python Scripts:
- [ ] `main_5k.py` - BUDAPEST_HOUSEHOLDS = 800000
- [ ] `main_clean.py` - BUDAPEST_HOUSEHOLDS = 800000
- [ ] `main_codecarbon.py` - BUDAPEST_HOUSEHOLDS = 800000
- [ ] All other .py files

### Frontend:
- [ ] `calculations.ts` - Correct formulas
- [ ] `SavingsCalculator.tsx` - Correct numbers
- [ ] `messages/en.json` - Correct text
- [ ] `messages/hu.json` - Correct text

---

## 📞 Questions?

If unsure about any number, refer to `CONFIG.py` as the single source of truth.

**Last Updated:** January 2025  
**Maintained by:** LUNARA Team
