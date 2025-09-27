
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np

# Import data (Make sure to parse dates. Consider setting index column to 'date'.)
date =pd.read_csv('fcc-forum-pageviews.csv')

# Clean data
date = date.drop(date[date['value'] < date['value'].quantile(0.025)].index)
date = date.drop(date[date['value'] > date['value'].quantile(0.975)].index)

date['date'] = pd.to_datetime(date['date'])
monthly = (
        date.groupby(date['date'].dt.to_period('M'))['value']
        .mean()
        .reset_index()
    )

def draw_line_plot():
    fig=plt.figure(figsize=(12, 6))
    plt.title('Daily freeCodeCamp Forum Page Views 5/2016-12/2019')
    plt.plot(date['date'], date['value'])
    plt.xlabel('Date')
    plt.ylabel('Page Views')
    plt.gcf().autofmt_xdate()
    fig.savefig('line_plot.png')
    return fig

def draw_bar_plot():
    monthly['year'] = monthly['date'].dt.year
    monthly['Months'] = monthly['date'].dt.strftime('%B')
    fig=sns.catplot(
    data=monthly,
    x='year',
    y='value',
    hue='Months',
    kind='bar',
    )
    plt.xlabel('Years')
    plt.ylabel('Average Page Views')
    plt.title('Monthly Average Page Views by Year')
    fig.savefig('bar_plot.png')
    return fig

def draw_box_plot():
    monthly['year'] = monthly['date'].dt.year
    monthly['Months'] = monthly['date'].dt.strftime('%B')
    fig=fig, axes = plt.subplots(1, 2, figsize=(16, 6))
    sns.boxplot(
    data=monthly,
    x='year',
    y='value',
    ax=axes[0]
    )
    axes[0].set_title('Year-wise Box Plot (Trend)')
    axes[0].set_xlabel('Month')
    axes[0].set_ylabel('Average Page Views per Year')

    month_order = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
    sns.boxplot(
        data=monthly,
        x='Months',
        y='value',
        order=month_order,
        ax=axes[1]
     )
    axes[1].set_title('Month-wise Box Plot (Seasonality).')
    axes[1].set_xlabel('Year')
    axes[1].set_ylabel('Average Page Views per Month')
    axes[1].tick_params(axis='x', rotation=45)
    fig.savefig('box_plot.png')
    return fig
