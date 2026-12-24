playlist = ["Believer", "Faded", "Havana", "Perfect"]

while True:
    print("1. Show 2. Add 3. Remove 4.Move to top 5. Quit")
    choice = input("Choose: ")

    if choice == "1":
        for i, song in enumerate(playlist, 1):
            print(i, "-", song)

    elif choice == "2":
        song = input("Song to add: ")
        playlist.append(song)

    elif choice == "3":
        song = input("Song to remove: ")
        if song in playlist:
            playlist.remove(song)
        else:
            print("Song not found.")

    elif choice == "4":
        song = input("Song to move on top: ")
        if song in playlist:
            playlist.remove(song)
            playlist.insert(0, song)
        else:
            print("Song not found")
    elif choice == "5":
        print("Closing....")
        break
    else:
        print("Choose 1-6.")
    
