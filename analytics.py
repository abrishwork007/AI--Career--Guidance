import matplotlib.pyplot as plt

GOLD = "#C9A227"
IVORY = "#F5F0E6"
CHARCOAL = "#0E0E10"
MUTED = "#8A8577"


class CareerAnalytics:
    @staticmethod
    def plot_matches(results):
        fig, ax = plt.subplots(figsize=(9, 4.5))
        fig.patch.set_facecolor(CHARCOAL)
        ax.set_facecolor(CHARCOAL)

        bars = ax.barh(results["Career"], results["Match Score"], color=GOLD, height=0.55)
        for bar in bars:
            ax.text(
                bar.get_width() + 1,
                bar.get_y() + bar.get_height() / 2,
                f"{bar.get_width():.1f}%",
                va="center",
                color=IVORY,
                fontsize=10,
            )

        ax.set_xlabel("Match score (%)", color=MUTED)
        ax.set_title("Top Career Matches", color=IVORY, fontsize=14, pad=14)
        ax.set_xlim(0, 100)
        ax.invert_yaxis()
        ax.tick_params(colors=IVORY)
        for spine in ax.spines.values():
            spine.set_visible(False)
        ax.xaxis.grid(True, color="#2A2830", linewidth=0.8)
        ax.set_axisbelow(True)
        fig.tight_layout()
        return fig
