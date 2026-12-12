tireCompounds=["Soft","Medium","Hard"]
baseTimes=[90.0,91.0,92.0]
degredation=[0.12,0.07,0.04]

pitStopTime=22.0

def formatTime(sec):
    minutes=int(sec//60)
    seconds=sec%60
    return f"{minutes} minutes {seconds:.2f} seconds"

def simRace(raceLength,tire,pitLap):
    totalTime=0
    tireAge=0
    lapTimes=[]

    for lap in range(1,raceLength+1):
        lapTime=baseTimes[tire]+tireAge*degredation[tire]

        lapTimes.append(lapTime)
        totalTime+=lapTime
        tireAge+=1

        if lap==pitLap and pitLap!=0:
            totalTime+=pitStopTime
            tireAge=0

    return totalTime,lapTimes

def displayResults(results):
    totalTime,lapTimes=results

    print("\nRace Results")

    for i in range(len(lapTimes)):
        print("Lap",i+1,":",round(lapTimes[i],3),"seconds")

    print("\nTotal Race Time:",formatTime(totalTime))

def main():
    print("F1 Strategy Simulator")

    raceLength=int(input("Enter race length: "))

    print("\nChoose tire compound:")
    for i in range(len(tireCompounds)):
        print(i+1,".",tireCompounds[i])

    tire=int(input("Choose tire compound: "))-1

    pitLap=int(input("Enter pit stop lap (0 for no stop): "))

    results=simRace(raceLength,tire,pitLap)
    displayResults(results)

if __name__=="__main__":
    main()
