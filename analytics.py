from collections import Counter

def crop_statistics(records):
    crops = [record[2] for record in records if len(record) >= 3]
    return Counter(crops)