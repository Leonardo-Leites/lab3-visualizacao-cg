# Visualização: anomalia acumulada de precipitação na bacia do Guaíba (ERA5 mensal)
import numpy as np
import pandas as pd
import xarray as xr
import matplotlib.pyplot as plt
import matplotlib.patheffects as pe
import sys

ARQ = sys.argv[1] if len(sys.argv) > 1 else "dataset.nc"

# ---------- dados ----------
ds = xr.open_dataset(ARQ)
# médias mensais do ERA5: tp em metros por dia -> mm no mês
mm = ds["tp"] * 1000 * ds["valid_time"].dt.days_in_month

# região usada na média (graus; use o sinal de menos "-", não o travessão "–")
# padrão: caixa aproximada da bacia do Guaíba
# o arquivo baixado cobre 23,5–35°S × 48–60,5°W; para usar tudo:
# LAT_N, LAT_S, LON_O, LON_L = -23.5, -35.0, -60.5, -48.0
LAT_N, LAT_S = -27.5, -31.0   # latitude no ERA5 é decrescente: norte primeiro
LON_O, LON_L = -54.5, -50.0   # longitude é crescente: oeste primeiro
NOME_REGIAO = "Bacia do Guaíba"  # troque se mudar a região
caixa = mm.sel(latitude=slice(LAT_N, LAT_S), longitude=slice(LON_O, LON_L))
print("células na média:", dict(caixa.sizes))
pesos = np.cos(np.deg2rad(caixa.latitude))          # área de cada célula
serie = caixa.weighted(pesos).mean(["latitude", "longitude"]).to_series()
serie.index = pd.to_datetime(serie.index).to_period("M")

# climatologia 1991–2020 de cada mês e anomalia mensal
ref = serie[(serie.index.year >= 1991) & (serie.index.year <= 2020)]
clim = ref.groupby(ref.index.month).mean()
anom = serie - clim.reindex(serie.index.month).values

# anomalia acumulada em cada "ano hidrológico" julho(Y-1) -> junho(Y)
meses = ["jul", "ago", "set", "out", "nov", "dez", "jan", "fev", "mar", "abr", "mai", "jun"]
curvas = {}
for Y in range(1941, 2026):
    seg = anom[pd.Period(f"{Y-1}-07", "M"):pd.Period(f"{Y}-06", "M")]
    if len(seg) == 12:
        curvas[Y] = np.r_[0, seg.cumsum().values]   # começa em 0 no início de julho
curvas = pd.DataFrame(curvas).T                     # linhas = anos, colunas = 0..12

ate_maio = curvas[11].sort_values(ascending=False)
print("Top 8 temporadas por anomalia acumulada jul–mai (mm):")
print(ate_maio.head(8).round(0))

# ---------- visualização ----------
DEST = {  # temporada (ano final) -> (rótulo, cor, estilo, espessura)
    2024: ("2023–24", "#257de0", "-", 3.2),
    1998: ("1997–98", "#f47230", "-", 2.2),
    1941: ("1940–41", "#00b894", (0, (4, 2)), 2.2),
    1983: ("1982–83", "#f2a600", "-", 2.0),
    1973: ("1972–73", "#ee7fac", "-", 2.0),
}
g = lambda v: f"{abs(v):g}".replace(".", ",")  # -27.5 -> "27,5"
TXT, TXT2, GRADE = "#191919", "#666666", "#e6e6e6"

plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11})
fig, ax = plt.subplots(figsize=(11.5, 6.6), dpi=150)
x = np.arange(13)
ymin = min(-420, curvas.values.min() - 20)
ymax = max(1150, curvas.values.max() + 100)

# faixa abril–maio
ax.axvspan(9, 11, color="#f2f2f2", zorder=0)

# todas as outras temporadas, recessivas
for Y, row in curvas.iterrows():
    if Y not in DEST:
        ax.plot(x, row.values, color="#c4c4c4", lw=0.8, alpha=0.7, zorder=1)
ax.plot([], [], color="#c4c4c4", lw=1.2, label="demais temporadas")
ax.axhline(0, color="#8a8a8a", lw=1, zorder=2)

