import streamlit as st
import pandas as pd
import numpy as np

def styled_table(df, rank_col="Rank", decimals=2):
    medals = {1: "🥇", 2: "🥈", 3: "🥉"}
    th = "".join(
        f'<th style="padding:13px 16px;text-align:left;font-weight:700;">{c}</th>'
        for c in df.columns
    )
    body = ""
    for i, (_, r) in enumerate(df.iterrows()):
        rank = int(r[rank_col])
        bg = "#F1E9FE" if rank == 1 else ("#FFFFFF" if i % 2 == 0 else "#F5F8FD")
        weight = "800" if rank == 1 else "500"
        tds = ""
        for c in df.columns:
            v = r[c]
            if c == rank_col:
                txt = f"{medals.get(rank, '')} {rank}".strip()
            elif "Rank" in str(c):
                txt = str(int(v))
            elif isinstance(v, (int, float, np.integer, np.floating)):
                txt = f"{v:.{decimals}f}"
            else:
                txt = str(v)
            tds += f'<td style="padding:12px 16px;font-weight:{weight};color:#1B2430;">{txt}</td>'
        body += f'<tr style="background:{bg};">{tds}</tr>'
    return (
        '<div style="border-radius:16px;overflow:hidden;box-shadow:0 6px 18px rgba(31,111,235,0.12);margin:8px 0 16px 0;">'
        '<table style="width:100%;border-collapse:collapse;font-size:15px;">'
        f'<thead><tr style="background:linear-gradient(90deg,#1F6FEB,#7C3AED);color:white;">{th}</tr></thead>'
        f'<tbody>{body}</tbody></table></div>'
    )
