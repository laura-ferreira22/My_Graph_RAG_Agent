import random
import time

def get_current_wait_time(hospital: str) -> int | str:
    hospital = hospital.strip().lower()

    mapping = {
        "a": "A",
        "b": "B",
        "c": "C",
        "d": "D",
        "hospital a": "A",
        "hospital b": "B",
        "hospital c": "C",
        "hospital d": "D",
    }

    hospital = mapping.get(hospital)

    if hospital not in ["A", "B", "C", "D"]:
        return f"Hospital {hospital} does not exist"

    time.sleep(1)
    

    return random.randint(0, 10000)