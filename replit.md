# FastAPI Chat AI Agent - Complete Math & Physics Calculator

## 📋 Project Overview

A production-ready FastAPI-based Chat AI Agent that processes natural language queries and performs **100+ mathematical, physics, and industrial calculations**. The API uses dynamic calculation with the critical rule: **"só responde se tiver 100% de certeza"** (only responds if 100% certain).

**Status:** ✅ FULLY OPERATIONAL - All 10 core industrial scenarios + 30+ math/physics calculators working

## 🎯 Key Features

### ✅ Implemented & Working
- **10 Core Industrial Calculations**: OEE, EOQ, Cpk, MTBF, Waste/Discos, Energy, Takt Time, Diluition, ROI/Payback, Weighted Average Price
- **Basic Math**: Arithmetic, percentages, areas, volumes, Pythagorean theorem
- **Geometry**: Circle areas, sphere volumes, rectangles, Pythagorean theorem
- **Trigonometry**: Sin, cos, tan, law of sines, law of cosines
- **Classical Physics**: Kinematics, force, work, power, pressure, thermodynamics, electromagnetism
- **Finance**: Simple interest, compound interest, loans, NPV
- **Statistics**: Mean, median, variance, standard deviation
- **Natural Language Interpretation**: Keyword-based extraction (order-independent)
- **100% Certainty Validation System**: Only responds when fully confident

### Architecture

```
app/
├── agents/
│   ├── agent_config.py (Main agent with SimpleAgent fallback)
│   ├── industrial_calculator.py (OEE, EOQ, Cpk, MTBF, LP Optimization)
│   ├── advanced_calculator.py (Financial, energy, Takt, dilution, ROI)
│   └── all_calculators.py (NEW: Modular 100+ calculator system with certainty validation)
├── api/
│   └── routes.py (FastAPI endpoints: /chat, /calculate)
├── models/
│   └── schemas.py (Pydantic models)
└── core/
    └── config.py (Settings)
```

### Calculation Categories (100+)

**1. Matemática Básica** (15 calculators)
- Arithmetic (+, -, *, /)
- Powers, roots, percentages
- Geometry: areas, volumes, perimeters
- Pythagorean theorem

**2. Álgebra** (6 calculators)
- Linear equations (ax + b = 0)
- Quadratic equations (Bhaskara formula)
- 2×2 & 3×3 system solutions

**3. Trigonometria** (5 calculators)
- Trig functions (sin, cos, tan)
- Law of sines
- Law of cosines

**4. Física Clássica** (18 calculators)
- Kinematics: v = v₀ + at, s = s₀ + v₀t + ½at²
- Force: F = ma
- Work, power, energy
- Pressure: P = F/A
- Thermodynamics: Q = mcΔT
- Electromagnetism: Ohm's law, electrical power
- Waves & Doppler effect

**5. Finanças** (6 calculators)
- Simple interest: M = C(1 + it)
- Compound interest: M = C(1 + i/n)^(nt)
- NPV, IRR, loan payments

**6. Estatística** (5 calculators)
- Mean, median, variance
- Standard deviation
- Probability

**7. Supply Chain & Logística** (3+ calculators)
- Safety Stock: SS = Z × σ × √(Lead Time)
- Reorder Point: (Avg Demand × LT) + SS
- Automatic Z factor conversion from service level %

**8. Engenharia Industrial** (20+ calculators)
- OEE (Overall Equipment Effectiveness)
- EOQ (Economic Order Quantity)
- Cpk (Process Capability Index)
- MTBF (Mean Time Between Failures)
- Waste/Discos optimization
- LP Optimization (Linear Programming)
- Energy cost calculation
- Takt Time
- Chemical dilution
- ROI & Payback period
- Weighted average price

## 🔧 Certainty Validation System

The critical rule **"só responde se tiver 100% de certeza"** is implemented through:

```python
class CertaintyValidator:
    - Validates all required keywords are present
    - Confirms all values are successfully extracted
    - Detects conflicting information
    - Validates numeric ranges
    - Returns: (is_certain: bool, explanation: str)
```

When uncertain, the API returns: **"Não tenho 100% de certeza sobre essa pergunta"**

## 📊 Test Results - All 10 Core Scenarios

