import os
import numpy as np
import matplotlib.pyplot as plt
from data_loader_BothDiv import DataLoader

def potential(axis, x, y, y2, y3):
    axis.plot(x, y, lw=2, color = "black", ls="--")
    axis.plot(x, y2, lw=2, color = "red")
    axis.plot(x, y3, lw=2, color = "blue")
    
    axis.set_ylim(-15, 5)
    axis.set_ylabel(
        r"$\phi \, \mathrm{[V]}$",
        fontsize = 14,
        labelpad=8
    )

def flux(axis, x, y, y2, y3):
    norm = 1e21
    axis.plot(x, y/norm, lw=2, color = "black", ls="--", zorder=3)
    axis.plot(x, y2/norm, lw=2, color = "red", zorder=2)
    axis.plot(x, y3/norm, lw=2, color = "blue", zorder=1)
    axis.set_ylim(-2.5, 2.5)
    axis.set_ylabel(
        r"$\Gamma \times 10^{21} \, \mathrm{[/(m^2 \cdot s)]}$",
        fontsize = 14,
        labelpad=10
    )

def mach_number(axis, x, y, y2, y3):
    axis.plot(x, y, lw=2, color = "black", ls="--")
    axis.plot(x, y2, lw=2, color = "red")
    axis.plot(x, y3, lw=2, color = "blue")

    axis.set_ylim(-1.8, 1.8)
    axis.set_ylabel(
        r"$V / C_{\mathrm{s}}$",
        fontsize = 14,
        labelpad=14
    )
    axis.axhline(-1, ls=":", c="black", alpha=0.5)
    axis.axhline(1, ls=":", c="black", alpha=0.5)

def density(axis, x, y, y2, y3):
    norm = 1e17
    axis.plot(x, y/norm, lw=2, color = "black", ls="--")
    axis.plot(x, y2/norm, lw=2, color = "red")
    axis.plot(x, y3/norm, lw=2, color = "blue")
    axis.set_ylim(0, 2.3)
    axis.set_ylabel(
        r"$n\times10^{17} \, \mathrm{[/m^3]}$",
        fontsize = 14,
        labelpad=18
    )

def setup_axes(ax):
    for a in ax:
        a.xaxis.set_ticks_position("both")
        a.yaxis.set_ticks_position("both")
        a.tick_params(labelsize=14)
        a.tick_params(axis="x", which="both", direction="in", length=4, width=1)
        a.tick_params(axis="y", which="both", direction="in", length=4, width=1)
        a.set_xlim(-7.85, 7.85)
        if a in ax[:-1]:
            a.set_xticklabels("")
        else:
            a.set_xlabel(
                r"$s \, \mathrm{[m]}$",
                fontsize=14
            )

def setup_color(ax, x1, x2):
    for a in ax:
        a.axvspan(-225, x1, color="purple", alpha=0.1, edgecolor="none")
        a.axvspan(x1, x2, color="skyblue", alpha=0.1, edgecolor="none")
        a.axvspan(x2, 225, color="purple", alpha=0.1, edgecolor="none")

def setup_lines(ax, x1, x2):
    for a in ax:
        a.axvline(x1, c="black", ls=":", alpha=0.5)
        a.axvline(x2, c="black", ls=":", alpha=0.5)

def plot_data(data1, data2):
    fig, ax = plt.subplots(4, 1, figsize=(5, 9))
    fig.subplots_adjust(wspace=0.2, hspace=0.075)
    setup_axes(ax)
    setup_lines(ax, -6, 6)
    
    potential(ax[0], data2[:,0], data2[:,1], data2[:,2], data2[:,3])
    mach_number(ax[1], data1[:,0], data1[:,4], data1[:,5], data1[:,6])
    flux(ax[2], data2[:,0], data2[:,4], data2[:,5], data2[:,6])
    density(ax[3], data1[:,0], data1[:,1], data1[:,2], data1[:,3])

    fig.savefig(
        f"{os.getcwd()}/fig/BothDiv_figSet_.png",
        dpi = 300,
        bbox_inches='tight', pad_inches=0.1
    )



if __name__ == "__main__":
    loader = DataLoader()
    data1, data2 = loader.load_pair("3.csv", "4.csv")
    plot_data(data1, data2)