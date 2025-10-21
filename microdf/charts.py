import microdf as mdf
import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns
import labellines as ll

def quantile_chg_plot(v1, v2, w1=None, w2=None, q=np.arange(0.1, 1, 0.1),
    label1='Base', label2='Reform'):
    """ Create plot with one line per quantile boundary between base and
        reform.

    Args:
        v1: First set of values.
        v2: Second set of values.
        w1: First set of weights. Defaults to equal weight.
        w2: Second set of weights. Defaults to equal weight.
        q: Quantiles. Defaults to decile boundaries.
        label1: Label for left side of x-axis. Defaults to 'Base'.
        label2: Label for right side of x-axis. Defaults to 'Reform'.

    Returns:
        Axis.
    """
    # Calculate weighted quantiles.
    df = mdf.quantile_chg(v1, v2, w1, w2, q).transpose()
    # Prepare dataset for plotting.
    df.columns = ['base', 'reform']
    
    # Create the plot
    fig, ax = plt.subplots()
    
    # Plot lines connecting base to reform for each quantile
    for i, (idx, row) in enumerate(df.iterrows()):
        ax.plot([0, 1], [row['base'], row['reform']], '-o', alpha=0.7)
    
    # Set x-axis labels and ticks
    ax.set_xlim(-0.1, 1.1)
    ax.set_xticks([0, 1])
    ax.set_xticklabels([label1, label2])
    
    # Format y-axis
    ax.yaxis.set_major_formatter(mdf.CURRENCY_FORMATTER)
    
    # Add labels for each line at the right side
    for i, (idx, row) in enumerate(df.iterrows()):
        ax.text(1.05, row['reform'], idx, va='center', fontsize=8)
    
    # Styling
    plt.title('Change in disposable income quantile boundaries', loc='left')
    plt.ylabel('Disposable income')
    sns.despine(left=True, bottom=True)
    ax.grid(color=mdf.GRID_COLOR, axis='y')
    
    return ax


def quantile_pct_chg_plot(v1, v2, w1=None, w2=None, q=np.arange(0.1, 1, 0.1)):
    """ Create stem plot with percent change in decile boundaries.

    Args:
        v1: First set of values.
        v2: Second set of values.
        w1: First set of weights. Defaults to equal weight.
        w2: Second set of weights. Defaults to equal weight.
        q: Quantiles. Defaults to decile boundaries.

    Returns:
        Axis.
    """
    # Calculate weighted quantiles.
    df = mdf.quantile_chg(v1, v2, w1, w2, q).transpose()
    # Prepare dataset for plotting.
    df.columns = ['base', 'reform']
    df['pct_chg'] = df.reform / df.base - 1
    df['index_newline'] = np.where(df.index == '50th (median)',
                                   '50th\n(median)', df.index)
    # Plot.
    fig, ax = plt.subplots()
    markerline, stemlines, baseline = ax.stem(df.index_newline, df.pct_chg)
    plt.setp(baseline, color='gray', linewidth=0)
    ax.yaxis.set_major_formatter(mpl.ticker.FuncFormatter(
        lambda x, _: '{:.0%}'.format(x)))
    ax.yaxis.set_major_locator(mpl.ticker.MaxNLocator(integer=True))
    plt.title('Change to disposable income percentiles', loc='left')
    plt.ylabel('Change in disposable income at the percentile boundary')
    plt.xlabel('Disposable income percentile')
    sns.despine(left=True, bottom=True)
    ax.grid(color=mdf.GRID_COLOR, axis='y')
    plt.xticks(rotation=0)
    return ax
