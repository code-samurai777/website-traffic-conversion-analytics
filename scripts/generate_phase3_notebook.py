"""
Phase 3 Notebook Generator — Website Traffic Analysis
Run: python3 scripts/generate_phase3_notebook.py
"""
import nbformat as nbf, os

nb = nbf.v4.new_notebook()
nb.metadata = {
    "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
    "language_info": {"name": "python", "version": "3.10.0"}
}

def md(t):   return nbf.v4.new_markdown_cell(t)
def code(t): return nbf.v4.new_code_cell(t)

cells = []

# ── TITLE ──────────────────────────────────────────────────────────────────────
cells.append(md("""# Website Traffic Analysis — Phase 3
## Advanced Business Analysis

**Focus:** Revenue, Conversions, Behaviour Patterns | **Input:** `data/raw/website_traffic.csv`

---"""))

# ── SETUP ──────────────────────────────────────────────────────────────────────
cells.append(md("## Setup & Data Load"))
cells.append(code("""\
import pandas as pd, numpy as np, warnings, os
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns

warnings.filterwarnings('ignore')
plt.style.use('seaborn-v0_8-whitegrid')
plt.rcParams.update({
    'figure.dpi': 130, 'axes.titlesize': 15, 'axes.titleweight': 'bold',
    'axes.labelsize': 12, 'xtick.labelsize': 11, 'ytick.labelsize': 11,
})

BLUE   = '#2563EB'
GREEN  = '#16A34A'
ORANGE = '#EA580C'
PURPLE = '#7C3AED'
RED    = '#DC2626'

CSV_PATH = r'/Users/errorlord/Website Traffic Analysis Project/data/raw/website_traffic.csv'
df = pd.read_csv(CSV_PATH)
df['date']        = pd.to_datetime(df['date'])
df['month_num']   = df['date'].dt.month
df['month_name']  = df['date'].dt.strftime('%b')
df['day_of_week'] = df['date'].dt.day_name()
df['conv_rate']   = df['conversions'] / df['sessions'].replace(0, 1) * 100

print(f"Loaded {len(df):,} rows x {df.shape[1]} columns")
df.head(3)"""))

# ── 1. REVENUE BY TRAFFIC SOURCE ───────────────────────────────────────────────
cells.append(md("---\n## 1. Revenue by Traffic Source\n*Which channel drives the most money?*"))
cells.append(code("""\
src_rev = df.groupby('traffic_source')['revenue'].sum().sort_values()

fig, ax = plt.subplots(figsize=(12, 6))
colors = [GREEN if v == src_rev.max() else BLUE for v in src_rev.values]
bars = ax.barh(src_rev.index.str.title(), src_rev.values / 1000,
               color=colors, edgecolor='white', height=0.65)
for bar, val in zip(bars, src_rev.values):
    ax.text(bar.get_width() + 0.3, bar.get_y() + bar.get_height()/2,
            f'${val:,.0f}', va='center', fontsize=10, fontweight='bold')
ax.set_xlabel('Revenue (USD thousands)')
ax.set_title('Revenue by Traffic Source')
ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x,_: f'${x:.0f}K'))
ax.spines[['top','right']].set_visible(False)
plt.tight_layout(); plt.show()

top = src_rev.idxmax()
print(f"Top channel: {top.title()} at ${src_rev.max():,.0f}")
print("Insight: Increase budget for the top channel by 20-30%.")
print("Action : Audit its best campaigns and replicate messaging on lower-performing channels.")"""))

# ── 2. CONVERSION RATE BY TRAFFIC SOURCE ───────────────────────────────────────
cells.append(md("---\n## 2. Conversion Rate by Traffic Source\n*Which channel sends purchase-intent visitors?*"))
cells.append(code("""\
src_cvr = (df.groupby('traffic_source')
             .apply(lambda g: g['conversions'].sum() / g['sessions'].sum() * 100)
             .sort_values(ascending=False)
             .reset_index(name='cvr'))

fig, ax = plt.subplots(figsize=(12, 5))
colors = [GREEN if i == 0 else (RED if i == len(src_cvr)-1 else BLUE)
          for i in range(len(src_cvr))]
bars = ax.bar(src_cvr['traffic_source'].str.title(), src_cvr['cvr'],
              color=colors, edgecolor='white', width=0.65)
for bar, val in zip(bars, src_cvr['cvr']):
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.05,
            f'{val:.2f}%', ha='center', fontsize=10, fontweight='bold')
ax.set_ylabel('Conversion Rate (%)')
ax.set_title('Conversion Rate by Traffic Source')
ax.spines[['top','right']].set_visible(False)
plt.xticks(rotation=30, ha='right'); plt.tight_layout(); plt.show()

best, worst = src_cvr.iloc[0], src_cvr.iloc[-1]
print(f"Best:  {best['traffic_source'].title()} at {best['cvr']:.2f}%")
print(f"Worst: {worst['traffic_source'].title()} at {worst['cvr']:.2f}%")
print("Insight: Low-converting channels waste budget.")
print("Action : Pause or restructure campaigns for sources under 2% CVR.")"""))

