from datetime import datetime



def convert_date(date_str):

    date_str = date_str.replace("|", "").strip()

    date = datetime.strptime(date_str, "%d-%m-%Y %H:%M")

    return date