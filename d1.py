# ---------------- DATE VALIDATION ----------------

def validate_date(date):

    if len(date) == 10 and date[4] == "-" and date[7] == "-":
        return True

    else:
        return False


# ---------------- INPUT FUNCTION ----------------

def get_input():

    # validate date
    while True:

        date = input("Enter date (YYYY-MM-DD): ")

        if validate_date(date):
            break

        else:
            print("Invalid date format!")

    # validate weight
    while True:

        try:
            weight = float(input("Enter your weight: "))
            break

        except:
            print("Enter numbers only!")

    return date, weight


# ---------------- SAVE DATA ----------------

def save_data(date, weight):

    file = open("gym.csv", "a")

    file.write(date + "," + str(weight) + "\n")

    file.close()


# ---------------- READ DATA ----------------

def read_data():

    records = []

    try:

        file = open("gym.csv", "r")

        for line in file:

            parts = line.strip().split(",")

            # dictionary record
            record = {
                "date": parts[0],
                "weight": float(parts[1])
            }

            records.append(record)

        file.close()

    except:

        print("No previous data found.")

    return records


# ---------------- ANALYSIS FUNCTION ----------------

def analyze(records):

    print("\n----- ANALYSIS -----")

    if len(records) == 0:
        print("No data available.")
        return

    # latest record
    latest = records[-1]

    print("Latest date:", latest["date"])
    print("Latest weight:", latest["weight"])

    # extract weights
    weights = [record["weight"] for record in records]

    # maximum
    print("Maximum weight:", max(weights))

    # minimum
    print("Minimum weight:", min(weights))

    # average
    average = sum(weights) / len(weights)

    print("Average weight:", round(average, 2))

    # recent change
    if len(weights) > 1:

        change = weights[-1] - weights[-2]

        if change > 0:
            print("You gained", round(change, 2), "kg")

        elif change < 0:
            print("You lost", abs(round(change, 2)), "kg")

        else:
            print("No weight change")

    # overall progress
    progress = weights[-1] - weights[0]

    if progress > 0:
        print("Overall progress: +", round(progress, 2), "kg")

    elif progress < 0:
        print("Overall progress:", round(progress, 2), "kg")

    else:
        print("Overall progress: No change")

    # trend
    if weights[-1] > weights[0]:
        print("Trend: Increasing")

    elif weights[-1] < weights[0]:
        print("Trend: Decreasing")

    else:
        print("Trend: Stable")


# ---------------- MAIN PROGRAM ----------------

date, weight = get_input()

save_data(date, weight)

records = read_data()

analyze(records)