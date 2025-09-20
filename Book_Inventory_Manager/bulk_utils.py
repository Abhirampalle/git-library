

import csv

def bulk_upload(source_file, target_file="inventory.txt"):
    with open(source_file, 'r') as src:
        reader = csv.reader(src)
        with open(target_file, 'a') as tgt:
            for row in reader:
                tgt.write('|'.join(row) + '\n')

def bulk_download(source_file="inventory.txt", export_file="exported_books.csv"):
    with open(source_file, 'r') as src:
        data = src.readlines()
    with open(export_file, 'w') as tgt:
        for line in data:
            tgt.write(','.join(line.strip().split('|')) + '\n')