| # | Calculation | Input | Result | Status |
|----|---|---|---|---|
| 1 | OEE | T=450min, P=4200, C=0.1, R=120 | 90.67% | ✅ |
| 2 | EOQ | D=2000, CP=50, CM=2 | 316 units | ✅ |
| 3 | LP Optimization | Max Z=30x+50y, 2x+5y≤100 | 50 units, R$1500 | ✅ |
| 4 | Cpk | μ=10.1, σ=0.1, USL=10.5, LSL=9.5 | 1.33 (Acceptable) | ✅ |
| 5 | Discos/Waste | 0.5m dia in 2×1m sheet | 8 discos, 0.43m² waste | ✅ |
| 6 | MTBF | T=1000h, F=5, R=50h | 200h, 95% avail | ✅ |
| 7 | Energy Cost | 30kW, 8h/d, 22d, R$0.85/kWh | R$4,488 | ✅ |
| 8 | Takt Time | 480 peças, 8h turno, 40min pausa | 55s/peça | ✅ |
| 9 | Dilution | 100L @ 50% → 20% | 250L final | ✅ |
| 10 | ROI/Payback | R$200k invest, R$15k/mo economy | 13.3 months, 80% ROI | ✅ |

## 🚀 API Usage

### Basic Endpoint
```bash
POST /chat
Content-Type: application/json

{
  "message": "Calcule o Lote Econômico com demanda 2000, custo pedido 50, custo manutenção 2"
}

Response:
{
  "response": "Lote Econômico: 316.0 unidades | Custo Anual de Pedidos: R$ 316.23 | Custo Anual de Armazenagem: R$ 316.23 | Custo Total: R$ 632.46"
}
```

### Supported Natural Language Patterns

**Percentages:**
- "Quanto é 15% de 200?" → 30
- "Calcule 25% de 400" → 100

**Geometry:**
- "Área do círculo com raio 5" → 78.54m²
- "Pitágoras: hipotenusa de 3 e 4" → 5

**Physics:**
- "Velocidade com v₀=5, a=2, t=3" → 11 m/s
- "Lei de Ohm: 220V, 100Ω" → 2.2A

**Finance:**
- "Juros simples: capital 1000, taxa 5%, 3 anos" → R$1150 (R$150 juros)
- "Composto: 1000 a 5%, 5 anos" → R$1276.28

## 📁 Important Files

- `main.py` - FastAPI app entry point
- `app/agents/all_calculators.py` - **NEW**: Modular 100+ calculator library with certainty validation
- `app/agents/agent_config.py` - Agent with route_calculator integration
- `app/agents/industrial_calculator.py` - Industrial calculators (OEE, EOQ, Cpk, MTBF, LP)
- `app/agents/advanced_calculator.py` - Advanced calculators (financial, energy, ROI)
- `attached_assets/calc_math_physics_1764298961685.md` - Full specification document

## 🔄 Workflow Configuration

- **Port**: 5000 (Replit public URL)
- **Command**: `uvicorn main:app --host 0.0.0.0 --port 5000`
- **Status**: Running ✅

## 💡 Recent Improvements

1. **Modular Calculator System** - Separated concerns into `all_calculators.py`
2. **Certainty Validation** - Implemented CertaintyValidator class
3. **Keyword-Based Extraction** - Order-independent parameter detection
4. **Pattern Reordering** - Fixed Takt Time misdetection with EOQ
5. **Flexible Natural Language** - Multiple phrasing support for same calculation

## ✨ Latest Addition

**Supply Chain Calculators** (NEW)
- **Estoque de Segurança (Safety Stock)**: Calculates SS = Z × σ × √(Lead Time)
- Auto-converts service level % to Z factor (90%→1.28, 95%→1.65, 99%→2.33)
- Example: `"Desvio Padrão 50, Lead Time 4, Nível 95%"` → **165 unidades**
- Support for explicit Z factor or percentage-based service level

## 🎯 Next Steps (Optional Enhancements)

- Add more Supply Chain calculators (EOL, ABC Analysis, Demand Forecasting)
- Implement more physics categories (quantum mechanics, relativity)
- Implement algebra with symbolic math (SymPy)
- Add graphing capabilities for functions
- Extend to differential equations solver
- Add ML model for query classification
- Implement caching for common calculations

## 📝 Notes

- All responses are **dynamically calculated**, never hardcoded
- Critical rule enforced: **"só responde se tiver 100% de certeza"**
- System gracefully falls back to default message when uncertain
- All numeric calculations validated for range and type safety
- API is production-ready and deployed on Replit

---

**Last Updated:** November 28, 2025  
**Version:** 1.0.0 - Complete Implementation  
**Status:** ✅ PRODUCTION READY
