import time
import datetime


currenttime = time.time()
formatedtime = f"{currenttime:,.4f}"
scientific = f"{currenttime:.2e}"






print(f"{"Seconds since January 1, 1970: " + formatedtime + " or " +  scientific  +  " in scientific notation"}")
print(f"{datetime.date.today().strftime("%b %d %Y")}")

