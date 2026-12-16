import json
import matplotlib.pyplot as plt
import statistics as st

# convert the json into a list
with open("response_1797388986579-mukwanago2026-ranked.json", "r", encoding="utf-8") as file:
    sample = json.load(file)
    print("Load Successful!")

teamNumber = []
teamName = []
teamRank = []
teamEPA = []

for i in range(len(sample)):
    teamNumber.append(sample[i]["team"])
    teamName.append(sample[i]["team_name"])
    teamRank.append(sample[i]["record"]["qual"]["rank"])
    teamEPA.append(sample[i]["epa"]["total_points"])

print(teamNumber)
print(teamName)
print(teamRank)
print(teamEPA)
print("Number of teams: " + str(len(sample)))

averageEPA = sum(teamEPA) / len(teamEPA)
epaSD = st.pstdev(teamEPA)

print("Average EPA: " + str(averageEPA))
print("Standard Deviation: " + str(epaSD))
# print("Test SD: " + str(st.pstdev([5, 4, 17, 12])))


plt.scatter(teamRank, teamEPA)


for i in range(len(teamRank)):
    plt.text(teamRank[i], teamEPA[i] + 1, str(str(teamRank[i]) + ", " + str(teamEPA[i])))
    plt.text(teamRank[i], teamEPA[i] + 3, str(teamName[i]))
plt.show()