st.set_page_config(page_title="Supplier Selection DSS", page_icon="🏭", layout="wide")
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700;800&display=swap');
.stApp, .stMarkdown, .stMarkdown *, h1, h2, h3, label, p {font-family: 'Poppins', sans-serif;}
[data-testid="stAppDeployButton"], .stDeployButton {display: none;}
footer {visibility: hidden;}
[data-baseweb="tab-list"] {gap: 10px;}
[data-baseweb="tab-highlight"], [data-baseweb="tab-border"] {display: none;}
button[data-baseweb="tab"] {
    background: white;
    border-radius: 14px;
    padding: 10px 22px;
    box-shadow: 0 3px 10px rgba(31, 111, 235, 0.10);
}
button[data-baseweb="tab"] p {font-weight: 600; color: #1B2430;}
button[data-baseweb="tab"][aria-selected="true"] {
    background: linear-gradient(90deg, #1F6FEB, #7C3AED);
    box-shadow: 0 6px 16px rgba(124, 58, 237, 0.30);
}
button[data-baseweb="tab"][aria-selected="true"] p {color: white;}
[data-testid="stDownloadButton"] button {
    background: linear-gradient(90deg, #1F6FEB, #7C3AED);
    color: white;
    border: none;
    border-radius: 999px;
    padding: 10px 26px;
    font-weight: 700;
    box-shadow: 0 6px 16px rgba(124, 58, 237, 0.3);
}
[data-testid="stDownloadButton"] button:hover {
    box-shadow: 0 8px 22px rgba(124, 58, 237, 0.45);
    color: white;
}
.block-container {padding-top: 2rem; max-width: 1200px;}
h1 {
    background: linear-gradient(90deg, #1F6FEB, #7C3AED);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    font-weight: 800;
}
h2 {
    border-left: 6px solid #1F6FEB;
        padding-left: 16px !important;
    margin-top: 2rem;
}
[data-testid="stMetric"] {
    background: white;
    border-radius: 16px;
    padding: 18px 20px;
    border-left: 6px solid #7C3AED;
    box-shadow: 0 4px 14px rgba(31, 111, 235, 0.12);
}
[data-testid="stDataFrame"], [data-testid="stDataEditor"] {
    border-radius: 14px;
    box-shadow: 0 2px 10px rgba(0, 0, 0, 0.08);
}
[data-testid="stExpander"] {
    border-radius: 14px;
    background: white;
    box-shadow: 0 2px 10px rgba(0, 0, 0, 0.06);
}
[data-testid="stAlert"] {border-radius: 14px;}
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #E8EEF7, #DCE6F7);
}
</style>
""", unsafe_allow_html=True)
st.markdown("""
<div style="background: linear-gradient(135deg, #1F6FEB 0%, #7C3AED 100%); color: white;
            border-radius: 24px; padding: 34px 38px; margin-bottom: 14px;
            box-shadow: 0 14px 34px rgba(124, 58, 237, 0.28);">
  <div style="font-size: 14px; letter-spacing: 2px; opacity: 0.85;">DECISION SUPPORT SYSTEM</div>
  <div style="font-size: 40px; font-weight: 800; line-height: 1.2; margin: 6px 0 8px 0;">
    Supplier Selection DSS
  </div>
  <div style="font-size: 17px; opacity: 0.92;">
    Nile Food Industries: choose the best raw material supplier with two decision techniques.
  </div>
  <div style="margin-top: 18px;">
    <span style="background: rgba(255,255,255,0.22); padding: 6px 14px; border-radius: 999px; margin-right: 8px; font-size: 14px;">Decision Matrix</span>
    <span style="background: rgba(255,255,255,0.22); padding: 6px 14px; border-radius: 999px; margin-right: 8px; font-size: 14px;">TOPSIS</span>
    <span style="background: rgba(255,255,255,0.22); padding: 6px 14px; border-radius: 999px; font-size: 14px;">Live Results</span>
  </div>
</div>
""", unsafe_allow_html=True)
st.sidebar.title("DSS Project")
st.sidebar.markdown("**Course:** Decision Support Systems 2026-2027")
st.sidebar.markdown("**Problem:** Supplier Selection")
st.sidebar.markdown("**Techniques:** Decision Matrix and TOPSIS")
tab_data, tab_tech, tab_results, tab_how = st.tabs(["1. Problem & Data", "2. Techniques", "3. Results", "4. How it works"])
tab_data.__enter__()
st.header("A. Problem Definition")
c1, c2, c3 = st.columns(3)
c1.markdown("""
<div style="background:white;border-radius:20px;padding:22px 24px;border-top:6px solid #1F6FEB;
            box-shadow:0 6px 18px rgba(31,111,235,0.12);min-height:300px;">
  <div style="font-size:34px;">🏭</div>
  <div style="font-size:13px;letter-spacing:1.5px;color:#1F6FEB;font-weight:700;margin-top:6px;">THE COMPANY</div>
  <div style="font-size:21px;font-weight:800;color:#1B2430;margin:4px 0 8px 0;">Nile Food Industries</div>
  <div style="color:#475569;line-height:1.6;">Mid-sized food manufacturer in 10th of Ramadan City, producing bakery products and snacks.</div>
  <div style="margin-top:14px;"><span style="background:#E8EEF7;color:#1F6FEB;padding:5px 12px;border-radius:999px;font-weight:700;font-size:14px;">1,200+ retail outlets</span></div>
</div>
""", unsafe_allow_html=True)
c2.markdown("""
<div style="background:white;border-radius:20px;padding:22px 24px;border-top:6px solid #F59E0B;
            box-shadow:0 6px 18px rgba(245,158,11,0.15);min-height:300px;">
  <div style="font-size:34px;">⚠️</div>
  <div style="font-size:13px;letter-spacing:1.5px;color:#D97706;font-weight:700;margin-top:6px;">THE PROBLEM</div>
  <div style="font-size:21px;font-weight:800;color:#1B2430;margin:4px 0 8px 0;">Unreliable supplier</div>
  <div style="color:#475569;line-height:1.6;">The current supplier delivered late repeatedly and raised prices, stopping two production lines.</div>
  <div style="margin-top:14px;">
    <span style="background:#FFF4E5;color:#B45309;padding:5px 12px;border-radius:999px;font-weight:700;font-size:14px;margin-right:6px;">+18% prices</span>
    <span style="background:#FFF4E5;color:#B45309;padding:5px 12px;border-radius:999px;font-weight:700;font-size:14px;">2 lines stopped</span>
  </div>
</div>
""", unsafe_allow_html=True)
c3.markdown("""
<div style="background:white;border-radius:20px;padding:22px 24px;border-top:6px solid #7C3AED;
            box-shadow:0 6px 18px rgba(124,58,237,0.14);min-height:300px;">
  <div style="font-size:34px;">🎯</div>
  <div style="font-size:13px;letter-spacing:1.5px;color:#7C3AED;font-weight:700;margin-top:6px;">THE DECISION</div>
  <div style="font-size:21px;font-weight:800;color:#1B2430;margin:4px 0 8px 0;">Pick one supplier</div>
  <div style="color:#475569;line-height:1.6;">A tender attracted four vendors and none is best on every criterion, so we compare them with two techniques.</div>
  <div style="margin-top:14px;">
    <span style="background:#F1E9FE;color:#6D28D9;padding:5px 12px;border-radius:999px;font-weight:700;font-size:14px;margin-right:6px;">4 vendors</span>
    <span style="background:#F1E9FE;color:#6D28D9;padding:5px 12px;border-radius:999px;font-weight:700;font-size:14px;">2 techniques</span>
  </div>
</div>
""", unsafe_allow_html=True)
st.header("B. Data Input")
data = pd.DataFrame({
    "Vendor": ["Vendor 1 (Delta)", "Vendor 2 (United)", "Vendor 3 (Al-Fath)", "Vendor 4 (Al-Ahram)"],
    "Quality": [6.0, 9.5, 8.5, 7.5],
    "Cost": [12000, 16500, 13500, 15000],
    "Delivery": [7, 2, 3, 5],
    "Payment": [9, 6, 8, 5],
})

st.markdown('<div style="display:inline-block;background:linear-gradient(90deg,#1F6FEB,#7C3AED);color:white;padding:8px 20px;border-radius:999px;font-weight:700;margin:10px 0 8px 0;box-shadow:0 4px 12px rgba(124,58,237,0.25);">✏️ Supplier data: click any cell to edit</div>', unsafe_allow_html=True)
edited = st.data_editor(data, num_rows="dynamic", width="stretch")

st.markdown('<div style="display:inline-block;background:linear-gradient(90deg,#7C3AED,#1F6FEB);color:white;padding:8px 20px;border-radius:999px;font-weight:700;margin:10px 0 8px 0;box-shadow:0 4px 12px rgba(31,111,235,0.25);">⚖️ Criteria weights and types: edit to change the priorities</div>', unsafe_allow_html=True)
criteria = pd.DataFrame({
    "Criterion": ["Quality", "Cost", "Delivery", "Payment"],
    "Weight": [5, 4, 3, 2],
    "Type": ["Benefit", "Cost", "Cost", "Benefit"],
})
crit = st.data_editor(
    criteria,
    column_config={"Type": st.column_config.SelectboxColumn("Type", options=["Benefit", "Cost"])},
    width="stretch",
    key="crit_editor",
)


def decision_matrix(df, crit):
    """Weighted scoring with Linear Min-Max scaling (1 to 5)."""
    names = df["Vendor"]
    scores = pd.DataFrame({"Vendor": names})
    for _, row in crit.iterrows():
        c = row["Criterion"]
        x = df[c].astype(float)
        span = x.max() - x.min()
        if span == 0:
            s = pd.Series(3.0, index=x.index)
        elif row["Type"] == "Benefit":
            s = 1 + 4 * (x - x.min()) / span
        else:
            s = 1 + 4 * (x.max() - x) / span
        scores[c] = s
    weights = crit.set_index("Criterion")["Weight"]
    scores["Total"] = sum(scores[c] * weights[c] for c in weights.index)
    scores["Rank"] = scores["Total"].rank(ascending=False).astype(int)
    return scores
cols = list(crit["Criterion"])
problems = []
if edited[["Vendor"] + cols].isnull().any().any():
    problems.append("Some cells in the data table are empty.")
if (crit["Weight"].fillna(0) < 0).any() or crit["Weight"].fillna(0).sum() <= 0:
    problems.append("Weights must be non-negative and their sum must be greater than zero.")
if len(edited) < 2:
    problems.append("At least two vendors are required.")
if problems:
    for p in problems:
        st.error(p)
    st.stop()
tab_data.__exit__(None, None, None)
tab_tech.__enter__()

st.subheader("Feasibility Screening (Hard Constraints)")
k1, k2, k3 = st.columns(3)
max_cost = k1.number_input("Max Cost (EGP/ton)", value=17000)
max_del = k2.number_input("Max Delivery (days)", value=7)
min_q = k3.number_input("Min Quality", value=6.0)
screen = edited[["Vendor"]].copy()
screen["Cost OK"] = edited["Cost"] <= max_cost
screen["Delivery OK"] = edited["Delivery"] <= max_del
screen["Quality OK"] = edited["Quality"] >= min_q
screen["Feasible"] = screen[["Cost OK", "Delivery OK", "Quality OK"]].all(axis=1)
def chip(label, passed):
    color = "#10B981" if passed else "#EF4444"
    mark = "✔" if passed else "✖"
    return (f'<span style="display:inline-block;background:{color};color:white;'
            f'padding:3px 10px;border-radius:999px;font-size:13px;margin:4px 4px 0 0;">{mark} {label}</span>')

cards = st.columns(len(screen))
for col, (_, r) in zip(cards, screen.iterrows()):
    ok = bool(r["Feasible"])
    bg, edge, txt = ("#ECFDF5", "#10B981", "#065F46") if ok else ("#FEF2F2", "#EF4444", "#991B1B")
    status = "FEASIBLE" if ok else "NOT FEASIBLE"
    short = r["Vendor"].split(" (")[0]
    col.markdown(
        f'<div style="background:{bg};border-top:6px solid {edge};border-radius:16px;'
        f'padding:16px 18px;box-shadow:0 4px 14px rgba(0,0,0,0.08);">'
        f'<div style="font-size:18px;font-weight:800;color:{txt};">{short}</div>'
        f'<div style="font-size:13px;color:{txt};opacity:0.8;">{r["Vendor"]}</div>'
        f'<div style="font-size:15px;font-weight:700;color:{edge};margin:10px 0 4px 0;">{status}</div>'
        f'{chip("Cost", r["Cost OK"])}{chip("Delivery", r["Delivery OK"])}{chip("Quality", r["Quality OK"])}'
        f'</div>',
        unsafe_allow_html=True,
    ) 
st.header("C. Apply Decision Techniques")
st.markdown('<div style="display:inline-block;background:#1F6FEB;color:white;padding:8px 20px;border-radius:12px;font-weight:700;font-size:18px;margin:12px 0 6px 0;box-shadow:0 4px 12px rgba(31,111,235,0.3);">① Technique 1: Decision Matrix</div>', unsafe_allow_html=True)
dm = decision_matrix(edited, crit)
st.markdown(styled_table(dm.sort_values("Rank")), unsafe_allow_html=True)


def topsis(df, crit):
    """TOPSIS with Euclidean vector normalization."""
    cols = list(crit["Criterion"])
    X = df[cols].astype(float).values
    w = crit["Weight"].astype(float).values
    w = w / w.sum()
    benefit = (crit["Type"] == "Benefit").values

    R = X / np.sqrt((X ** 2).sum(axis=0))
    V = R * w

    ideal = np.where(benefit, V.max(axis=0), V.min(axis=0))
    anti = np.where(benefit, V.min(axis=0), V.max(axis=0))

    s_plus = np.sqrt(((V - ideal) ** 2).sum(axis=1))
    s_minus = np.sqrt(((V - anti) ** 2).sum(axis=1))
    closeness = s_minus / (s_plus + s_minus)

    out = pd.DataFrame({
        "Vendor": df["Vendor"],
        "S+": s_plus,
        "S-": s_minus,
        "Closeness": closeness,
    })
    out["Rank"] = out["Closeness"].rank(ascending=False).astype(int)
    return out
st.markdown('<div style="display:inline-block;background:#7C3AED;color:white;padding:8px 20px;border-radius:12px;font-weight:700;font-size:18px;margin:12px 0 6px 0;box-shadow:0 4px 12px rgba(124,58,237,0.3);">② Technique 2: TOPSIS</div>', unsafe_allow_html=True)
tp = topsis(edited, crit)
st.markdown(styled_table(tp.sort_values("Rank"), decimals=4), unsafe_allow_html=True)
tab_tech.__exit__(None, None, None)
tab_results.__enter__()

st.header("D. Results & Recommendation")
m1, m2, m3 = st.columns(3)
m1.metric("Best by Decision Matrix", dm.loc[dm["Rank"].idxmin(), "Vendor"].split(" (")[0])
m2.metric("Best by TOPSIS", tp.loc[tp["Rank"].idxmin(), "Vendor"].split(" (")[0])
m3.metric("Highest TOPSIS closeness", f'{tp["Closeness"].max():.4f}')
cmp = pd.DataFrame({
    "Vendor": dm["Vendor"],
    "Matrix Score": dm["Total"],
    "Matrix Rank": dm["Rank"],
    "TOPSIS Closeness": tp["Closeness"],
    "TOPSIS Rank": tp["Rank"],
}).sort_values("TOPSIS Rank")
st.markdown(styled_table(cmp, rank_col="TOPSIS Rank", decimals=4), unsafe_allow_html=True)
st.download_button("⬇ Download results (CSV)", cmp.to_csv(index=False).encode("utf-8"), "supplier_results.csv", "text/csv")
best_dm = dm.loc[dm["Rank"].idxmin(), "Vendor"]
best_tp = tp.loc[tp["Rank"].idxmin(), "Vendor"]
if best_dm == best_tp:
    badge, note = "Both techniques agree", "Recommended by Decision Matrix and TOPSIS"
else:
    badge, note = "Techniques disagree", f"Matrix: {best_dm} | TOPSIS: {best_tp}"
st.markdown(f"""
<div style="background: linear-gradient(135deg, #1F6FEB 0%, #7C3AED 100%);
            color: white; border-radius: 20px; padding: 28px 32px; margin: 16px 0;
            box-shadow: 0 10px 28px rgba(31, 111, 235, 0.3);">
  <div style="display:inline-block; background: rgba(255,255,255,0.22); padding: 5px 14px;
              border-radius: 999px; font-size: 14px;">{badge}</div>
  <div style="font-size: 14px; opacity: 0.85; margin-top: 14px;">RECOMMENDED SUPPLIER</div>
  <div style="font-size: 38px; font-weight: 800; line-height: 1.2;">{best_tp}</div>
  <div style="font-size: 15px; opacity: 0.9; margin-top: 6px;">{note}</div>
</div>
""", unsafe_allow_html=True)
crit_names = list(crit["Criterion"])
best_row = dm[dm["Vendor"] == best_tp].iloc[0]
strong = max(crit_names, key=lambda c: best_row[c])
weak = min(crit_names, key=lambda c: best_row[c])
st.markdown(f"""
<div style="background: #FFF4E5; border-left: 6px solid #F59E0B; border-radius: 16px;
            padding: 16px 22px; margin: 8px 0 18px 0; color: #7A4A00;">
  <b>Why this supplier?</b><br>
  Strongest criterion: <b>{strong}</b> ({best_row[strong]:.2f} / 5)
  &nbsp;|&nbsp; Weakest criterion: <b>{weak}</b> ({best_row[weak]:.2f} / 5)
</div>
""", unsafe_allow_html=True)
st.subheader("Supplier Ranking (TOPSIS closeness)")
rank_view = tp.sort_values("Closeness", ascending=False).reset_index(drop=True)
for i, r in rank_view.iterrows():
    c1, c2 = st.columns([1, 3])
    c1.markdown(f"**#{i + 1} {r['Vendor']}**")
    c2.progress(float(max(0.0, min(1.0, r["Closeness"]))), text=f"{r['Closeness']:.1%}")
st.subheader("Explanation of the recommended decision")
top = tp.loc[tp["Rank"].idxmin()]
top_dm = dm.loc[dm["Total"].idxmax()]
st.write(
    f"**{best_tp}** is recommended. It earned the highest weighted score in the Decision Matrix "
    f"({top_dm['Total']:.2f} points) and the highest TOPSIS closeness to the ideal solution "
    f"({top['Closeness']:.4f}), meaning it offers the best overall balance across quality, cost, "
    f"delivery time and payment terms under the current weights."
)

st.subheader("Comparison Between the Two Techniques")
same = cmp["Matrix Rank"] == cmp["TOPSIS Rank"]
if same.all():
    st.info("Both techniques produce exactly the same ranking, which strengthens confidence in the decision.")
else:
    diff = ", ".join(cmp.loc[~same, "Vendor"])
    st.info(
        f"The rankings differ for: {diff}. The Decision Matrix adds weighted scores linearly, so a strong "
        "criterion can offset a weak one. TOPSIS measures distance from the ideal and worst solutions, "
        "so it penalizes extreme weaknesses more heavily."
    )
import plotly.express as px

st.subheader("Charts")
col1, col2 = st.columns(2)
with col1:
    bar_colors1 = ["#7C3AED" if v == dm["Total"].max() else "#1F6FEB" for v in dm.sort_values("Total", ascending=False)["Total"]]
    fig1 = px.bar(dm.sort_values("Total", ascending=False), x="Vendor", y="Total",
                  title="Decision Matrix: Total Weighted Score")
    fig1.update_traces(marker_color=bar_colors1)
    fig1.update_layout(plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)")
    st.plotly_chart(fig1, width="stretch")
with col2:
    bar_colors2 = ["#7C3AED" if v == tp["Closeness"].max() else "#1F6FEB" for v in tp.sort_values("Closeness", ascending=False)["Closeness"]]
    fig2 = px.bar(tp.sort_values("Closeness", ascending=False), x="Vendor", y="Closeness",
                  title="TOPSIS: Closeness to Ideal Solution")
    fig2.update_traces(marker_color=bar_colors2)
    fig2.update_layout(plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)")
    st.plotly_chart(fig2, width="stretch")
import plotly.graph_objects as go

st.subheader("Supplier Profile Comparison (Radar)")
radar_cols = list(crit["Criterion"])
palette = ["#1F6FEB", "#7C3AED", "#F59E0B", "#10B981", "#EF4444", "#0EA5E9"]
radar = go.Figure()
for i, (_, row) in enumerate(dm.iterrows()):
    vals = [row[c] for c in radar_cols]
    radar.add_trace(go.Scatterpolar(
        r=vals + [vals[0]],
        theta=radar_cols + [radar_cols[0]],
        fill="toself",
        name=row["Vendor"],
        opacity=0.55,
        line=dict(color=palette[i % len(palette)]),
    ))
radar.update_layout(
    polar=dict(radialaxis=dict(visible=True, range=[0, 5])),
    paper_bgcolor="rgba(0,0,0,0)",
    showlegend=True,
    height=480,
)
st.plotly_chart(radar, width="stretch")
st.caption("Scores are scaled from 1 to 5 for each criterion (Cost and Delivery are inverted, so a larger area is always better).")
tab_results.__exit__(None, None, None)
tab_how.__enter__()

st.header("How the calculations work")
with st.expander("Technique 1: Decision Matrix (Weighted Scoring)"):
    st.markdown("""
1. Convert each raw value to a 1-5 score using Linear Min-Max Scaling:
   - Benefit: `score = 1 + 4 * (x - min) / (max - min)`
   - Cost: `score = 1 + 4 * (max - x) / (max - min)`
2. Multiply each score by its criterion weight.
3. Sum the weighted scores to get each vendor's total (maximum = 5 x sum of weights).
4. Rank vendors from the highest total to the lowest.
""")
with st.expander("Technique 2: TOPSIS"):
    st.markdown("""
1. Normalize each column: `r = x / sqrt(sum of x^2 in that column)`.
2. Multiply by the normalized weights: `v = w * r`, where `w = weight / sum of weights`.
3. Find the ideal solution A+ (best value per criterion) and the worst solution A-.
4. Compute each vendor's Euclidean distance from A+ (S+) and from A- (S-).
5. Compute closeness: `C = S- / (S+ + S-)`. The closer to 1, the better.
6. Rank vendors from the highest C to the lowest.
""") 
tab_how.__exit__(None, None, None)           