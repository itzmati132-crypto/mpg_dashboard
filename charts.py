import streamlit as st
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import seaborn as sns
import numpy as np

PALETTE = {"usa": "#378ADD", "europe": "#1D9E75", "japan": "#EF9F27"}
BG = "#0f1117"
CARD_BG = "#161b27"
TEXT = "#c8ddf5"
GRID = "#1e2d47"

def style_ax(ax, title=""):
    ax.set_facecolor(CARD_BG)
    ax.figure.set_facecolor(BG)
    ax.tick_params(colors=TEXT, labelsize=9)
    ax.xaxis.label.set_color(TEXT)
    ax.yaxis.label.set_color(TEXT)
    for spine in ax.spines.values():
        spine.set_edgecolor(GRID)
    ax.grid(color=GRID, linewidth=0.5, linestyle="--", alpha=0.7)
    if title:
        ax.set_title(title, color=TEXT, fontsize=11, fontweight="bold", pad=10)

def make_fig(w=6, h=4):
    fig, ax = plt.subplots(figsize=(w, h), facecolor=BG)
    ax.set_facecolor(CARD_BG)
    return fig, ax

def plot_origin_breakdown(df):
    st.subheader("Origin Breakdown")

    total = len(df)
    counts = df["origin"].value_counts()
    avg_mpg = df.groupby("origin")["mpg"].mean()
    avg_hp  = df.groupby("origin")["horsepower"].mean()
    avg_wt  = df.groupby("origin")["weight"].mean()

    origin_order = ["usa", "europe", "japan"]
    flags = {"usa": "🇺🇸 USA", "europe": "🌍 Europe", "japan": "🇯🇵 Japan"}

    # ── Metric cards row ──────────────────────────────────────────────────────
    card_css = """
    <style>
    .ob-card {
        background: #161b27;
        border: 1px solid #1e2d47;
        border-radius: 12px;
        padding: 1rem 1.2rem;
        text-align: center;
        height: 100%;
    }
    .ob-flag  { font-size: 15px; color: #5a8ab8; letter-spacing: 1px; margin: 0 0 4px; }
    .ob-count { font-size: 36px; font-weight: 700; margin: 0; line-height: 1.1; }
    .ob-pct   { font-size: 12px; color: #5a8ab8; margin: 4px 0 10px; }
    .ob-stats { font-size: 12px; color: #8ab0d0; line-height: 1.8; margin: 0; }
    .ob-divider { border-top: 1px solid #1e2d47; margin: 8px 0; }
    </style>
    """
    st.markdown(card_css, unsafe_allow_html=True)

    cols = st.columns(3)
    color_map = {"usa": "#378ADD", "europe": "#1D9E75", "japan": "#EF9F27"}

    for col, orig in zip(cols, origin_order):
        cnt  = counts.get(orig, 0)
        pct  = cnt / total * 100 if total else 0
        mpg  = avg_mpg.get(orig, 0)
        hp   = avg_hp.get(orig, 0)
        wt   = avg_wt.get(orig, 0)
        clr  = color_map[orig]
        with col:
            st.markdown(f"""
            <div class="ob-card">
              <p class="ob-flag">{flags[orig]}</p>
              <p class="ob-count" style="color:{clr};">{cnt}</p>
              <p class="ob-pct">{pct:.1f}% of {total} cars</p>
              <div class="ob-divider"></div>
              <p class="ob-stats">
                ⛽ Avg MPG &nbsp;<strong style="color:{clr};">{mpg:.1f}</strong><br>
                ⚡ Avg HP &nbsp;&nbsp;<strong style="color:{clr};">{hp:.0f}</strong><br>
                ⚖️ Avg Wt &nbsp;&nbsp;<strong style="color:{clr};">{wt:,.0f} lbs</strong>
              </p>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("<div style='margin-top:1rem'></div>", unsafe_allow_html=True)

    # ── Horizontal bar chart ──────────────────────────────────────────────────
    fig, ax = plt.subplots(figsize=(10, 2.8), facecolor=BG)
    ax.set_facecolor(CARD_BG)

    origs_present = [o for o in origin_order if o in counts.index]
    values = [counts[o] for o in origs_present]
    colors = [color_map[o] for o in origs_present]
    labels = [flags[o] for o in origs_present]
    max_val = max(values) if values else 1

    bars = ax.barh(labels, values, color=colors, edgecolor=BG, linewidth=0.8, height=0.5)

    for bar, val in zip(bars, values):
        pct = val / total * 100 if total else 0
        ax.text(bar.get_width() + max_val * 0.01, bar.get_y() + bar.get_height() / 2,
                f"{val} cars  ({pct:.1f}%)",
                va="center", ha="left", color=TEXT, fontsize=10, fontweight="500")

    ax.set_xlim(0, max_val * 1.35)
    ax.invert_yaxis()
    ax.tick_params(colors=TEXT, labelsize=10)
    ax.xaxis.label.set_color(TEXT)
    for spine in ax.spines.values():
        spine.set_edgecolor(GRID)
    ax.grid(axis="x", color=GRID, linewidth=0.5, linestyle="--", alpha=0.6)
    ax.set_title("Cars by Origin", color=TEXT, fontsize=11, fontweight="bold", pad=10)
    ax.set_xlabel("Number of Cars", color=TEXT)
    fig.tight_layout()
    st.pyplot(fig)
    plt.close(fig)


def plot_all(df):
    # ── Row 1 — Distribution ──────────────────────────────────────────────────
    st.subheader("Performance Overview")
    col1, col2 = st.columns(2)

    with col1:
        fig, ax = make_fig()
        ax.hist(df["mpg"], bins=20, color="#378ADD", edgecolor=BG, alpha=0.85)
        style_ax(ax, "MPG Distribution")
        ax.set_xlabel("MPG")
        ax.set_ylabel("Count")
        st.pyplot(fig)
        plt.close(fig)

    with col2:
        fig, ax = make_fig()
        trend = df.groupby("model_year")["mpg"].mean()
        ax.plot(trend.index, trend.values, color="#1D9E75", linewidth=2.5, marker="o", markersize=4)
        ax.fill_between(trend.index, trend.values, alpha=0.15, color="#1D9E75")
        style_ax(ax, "Avg MPG by Model Year")
        ax.set_xlabel("Year")
        ax.set_ylabel("Avg MPG")
        st.pyplot(fig)
        plt.close(fig)

    # ── Row 2 — Engine ────────────────────────────────────────────────────────
    st.subheader("Engine & Power")
    col3, col4 = st.columns(2)

    with col3:
        fig, ax = make_fig()
        for orig, grp in df.groupby("origin"):
            ax.scatter(grp["horsepower"], grp["mpg"], label=orig,
                       color=PALETTE.get(orig, "#888"), alpha=0.65, s=20, edgecolors="none")
        style_ax(ax, "Horsepower vs MPG")
        ax.set_xlabel("Horsepower")
        ax.set_ylabel("MPG")
        ax.legend(facecolor=CARD_BG, labelcolor=TEXT, fontsize=8, framealpha=0.7)
        st.pyplot(fig)
        plt.close(fig)

    with col4:
        fig, ax = make_fig()
        cyl_colors = ["#5DCAA5", "#378ADD", "#EF9F27", "#D4537E", "#9FE1CB"]
        cyls = sorted(df["cylinders"].unique())
        means = [df[df["cylinders"] == c]["mpg"].mean() for c in cyls]
        bars = ax.bar([str(c) for c in cyls], means, color=cyl_colors[:len(cyls)],
                      edgecolor=BG, width=0.6)
        for bar, val in zip(bars, means):
            ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.3,
                    f"{val:.1f}", ha="center", va="bottom", color=TEXT, fontsize=8)
        style_ax(ax, "Avg MPG by Cylinders")
        ax.set_xlabel("Cylinders")
        ax.set_ylabel("Avg MPG")
        st.pyplot(fig)
        plt.close(fig)

    # ── Row 3 — Origin (pie + bars) ───────────────────────────────────────────
    st.subheader("Origin Analysis")
    col5, col6, col7 = st.columns(3)
    origs = df["origin"].unique()

    with col5:
        fig, ax = make_fig(5, 4)
        counts = df["origin"].value_counts()
        wedge_colors = [PALETTE.get(o, "#888") for o in counts.index]
        wedges, texts, autotexts = ax.pie(
            counts, labels=counts.index, autopct="%1.1f%%",
            colors=wedge_colors, startangle=90,
            wedgeprops=dict(edgecolor=BG, linewidth=2))
        for t in texts:      t.set_color(TEXT)
        for t in autotexts:  t.set_color("white"); t.set_fontsize(9)
        style_ax(ax, "Cars by Origin")
        ax.set_facecolor(BG)
        st.pyplot(fig)
        plt.close(fig)

    with col6:
        fig, ax = make_fig(5, 4)
        avg_mpg = [df[df["origin"] == o]["mpg"].mean() for o in origs]
        bars = ax.bar(origs, avg_mpg, color=[PALETTE.get(o, "#888") for o in origs],
                      edgecolor=BG, width=0.5)
        for bar, val in zip(bars, avg_mpg):
            ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.2,
                    f"{val:.1f}", ha="center", va="bottom", color=TEXT, fontsize=9)
        style_ax(ax, "Avg MPG by Origin")
        ax.set_ylabel("MPG")
        st.pyplot(fig)
        plt.close(fig)

    with col7:
        fig, ax = make_fig(5, 4)
        avg_hp = [df[df["origin"] == o]["horsepower"].mean() for o in origs]
        bars = ax.bar(origs, avg_hp, color=[PALETTE.get(o, "#888") + "cc" for o in origs],
                      edgecolor=BG, width=0.5)
        for bar, val in zip(bars, avg_hp):
            ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.5,
                    f"{val:.0f}", ha="center", va="bottom", color=TEXT, fontsize=9)
        style_ax(ax, "Avg Horsepower by Origin")
        ax.set_ylabel("HP")
        st.pyplot(fig)
        plt.close(fig)

    # ── Row 4 — Origin Breakdown (NEW) ────────────────────────────────────────
    plot_origin_breakdown(df)

    # ── Row 5 — Weight / Accel ────────────────────────────────────────────────
    st.subheader("Weight & Acceleration")
    col8, col9 = st.columns(2)

    with col8:
        fig, ax = make_fig()
        for orig, grp in df.groupby("origin"):
            ax.scatter(grp["weight"], grp["mpg"], label=orig,
                       color=PALETTE.get(orig, "#888"), alpha=0.6, s=20, edgecolors="none")
        style_ax(ax, "Weight vs MPG")
        ax.set_xlabel("Weight (lbs)")
        ax.set_ylabel("MPG")
        ax.legend(facecolor=CARD_BG, labelcolor=TEXT, fontsize=8, framealpha=0.7)
        st.pyplot(fig)
        plt.close(fig)

    with col9:
        fig, ax = make_fig()
        ax.hist(df["acceleration"], bins=20, color="#D4537E", edgecolor=BG, alpha=0.85)
        style_ax(ax, "Acceleration Distribution")
        ax.set_xlabel("Acceleration (0-60 mph, sec)")
        ax.set_ylabel("Count")
        st.pyplot(fig)
        plt.close(fig)

    # ── Row 6 — Stacked bar + Heatmap ─────────────────────────────────────────
    st.subheader("Yearly Production & Correlation")
    col10, col11 = st.columns([2, 1])

    with col10:
        fig, ax = make_fig(9, 4)
        years = sorted(df["model_year"].unique())
        bottom = np.zeros(len(years))
        for orig in ["usa", "europe", "japan"]:
            vals = [len(df[(df["model_year"] == y) & (df["origin"] == orig)]) for y in years]
            ax.bar([f"'{y}" for y in years], vals, bottom=bottom,
                   color=PALETTE.get(orig, "#888"), label=orig, edgecolor=BG, linewidth=0.5)
            bottom += np.array(vals)
        style_ax(ax, "Car Count by Model Year (Stacked by Origin)")
        ax.set_ylabel("Count")
        ax.legend(facecolor=CARD_BG, labelcolor=TEXT, fontsize=8, framealpha=0.7)
        st.pyplot(fig)
        plt.close(fig)

    with col11:
        fig, ax = make_fig(5, 4)
        corr = df[["mpg", "horsepower", "weight", "acceleration", "displacement"]].corr()
        sns.heatmap(corr, annot=True, fmt=".1f", ax=ax, cmap="Blues",
                    annot_kws={"size": 7, "color": "white"},
                    linewidths=0.5, linecolor=BG,
                    cbar_kws={"shrink": 0.7})
        ax.tick_params(colors=TEXT, labelsize=7)
        style_ax(ax, "Correlation Heatmap")
        ax.set_xticklabels(ax.get_xticklabels(), rotation=30, ha="right")
        st.pyplot(fig)
        plt.close(fig)
