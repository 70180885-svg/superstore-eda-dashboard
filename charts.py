import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import streamlit as st

sns.set_theme(style="whitegrid")

def clean_ax(ax, title, xlabel="", ylabel="", rotate=0, limit_x=False):
    ax.set_title(title, fontsize=12, fontweight="bold", pad=10)
    ax.set_xlabel(xlabel, fontsize=10)
    ax.set_ylabel(ylabel, fontsize=10)
    if rotate:
        plt.setp(ax.get_xticklabels(), rotation=rotate, ha="right", fontsize=8)
    if limit_x:
        ax.xaxis.set_major_locator(plt.MaxNLocator(8))

def plot_pie_chart(df, col):
    fig, ax = plt.subplots(figsize=(6, 4))
    data = df[col].value_counts().head(6)
    ax.pie(data, labels=data.index, autopct="%1.1f%%", startangle=140, colors=sns.color_palette("viridis", len(data)))
    ax.set_title(f"Pie Chart: Distribution of {col}", fontsize=12, fontweight="bold")
    return fig

def plot_bar_chart(df, cat_col, num_col):
    fig, ax = plt.subplots(figsize=(6, 4))
    data = df.groupby(cat_col)[num_col].sum().sort_values(ascending=False).head(8)
    sns.barplot(x=data.index.astype(str), y=data.values, palette="viridis", ax=ax)
    clean_ax(ax, f"Bar Chart: Total {num_col} by {cat_col}", cat_col, f"Total {num_col}", rotate=35)
    fig.tight_layout()
    return fig
pie_chart = plot_pie_chart
bar_chart = plot_bar_chart
line_chart = plot_line_chart
area_chart = plot_area_chart
histogram = plot_histogram
scatter_plot = plot_scatter_plot
box_plot = plot_box_plot
heatmap = plot_heatmap
count_plot = plot_count_plot
violin_plot = plot_violin_plot
def plot_line_chart(df, date_col, num_col):
    fig, ax = plt.subplots(figsize=(6, 4))
    temp = df.copy()
    temp[date_col] = pd.to_datetime(temp[date_col], errors="coerce")
    temp = temp.dropna(subset=[date_col])
    monthly = temp.groupby(temp[date_col].dt.to_period("M"))[num_col].sum()
    monthly.index = monthly.index.astype(str)
    ax.plot(monthly.index, monthly.values, marker="o", color="#2c3e50", linewidth=2, markersize=4)
    clean_ax(ax, f"Line Chart: {num_col} Trend Over Time", date_col, num_col, rotate=45, limit_x=True)
    fig.tight_layout()
    return fig

def plot_area_chart(df, date_col, num_col):
    fig, ax = plt.subplots(figsize=(6, 4))
    temp = df.copy()
    temp[date_col] = pd.to_datetime(temp[date_col], errors="coerce")
    temp = temp.dropna(subset=[date_col])
    monthly = temp.groupby(temp[date_col].dt.to_period("M"))[num_col].sum().cumsum()
    monthly.index = monthly.index.astype(str)
    ax.fill_between(monthly.index, monthly.values, color="#16a085", alpha=0.45)
    ax.plot(monthly.index, monthly.values, color="#117864", linewidth=2)
    clean_ax(ax, f"Area Chart: Cumulative {num_col}", date_col, f"Cumulative {num_col}", rotate=45, limit_x=True)
    fig.tight_layout()
    return fig

def plot_histogram(df, num_col):
    fig, ax = plt.subplots(figsize=(6, 4))
    sns.histplot(df[num_col].dropna(), bins=25, kde=True, color="#2980b9", ax=ax)
    clean_ax(ax, f"Histogram: Distribution of {num_col}", num_col, "Frequency")
    fig.tight_layout()
    return fig

def plot_scatter_plot(df, x_col, y_col):
    fig, ax = plt.subplots(figsize=(6, 4))
    sns.scatterplot(data=df, x=x_col, y=y_col, color="#8e44ad", alpha=0.6, ax=ax)
    clean_ax(ax, f"Scatter Plot: {x_col} vs {y_col}", x_col, y_col)
    fig.tight_layout()
    return fig

def plot_box_plot(df, cat_col, num_col):
    fig, ax = plt.subplots(figsize=(6, 4))
    top_cats = df[cat_col].value_counts().head(6).index
    sns.boxplot(data=df[df[cat_col].isin(top_cats)], x=cat_col, y=num_col, palette="Set2", ax=ax)
    clean_ax(ax, f"Box Plot: {num_col} by {cat_col}", cat_col, num_col, rotate=30)
    fig.tight_layout()
    return fig

def plot_heatmap(df):
    fig, ax = plt.subplots(figsize=(6, 4))
    num_df = df.select_dtypes(include="number")
    if num_df.shape[1] >= 2:
        sns.heatmap(num_df.corr(), annot=True, fmt=".2f", cmap="coolwarm", ax=ax, square=True)
    ax.set_title("Heatmap: Correlation Matrix", fontsize=12, fontweight="bold")
    fig.tight_layout()
    return fig

def plot_count_plot(df, cat_col):
    fig, ax = plt.subplots(figsize=(6, 4))
    top_cats = df[cat_col].value_counts().head(8).index
    sns.countplot(data=df[df[cat_col].isin(top_cats)], x=cat_col, order=top_cats, palette="mako", ax=ax)
    clean_ax(ax, f"Count Plot: {cat_col}", cat_col, "Count", rotate=30)
    fig.tight_layout()
    return fig

def plot_violin_plot(df, cat_col, num_col):
    fig, ax = plt.subplots(figsize=(6, 4))
    top_cats = df[cat_col].value_counts().head(6).index
    sns.violinplot(data=df[df[cat_col].isin(top_cats)], x=cat_col, y=num_col, palette="pastel", ax=ax)
    clean_ax(ax, f"Violin Plot: {num_col} by {cat_col}", cat_col, num_col, rotate=30)
    fig.tight_layout()
    return fig
