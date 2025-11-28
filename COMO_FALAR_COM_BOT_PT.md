# 🤖 Como Falar com o Bot para Interpretar Melhor - PORTUGUÊS

O bot **interpreta melhor quando você estrutura as perguntas de forma clara e específica**. Use este guia!

---

## 🌍 IDIOMAS SUPORTADOS

O bot entende automaticamente os seguintes idiomas:
- 🇧🇷 **Português Brasileiro** (PT-BR)
- 🇬🇧 **English** (US/UK)
- 🇪🇸 **Español** (Spanish)
- 🇫🇷 **Français** (French)

✅ **Bot detecta automaticamente seu idioma e responde na mesma língua!**

---

## ⚠️ IMPORTANTE: ESCOPO DO BOT

### O bot **RESPONDE** a:
✅ Cálculos matemáticos (porcentagem, geometria, álgebra, trigonometria)  
✅ Física clássica (força, velocidade, energia, termodinâmica, eletromagnetismo)  
✅ Cálculos industriais (OEE, EOQ, Cpk, MTBF, Takt Time, etc)  
✅ Finanças (juros, empréstimos, ROI, payback, amortização)  
✅ Estatística (média, desvio padrão, variância, probabilidade)  

### O bot **NÃO RESPONDE** a:
❌ Perguntas fora do tema (piadas, dicas de vida, notícias, esportes)  
❌ Conteúdo ilegal ou prejudicial  
❌ Pedidos que não sejam cálculos  

**Exemplo:**
- ❌ "Conte uma piada" → Bot recusa
- ✅ "Calcule 20% de 500" → Bot responde

---

## ✨ 4 REGRAS DE OURO

### 1️⃣ **USE PALAVRAS-CHAVE CLARAS**
- ❌ Evite: "Quanto custa?"
- ✅ Use: "Calcule o custo", "Qual é o EOQ?", "Quanto é 20%?"

### 2️⃣ **ESTRUTURE COM "=" OU ":"**
- ❌ Evite: "Desvio 50, Lead 4"
- ✅ Use: "Desvio Padrão = 50", "Lead Time = 4"

### 3️⃣ **INDIQUE AS UNIDADES**
- ❌ Evite: "Motor 30, 8, 22, 0.85"
- ✅ Use: "Motor 30kW, 8h/dia, 22 dias, R$ 0.85/kWh"

### 4️⃣ **CITE O TIPO DE CÁLCULO**
- ❌ Evite: "450, 4200, 0.1, 120?"
- ✅ Use: "OEE: Tempo=450, Produção=4200, Ciclo=0.1, Ruins=120"

---

## 🎯 TEMPLATE MÁGICO - COPIE E USE!

```
[TIPO DE CÁLCULO]: [VARIÁVEL1]=[VALOR1], [VARIÁVEL2]=[VALOR2], [VARIÁVEL3]=[VALOR3]
```

### Exemplos com Template

| Cálculo | Template | Exemplo |
|---------|----------|---------|
| Porcentagem | `[X]% de [Y]` | `"20% de 500"` |
| Círculo | `raio = [R]` | `"Área círculo raio = 5"` |
| OEE | `Tempo=[T], Produção=[P], Ciclo=[C], Ruins=[R]` | `"OEE: Tempo=450, Produção=4200, Ciclo=0.1, Ruins=120"` |
| EOQ | `Demanda=[D], CustoPedido=[CP], CustoMan=[CM]` | `"EOQ: Demanda=2000, CP=50, CM=2"` |
| Juros | `capital=[C], taxa=[T]%, tempo=[A]` | `"Juros simples: capital=1000, taxa=5%, tempo=3"` |
| Energia | `Motor=[M]kW, Horas=[H]/dia, Dias=[D], Tarifa=[T]/kWh` | `"Energia: Motor=30kW, 8h/dia, 22dias, 0.85/kWh"` |
| Takt | `Demanda=[D] peças, Turno=[T]h, Pausa=[P]min` | `"Takt: Demanda=480, Turno=8h, Pausa=40min"` |
| Estoque Seg. | `Desvio=[D], Lead=[L], Nível=[N]%` | `"Estoque Seg: Desvio=50, Lead=4, Nível=95%"` |

---

## 📋 EXEMPLOS PRONTOS (FUNCIONANDO!)