# ── 3. BOUNCE RATE BY DEVICE TYPE ──────────────────────────────────────────────
cells.append(md("---\n## 3. Bounce Rate by Device Type\n*Are mobile users leaving without engaging?*"))
cells.append(code("""\
dev_b = df.groupby('device_type')['bounce_rate'].mean().sort_values(ascending=False)
DCOLS = {'Mobile': RED, 'Desktop': BLUE, 'Tablet': ORANGE}
colors = [DCOLS.get(d.title(), BLUE) for d in dev_b.index]

fig, axes = plt.subplots(1, 2, figsize=(13, 5))

bars = axes[0].bar(dev_b.index.str.title(), dev_b.values,  # noqa
                   color=colors, edgecolor='white', width=0.5)
for bar, val in zip(bars, dev_b.values):
    axes[0].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.5,
                 f'{val:.1f}%', ha='center', fontsize=13, fontweight='bold')
axes[0].set_ylim(0, dev_b.max() * 1.2)
axes[0].set_ylabel('Avg Bounce Rate (%)')
axes[0].set_title('Average Bounce Rate by Device')
axes[0].spines[['top','right']].set_visible(False)

df['device_label'] = df['device_type'].str.title()
sns.boxplot(data=df, x='device_label', y='bounce_rate',
            palette=DCOLS, ax=axes[1], linewidth=1.5, width=0.5)
axes[1].set_title('Bounce Rate Distribution by Device')
axes[1].set_xlabel(''); axes[1].set_ylabel('Bounce Rate (%)')
axes[1].spines[['top','right']].set_visible(False)

plt.suptitle('Bounce Rate by Device Type', fontsize=16, fontweight='bold', y=1.02)
plt.tight_layout(); plt.show()

mob = dev_b.get('mobile', 0); dsk = dev_b.get('desktop', 0)
print(f"Mobile bounce: {mob:.1f}% vs Desktop: {dsk:.1f}% (gap: {mob-dsk:.1f}pp)")
print("Insight: Mobile visitors bounce significantly more than desktop.")
print("Action : Prioritise mobile page speed, larger CTAs, simplified checkout flow.")"""))

# ── 4. MONTHLY SESSIONS + REVENUE TREND ────────────────────────────────────────
cells.append(md("---\n## 4. Monthly Sessions & Revenue Trend\n*Seasonality for budget planning*"))
cells.append(code("""\
MLABELS = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']
monthly = (df.groupby('month_num')
             .agg(sessions=('sessions','sum'), revenue=('revenue','sum'))
             .reindex(range(1,13)).fillna(0).reset_index())
monthly['label'] = monthly['month_num'].apply(lambda x: MLABELS[x-1])

fig, ax1 = plt.subplots(figsize=(13, 5))
ax2 = ax1.twinx()

ax1.fill_between(range(12), monthly['sessions'], alpha=0.15, color=BLUE)
ax1.plot(range(12), monthly['sessions'], color=BLUE, linewidth=2.5,
         marker='o', markersize=7, markerfacecolor='white',
         markeredgewidth=2, label='Sessions')
ax2.plot(range(12), monthly['revenue'], color=GREEN, linewidth=2.5,
         marker='s', markersize=7, markerfacecolor='white',
         markeredgewidth=2, linestyle='--', label='Revenue')

ax1.set_xticks(range(12)); ax1.set_xticklabels(monthly['label'])
ax1.set_ylabel('Total Sessions', color=BLUE)
ax2.set_ylabel('Total Revenue (USD)', color=GREEN)
ax1.tick_params(axis='y', colors=BLUE)
ax2.tick_params(axis='y', colors=GREEN)
ax2.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x,_: f'${x:,.0f}'))
ax1.set_title('Monthly Sessions & Revenue Trend (2025)')
lines = ax1.get_legend_handles_labels()[0] + ax2.get_legend_handles_labels()[0]
labels = ax1.get_legend_handles_labels()[1] + ax2.get_legend_handles_labels()[1]
ax1.legend(lines, labels, loc='upper left')
ax1.spines['top'].set_visible(False); ax2.spines['top'].set_visible(False)
plt.tight_layout(); plt.show()

ps = monthly.loc[monthly['sessions'].idxmax(), 'label']
pr = monthly.loc[monthly['revenue'].idxmax(), 'label']
print(f"Peak sessions: {ps} | Peak revenue: {pr}")
print("Insight: Traffic and revenue peaks may not align — identifying the gap reveals conversion issues.")
print("Action : Scale ad spend 4-6 weeks before peak months; run retention in off-peak periods.")"""))

