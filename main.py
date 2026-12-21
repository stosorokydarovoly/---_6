import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import seaborn as sns
import plotly.express as px
from datetime import datetime, timedelta

#task 1
print(f"\n1\n")

np.random.seed(42)
n = 120
start = datetime(2024, 1, 1)
dates = [start + timedelta(days=i) for i in range(n)]

channels = np.random.choice(['organic', 'ads', 'email', 'social'], n)
regions = np.random.choice(['North', 'South', 'East', 'West'], n)

base_revenue = 5000 + np.arange(n) * 15 + np.random.normal(0, 400, n)
users = (200 + np.arange(n) * 1.5 + np.random.normal(0, 30, n)).astype(int)
conversion = np.clip(0.02 + np.random.normal(0, 0.008, n) + (channels == 'ads') * 0.01, 0.005, 0.12)
revenue = np.maximum(base_revenue * (1 + conversion * 2), 100)

df = pd.DataFrame({
    'date': dates,
    'revenue': revenue.round(2),
    'users': users,
    'conversion': conversion.round(4),
    'channel': channels,
    'region': regions,
})
df['week'] = df['date'].dt.isocalendar().week.astype(int)

print(df.head(10))
print(f"\nСтрок: {len(df)}")
print(df.dtypes)

input("Нажмите для продолжения...")

#task 2
print(f"\n2\n")

#sub-task 2.1
fig1, ax1 = plt.subplots(figsize=(10, 4))
ax1.plot(df['date'], df['revenue'], color='steelblue', linewidth=1.5)
ax1.set_title('Revenue по времени')
ax1.set_xlabel('Дата')
ax1.set_ylabel('Revenue')
ax1.xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m'))
fig1.autofmt_xdate()
fig1.tight_layout()
fig1.savefig('plot_2_1_revenue_line.png', dpi=120)
plt.close(fig1)
print("Сохранён plot_2_1_revenue_line.png")

#sub-task 2.2
fig2, ax2 = plt.subplots(figsize=(8, 4))
ax2.hist(df['conversion'], bins=20, color='coral', edgecolor='black', alpha=0.8)
ax2.set_title('Распределение conversion')
ax2.set_xlabel('Conversion')
ax2.set_ylabel('Частота')
fig2.tight_layout()
fig2.savefig('plot_2_2_conversion_hist.png', dpi=120)
plt.close(fig2)
print("Сохранён plot_2_2_conversion_hist.png")

#sub-task 2.3
fig3, ax3 = plt.subplots(figsize=(8, 5))
ax3.scatter(df['users'], df['revenue'], alpha=0.6, c='teal', edgecolors='white', s=40)
ax3.set_title('Users vs Revenue')
ax3.set_xlabel('Users')
ax3.set_ylabel('Revenue')
fig3.tight_layout()
fig3.savefig('plot_2_3_scatter.png', dpi=120)
plt.close(fig3)
print("Сохранён plot_2_3_scatter.png")

#sub-task 2.4
fig, axes = plt.subplots(1, 3, figsize=(15, 4))

axes[0].plot(df['date'], df['revenue'], color='steelblue')
axes[0].set_title('Revenue')
axes[0].set_xlabel('Дата')
axes[0].tick_params(axis='x', rotation=45)

axes[1].hist(df['conversion'], bins=15, color='coral', edgecolor='black')
axes[1].set_title('Conversion hist')
axes[1].set_xlabel('Conversion')

axes[2].scatter(df['users'], df['revenue'], alpha=0.6, c='teal', s=25)
axes[2].set_title('Users vs Revenue')
axes[2].set_xlabel('Users')

fig.suptitle('Три базовых графика', fontsize=14)
fig.tight_layout()
fig.savefig('plot_2_4_subplots.png', dpi=120)
plt.close(fig)
print("Сохранён plot_2_4_subplots.png")

input("Нажмите для продолжения...")

#task 3
print(f"\n3\n")

plt.rcParams['font.family'] = 'DejaVu Sans'

fig, ax1 = plt.subplots(figsize=(11, 5))
color1 = 'tab:blue'
ax1.plot(df['date'], df['revenue'], color=color1, label='revenue')
ax1.set_xlabel('Дата')
ax1.set_ylabel('Revenue', color=color1)
ax1.tick_params(axis='y', labelcolor=color1)

