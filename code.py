tireCompounds=["Soft","Medium","Hard"]
baseTimes=[90.0,91.0,92.0]
degredation=[0.12,0.07,0.04]

pitStopTime=22.0

def simRace(raceLength,tire):
    totalTime=0
    tireAge=0
    lapTimes=[]

    for lap in range(1,raceLength+1):
        lapTime=baseTimes[tire]+tireAge*degredation[tire]

        lapTimes.append(lapTime)
        totalTime+=lapTime
        tireAge+=1

    return totalTime,lapTimes


def displayResults(results):
    totalTime,lapTimes=results

    print("\nRace Results")
    print("Total Time:",round(totalTime,2))

    for i in range(len(lapTimes)):
        print("Lap",i+1,":",round(lapTimes[i],3))

def compareStrategies(strategy1,strategy2):
    #Race strategies are a Work in Progress, it is harder to implement than I thought
    pass

def main():
    print("F1 Strategy Simulator")

    raceLength=int(input("Enter race length: "))

    print("1. Soft")
    print("2. Medium")
    print("3. Hard")

    tire=int(input("Choose tire compound: "))-1

    results=simRace(raceLength,tire)
    displayResults(results)

if __name__=="__main__":
    main()
