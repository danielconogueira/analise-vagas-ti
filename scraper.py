import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker

# ── 1. Carregar os dados ──────────────────────────
print("Carregando dados...")
df = pd.read_csv("postings.csv", low_memory=False)
print(f"Total de vagas carregadas: {len(df)}\n")

# ── 2. Filtrar vagas de TI ────────────────────────
termos_ti = ["developer", "engineer", "data", "software", "analyst",
             "devops", "cloud", "machine learning", "backend", "frontend"]

mascara = df["title"].str.lower().str.contains("|".join(termos_ti), na=False)
df_ti = df[mascara].copy()
print(f"Vagas de TI encontradas: {len(df_ti)}\n")

# ── 3. Limpeza básica ─────────────────────────────
df_ti["title"] = df_ti["title"].str.strip()
df_ti["company_name"] = df_ti["company_name"].fillna("Nao informado")
df_ti["location"] = df_ti["location"].fillna("Nao informado")
df_ti["work_type"] = df_ti["work_type"].fillna("Nao informado")

# ── 4. Análises ───────────────────────────────────
top_cargos = df_ti["title"].value_counts().head(10)
top_empresas = df_ti["company_name"].value_counts().head(10)
tipo_trabalho = df_ti["work_type"].value_counts()

# ── 5. Gráfico 1 — Top 10 Cargos ─────────────────
fig1, ax1 = plt.subplots(figsize=(14, 7))
ax1.barh(top_cargos.index[::-1], top_cargos.values[::-1], color="#2a7de1")
ax1.set_title("Top 10 Cargos Mais Anunciados em TI", fontsize=14, fontweight="bold", pad=15)
ax1.set_xlabel("Quantidade de Vagas", fontsize=11)
ax1.xaxis.set_major_formatter(ticker.FuncFormatter(lambda x, _: f"{int(x):,}"))
ax1.tick_params(axis="y", labelsize=10)
for i, v in enumerate(top_cargos.values[::-1]):
    ax1.text(v + 1, i, f"{v:,}", va="center", fontsize=9)
plt.tight_layout()
plt.savefig("grafico_cargos.png", dpi=150, bbox_inches="tight")
plt.show()
print("Salvo: grafico_cargos.png")

# ── 6. Gráfico 2 — Top 10 Empresas ───────────────
fig2, ax2 = plt.subplots(figsize=(14, 7))
ax2.barh(top_empresas.index[::-1], top_empresas.values[::-1], color="#00b4d8")
ax2.set_title("Top 10 Empresas que Mais Contratam em TI", fontsize=14, fontweight="bold", pad=15)
ax2.set_xlabel("Quantidade de Vagas", fontsize=11)
ax2.xaxis.set_major_formatter(ticker.FuncFormatter(lambda x, _: f"{int(x):,}"))
ax2.tick_params(axis="y", labelsize=10)
for i, v in enumerate(top_empresas.values[::-1]):
    ax2.text(v + 1, i, f"{v:,}", va="center", fontsize=9)
plt.tight_layout()
plt.savefig("grafico_empresas.png", dpi=150, bbox_inches="tight")
plt.show()
print("Salvo: grafico_empresas.png")

# ── 7. Gráfico 3 — Tipo de Trabalho ──────────────
fig3, ax3 = plt.subplots(figsize=(10, 7))
cores = ["#2a7de1", "#00c49a", "#ff6b6b", "#ffd166", "#9b5de5", "#f77f00", "#06d6a0"]

# Separar fatias pequenas para destacar
explode = [0.03] * len(tipo_trabalho)

wedges, texts, autotexts = ax3.pie(
    tipo_trabalho.values,
    autopct=lambda p: f"{p:.1f}%" if p > 1 else "",
    colors=cores[:len(tipo_trabalho)],
    startangle=140,
    explode=explode,
    pctdistance=0.78,
    textprops={"fontsize": 11}
)

for autotext in autotexts:
    autotext.set_fontweight("bold")

# Legenda lateral no lugar dos labels
legenda = [f"{label} ({v:,})" for label, v in
           zip(tipo_trabalho.index, tipo_trabalho.values)]
ax3.legend(wedges, legenda,
           title="Tipo de Trabalho",
           loc="center left",
           bbox_to_anchor=(1, 0, 0.5, 1),
           fontsize=10,
           title_fontsize=11)

ax3.set_title("Distribuição por Tipo de Trabalho", fontsize=14,
              fontweight="bold", pad=20)
plt.tight_layout()
plt.savefig("grafico_tipo_trabalho.png", dpi=150, bbox_inches="tight")
plt.show()
print("Salvo: grafico_tipo_trabalho.png")

# ── 8. Salvar CSV ─────────────────────────────────
resumo = df_ti[["title", "company_name", "location", "work_type"]].head(100)
resumo.to_csv("vagas_ti_filtradas.csv", index=False, encoding="utf-8-sig")
print("\nResumo salvo como: vagas_ti_filtradas.csv")
print(f"Total de vagas de TI analisadas: {len(df_ti)}")