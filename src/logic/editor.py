def set_count(di2_path, save_path, item_id, count):
    return run_command(di2_path, save_path, [
        "stash", "edit",
        "--item", item_id,
        "--count", str(count)
    ])