topics = []
while True:
    
    print("----------------------------")
    print("    AI Learning Tracker     ")
    print("----------------------------\n")

    print("1. Add Topic")
    print("2. View All Topics")
    print("3. Mark Topic Completed")
    print("4. Delete Topic")
    print("5. Save Progress")
    print("6. Load Progress")
    print("7. Exit\n")

    choice = int(input("Enter your choice : "))
    
    print("You selected : ",choice)

    if choice == 7:
        print("Thank you for using AI Learning Tracker !!")
        break
    
    if choice == 1:
        topic = input("enter the topic : ")
        status = "Pending"
        
        new_topic = {
            "topic" : topic,
            "status" : status
        }
        
        topics.append(new_topic)
    
    if choice == 2:
        
        print("----- Topics -----")
        for i in topics:
            print(i["topic"], " - ", i["status"])
            
        print("----- Topics -----")
        
    if choice == 3:

        print("----- Topics -----")

        for index, i in enumerate(topics, start=1):
            print(index, ".", i["topic"], "-", i["status"])

        topic_number = int(input("Enter the topic number to mark as completed: "))

        index = topic_number - 1

        if 0 <= index < len(topics):

              topics[index]["status"] = "Completed"

              print("Topic marked as completed successfully!")

        else:

              print("Invalid topic number!")
              
    if choice == 4:
        
        print("----- Topics -----")

        for index, i in enumerate(topics, start=1):
            print(index, ".", i["topic"], "-", i["status"])
        
        topic_num = int(input("enter thr number to delete topic : "))
        
        ind = topic_num - 1
            
        if 0 <= ind < len(topics):
             topics.pop(ind)
             print("Topic deleted successfully!")
        else:
             print("Invalid topic number!")
             
    if choice == 5:

        file = open("progress.txt", "w")

        for i in topics:
            file.write(i["topic"] + "," + i["status"] + "\n")

        file.close()

        print("Progress saved successfully!")
     
    if choice == 6:

        try:

            file = open("progress.txt", "r")

            topics.clear()

            for line in file:

                line = line.strip()

                if line == "":
                    continue

                topic, status = line.split(",")

                new_topic = {
                    "topic": topic,
                    "status": status
                }

                topics.append(new_topic)

            file.close()

            print("Progress loaded successfully!")

        except FileNotFoundError:
            print("No saved progress found!")