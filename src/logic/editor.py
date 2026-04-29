from logic.di2_commands import run_command

def list_stash(save_path):
    return run_command(save_path, ["stash", "ls"])

def show_item(save_path, item_id):
    return run_command(save_path, ["stash", "show", item_id])

def clone_item(save_path, item_id):
    return run_command(save_path, ["stash", "clone", item_id])

def remove_item(save_path, item_id):
    return run_command(save_path, ["stash", "rm", item_id])

def set_count(save_path, item_id, count):
    return run_command(save_path, [
        "stash", "edit",
        "--item", item_id,
        "--count", str(count)
    ])
    
def set_level(save_path, item_id, level):
    return run_command(save_path, [
        "stash", "edit",
        "--item", item_id,
        "--level", str(level)
    ])

def set_rarity(save_path, item_id, rarity):
    return run_command(save_path, [
        "stash", "edit",
        "--item", item_id,
        "--rarity", rarity
    ])

def set_durability(save_path, item_id, durability):
    return run_command(save_path, [
        "stash", "edit",
        "--item", item_id,
        "--durability", str(durability)
    ])
    
def max_weapon(save_path, item_id):
    run_command(save_path, [
        "stash", "edit",
        "--item", item_id,
        "--level", "40"
    ])

    run_command(save_path, [
        "stash", "edit",
        "--item", item_id,
        "--durability", "9999"
    ])
    
def add_item(save_path, archetype):
    return run_command(save_path, [
        "stash", "add",
        "--type", archetype
    ])
    
def clone_multiple(save_path, item_id, times):
    for _ in range(times):
        clone_item(save_path, item_id)

def set_money(save_path, amount):
    return run_command(save_path, [
        "player", "edit",
        "--money", str(amount)
    ])
    
def set_player_level(save_path, level):
    return run_command(save_path, [
        "player", "edit",
        "--level", str(level)
    ])