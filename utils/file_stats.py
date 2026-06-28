def export_stats(count: int, total: int):
    with open('stats.txt', 'w') as f:
        f.write(f'Your stats:\n * Total: {total} seconds\n * Count of sessions: {count}')