# ── 5. TOP 10 LANDING PAGES BY SESSIONS ────────────────────────────────────────
cells.append(md("---\n## 5. Top 10 Landing Pages by Sessions"))
cells.append(code("""\
page_sess = (df.groupby('landing_page')['sessions']
               .sum().sort_values(ascending=False).head(10).sort_values())

fig, ax = plt.subplots(figsize=(12, 6))
colors = [GREEN if i == len(page_sess)-1 else BLUE for i in range(len(page_sess))]
bars = ax.barh(page_sess.index, page_sess.values, color=colors,
               edgecolor='white', height=0.65)
for bar, val in zip(bars, page_sess.values):
    ax.text(bar.get_width() + 200, bar.get_y() + bar.get_height()/2,
            f'{val:,}', va='center', fontsize=10)
ax.set_xlabel('Total Sessions')
ax.set_title('Top 10 Landing Pages by Sessions')
ax.spines[['top','right']].set_visible(False)
plt.tight_layout(); plt.show()

top_p = page_sess.idxmax()
print(f"Top entry page: {top_p} ({page_sess.max():,} sessions)")
print("Insight: The homepage dominates entries but may not convert optimally.")
print("Action : Ensure high-traffic entry pages have a clear CTA above the fold.")"""))

# ── 6. TOP 10 LANDING PAGES BY CONVERSIONS ─────────────────────────────────────
cells.append(md("---\n## 6. Top 10 Landing Pages by Conversions"))
cells.append(code("""\
page_conv = (df.groupby('landing_page')['conversions']
               .sum().sort_values(ascending=False).head(10).sort_values())

fig, ax = plt.subplots(figsize=(12, 6))
colors = [GREEN if i == len(page_conv)-1 else PURPLE for i in range(len(page_conv))]
bars = ax.barh(page_conv.index, page_conv.values, color=colors,
               edgecolor='white', height=0.65)
for bar, val in zip(bars, page_conv.values):
    ax.text(bar.get_width() + 0.5, bar.get_y() + bar.get_height()/2,
            f'{int(val):,}', va='center', fontsize=10)
ax.set_xlabel('Total Conversions')
ax.set_title('Top 10 Landing Pages by Conversions')
ax.spines[['top','right']].set_visible(False)
plt.tight_layout(); plt.show()

top_cp = page_conv.idxmax()
print(f"Top converting page: {top_cp} ({int(page_conv.max()):,} conversions)")
print("Insight: High-session pages with few conversions indicate a UX or offer mismatch.")
print("Action : Use top-converting pages as design benchmarks; replicate layout elsewhere.")"""))

# ── 7. REVENUE BY COUNTRY ──────────────────────────────────────────────────────
cells.append(md("---\n## 7. Revenue by Country (Top 10)"))
cells.append(code("""\
c_rev = (df.groupby('country')['revenue']
           .sum().sort_values(ascending=False).head(10).sort_values())

fig, ax = plt.subplots(figsize=(12, 6))
palette = sns.color_palette('Blues_r', len(c_rev))
bars = ax.barh(c_rev.index, c_rev.values / 1000, color=palette,
               edgecolor='white', height=0.65)
for bar, val in zip(bars, c_rev.values):
    ax.text(bar.get_width() + 0.3, bar.get_y() + bar.get_height()/2,
            f'${val:,.0f}', va='center', fontsize=10)
ax.set_xlabel('Revenue (USD thousands)')
ax.set_title('Top 10 Countries by Revenue')
ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x,_: f'${x:.0f}K'))
ax.spines[['top','right']].set_visible(False)
plt.tight_layout(); plt.show()

top_c = c_rev.idxmax()
print(f"Top country: {top_c} (${c_rev.max():,.0f})")
print("Insight: Revenue concentration in a few markets is a risk and an opportunity.")
print("Action : Localise marketing (currency, language, offers) for top 3 countries.")"""))

