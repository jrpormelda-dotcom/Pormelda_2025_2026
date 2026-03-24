def print_menu():
    print("[1] Print all data")
    print("[2] Select anime")
    print("[3] Update data")
    print("[4] Summarize data")
    print("[5] Exit")

def create_sample_dataset():
    data = [
        [2, 3, 1, 2, 4],
        [1, 0, 2, 1, 0],
        [0, 1, 2, 1, 3] 
    ]
    anime_titles = ["Dandadan", "Jujutsu Kaisen", "Spy x Family"]
    days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
    return data, anime_titles, days

def print_data(data, anime_titles, days):
    print("Anime Data:")
    for i, title in enumerate(anime_titles):
        print(f"{title}: {data[i]}")

def select_anime(data, anime_titles, days):
    print("Select an anime:")
    for i, title in enumerate(anime_titles):
        print(f"[{i}] {title}")
    choice = int(input("Enter choice: "))
    if 0 <= choice < len(anime_titles):
        print(f"{anime_titles[choice]}: {data[choice]}")
    else:
        print("Invalid choice.")

def update_data(data, anime_titles, days):
    print("Select an anime to update:")
    for i, title in enumerate(anime_titles):
        print(f"[{i}] {title}")
    anime_choice = int(input("Enter choice: "))

    if 0 <= anime_choice < len(anime_titles):
        print("Select a day to update:")
        for j, day in enumerate(days):
            print(f"[{j}] {day}")
        day_choice = int(input("Enter choice: "))

        if 0 <= day_choice < len(days):
            new_data = int(input("Enter new data: "))
            data[anime_choice][day_choice] = new_data
            print("Updated data:", anime_titles[anime_choice], "-", data[anime_choice])
        else:
            print("Invalid day choice.")
    else:
        print("Invalid anime choice.")

def summarize_data(data, anime_titles, days):
    print("Data Summary:")
    for i, title in enumerate(anime_titles):
        total_watched = sum(data[i])
        average_watched = total_watched / len(data[i])
        min_watched = min(data[i])
        max_watched = max(data[i])
        print(f"{title}:")
        print(f"  Total Episodes Watched: {total_watched}")
        print(f"  Average: {average_watched:.1f}")
        print(f"  Min: {min_watched}")
        print(f"  Max: {max_watched}")

# Main program
data, anime_titles, days = create_sample_dataset()

while True:
    print_menu()
    choice = input("Enter choice: ")

    if choice == "1":
        print_data(data, anime_titles, days)
    elif choice == "2":
        select_anime(data, anime_titles, days)
    elif choice == "3":
        update_data(data, anime_titles, days)
    elif choice == "4":
        summarize_data(data, anime_titles, days)
    elif choice == "5":
        print("Exiting program.")
        break
    else:
        print("Invalid choice. Please try again.")