ax2 = ax1.twinx()
color2 = 'tab:orange'
ax2.plot(df['date'], df['users'], color=color2, alpha=0.8, label='users')
ax2.set_ylabel('Users', color=color2)
ax2.tick_params(axis='y', labelcolor=color2)

idx_max = df['revenue'].idxmax()
x_max = df.loc[idx_max, 'date']
y_max = df.loc[idx_max, 'revenue']
ax1.annotate(
    f'Max revenue\n{y_max:.0f}',
    xy=(x_max, y_max),
    xytext=(x_max, y_max * 0.85),
    arrowprops=dict(arrowstyle='->', color='red'),
    color='red',
    ha='center',
    fontsize=9,
)

ax1.set_title('Выручка и пользователи (две оси Y)')
fig.tight_layout()

try:
    plt.style.use('seaborn-v0_8-whitegrid')
except OSError:
    try:
        plt.style.use('seaborn-whitegrid')
    except OSError:
        pass

fig.savefig('plot_3_dual_axis.png', dpi=150)
fig.savefig('plot_3_dual_axis.svg')
plt.close(fig)
print("Сохранены plot_3_dual_axis.png и plot_3_dual_axis.svg (dpi=150)")

input("Нажмите для продолжения...")

#task 4
print(f"\n4\n")
sns.set_theme(style='whitegrid')

g = sns.displot(
    data=df,
    x='conversion',
    col='channel',
    kde=True,
    bins=15,
    height=3,
    aspect=1.0,
    color='steelblue',
)
g.fig.suptitle('Conversion по каналам (hist + KDE)', y=1.02)
g.savefig('plot_4_1_histplot_channel.png', dpi=120)
plt.close('all')
print("Сохранён plot_4_1_histplot_channel.png")

fig, ax = plt.subplots(figsize=(10, 5))
sns.boxplot(data=df, x='region', y='revenue', hue='channel', ax=ax)
ax.set_title('Revenue: region × channel')
fig.tight_layout()
fig.savefig('plot_4_2_boxplot.png', dpi=120)
plt.close(fig)
print("Сохранён plot_4_2_boxplot.png")

fig, ax = plt.subplots(figsize=(8, 5))
sns.violinplot(data=df, x='region', y='conversion', inner='box', ax=ax, palette='muted')
ax.set_title('Conversion по region (violin)')
fig.tight_layout()
fig.savefig('plot_4_3_violin.png', dpi=120)
plt.close(fig)
print("Сохранён plot_4_3_violin.png")

input("Нажмите для продолжения...")

#task 6
print(f"\n6\n")

daily = (
    df.groupby(['date', 'channel'], as_index=False)
    .agg(revenue=('revenue', 'sum'), users=('users', 'sum'), conversion=('conversion', 'mean'))
)

fig1 = px.line(
    daily,
    x='date',
    y='revenue',
    color='channel',
    title='Revenue по каналам (интерактив)',
    hover_data=['users', 'conversion'],
)
fig1.write_html('plot_6_1_line.html')
print("Сохранён plot_6_1_line.html")

fig2 = px.scatter(
    df,
    x='users',
    y='revenue',
    size='users',
    color='region',
    hover_data=['channel', 'conversion', 'date'],
    title='Users vs Revenue (size=users, color=region)',
    size_max=25,
)
fig2.write_html('plot_6_2_scatter.html')
print("Сохранён plot_6_2_scatter.html")

weekly = (
    df.groupby(['week', 'region'], as_index=False)
    .agg(users=('users', 'sum'), revenue=('revenue', 'sum'), conversion=('conversion', 'mean'))
)
fig3 = px.scatter(
    weekly,
    x='users',
    y='revenue',
    color='region',
    size='conversion',
    animation_frame='week',
    title='Анимация по неделям',
    size_max=30,
    range_x=[weekly['users'].min() * 0.8, weekly['users'].max() * 1.1],
    range_y=[weekly['revenue'].min() * 0.8, weekly['revenue'].max() * 1.1],
)
fig3.write_html('plot_6_3_animated.html')
print("Сохранён plot_6_3_animated.html")
print("Все Plotly-графики сохранены как standalone HTML")