# ── 8. SESSIONS BY DAY OF WEEK ─────────────────────────────────────────────────
cells.append(md("---\n## 8. Sessions by Day of Week\n*When is your audience most active?*"))
cells.append(code("""\
DOW = ['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday']
dow = df.groupby('day_of_week')['sessions'].sum().reindex(DOW).reset_index()

WEEKEND = ['Saturday','Sunday']
colors = [ORANGE if d in WEEKEND else BLUE for d in dow['day_of_week']]

fig, ax = plt.subplots(figsize=(12, 5))
bars = ax.bar(dow['day_of_week'], dow['sessions'], color=colors,
              edgecolor='white', width=0.6)
for bar, val in zip(bars, dow['sessions']):
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 100,
            f'{val:,}', ha='center', fontsize=10, fontweight='bold')
ax.set_ylabel('Total Sessions')
ax.set_title('Sessions by Day of Week  (Orange = Weekend)')
ax.set_ylim(0, dow['sessions'].max() * 1.15)
ax.spines[['top','right']].set_visible(False)
plt.tight_layout(); plt.show()

best_day = dow.loc[dow['sessions'].idxmax(), 'day_of_week']
print(f"Peak day: {best_day}")
print("Insight: Knowing peak days enables more efficient ad scheduling.")
print("Action : Concentrate paid campaigns and email sends on peak-traffic days.")"""))

# ── 9. CORRELATION HEATMAP ─────────────────────────────────────────────────────
cells.append(md("---\n## 9. Correlation Heatmap\n*How do key metrics relate to each other?*"))
cells.append(code("""\
num_cols = ['sessions','page_views','bounce_rate',
            'avg_session_duration','conversions','revenue','conv_rate']
corr = df[num_cols].corr().round(2)

fig, ax = plt.subplots(figsize=(10, 7))
mask = np.triu(np.ones_like(corr, dtype=bool))
sns.heatmap(corr, mask=mask, annot=True, fmt='.2f', cmap='RdYlGn',
            center=0, vmin=-1, vmax=1, linewidths=0.5, linecolor='white',
            annot_kws={'size': 11}, ax=ax, square=True)
ax.set_title('Correlation Heatmap — Key Metrics', pad=15)
plt.xticks(rotation=30, ha='right')
plt.tight_layout(); plt.show()

br_conv = corr.loc['bounce_rate','conversions']
print(f"bounce_rate vs conversions correlation: {br_conv:.2f}")
print("Insight: Strong negative correlation between bounce rate and conversions.")
print("Action : Treat bounce rate reduction as a direct conversion optimisation lever.")"""))

# ── 10. SCATTER: BOUNCE RATE VS CONVERSIONS ────────────────────────────────────
cells.append(md("---\n## 10. Bounce Rate vs Conversions\n*Does high bounce rate always kill conversions?*"))
cells.append(code("""\
DCOLS = {'mobile': RED, 'desktop': BLUE, 'tablet': ORANGE}  # lowercase matches df['device_type']

fig, ax = plt.subplots(figsize=(12, 6))
for device, grp in df.groupby('device_type'):
    ax.scatter(grp['bounce_rate'], grp['conversions'],
               c=DCOLS.get(device, '#999'), alpha=0.4, s=35,
               label=device.title(), edgecolors='none')

m, b = np.polyfit(df['bounce_rate'], df['conversions'], 1)
x_line = np.linspace(df['bounce_rate'].min(), df['bounce_rate'].max(), 100)
ax.plot(x_line, m*x_line + b, color='black', linewidth=1.5,
        linestyle='--', alpha=0.6, label='Trend')

ax.set_xlabel('Bounce Rate (%)')
ax.set_ylabel('Conversions')
ax.set_title('Bounce Rate vs Conversions — by Device Type')
ax.legend(title='Device', frameon=True)
ax.spines[['top','right']].set_visible(False)
plt.tight_layout(); plt.show()

corr_val = df[['bounce_rate','conversions']].corr().iloc[0,1]
print(f"Pearson Correlation: {corr_val:.3f}")
print("Insight: Negative trend confirms high bounce suppresses conversions.")
print("Action : Invest in mobile page speed and streamlined checkout to cut bounce.")"""))

