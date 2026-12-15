# Game ID and Player Count Verification
games = {
    101: ("Chess", 2),
    102: ("Ludo", 4),
    103: ("Basketball", 5),
    104: ("Cricket", 11),
    105: ("Football", 11)
}

print("Available Game IDs:", {gid: info[0] for gid, info in games.items()})
game_id = int(input("Enter Game ID: "))
player_count = int(input("Enter number of players: "))

if game_id in games:
    game_name, required_players = games[game_id]
    if player_count == required_players:
        print(f"Right number of players ({player_count}) for {game_name}!")
    else:
        print(f"Incorrect player count for {game_name}. Required: {required_players}, Entered: {player_count}.")
else:
    print("Invalid Game ID.")
