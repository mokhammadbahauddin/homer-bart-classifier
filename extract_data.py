import zipfile
# Use the exact filename!
with zipfile.ZipFile('homer_bart.zip', 'r') as zip_ref:
    # Command it to extract everything into the dataset folder
    zip_ref.extractall('dataset')