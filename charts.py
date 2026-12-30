import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

sns.set_theme(style="whitegrid", palette="viridis")

def pie_chart(df, col):
    fig, ax = plt.subplots(figsize=(6, 4))
    counts = df[col].value_counts().head(6)
    ax.pie(counts, labels=counts.index, autopct='%1.1f%%', startangle=90)
    ax.set_title(f"Pie Chart: Distribution of {col}")
    return fig

def histogram(df, col):
    fig, ax = plt.subplots(figsize=(6, 4))
    sns.histplot(df[col].dropna(), kde=True, ax=ax, color="#2a9d8f")
    ax.set_title(f"Histogram: {col}")
    ax.set_xlabel(col)
    ax.set_ylabel("Frequency")
    return fig

def line_chart(df, date_col, num_col):
    fig, ax = plt.subplots(figsize=(6, 4))
    temp = df.copy()
    temp[date_col] = pd.to_datetime(temp[date_col], errors='coerce')
    grouped = temp.groupby(temp[date_col].dt.to_period('M'))[num_col].sum().reset_index()
    grouped[date_col] = grouped[date_col].astype(str)
    sns.lineplot(data=grouped, x=date_col, y=num_col, marker='o', ax=ax)
    ax.set_title(f"Line Chart: {num_col} Over Time")
    ax.tick_params(axis='x', rotation=45)
    return fig

def bar_chart(df, cat_col, num_col):
    fig, ax = plt.subplots(figsize=(6, 4))
    grouped = df.groupby(cat_col)[num_col].sum().sort_values(ascending=False).head(8)
    sns.barplot(x=grouped.index, y=grouped.values, ax=ax, palette="viridis")
    ax.set_title(f"Bar Chart: Total {num_col} by {cat_col}")
    ax.set_ylabel(num_col)
    ax.tick_params(axis='x', rotation=30)
    return fig

def scatter_plot(df, x_col, y_col):
    fig, ax = plt.subplots(figsize=(6, 4))
    sns.scatterplot(data=df, x=x_col, y=y_col, alpha=0.6, ax=ax, color="#264653")
    ax.set_title(f"Scatter Plot: {x_col} vs {y_col}")
    return fig

def box_plot(df, cat_col, num_col):
    fig, ax = plt.subplots(figsize=(6, 4))
    top_cats = df[cat_col].value_counts().head(5).index
    sns.boxplot(data=df[df[cat_col].isin(top_cats)], x=cat_col, y=num_col, ax=ax, palette="viridis")
    ax.set_title(f"Box Plot: {num_col} by {cat_col}")
    ax.tick_params(axis='x', rotation=30)
    return fig

def heatmap(df):
    fig, ax = plt.subplots(figsize=(6, 4))
    corr = df.select_dtypes(include='number').corr()
    sns.heatmap(corr, annot=True, fmt=".2f", cmap="coolwarm", ax=ax)
    ax.set_title("Heatmap: Feature Correlation Matrix")
    return fig

def area_chart(df, date_col, num_col):
    fig, ax = plt.subplots(figsize=(6, 4))
    temp = df.copy()
    temp[date_col] = pd.to_datetime(temp[date_col], errors='coerce')
    grouped = temp.groupby(temp[date_col].dt.to_period('M'))[num_col].sum().cumsum()
    x_vals = grouped.index.astype(str)
    ax.fill_between(x_vals, grouped.values, alpha=0.5, color="#2a9d8f")
    ax.plot(x_vals, grouped.values, color="#264653")
    ax.set_title(f"Area Chart: Cumulative {num_col} Over Time")
    ax.tick_params(axis='x', rotation=45)
    return fig

def count_plot(df, cat_col):
    fig, ax = plt.subplots(figsize=(6, 4))
    top_cats = df[cat_col].value_counts().head(8).index
    sns.countplot(data=df[df[cat_col].isin(top_cats)], x=cat_col, order=top_cats, ax=ax, palette="viridis")
    ax.set_title(f"Count Plot: Frequency of {cat_col}")
    ax.tick_params(axis='x', rotation=30)
    return fig

def violin_plot(df, cat_col, num_col):
    fig, ax = plt.subplots(figsize=(6, 4))
    top_cats = df[cat_col].value_counts().head(5).index
    sns.violinplot(data=df[df[cat_col].isin(top_cats)], x=cat_col, y=num_col, ax=ax, palette="viridis")
    ax.set_title(f"Violin Plot: Density of {num_col} by {cat_col}")
    ax.tick_params(axis='x', rotation=30)
    return fig