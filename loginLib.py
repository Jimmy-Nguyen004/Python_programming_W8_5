import hashlib

CREDENTIALS_FILE = "credentials.txt"
DELIMITER = ";"

def hash_password(PPassword: str) -> str:
    return hashlib.md5(PPassword.encode("UTF-8")).hexdigest()

def read_credentials() -> list[list[str]]:
    credentials: list[list[str]] = []
    with open(CREDENTIALS_FILE, "r", encoding="UTF-8") as source:
        for row in source:
            row = row.strip()
            if len(row) == 0:
                continue
            credentials.append(row.split(DELIMITER))
    return credentials
# print(readCredentials())

def write_credentials(PCredentials: list[list[str]]) -> None:
    with open(CREDENTIALS_FILE, "w", encoding="UTF-8") as filehandle:
        for user in PCredentials:
            filehandle.write(DELIMITER.join(user) + "\n")
    return None

def register(PUsername: str, PPassword: str) -> None:
    new_user_id = len(read_credentials())
    row = DELIMITER.join([str(new_user_id), PUsername, hash_password(PPassword)])
    with open(CREDENTIALS_FILE, "a", encoding="UTF-8") as filehandle:
        filehandle.write(row + "\n")
    return None

def login(PUsername: str, PPassword: str):
    password_hashed = hash_password(PPassword)
    credentials = read_credentials()
    for user in credentials:
        username = user[1]
        stored_password = user[2]
        if username == PUsername and stored_password == password_hashed:
            return user
    return []

def viewProfile(PUsername: str) -> list[str]:
    # Returns the user's row [id, username, hash], or [] if not found
    for user in read_credentials():
        if user[1] == PUsername:
            return user
    return []

def change_password(PUsername: str, PNewPassword: str) -> bool:
    credentials = read_credentials()
    for user in credentials:
        if user[1] == PUsername:
            user[2] = hash_password(PNewPassword)
            write_credentials(credentials)
            return True
    return False