import datetime

def clean_text(text):
    return text.strip().lower()

def log_event(message):

    with open("logs.txt","a") as f:

        f.write(
            str(datetime.datetime.now())
            + " : "
            + message
            + "\n"
        )
