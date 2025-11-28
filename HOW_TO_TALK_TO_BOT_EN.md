# 🤖 How to Talk to the Bot for Better Interpretation - ENGLISH

The bot **interprets better when you structure questions clearly and specifically**. Use this guide!

---

## 🌍 SUPPORTED LANGUAGES

The bot automatically understands the following languages:
- 🇧🇷 **Português Brasileiro** (Brazilian Portuguese)
- 🇬🇧 **English** (US/UK)
- 🇪🇸 **Español** (Spanish)
- 🇫🇷 **Français** (French)

✅ **Bot automatically detects your language and responds in the same language!**

---

## ⚠️ IMPORTANT: BOT SCOPE

### The bot **RESPONDS TO**:
✅ Mathematical calculations (percentage, geometry, algebra, trigonometry)  
✅ Classical physics (force, velocity, energy, thermodynamics, electromagnetism)  
✅ Industrial calculations (OEE, EOQ, Cpk, MTBF, Takt Time, etc)  
✅ Finance (interest, loans, ROI, payback, amortization)  
✅ Statistics (mean, standard deviation, variance, probability)  

### The bot **DOES NOT RESPOND TO**:
❌ Off-topic questions (jokes, life tips, news, sports)  
❌ Illegal or harmful content  
❌ Requests that are not calculations  

**Example:**
- ❌ "Tell me a joke" → Bot refuses
- ✅ "Calculate 20% of 500" → Bot responds

---

## ✨ 4 GOLDEN RULES

### 1️⃣ **USE CLEAR KEYWORDS**
- ❌ Avoid: "How much does it cost?"
- ✅ Use: "Calculate the cost", "What is the EOQ?", "What is 20%?"

### 2️⃣ **STRUCTURE WITH "=" OR ":"**
- ❌ Avoid: "Deviation 50, Lead 4"
- ✅ Use: "Standard Deviation = 50", "Lead Time = 4"

### 3️⃣ **INDICATE UNITS**
- ❌ Avoid: "Motor 30, 8, 22, 0.85"
- ✅ Use: "Motor 30kW, 8h/day, 22 days, $0.85/kWh"

### 4️⃣ **CITE THE CALCULATION TYPE**
- ❌ Avoid: "450, 4200, 0.1, 120?"
- ✅ Use: "OEE: Time=450, Production=4200, Cycle=0.1, Defects=120"

---

## 🎯 MAGIC TEMPLATE - COPY AND USE!

```
[CALCULATION TYPE]: [VARIABLE1]=[VALUE1], [VARIABLE2]=[VALUE2], [VARIABLE3]=[VALUE3]
```

### Examples with Template

| Calculation | Template | Example |
|-------------|----------|---------|
| Percentage | `[X]% of [Y]` | `"20% of 500"` |
| Circle | `radius = [R]` | `"Circle area radius = 5"` |
| OEE | `Time=[T], Production=[P], Cycle=[C], Defects=[R]` | `"OEE: Time=450, Production=4200, Cycle=0.1, Defects=120"` |
| EOQ | `Demand=[D], OrderCost=[CP], HoldingCost=[CM]` | `"EOQ: Demand=2000, OrderCost=50, HoldingCost=2"` |
| Interest | `principal=[C], rate=[T]%, time=[A]` | `"Simple interest: principal=1000, rate=5%, time=3"` |
| Energy | `Motor=[M]kW, Hours=[H]/day, Days=[D], Rate=[T]/kWh` | `"Energy: Motor=30kW, 8h/day, 22days, 0.85/kWh"` |
| Takt | `Demand=[D] units, Shift=[T]h, Break=[P]min` | `"Takt: Demand=480, Shift=8h, Break=40min"` |
| Safety Stock | `StdDev=[D], Lead=[L], ServiceLevel=[N]%` | `"Safety Stock: StdDev=50, Lead=4, Level=95%"` |

---

## 📋 READY-TO-USE EXAMPLES (WORKING!)

