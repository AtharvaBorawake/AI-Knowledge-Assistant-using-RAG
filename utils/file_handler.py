import os

def save_uploaded_files(uploaded_files):
    os.makedirs("temp_files", exist_ok=True)
    file_paths = []

    for file in uploaded_files:
        file_path = os.path.join("temp_files", file.name)

        with open(file_path, "wb") as f:
            f.write(file.getbuffer())

        file_paths.append(file_path)

    return file_paths