### Porcentagem
```
✅ "Quanto é 15% de 200?"
✅ "Calcule 25% de 400"
✅ "20% de 500"
```

### Geometria
```
✅ "Área do círculo com raio 5"
✅ "Calcule a área: círculo raio 3m"
✅ "Hipotenusa cateto 3 e 4"
```

### Física
```
✅ "Velocidade v0=5, a=2, t=3"
✅ "Lei de Ohm: 220V, 100Ω"
✅ "Força massa=10kg, aceleração=5"
```

### Finanças
```
✅ "Juros simples: capital 1000, taxa 5%, 3 anos"
✅ "Juros compostos: 1000 a 5%, 5 anos"
✅ "Empréstimo: 100000, 5% a.a., 60 meses"
```

### Industrial (MAIS IMPORTANTE!)
```
✅ "OEE: Tempo 450, Produção 4200, Ciclo 0.1, Ruins 120"
✅ "EOQ: Demanda 2000, CustoPedido 50, CustoManu 2"
✅ "Takt Time: Demanda 480 peças, Turno 8h, Pausa 40min"
✅ "MTBF: Tempo 1000h, Falhas 5, Reparo 50h"
✅ "Estoque Segurança: Desvio 50, Lead 4, Nível 95%"
```

---

## ❌ ERROS COMUNS (EVITE!)

| ❌ ERRADO | ✅ CORRETO |
|-----------|-----------|
| "Motor 30" | "Motor 30kW" |
| "Tempo 8" | "Turno 8 horas" ou "Tempo = 8h/dia" |
| "Taxa 5" | "Taxa 5%" ou "Taxa 5% a.a." |
| "Desvio 50" | "Desvio Padrão = 50 unidades" |
| "Lead 4" | "Lead Time = 4 dias" |
| "Z 1,65" | "Fator Z = 1.65" ou "Nível 95%" |
| "Demanda 480" | "Demanda 480 peças" ou "Demanda = 480 peças" |

---

## 💡 DICA EXTRA

**Use "=" ou ":" para atribuir valores:**
- ✅ `"Tempo = 450"` (melhor)
- ✅ `"Tempo: 450"` (ok)
- ❌ `"Tempo 450"` (difícil de interpretar)

**Use unidades SEMPRE:**
- ✅ `"Demanda 480 peças"` (claro)
- ✅ `"Turno 8 horas"` (claro)
- ❌ `"Demanda 480"` (ambíguo)
- ❌ `"Turno 8"` (ambíguo)

---

## 🔍 CHECKLIST ANTES DE PERGUNTAR

Antes de enviar a pergunta, verifique:

- [ ] Mencionei o **tipo de cálculo**? (OEE, EOQ, porcentagem, etc)
- [ ] Usei **palavras-chave claras**?
- [ ] Incluí **todas as variáveis necessárias**?
- [ ] Especifiquei as **unidades**? (kg, h, dias, %, R$, m, etc)
- [ ] Separei os valores com **"="** ou **":"**?
- [ ] A estrutura é clara e **fácil de ler**?

---

## 📞 RESUMO RÁPIDO POR CATEGORIA

| O quê | Use |
|-------|-----|
| Porcentagem | `"Quanto é [X]% de [Y]?"` |
| Área | `"Área [forma] raio/lado = [valor]"` |
| Força | `"Força massa=[M], aceleração=[A]"` |
| OEE | `"OEE: Tempo=[T], Produção=[P], Ciclo=[C], Ruins=[R]"` |
| EOQ | `"EOQ: Demanda=[D], Pedido=[CP], Manu=[CM]"` |
| Juros | `"Juros [simples/composto]: capital=[C], taxa=[T]%, tempo=[A]"` |
| Energia | `"Energia: Motor=[M]kW, [H]h/dia, [D]dias, [R]/kWh"` |
| Takt | `"Takt: Demanda=[D] peças, Turno=[T]h, Pausa=[P]min"` |
| Estoque Seg. | `"Estoque Seg: Desvio=[D], Lead=[L], Nível=[N]%"` |

---

## ✅ RESUMO FINAL

1. **Use palavras-chave** - Mencione o tipo de cálculo
2. **Estruture com =** - Separe variáveis de valores
3. **Indique unidades** - Sempre coloque a unidade
4. **Siga o template** - Use a estrutura recomendada

**Pronto! Agora o bot entenderá perfeitamente!** 🎯