### Percentage
```
✅ "What is 15% of 200?"
✅ "Calculate 25% of 400"
✅ "20% of 500"
```

### Geometry
```
✅ "Area of circle with radius 5"
✅ "Calculate the area: circle radius 3m"
✅ "Hypotenuse with sides 3 and 4"
```

### Physics
```
✅ "Velocity v0=5, a=2, t=3"
✅ "Ohm's Law: 220V, 100Ω"
✅ "Force mass=10kg, acceleration=5"
```

### Finance
```
✅ "Simple interest: principal 1000, rate 5%, 3 years"
✅ "Compound interest: 1000 at 5%, 5 years"
✅ "Loan: 100000, 5% p.a., 60 months"
```

### Industrial (MOST IMPORTANT!)
```
✅ "OEE: Time 450, Production 4200, Cycle 0.1, Defects 120"
✅ "EOQ: Demand 2000, OrderCost 50, HoldingCost 2"
✅ "Takt Time: Demand 480 units, Shift 8h, Break 40min"
✅ "MTBF: Time 1000h, Failures 5, Repair 50h"
✅ "Safety Stock: StdDev 50, Lead 4, Level 95%"
```

---

## ❌ COMMON MISTAKES (AVOID!)

| ❌ WRONG | ✅ CORRECT |
|---------|-----------|
| "Motor 30" | "Motor 30kW" |
| "Time 8" | "Shift 8 hours" or "Time = 8h/day" |
| "Rate 5" | "Rate 5%" or "Rate 5% p.a." |
| "Deviation 50" | "Standard Deviation = 50 units" |
| "Lead 4" | "Lead Time = 4 days" |
| "Z 1.65" | "Z Factor = 1.65" or "Service Level 95%" |
| "Demand 480" | "Demand 480 units" or "Demand = 480 units" |

---

## 💡 EXTRA TIP

**Use "=" or ":" to assign values:**
- ✅ `"Time = 450"` (better)
- ✅ `"Time: 450"` (ok)
- ❌ `"Time 450"` (hard to interpret)

**ALWAYS use units:**
- ✅ `"Demand 480 units"` (clear)
- ✅ `"Shift 8 hours"` (clear)
- ❌ `"Demand 480"` (ambiguous)
- ❌ `"Shift 8"` (ambiguous)

---

## 🔍 CHECKLIST BEFORE ASKING

Before sending your question, verify:

- [ ] Did I mention the **calculation type**? (OEE, EOQ, percentage, etc)
- [ ] Did I use **clear keywords**?
- [ ] Did I include **all necessary variables**?
- [ ] Did I specify the **units**? (kg, h, days, %, $, m, etc)
- [ ] Did I separate values with **"="** or **":"**?
- [ ] Is the structure clear and **easy to read**?

---

## 📞 QUICK REFERENCE BY CATEGORY

| What | Use |
|-----|-----|
| Percentage | `"What is [X]% of [Y]?"` |
| Area | `"Area [shape] radius/side = [value]"` |
| Force | `"Force mass=[M], acceleration=[A]"` |
| OEE | `"OEE: Time=[T], Production=[P], Cycle=[C], Defects=[R]"` |
| EOQ | `"EOQ: Demand=[D], OrderCost=[CP], HoldingCost=[CM]"` |
| Interest | `"Interest [simple/compound]: principal=[C], rate=[T]%, time=[A]"` |
| Energy | `"Energy: Motor=[M]kW, [H]h/day, [D]days, [R]/kWh"` |
| Takt | `"Takt: Demand=[D] units, Shift=[T]h, Break=[P]min"` |
| Safety Stock | `"Safety Stock: StdDev=[D], Lead=[L], Level=[N]%"` |

---

## ✅ FINAL SUMMARY

1. **Use keywords** - Mention the calculation type
2. **Structure with =** - Separate variables from values
3. **Indicate units** - Always include the unit
4. **Follow the template** - Use the recommended structure

**Ready! The bot will now understand perfectly!** 🎯