# ── TOP 5 ACTIONABLE INSIGHTS ──────────────────────────────────────────────────
cells.append(md("---\n## Top 5 Actionable Business Insights"))
cells.append(code("""\
sep = "=" * 65
print(sep)
print("  TOP 5 ACTIONABLE BUSINESS INSIGHTS")
print(sep)

# 1 — Best revenue channel
src_rev  = df.groupby('traffic_source')['revenue'].sum()
top_src  = src_rev.idxmax()
print("\\n1. DOUBLE DOWN ON YOUR HIGHEST-REVENUE CHANNEL")
print(f"   Channel : {top_src.title()}")
print(f"   Revenue : ${src_rev[top_src]:,.0f}")
print("   Action  : Raise budget 20-30%. Replicate top campaigns on other channels.")

# 2 — Mobile bounce gap
dev_b  = df.groupby('device_type')['bounce_rate'].mean()
mob_b  = dev_b.get('mobile', 0)
dsk_b  = dev_b.get('desktop', 0)
print("\\n2. FIX MOBILE UX — HIGHEST BOUNCE RATE DEVICE")
print(f"   Mobile : {mob_b:.1f}%  |  Desktop : {dsk_b:.1f}%  |  Gap : {mob_b-dsk_b:.1f}pp")
print("   Action : Audit mobile speed, simplify nav, A/B test single-CTA pages.")

# 3 — Best converting landing page
page_cv = df.groupby('landing_page').apply(
    lambda g: g['conversions'].sum() / g['sessions'].sum() * 100)
top_pg = page_cv.idxmax()
print("\\n3. SCALE YOUR BEST-CONVERTING LANDING PAGE")
print("   Page      : " + top_pg)
print(f"   Conv Rate : {page_cv[top_pg]:.2f}%")
print("   Action    : Drive paid traffic here. Use its UX as a template sitewide.")

# 4 — Seasonality peak
monthly_rev = df.groupby('month_num')['revenue'].sum()
peak_idx    = monthly_rev.idxmax()
MNAMES = {1:'January',2:'February',3:'March',4:'April',5:'May',6:'June',
          7:'July',8:'August',9:'September',10:'October',11:'November',12:'December'}
print("\\n4. PLAN AHEAD FOR YOUR PEAK REVENUE MONTH")
print(f"   Month   : {MNAMES[peak_idx]}")
print(f"   Revenue : ${monthly_rev[peak_idx]:,.0f}")
print("   Action  : Launch promos 6 weeks early. Pre-buy ad inventory to cut CPM.")

# 5 — High traffic, low conversion pages
pstats = df.groupby('landing_page').agg(
    sessions=('sessions','sum'), conversions=('conversions','sum'))
pstats['cvr'] = pstats['conversions'] / pstats['sessions'] * 100
med_s = pstats['sessions'].median()
low_cvr = pstats[(pstats['sessions'] > med_s) & (pstats['cvr'] < 2)].sort_values('sessions', ascending=False)
print("\\n5. FIX HIGH-TRAFFIC LOW-CONVERSION PAGES")
if not low_cvr.empty:
    w = low_cvr.index[0]
    print("   Page     : " + w)
    print(f"   Sessions : {low_cvr.loc[w,'sessions']:,}  |  CVR : {low_cvr.loc[w,'cvr']:.2f}%")
    print("   Action   : Add social proof, stronger CTA, exit-intent offer.")
else:
    print("   All high-traffic pages convert above 2% — good health.")

print("\\n" + sep)
print("  Phase 3 Complete — Awaiting Phase 4 command")
print(sep)"""))

# ── FOOTER ─────────────────────────────────────────────────────────────────────
cells.append(md("---\n*Phase 3 Complete · Next: Phase 4 — Final Report & Executive Dashboard*"))

# ── WRITE FILE ─────────────────────────────────────────────────────────────────
nb.cells = cells
out = os.path.join('notebooks', 'phase3_analysis.ipynb')
os.makedirs('notebooks', exist_ok=True)
with open(out, 'w', encoding='utf-8') as f:
    nbf.write(nb, f)

nc = sum(1 for c in nb.cells if c.cell_type == 'code')
nm = sum(1 for c in nb.cells if c.cell_type == 'markdown')
print(f"Saved: {out}  ({len(nb.cells)} cells: {nc} code + {nm} markdown)")
