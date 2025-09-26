from datetime import datetime
DATE_TIME_FORMAT = "%Y-%m-%d %H:%M:%S"

def date_to_string(date):
    if not isinstance(date, datetime):
        raise TypeError("date debe ser una instancia de datetime")
    return date.strftime(DATE_TIME_FORMAT)

def string_to_date(date_string):
    if not date_string:
        raise ValueError("date_string no puede estar vacío o ser None")
    return datetime.strptime(date_string, DATE_TIME_FORMAT)

