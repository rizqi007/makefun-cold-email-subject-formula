"""Print a reusable cold-email subject-line formula with a filled example."""

LINE = (
    "Formula: [measurable result] for [their company] "
    "in [timeframe], no [big pain] — e.g. "
    "'Cut Acme checkout drop-off 18% in 30 days, no redesign'"
)


def main():
    print(LINE)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