# temporadas destacadas (desenha 2023–24 por último, por cima)
for Y in [1973, 1983, 1941, 1998, 2024]:
    lab, cor, ls, lw = DEST[Y]
    ax.plot(x, curvas.loc[Y].values, color=cor, lw=lw, ls=ls, zorder=4,
            solid_capstyle="round", label=lab,
            path_effects=[pe.Stroke(linewidth=lw + 2, foreground="white"), pe.Normal()])
    ax.plot(11, curvas.loc[Y, 11], "o", ms=8, color=cor, mec="white", mew=2, zorder=5)

# rótulos diretos à direita: nome + valor acumulado até o fim de maio
for Y, (lab, cor, ls, lw) in DEST.items():
    ax.annotate(f"{lab}   {curvas.loc[Y, 11]:+.0f} mm até mai",
                xy=(12, curvas.loc[Y, 12]), xytext=(12.2, curvas.loc[Y, 12]),
                va="center", ha="left", color=TXT, fontsize=10.5, annotation_clip=False,
                arrowprops=dict(arrowstyle="-", color=cor, lw=1.8))

# anotações (números calculados a partir dos dados)
c24 = curvas.loc[2024]
ax.annotate(f"set–nov/2023:\n+{c24[5]-c24[2]:.0f} mm em 3 meses",
            xy=(4.5, (c24[4] + c24[5]) / 2 + 15), xytext=(1.6, c24[5] + 200), ha="left", color=TXT, fontsize=10,
            arrowprops=dict(arrowstyle="->", color=TXT2, lw=1))
ax.annotate(f"abr–mai/2024: +{c24[11]-c24[9]:.0f} mm\n(já havia +{c24[9]:.0f} mm antes)",
            xy=(10.5, (c24[10] + c24[11]) / 2 + 10), xytext=(5.6, c24[11] + 140), ha="left", color=TXT, fontsize=10,
            arrowprops=dict(arrowstyle="->", color=TXT2, lw=1))
ax.annotate("1940–41: anos 1940 têm poucas observações no ERA5;\na cheia de 1941 aparece bem subestimada",
            xy=(10.5, (curvas.loc[1941, 10] + curvas.loc[1941, 11]) / 2 - 15), xytext=(4.3, ymin + 0.22 * (ymax - ymin)),
            ha="left", color=TXT, fontsize=9.5,
            arrowprops=dict(arrowstyle="->", color=TXT2, lw=1))

# eixos
ax.set_xticks(x)
ax.set_xticklabels(["início"] + meses, color=TXT2)
ax.set_xlabel("Acumulado até o fim de cada mês (de julho de um ano a junho do seguinte)", color=TXT2, fontsize=10)
ax.set_xlim(0, 12)
ax.set_ylim(ymin, ymax)
ax.text(10, ax.get_ylim()[0] + 15, "abr–mai", ha="center", va="bottom", color=TXT2, fontsize=10)
ax.set_ylabel("Chuva acumulada acima (+) ou abaixo (−) do normal (mm)", color=TXT)
ax.yaxis.grid(True, color=GRADE, lw=0.8)
ax.set_axisbelow(True)
for sp in ["top", "right"]:
    ax.spines[sp].set_visible(False)
for sp in ["left", "bottom"]:
    ax.spines[sp].set_color("#bdbdbd")
ax.tick_params(colors=TXT2)
leg = ax.legend(loc="lower left", frameon=False, fontsize=9.5, ncol=2, labelcolor=TXT)

fig.suptitle(f"{NOME_REGIAO}: excesso de chuva acumulado de julho a junho, temporadas 1940–41 a 2024–25",
             x=0.06, ha="left", fontsize=13.5, fontweight="bold", color=TXT)
ax.set_title("Cada linha é uma temporada; em cor, temporadas destacadas. "
             "Normal = média de cada mês em 1991–2020.\n"
             f"Fonte: ERA5 (Copernicus), médias mensais, média espacial {g(LAT_N)}–{g(LAT_S)}°S × {g(LON_L)}–{g(LON_O)}°W.",
             loc="left", fontsize=9.5, color=TXT2, pad=12)

fig.subplots_adjust(left=0.08, right=0.76, top=0.84, bottom=0.12)
fig.savefig("vis-enchente-guaiba.svg")
fig.savefig("vis-enchente-guaiba.png")
print("salvo")
