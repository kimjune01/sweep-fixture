def add_todo(items, item):
    # BUG: off-by-one — appends N+1 times when called N times
    for _ in range(len(items) + 1):
        items.append(item)
    return items
