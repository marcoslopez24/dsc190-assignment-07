import marimo

__generated_with = "0.13.0"
app = marimo.App(width="medium")


@app.cell
def _():
    import csv
    from pathlib import Path

    import matplotlib.pyplot as plt
    return Path, csv, plt


@app.cell
def _(Path, csv):
    events_path = Path(__file__).resolve().parents[1] / "data/features/events.csv"
    with events_path.open(newline="") as events_file:
        durations = [
            float(row["duration_minutes"])
            for row in csv.DictReader(events_file)
            if row["duration_minutes"]
        ]
    return (durations,)


@app.cell
def _(durations, plt):
    fig, ax = plt.subplots()
    ax.hist(durations, bins=30, edgecolor="white")
    ax.set_title("Distribution of Event Durations")
    ax.set_xlabel("Duration (minutes)")
    ax.set_ylabel("Events")
    fig
    return


if __name__ == "__main__":
    app.run()
